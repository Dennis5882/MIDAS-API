"""Check docs/civil-designer/ against the export it was built from. Does not use convert.py.

  python -X utf8 check.py <export folder> [output folder]

Reads both sides as one ordered flow per page (text, tables, code blocks with their captions,
images, links) and compares it after normalisation (whitespace and Markdown markup removed). The
provider-confirmed corrections in corrections.json are undone in the output first, so any difference
that is not listed there counts as a problem, and so does a listed one that is not in the output. Also
compares the published pictures with the originals outside the covered regions, and the methods and
parameter keys in site.json with the sections, and resolves every link. The URL and the methods a
section shows must also be those in its heading, the list table and site.json, and every image file
must be shown somewhere. Exit 1 on any difference.
"""
import hashlib
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "manual_sync"))
from common import HEADING_ID_RE, fence_mask  # noqa: E402  the id and fence rules of the main manual

RULES = json.loads((Path(__file__).resolve().parent / "images.json").read_text(encoding="utf-8"))
CORRECTIONS = json.loads((Path(__file__).resolve().parent / "corrections.json").read_text(encoding="utf-8"))["corrections"]
MARK = re.compile("\ue000(\\d+)\ue001")
# Link to the authoring site whose text is not the beginning of the title of the page it means.
LINK_EXCEPTIONS = {"MAPI-Key": "BaseURLandAPI-Key"}


def squash(s):
    return re.sub(r"[\s\u200b\ufeff]+", "", s)


def tags_off(s):
    return html.unescape(re.sub(r"<[^>]*>", "", s))


# ------------------------------------------------ source side: regular expressions over the HTML

def source_page(path):
    s = path.read_text(encoding="utf-8")
    title = squash(html.unescape(re.search(r'data-title="([^"]*)"', s).group(1)))
    s = re.sub(r"<svg.*?</svg>", "", s[s.index("<article>"):s.index("</article>")], flags=re.S)
    if "wolai-sub-page" in s:
        return {"title": title, "index": True}
    items, links, pictures = [], [], []

    def mark(*item):
        items.append(item)
        return f"\ue000{len(items) - 1}\ue001"

    def table(m):
        rows = [[squash(tags_off(c)) for c in re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", row, re.S)]
                for row in re.findall(r"<tr>(.*?)</tr>", m[1], re.S)]
        return m[0] if len(rows) == 1 and len(rows[0]) == 1 else mark("table", rows)

    def code(m):
        text = tags_off(m[1])
        cut = max(text.rfind("}"), text.rfind("]")) + 1  # what follows the JSON is its caption
        return mark("code", *((squash(text[:cut]), squash(text[cut:])) if cut else (squash(text), "")))

    def image(m):
        file = path.parent.joinpath(*unquote(m[1]).split("/"))
        rule = RULES[hashlib.sha256(file.read_bytes()).hexdigest()[:16]]
        if "skip" in rule:
            return ""
        pictures.append((rule["name"], file, rule.get("mask", [])))
        return mark("image", rule["name"], title)

    for href, text in re.findall(r'<a\b[^>]*href="([^"]*)"[^>]*>(.*?)</a>', s, re.S):
        file = unquote(href).partition("#")[0]
        inside = not re.match(r"https?:|/", file)
        links.append((squash(tags_off(text)), path.parent.joinpath(*file.split("/")).resolve() if inside else None))
    boxes = [squash(tags_off(t)) for t in re.findall(r"<table>(.*?)</table>", s, re.S) if len(re.findall(r"<t[dh]\b", t)) == 1]
    s = re.sub(r"<table>(.*?)</table>", table, s, flags=re.S)
    s = re.sub(r"<pre>(.*?)</pre>", code, s, flags=re.S)
    s = re.sub(r'<img\b[^>]*src="([^"]*)"[^>]*>', image, s)
    text, flow, at = squash(tags_off(s)), [], 0
    for m in MARK.finditer(text):
        flow += [("text", text[at:m.start()]), items[int(m[1])]]
        at = m.end()
    flow = [f for f in flow + [("text", text[at:])] if f != ("text", "")]
    uri = re.fullmatch(r"\{baseurl\}\+(/[A-Z]+/[A-Z]+)", boxes[0])[1] if boxes else ""
    return {"title": title, "path": path.resolve(), "uri": uri, "flow": flow, "links": links,
            "pictures": pictures, "boxes": len(boxes),
            "methods": re.split("[、,]", boxes[1].upper()) if boxes else []}


# ------------------------------------------------ output side: the Markdown

LINK = re.compile(r"(?<![!\\])\[((?:\\.|[^\]\\])*)\]\(([^)]*)\)")


def md_text(s):
    s = LINK.sub(r"\1", s)
    s = re.sub(r"</?(?:br|details|summary)>", "", s)
    s = re.sub(r"(?<!\\)(?:\*\*|`)", "", s)
    return squash(html.unescape(re.sub(r"\\([\\*`~|<_\[#>+.)-])", r"\1", s)))


def flow_keys(flow):
    keys = {row[0] for f in flow if f[0] == "table" and f[1][0][1:2] == ["数据类型"] for row in f[1][1:]}
    return sorted(keys | {k for f in flow if f[0] == "code" for k in re.findall(r'"([^"]+)":', f[1])})


def undo_corrections(anchor, lines, problems):
    """The section as it was before the corrections. Last one first; each must be there exactly as
    often as listed, otherwise undoing it would also touch text that was not corrected."""
    text = "\n".join(lines)
    for c in reversed(CORRECTIONS):
        if anchor in c["sections"]:
            find, replace = ("\n".join([v] if isinstance(v, str) else v) for v in (c["find"], c["replace"]))
            if not replace:
                problems.append(f"correction {c['ids']} in {anchor}: empty replace cannot be undone; "
                                "keep some of the text around it in find and replace")
                continue
            if text.count(replace) != c["count"]:
                problems.append(f"correction {c['ids']} in {anchor}: {text.count(replace)} times in the output, "
                                f"listed {c['count']}: {replace[:60]!r}")
            text = text.replace(replace, find)
    return text.split("\n")


def markdown_sections(path, problems):
    """Each section with its corrections undone, plus what the published text itself has to say."""
    lines = path.read_text(encoding="utf-8").split("\n")
    code = fence_mask(lines)
    heads = [i for i, (line, c) in enumerate(zip(lines, code)) if not c and HEADING_ID_RE.search(line)]
    for at, end in zip(heads, heads[1:] + [len(lines)]):
        published = markdown_section(path.name, lines[at], lines[at + 1:end], code[at + 1:end])
        source = undo_corrections(published["anchor"], lines[at + 1:end], problems)
        section = markdown_section(path.name, lines[at], source, fence_mask(source))
        yield section | {"keys": flow_keys(published["flow"]), "published": published}


def markdown_section(file, heading, lines, code):
    head = re.sub(r"^#+ [\d.]+ ", "", HEADING_ID_RE.sub("", heading))
    uri, _, title = head.rpartition(" — ")
    flow, texts, links, block, table, caption = [], [], [], None, None, ""
    for line, fenced in zip(lines, code):
        if fenced:
            if block is None:
                block, caption = [], ""
                if uri and texts and flow[-1][0] == "text" and re.fullmatch(r"\*\*.*\*\*", texts[-1]):
                    caption = md_text(texts.pop())
                    flow.pop()
            elif re.match(r"\s*```", line):
                flow.append(("code", squash("".join(block)), caption))
                block = None
            else:
                block.append(line)
            continue
        if not line.strip() or line == "---":
            table = None
            continue
        links += LINK.findall(line)
        if line.startswith("|"):
            if table is None:
                table = []
                flow.append(("table", table))
            if not re.fullmatch(r"\|(?: --- \|)+", line):
                table.append([md_text(c) for c in re.split(r"(?<!\\)\|", line)[1:-1]])
            continue
        table = None
        line = re.sub(r"^#+ ", "", re.sub(r"^[\s>]*(?:\d+\. |- |>\s*)*", "", line))
        picture = re.fullmatch(r"!\[(.*)\]\(images/(.*)\)", line)
        if picture:
            flow.append(("image", picture[2], squash(picture[1])))
        else:
            texts.append(line)
            flow.append(("text", md_text(line)))
    merged = []
    for f in flow:
        if f[0] == "text" and merged and merged[-1][0] == "text":
            merged[-1] = ("text", merged[-1][1] + f[1])
        elif f != ("text", ""):
            merged.append(f)
    methods = texts[texts.index("支持的方法") + 1].upper() if uri else ""
    url = squash(texts[texts.index("接口 URL") + 1]) if uri else ""
    return {"file": file, "anchor": HEADING_ID_RE.search(heading).group(1), "title": md_text(title),
            "uri": uri, "url": url.strip("`").removeprefix("{baseurl}+"), "flow": merged, "links": links,
            "methods": [m.strip() for m in re.split("[、,]", methods)] if uri else []}


# ------------------------------------------------ comparison

def first_difference(a, b):
    """The first place where two flows differ, short enough to read."""
    for x, y in zip(a, b):
        if x != y:
            if x[0] == y[0] and isinstance(x[1], str) and x[1] != y[1]:
                at = next((i for i, (p, q) in enumerate(zip(x[1], y[1])) if p != q), min(len(x[1]), len(y[1])))
                return f"{x[0]}: source {x[1][max(0, at - 15):at + 30]!r} != output {y[1][max(0, at - 15):at + 30]!r}"
            if x[0] == y[0] == "table":
                rows = next(((p, q) for p, q in zip(x[1], y[1]) if p != q), (len(x[1]), len(y[1])))
                return f"table: source {str(rows[0])[:90]} != output {str(rows[1])[:90]}"
            return f"source {str(x)[-90:]} != output {str(y)[-90:]}"
    return f"source has {len(a)} parts, output {len(b)}"


def expected_title(text, target, pages, titles):
    """Title of the page a source link means."""
    if target:
        return next((p["title"] for p in pages if p["path"] == target), f"unknown page {target.name}")
    if text in titles:
        return text
    begins = [t for t in titles if t.startswith(text)]
    return begins[0] if len(begins) == 1 else LINK_EXCEPTIONS.get(text, f"unknown link {text}")


def compare(source_dir, docs):
    problems = []
    every = [source_page(f) for f in sorted(source_dir.rglob("*.html"))]
    pages = [p for p in every if "index" not in p]
    titles = {p["title"] for p in every}
    sections = [s for f in sorted(docs.glob("[0-9]*.md")) for s in markdown_sections(f, problems)]
    by_key = {(s["uri"], s["title"]): s for s in sections}
    by_ref = {(s["file"], s["anchor"]): s for s in sections}
    problems += [f"corrections.json: no section {a}" for a in sorted(
        {a for c in CORRECTIONS for a in c["sections"]} - {s["anchor"] for s in sections})]
    for s in sections:
        if s["published"]["url"] != s["uri"]:
            problems.append(f"{s['title']}: shows the URL {s['published']['url']}, its heading {s['uri']}")
        for _, target in s["published"]["links"]:
            file, _, anchor = target.removeprefix("./").partition("#")
            if (file or s["file"], anchor) not in by_ref:
                problems.append(f"{s['title']}: link to nothing at {target}")
        if any(len(row) != len(f[1][0]) for f in s["published"]["flow"] if f[0] == "table" for row in f[1]):
            problems.append(f"{s['title']}: table rows of different length")
    matched = 0
    for p in pages:
        s = by_key.get((p["uri"], p["title"]))
        if s is None:
            problems.append(f"no section for {p['title']} {p['uri']}")
            continue
        matched += 1
        if p["methods"] != s["methods"]:
            problems.append(f"{p['title']}: methods {p['methods']} != {s['methods']}")
        if p["flow"] != s["flow"]:
            problems.append(f"{p['title']}: {first_difference(p['flow'], s['flow'])}")
        wanted = [(text, expected_title(text, target, pages, titles)) for text, target in p["links"]]
        found = []
        for text, target in s["links"]:
            file, _, anchor = target.removeprefix("./").partition("#")
            found.append((md_text(text), by_ref.get((file or s["file"], anchor), {"title": f"nothing at {target}"})["title"]))
        if wanted != found:
            a, b = next(((a, b) for a, b in zip(wanted, found) if a != b), (len(wanted), len(found)))
            problems.append(f"{p['title']}: link {a} in the source, {b} in the output")

    parts = lambda rows, kind: [f for r in rows for f in r["flow"] if f[0] == kind]
    print(f"{'':28}{'source':>8}{'output':>8}")
    for name, a, b in [
        ("content pages / sections", len(pages), matched),
        ("endpoint sections", *(sum(bool(r["uri"]) for r in rows) for rows in (pages, sections))),
        ("unique URIs", *(len({r["uri"] for r in rows} - {""}) for rows in (pages, sections))),
        ("methods", *(sum(len(r["methods"]) for r in rows) for rows in (pages, sections))),
        ("tables", *(len(parts(rows, "table")) for rows in (pages, sections))),
        ("table rows", *(sum(len(t[1]) for t in parts(rows, "table")) for rows in (pages, sections))),
        ("code blocks", *(len(parts(rows, "code")) for rows in (pages, sections))),
        ("captions", *(sum(bool(c[2]) for c in parts(rows, "code")) for rows in (pages, sections))),
        ("images shown", *(len(parts(rows, "image")) for rows in (pages, sections))),
        ("links in the text", *(sum(len(r["links"]) for r in rows) for rows in (pages, sections))),
        ("text characters", *(sum(len(t[1]) for t in parts(rows, "text")) for rows in (pages, sections))),
    ]:
        print(f"{name:28}{a:>8}{b:>8}")
        if a != b:
            problems.append(f"{name}: {a} != {b}")
    print(f"corrections undone before comparing: {len(CORRECTIONS)}")
    print(f"one-cell boxes (URL, methods) written as lines: {sum(p['boxes'] for p in pages)}")
    return problems, sections, {name: (file, mask) for p in pages for name, file, mask in p["pictures"]}


def check_pictures(pictures, sections, docs):
    """Same picture as the original outside the covered regions, and nothing of it inside them."""
    from PIL import Image, ImageChops
    problems = []
    stored = {p.name for p in (docs / "images").iterdir()}
    shown = {f[1] for s in sections for f in s["published"]["flow"] if f[0] == "image"}
    problems += [f"image {n}: not used by any page" for n in sorted(stored - shown)]
    for name, (file, mask) in sorted(pictures.items()):
        if name not in stored:
            problems.append(f"image {name}: missing")
            continue
        with Image.open(file) as a, Image.open(docs / "images" / name) as b:
            info, a, b = dict(b.info), a.convert("RGB"), b.convert("RGB")
        if info:
            problems.append(f"image {name}: carries metadata {sorted(info)}")
        if a.size != b.size:
            problems.append(f"image {name}: {b.size}, original {a.size}")
            continue
        for region in mask:
            same = ImageChops.difference(a.crop(region), b.crop(region)).convert("L").histogram()[0]
            if same > 0.02 * (region[2] - region[0]) * (region[3] - region[1]):  # chance matches only
                problems.append(f"image {name}: region {region} is not fully covered")
            for im in (a, b):
                im.paste((0, 0, 0), tuple(region))
        if ImageChops.difference(a, b).getbbox():
            problems.append(f"image {name}: differs from the original outside the covered regions")
    print(f"{len(stored)} image files compared with the originals")
    return problems


def check_references(sections, docs):
    problems, links = [], 0
    by_ref = {(s["file"], s["anchor"]): s for s in sections}
    ids = Counter((s["file"], s["anchor"]) for s in sections)
    problems += [f"{f}: duplicate id {a}" for (f, a), n in ids.items() if n > 1]
    names = {}
    for f in sorted(docs.glob("[0-9]*.md")):  # the list table at the top of each chapter
        top = f.read_text(encoding="utf-8").split("\n## ", 1)[0]
        names[f.name] = squash(top.split("\n")[0].removeprefix("# "))
        rows = re.findall(r"^\| [\d.]+ \| \[([^\]]*)\]\(#([^)]*)\) \|(?: (.*?) \| (.*?) \|)?$", top, re.M)
        links += len(rows)
        listed = [(f.name, anchor) for _, anchor, _, _ in rows]
        if listed != [(s["file"], s["anchor"]) for s in sections if s["file"] == f.name]:
            problems.append(f"{f.name}: list table and sections differ")
        for label, anchor, title, methods in rows:
            s = by_ref.get((f.name, anchor))
            if s and (md_text(label), md_text(title)) != ((s["uri"], s["title"]) if s["uri"] else (s["title"], "")):
                problems.append(f"{f.name}: list row {label} leads to {s['title']}")
            if s and methods and methods.split(", ") != s["published"]["methods"]:
                problems.append(f"{f.name}: methods in list row {label}")
    index = re.findall(r"^\| \[(.*?)\]\(\./(.*?)\) \| (.*?) \| (\d+) \|$", (docs / "INDEX.md").read_text(encoding="utf-8"), re.M)
    links += len(index)
    if [(a, b, squash(c), int(n)) for a, b, c, n in index] != [
            (f, f, name, sum(s["file"] == f for s in sections)) for f, name in names.items()]:
        problems.append("INDEX.md: rows do not match the chapters")

    site = json.loads((docs / "site.json").read_text(encoding="utf-8"))
    if [(c["file"], squash(c["name"])) for c in site["chapters"]] != list(names.items()):
        problems.append("site.json: chapters")
    open_refs = {f"{s['file']}#{s['anchor']}": s for s in sections if s["uri"]}
    refs = [(e, a, ref) for e in site["endpoints"] for a in e["a"] for ref in a["d"]]
    for e, a, ref in refs:
        s = open_refs.pop(ref, None)
        if s is None or s["uri"] != "/" + e["e"] or squash(a["t"]) != s["title"]:
            problems.append(f"site.json: {ref} does not match its section")
            continue
        if sorted(s["published"]["methods"]) != a["m"]:
            problems.append(f"site.json: methods of {ref}")
        keys = s["keys"]
        if keys != a["k"]:
            problems.append(f"site.json: keys of {ref}: missing {sorted(set(keys) - set(a['k']))}, "
                            f"extra {sorted(set(a['k']) - set(keys))}")
    for e in site["endpoints"]:
        if e["m"] != sorted({m for a in e["a"] for m in a["m"]}):
            problems.append(f"site.json: methods of {e['e']}")
    problems += [f"site.json: missing {ref}" for ref in open_refs]
    print(f"site.json: {len(site['endpoints'])} endpoints, {len(refs)} pages, "
          f"{sum(len(a['k']) for _, a, _ in refs)} keys; {links} list links")
    return problems


def main(source, docs=ROOT / "docs" / "civil-designer"):
    problems, sections, pictures = compare(source, docs)
    problems += check_pictures(pictures, sections, docs) + check_references(sections, docs)
    print(f"problems: {len(problems)}")
    print("\n".join("  " + p for p in problems))
    return 1 if problems else 0


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main(*map(Path, sys.argv[1:])))
