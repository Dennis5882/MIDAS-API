"""Build the machine-readable index and retrieval chunks from docs/manual (no AI, no embeddings).

  docs/index/endpoints.json   one record per official endpoint: methods, article id/url, chapter and
                              section, Key list, JP-only flag
  docs/index/chunks.jsonl     docs/manual cut into retrieval chunks with the same metadata
  docs/index/site.json        compact copy for the GitHub Pages landing page (build_site.py)

All are generated; do not edit by hand. Confirmed article sources are recorded per chunk.

  python build_index.py
"""
import argparse
import collections
import glob
import json
import os
import re
import sys

import build_llms
import build_site
import check_fields as cf
import index_articles as ia
from check_coverage import fetch_bodies, fetch_top_toc_ko, shared_uri
from common import heading_id, load_manifest, strip_heading_id
from spec_source import load_json

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
OUT = os.path.join(ROOT, "docs", "index")
MAX_CHARS = 3500
FIELD_BLOCK = re.compile(r"<!-- om-fields:(\d+) -->.*?<!-- /om-fields -->", re.S)
SOURCE_LABEL = re.compile(r"^\s*(?:>\s*)?(?:[-*]\s+)?\*\*(?:원문|출처|Source)\b", re.I)
SOURCE_ID = re.compile(r"https://support\.midasuser\.com/hc/(?:en-us|ko)/articles/(\d+)")
INLINE_HEADING = re.compile(r"^\*\*[^*]+\*\*")
INLINE_SOURCE = re.compile(r"\[(?:원문|출처|Source)\]", re.I)
SOURCE_COLUMN = re.compile(r"\|\s*(?:원문|출처|Source)\s*\|\s*$", re.I)


def slug(heading):
    """GitHub's anchor for a heading: the text without its section id tag, slugged."""
    text = re.sub(r"^#+\s*", "", strip_heading_id(heading)).lower().replace("`", "")
    return re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", text))


_ANCHORS = {}


def anchor(section):
    """Anchor of a section heading: its language-neutral id (assign_section_ids.py) when it has
    one, else GitHub's anchor with the -1, -2 suffix of repeated headings."""
    path = section.get("path", "")
    if path not in _ANCHORS:
        out, seen, fenced = {}, {}, False
        try:
            with open(path, encoding="utf-8") as f:
                lines = f.read().splitlines()
        except OSError:
            lines = []
        for n, line in enumerate(lines):
            if line.startswith("```"):
                fenced = not fenced
            elif not fenced and re.match(r"#{1,6} ", line):
                base = slug(line)
                seen[base] = seen.get(base, -1) + 1
                out[n] = heading_id(line) or (f"{base}-{seen[base]}" if seen[base] else base)
        _ANCHORS[path] = out
    return _ANCHORS[path].get(section.get("start"), slug(section["heading"]))


TABLE_SEP = re.compile(r"^\|\s*:?-{3,}")
JSON_FENCE = re.compile(r"^```[ \t]*json(?:\s|$)", re.I)
JSON_BLOCK = re.compile(r"^(?P<fence>```[ \t]*json\b[^\n]*)\n(?P<body>.*?)^```[ \t]*$", re.I | re.M | re.S)
JSON_DECODER = json.JSONDecoder()
JSON_SPACE = re.compile(r'("(?:\\.|[^"\\])*")|\s+')
SPACE = re.compile(r"\s*")


def json_members(raw):
    """Read immediate members as source slices so numbers, strings and duplicate keys survive."""
    object_ = raw.startswith("{")
    pos = 1
    while True:
        start = SPACE.match(raw, pos).end()
        if raw[start] in "}]":
            break
        key, value_start = None, start
        if object_:
            key, key_end = JSON_DECODER.raw_decode(raw, start)
            value_start = SPACE.match(raw, raw.index(":", key_end) + 1).end()
        _, end = JSON_DECODER.raw_decode(raw, value_start)
        indent = raw[raw.rfind("\n", 0, start) + 1:start]
        lead = (indent if not indent.strip() else "  ") + raw[start:value_start]
        yield key, lead, raw[value_start:end]
        pos = SPACE.match(raw, end).end()
        if raw[pos] != ",":
            break
        pos += 1


def scalar_list(raw):
    """A list holding only scalars, such as one row of a DATA table."""
    return raw.startswith("[") and all(value[:1] not in ("{", "[") for _, _, value in json_members(raw))


def partition_json(raw, limit):
    """Group adjacent object members or array elements under the original enclosing keys."""
    if len(raw) <= limit or raw[0] not in "{[":
        return [raw]
    members = list(json_members(raw))
    if not members:
        return [raw[0] + raw[-1]]
    closing_indent = raw.rsplit("\n", 1)[-1][:-1]
    opening = raw[0] + "\n"
    closing = "\n" + (closing_indent if not closing_indent.strip() else "") + raw[-1]

    # Every group of DATA rows needs the column labels from the same table.
    head = next((lead + value for key, lead, value in members if key == "HEAD"), "")
    parts, group = [], []

    def render(items):
        labels = [head] if head and any(key == "DATA" for key, _ in items) and not any(
            key == "HEAD" for key, _ in items) else []
        return opening + ",\n".join(labels + [text for _, text in items]) + closing

    for key, lead, value in members:
        # Split a large child only after accounting for its entire enclosing structure.
        room = limit - len(render([(key, lead)]))
        if key is None and (value[0] not in "{[" or scalar_list(value)):
            # A scalar element or a DATA row is indivisible: the row must keep all its columns.
            pieces = [value if len(value) <= room else JSON_SPACE.sub(lambda m: m[1] or "", value)]
        else:
            # Objects and nested arrays inside an array are split like any other member.
            pieces = partition_json(value, room)
        for part_number, piece in enumerate(pieces):
            member = (key, lead + piece)
            if group and (part_number or len(render([*group, member])) > limit):
                parts.append(render(group))
                group = []
            group.append(member)
    if group:
        parts.append(render(group))
    return [part if len(part) <= limit else JSON_SPACE.sub(lambda m: m[1] or "", part) for part in parts]


PART_PREFIX = 4  # carry text before a split block into its first part when it is this short (fraction of limit)


def split_lines(fence, body, limit):
    """Fallback for a block that cannot be parsed: cut at line boundaries, each piece fenced."""
    pieces, cur, size = [], [], 0
    room = limit - len(fence) - len("\n\n```") - len("(일부: 999/999)\n\n")
    for line in body.split("\n"):
        if cur and size + len(line) + 1 > room:
            pieces.append("\n".join(cur))
            cur, size = [], 0
        cur.append(line)
        size += len(line) + 1
    if cur:
        pieces.append("\n".join(cur))
    return pieces


def split_oversized_chunk(text, limit):
    """Split around JSON fences, then split any individual fence that exceeds the limit.

    Short text before a split block goes into its first part and short text after it into its
    last part, so no part is left holding only a heading or caption.
    """
    if len(text) <= limit:
        yield text
        return
    out = []
    pending, cursor = "", 0
    for match in JSON_BLOCK.finditer(text):
        pending += text[cursor:match.start()]
        cursor = match.end()
        block = match[0]
        if len(pending) + len(block) <= limit:
            pending += block
            continue
        if len(block) <= limit:
            # Keep nearby specifications and captions with an intact JSON example if it fits
            # after removing indentation. The content of each JSON line stays the same.
            compact = "\n".join(line.lstrip(" \t") for line in block.split("\n"))
            if len(pending) + len(compact) <= limit:
                pending += compact
                continue
        prefix = pending.strip("\n")
        if prefix.strip() and len(prefix) > limit // PART_PREFIX:
            out.append(prefix)
            prefix = ""
        pending = ""
        if len(block) <= limit:
            pending = (prefix + "\n\n" if prefix.strip() else "") + block
            continue
        fence = match["fence"]
        raw = match["body"].strip()
        try:
            json.loads(raw)
            parsed = True
        except json.JSONDecodeError:
            value, note = load_json(raw)
            parsed = value is not None
            if parsed:
                raw = json.dumps(value, ensure_ascii=False, indent=2)
            else:
                print(f"warning: JSON block not parsed ({note}); split by line", file=sys.stderr)
        lead = prefix + "\n\n" if prefix.strip() else ""
        # Reserve space for the lead text, both fences, newlines and the largest possible part label.
        digits = len(str(len(raw)))
        overhead = len(lead) + len(f"(일부: {'9' * digits}/{'9' * digits})\n\n{fence}\n\n```")
        pieces = partition_json(raw, limit - overhead) if parsed else split_lines(fence, raw, limit - len(lead))
        for number, piece in enumerate(pieces, 1):
            out.append(f"{lead if number == 1 else ''}(일부: {number}/{len(pieces)})\n\n{fence}\n{piece}\n```")
    pending += text[cursor:]
    tail = pending.strip("\n")
    if tail.strip():
        if out and len(out[-1]) + len(tail) + 2 <= limit and (trivial(tail) or len(tail) <= limit // PART_PREFIX):
            out[-1] += "\n\n" + tail
        else:
            out.append(tail)
    for part in out:
        if not trivial(part):
            yield part


def split_text(lines, limit=MAX_CHARS, *, split_json=True):
    """Split at blank lines and repeat the header of split tables.

    Split large JSON at member boundaries. Other fenced blocks can be split by line
    after twice the target size, with a fence around each piece.
    """
    parts, cur, size, fenced, fence_open, header = [], [], 0, False, "", []
    for line in lines:
        if line.startswith("```"):
            fenced = not fenced
            fence_open = line if fenced else ""
        elif fenced and size >= limit * 2 and not JSON_FENCE.match(fence_open):
            parts.append("\n".join(cur + ["```"]).strip("\n"))
            cur, size = [fence_open], 0
        elif not fenced and line.startswith("|"):
            if TABLE_SEP.match(line) and cur and cur[-1].startswith("|"):
                header = [cur[-1], line]
            elif header and size >= limit:
                parts.append("\n".join(cur).strip("\n"))
                cur, size = list(header), sum(len(h) + 1 for h in header)
        elif not fenced:
            header = []
        cur.append(line)
        size += len(line) + 1
        if not fenced and line.strip() == "" and size >= limit:
            parts.append("\n".join(cur).strip("\n"))
            cur, size = [], 0
    if "".join(cur).strip():
        parts.append("\n".join(cur).strip("\n"))
    return [chunk for part in parts for chunk in split_oversized_chunk(part, limit * 2)] if split_json else parts


# subsection headings that never name an endpoint ("### Request Example"); matched at the start only,
# so an endpoint title such as "/db/SPFC – Response Spectrum Functions" is not mistaken for one
GENERIC = re.compile(r"^(?:Python|예제|HTTP|Specifications|Request|Response|JSON Schema|Input URI|"
                     r"Active Methods|파라미터|Parameters|전체|개요|공통)", re.I)
# content written by this repository, not taken from the official manual
REPO_AUTHORED = re.compile(r"Python|워크플로|Workflow", re.I)


def bare(heading):
    return re.sub(r"^#+\s*(?:\d+(?:\.\d+)*\.?\s*)?", "", heading).strip("` ")


def generic(heading):
    text = bare(heading)
    return bool(GENERIC.match(text) or re.search(r"워크플로|Workflow", text, re.I))


def split_python(text):
    """(official text, repo-authored text). Every ```python block in docs/manual was written by this
    repository (README), so it is moved out together with a label line such as "**Python 예제**"."""
    keep, moved, fenced, py = [], [], False, False
    for line in text.split("\n"):
        if line.startswith("```"):
            if not fenced and line[3:].strip().lower() in ("python", "py"):
                py = True
                while keep and not keep[-1].strip():
                    keep.pop()
                if keep and "python" in keep[-1].lower() and not keep[-1].startswith("#"):
                    moved.append(keep.pop())
            fenced = not fenced
            (moved if py else keep).append(line)
            if not fenced:
                py = False
                keep.append("")
            continue
        (moved if py else keep).append(line)
    return "\n".join(keep).strip(), "\n".join(moved).strip()


def trivial(text):
    """Nothing left once headings, rules and generated markers are removed."""
    return not re.sub(r"<!--.*?-->|^-{3,}\s*$|^#+ .*$", "", text, flags=re.M).strip()


def pack(raw, locations, limit=MAX_CHARS):
    """Join consecutive pieces of the same group (endpoint section + source) up to the limit, so an
    endpoint's URI, methods, table and request example travel together instead of as 100-char scraps."""
    out = []
    for p in raw:
        last = out[-1] if out else None
        if (last and last["_group"] == p["_group"] and last["articles"] == p["articles"]
                and last["candidate_articles"] == p["candidate_articles"] and last["_refs"] == p["_refs"]
                and len(last["text"]) + len(p["text"]) + 2 <= limit):
            last["text"] += "\n\n" + p["text"]
            last["endpoints"] = sorted(set(last["endpoints"]) | set(p["endpoints"]))
            last["jp_only"] = last["jp_only"] or p["jp_only"]
            if last["heading"] != p["heading"]:
                last["heading"] = p["_host_trail"]
        else:
            out.append(dict(p))
    counter, final = collections.Counter(), []
    for c in out:
        # Pack first to retain the original context and boundaries of normal-sized chunks.
        for part in split_oversized_chunk(c["text"], limit * 2):
            n = counter[(c["file"], c["_slug"])]
            counter[(c["file"], c["_slug"])] += 1
            cid = f"{c['file'][:-3]}:{c['_slug']}:{n}"
            record = {"id": cid, **{k: c[k] for k in FIELDS}, "text": part}
            if c["candidate_articles"]:
                record["candidate_articles"] = c["candidate_articles"]
            if c["source"] != "repo-example":
                for aid in c["articles"]:
                    for ref, kind in sorted(c["_refs"]):
                        locations[aid][ref, kind].append(cid)
            final.append(record)
    return final


FIELDS = ("file", "heading", "anchor", "source", "endpoints", "articles", "jp_only", "text")


def ancestry(sections):
    """{(path, start): [ancestor sections, outermost first]} using heading levels."""
    out = {}
    for path in {s["path"] for s in sections}:
        stack = []
        for s in sorted((x for x in sections if x["path"] == path), key=lambda x: x["start"]):
            while stack and stack[-1]["level"] >= s["level"]:
                stack.pop()
            out[(path, s["start"])] = list(stack)
            stack.append(s)
    return out


def section_key(section):
    return section["path"], section["start"]


def direct_sources(text, metadata):
    return {aid for line in text.splitlines() if SOURCE_LABEL.match(line)
            for aid in SOURCE_ID.findall(line) if aid in metadata}


def source_blocks(text, metadata):
    """Yield text partitions with their local source citations and optional heading."""
    lines = text.splitlines()
    start, ids, heading, fenced = 0, set(), None, False
    for n, line in enumerate(lines):
        if line.startswith("```"):
            fenced = not fenced
        match = INLINE_HEADING.match(line)
        if fenced or match is None or SOURCE_LABEL.match(line):
            continue
        local = set(SOURCE_ID.findall(line)) & metadata.keys() if INLINE_SOURCE.search(line) else set()
        if local or ids:
            yield "\n".join(lines[start:n]), ids, heading
            start, ids, heading = n, local, match[0].strip("*") if local else None
    yield "\n".join(lines[start:]), ids, heading


def table_sources(text, metadata):
    """Keep a source-named column on the rows it supports, along with the table header."""
    lines = text.splitlines()
    start = n = 0
    while n + 1 < len(lines):
        if not (lines[n].startswith("|") and SOURCE_COLUMN.search(lines[n]) and TABLE_SEP.match(lines[n + 1])):
            n += 1
            continue
        header = lines[n:n + 2]
        end = n + 2
        while end < len(lines) and lines[end].startswith("|"):
            end += 1
        rows = [(line, set(SOURCE_ID.findall(line.rstrip("| ").rsplit("|", 1)[-1])) & metadata.keys())
                for line in lines[n + 2:end]]
        if any(ids for _, ids in rows):
            yield "\n".join(lines[start:n]), set()
            for line, ids in rows:
                yield "\n".join([*header, line]), ids
            start = end
        n = end
    yield "\n".join(lines[start:]), set()


def infer_sources(text, endpoints, by_uri):
    variants = set(ia.VARIANT_RE.findall(text))
    return {a["id"] for uri in endpoints for a in by_uri.get(uri, ())
            if not shared_uri(uri) or variants & ia.variant_pairs(a)}


def mapped_sources(sections, mapping, children, metadata):
    matches_by_section = collections.defaultdict(list)
    for aid in mapping.keys() & metadata.keys():
        for filename, label in mapping[aid]:
            for section in cf.mapped_sections(aid, sections, {aid: [(filename, label)]}):
                matches_by_section[section_key(section)].append((aid, label))
    sources = collections.defaultdict(set)
    for key, matches in matches_by_section.items():
        for aid, label in matches:
            qualifier = re.search(r"\(([^()]+)\)\s*$", label)
            children_with_label = [child for child in children[key]
                                   if qualifier and qualifier[1].casefold() in child["heading"].casefold()]
            target = section_key(children_with_label[0]) if len(matches) > 1 and len(children_with_label) == 1 else key
            sources[target].add(aid)
    return sources


def document_chunks(sections, mapping, metadata, by_uri, jp_endpoints):
    tree = ancestry(sections)
    children = collections.defaultdict(list)
    for section in sections:
        parents = tree[section_key(section)]
        if parents:
            children[section_key(parents[-1])].append(section)
    own, extras, direct = {}, {}, {}
    for section in sections:
        key = section_key(section)
        lines = section["text"].splitlines()
        if children[key]:
            lines = lines[:children[key][0]["start"] - section["start"]]
        text = "\n".join(lines).strip()
        extras[key] = [(match[1], match[0]) for match in FIELD_BLOCK.finditer(text)]
        own[key] = FIELD_BLOCK.sub("", text).strip()
        direct[key] = direct_sources(own[key], metadata)
    mapped = mapped_sources(sections, mapping, children, metadata)
    raw, candidates = [], collections.defaultdict(set)
    for s in sections:
        if s["level"] > 3 or re.search(r"Table of Contents|목차", s["heading"]):
            continue
        key = section_key(s)
        parents = tree[key]
        text = own[key]
        chain = parents + [s]
        eps = sorted(set().union(*(x["endpoints"] for x in chain)))
        ids = direct[key] or next((direct[section_key(x)] for x in reversed(parents)
                                   if direct[section_key(x)]), set())
        if not ids:
            for ancestor in reversed(chain):
                akey = section_key(ancestor)
                specs = [direct[section_key(child)] for child in children[akey]
                         if bare(child["heading"]).casefold().startswith("specifications")]
                ids = set().union(*specs) or mapped[akey]
                if ids:
                    break
        possible = set()
        if not ids and eps and not any("공통" in x["heading"] for x in chain):
            private_text = "\n".join([text, *(own[section_key(x)] for x in parents),
                                      *(own[section_key(x)] for host in chain for x in children[section_key(host)]
                                        if generic(x["heading"]) and not direct[section_key(x)])])
            possible = infer_sources(private_text, eps, by_uri)
            if len(possible) == 1:
                ids, possible = possible, set()
        trail = " > ".join(re.sub(r"^#+\s*", "", x["heading"]) for x in chain)
        # the group a piece is packed into: the outermost section of the chain that names an endpoint,
        # else the level-2 section
        host = next((x for x in chain if x["level"] >= 2 and x["endpoints"]), None) \
            or ([x for x in chain if x["level"] == 2] or chain)[0]
        host_chain = chain[: chain.index(host) + 1]
        host_slug = "/".join(slug(x["heading"]) for x in host_chain)
        host_trail = " > ".join(re.sub(r"^#+\s*", "", x["heading"]) for x in host_chain)
        ref_section = s if (direct[key] or mapped[key]) and not generic(s["heading"]) else host
        ref = f"{s['file']}#{anchor(ref_section)}"
        kind = "supplement" if ref_section is not host else "section"
        links = {(ref, kind)}
        for aid in possible:
            candidates[aid].add(ref)
        source = "repo-example" if any(REPO_AUTHORED.search(bare(x["heading"])) for x in chain) else "om"
        if source == "repo-example":
            pieces = [(host_slug + "/example", trail, ids, possible, source, text, links)]
        else:
            pieces = []
            for block, local, label in source_blocks(text, metadata):
                official, python = split_python(block)
                for fragment, row_ids in table_sources(official, metadata):
                    own_ids = row_ids or local
                    block_ref = {(f"{s['file']}#{anchor(s)}", "supplement")} if own_ids else links
                    title = f"{trail} > {label}" if label else trail
                    pieces.append((host_slug, title, own_ids or ids, set() if own_ids else possible,
                                   "om", fragment, block_ref))
                pieces.append((host_slug + "/example", trail, local or ids, set() if local else possible,
                               "repo-example", python, links))
        for aid, blk in extras[key]:
            pieces.append((f"{host_slug}/om-fields-{aid}", f"{host_trail} > OM 원문 추가 필드",
                           {aid}, set(), "om-verbatim", blk, {(f"{s['file']}#{anchor(host)}", "om-fields")}))
        for pslug, ptrail, pids, pending, psource, ptext, refs in pieces:
            for part in split_text(ptext.split("\n"), split_json=False):
                if trivial(part):
                    continue
                raw.append({
                    "_slug": pslug, "_group": (s["file"], pslug), "_host_trail": host_trail,
                    "_refs": refs,
                    "file": s["file"], "heading": ptrail, "anchor": anchor(host), "source": psource,
                    "endpoints": eps, "articles": sorted(pids), "candidate_articles": sorted(pending),
                    "jp_only": any(e in jp_endpoints for e in eps), "text": part,
                })
    locations = collections.defaultdict(lambda: collections.defaultdict(list))
    return pack(raw, locations), locations, candidates


def article_locations(article, locations):
    """Own locations, or for a legacy article without any, those of every successor.

    A successor's documentation is a navigation target for the legacy article. Its chunks
    retain their original citation through source_article_id.
    """
    aid = article["id"]
    if locations[aid] or not article.get("legacy_of"):
        return [{"ref": ref, "kind": kind, "chunk_ids": ids}
                for (ref, kind), ids in sorted(locations[aid].items())]
    return [{"ref": ref, "kind": "legacy-reference", "chunk_ids": ids, "source_article_id": source}
            for source in article["legacy_of"]
            for (ref, kind), ids in sorted(locations[source].items())]


def main():
    argparse.ArgumentParser().parse_args()
    os.makedirs(OUT, exist_ok=True)
    articles = fetch_bodies()
    manifest = load_manifest()
    with open(os.path.join(ROOT, "docs", "manual", "jp_only.json"), encoding="utf-8") as stream:
        jp = json.load(stream)
    jp_endpoints = {x["uri"].lstrip("/").upper() for x in jp["exclude"] if x["type"] == "endpoint"}
    sections, _ = cf.load_sections()
    links, catalogs = ia.toc_links(articles, fetch_top_toc_ko())
    metadata, by_uri = ia.collect(articles, manifest, links, catalogs)
    ia.classify(by_uri)
    chunks, locations, candidates = document_chunks(sections, cf.mapped_headings(), metadata, by_uri, jp_endpoints)
    with open(os.path.join(OUT, "chunks.jsonl"), "w", encoding="utf-8", newline="\n") as f:
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    # an endpoint is documented when docs/manual has a section for it (PSC is listed but on hold)
    tagged = {e for c in chunks if c["source"] != "repo-example" for e in c["endpoints"]}
    records = []
    for uri, entries in sorted(by_uri.items()):
        for article in entries:
            aid = article["id"]
            article["locations"] = article_locations(article, locations)
            article["doc"] = sorted({loc["ref"] for loc in article["locations"]})
            pending = candidates[aid] - set(article["doc"])
            if pending:
                article["doc_candidates"] = sorted(pending)
        records.append(ia.summarize(uri, entries, uri in jp_endpoints, uri in tagged))
    with open(os.path.join(OUT, "endpoints.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"_note": "Generated by scripts/manual_sync/build_index.py from the official online manual and docs/manual. Do not edit.",
                   "schema_version": 2, "endpoints": records}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    sizes = sorted(len(c["text"]) for c in chunks)
    by_source = collections.Counter(c["source"] for c in chunks)
    print(f"endpoints: {len(records)} (documented {sum(r['documented'] for r in records)})  "
          f"chunks: {len(chunks)} {dict(by_source)}  chunk chars median {(sizes or [0])[len(sizes)//2]} "
          f"max {max(sizes, default=0)}")
    # llms.txt reads the files just written, so its figures match the index. A run into another
    # folder (tests) keeps its llms.txt there instead of touching the repository root.
    default = os.path.abspath(OUT) == os.path.abspath(build_llms.INDEX_DIR)
    build_llms.main(index_dir=OUT, out=build_llms.OUT if default else os.path.join(OUT, "llms.txt"))
    build_site.main(index_dir=OUT)
    if default:
        update_readme_counts(os.path.join(ROOT, "README.md"), len(records),
                             sum(r["documented"] for r in records), len(chunks))


README_COUNTS = re.compile(r"^(\| AI 검색용 색인 \| .*?엔드포인트 )[\d,]+(개, 문서화 )[\d,]+(개, 청크 )[\d,]+(개)", re.M)


def update_readme_counts(path, endpoints, documented, chunks):
    """Write the generated index counts into the README row that validate_manual.py checks."""
    with open(path, encoding="utf-8", newline="") as stream:
        text = stream.read()
    updated, found = README_COUNTS.subn(
        lambda m: f"{m[1]}{endpoints:,}{m[2]}{documented:,}{m[3]}{chunks:,}{m[4]}", text)
    if not found:
        print("warning: README.md has no AI index counts row", file=sys.stderr)
    elif updated != text:
        with open(path, "w", encoding="utf-8", newline="") as stream:
            stream.write(updated)
        print(f"README.md index counts updated: {endpoints:,} / {documented:,} / {chunks:,}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
