"""Build per-language copies of manual chapters from a translation memory. No AI calls here.

A translated chapter (docs/manual/<lang>/<chapter>.md) is generated, never edited by hand:

    canonical chapter (docs/manual/<chapter>.md) + translation memory -> translated chapter

The translation memory (docs/manual/<lang>/translation_memory.json) maps each source text
segment to its translation. Only prose is segmented, so everything else is copied byte for byte:
code blocks, the rows of generated <!-- om-fields --> tables, section id tags, link targets, and table cells in
columns such as Key, Value Type, Default and Required. See docs/MULTILINGUAL_PLAN.md (D2, D3).

    python translate_manual.py missing --file 105_DB_Static_Loads.md --lang zh-CN --out todo.json
        # source segments with no translation yet (fill them in, then `merge`)
    python translate_manual.py merge --lang zh-CN --todo todo.json answers.json [--dry-run]
        # answers are {"<number>": "<translation>"}; rejected if a protected part or term differs
    python translate_manual.py derive                         # zh-TW memory from zh-CN (s2tw + Taiwan terms)
    python translate_manual.py build --lang zh-CN             # write every chapter that is complete
    python translate_manual.py check                          # exit 1 if a copy is stale or incomplete

`check` reports, per language and chapter: missing segments, a copy that differs from a fresh build
(canonical text changed), memory entries whose protected parts (inline code, link targets,
HTML tags, numbers, bold markers) differ from the source, and zh-CN / zh-TW entries that use the
other variant's term (i18n_terms.json: Load 荷载/載重, Section 截面/斷面, ...).
"""
import argparse
import glob
import json
import os
import re
import sys
from collections import Counter
from functools import lru_cache

from common import fence_mask, fence_marker

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
MANUAL = os.path.join(ROOT, "docs", "manual")
LANGS = ("en", "zh-CN", "zh-TW")

# Table columns whose cells are data, not prose; a cell there is translated only if it has Hangul.
KEEP_COLUMNS = {
    "no.", "#", "sub-no.", "key", "키", "추가 key", "value 타입", "value type", "타입", "type",
    "기본값", "기본값/enum", "default", "필수", "required", "method", "메서드", "methods",
    "active methods", "url", "endpoint", "값", "value", "코드", "dgncode", "표기", "min nodes",
    "max nodes", "spec_code 값",
}
HANGUL = re.compile(r"[가-힣]")
INLINE_CODE = re.compile(r"`[^`]*`")
LINK_TARGET = re.compile(r"\]\(([^)\s]+)\)")
HTML_TAG = re.compile(r"<[^>]+>")
HEADING_ID = re.compile(r'<a id="[^"]+"></a>\s*$')
LINE_PREFIX = re.compile(r"^(\s*(?:#{1,6} |>\s?|[-*+] |\d+\. )*)")
PIPE = re.compile(r"(?<!\\)\|")
TABLE_SEP = re.compile(r"^\|?\s*:?-{3,}")

NOTICE = {
    "en": "> **Unofficial reference translation** of [{name}](../{name}). Keys, URIs, values and code are "
          "unchanged; the source chapter and the official MIDAS article are authoritative.",
    "zh-CN": "> **非官方参考译文**，原文为 [{name}](../{name})。Key、URI、取值和代码保持不变；"
             "以原文章节和 MIDAS 官方文章为准。",
    "zh-TW": "> **非官方參考譯文**，原文為 [{name}](../{name})。Key、URI、取值與程式碼保持不變；"
             "以原文章節與 MIDAS 官方文章為準。",
}


def is_prose(text):
    """Text worth translating: Hangul, or Latin words outside code, links and tags.
    A bare code-like token (ELEM_TYPE, GX) is not prose."""
    if re.fullmatch(r"[A-Z0-9_]+", text.strip()):
        return False
    bare = HTML_TAG.sub(" ", LINK_TARGET.sub("]", INLINE_CODE.sub(" ", text)))
    return bool(HANGUL.search(bare) or re.search(r"[A-Za-z]{2,}", bare))


def already_target(lang, text):
    """English copies keep segments without Hangul outside code: they are the official English."""
    return lang == "en" and not HANGUL.search(INLINE_CODE.sub(" ", text))


def split_row(line):
    """Cells of a table row, keeping the outer pipes out. Inline code may hold escaped pipes."""
    body = line.strip()
    lead = body.startswith("|")
    body = body[1:] if lead else body
    body = body[:-1] if body.endswith("|") and not body.endswith("\\|") else body
    return PIPE.split(body)


# Lines that start a new block, so they are never joined to the paragraph above: headings, quotes,
# list items, tables, comments, fences, block-level HTML tags, and --- / === / *** lines (a setext
# heading underline or a thematic break).
BLOCK_HTML = r"</?(?:details|summary|div|p|table|thead|tbody|tr|td|th|ul|ol|li|h[1-6]|blockquote|pre|hr|section|figure|br)\b"
MARKER = re.compile(r"^\s*(?:#{1,6} |>|[-*+] |\d+\. |\||<!--|```|~~~|" + BLOCK_HTML + r"|(?:-{3,}|={3,}|\*{3,})\s*$)", re.I)


def segments(lines):
    """Yield (line index, cell index or None, prefix, text, suffix, continuation line indices).

    Prose lines wrapped inside one paragraph or list item are one segment: the continuation lines
    (no Markdown marker, previous line not ending in a hard break) are joined to the first line
    with a space and dropped from the translated copy. The paragraph keeps the trailing spaces of
    its last line (a Markdown hard break before the next line)."""
    generated = False
    code = fence_mask(lines)
    header = None
    para = None  # [line index, prefix, parts, suffix, continuation lines] of the open paragraph

    def close():
        nonlocal para
        if para:
            text = " ".join(para[2])
            if is_prose(text):
                yield para[0], None, para[1], text, para[3], para[4]
        para = None

    for n, line in enumerate(lines):
        stripped = line.strip()
        if para and stripped and not fence_marker(line) and not re.search(r"(  |\\)$", lines[n - 1]):
            quote = re.match(r"\s*>\s?", line)
            inner = line[quote.end():] if quote and para[1].lstrip().startswith(">") else line
            if (quote is None or para[1].lstrip().startswith(">")) and inner.strip() and not MARKER.match(inner):
                para[2].append(inner.strip())
                para[3] = re.search(r"\s*$", inner).group(0)  # hard break of the last joined line
                para[4].append(n)
                continue
        yield from close()
        if code[n]:
            continue
        if stripped.startswith("<!-- om-fields"):
            generated = True
        if stripped.startswith("<!-- /om-fields"):
            generated = False
            continue
        if not stripped or stripped == "---" or (stripped.startswith("<!--") and stripped.endswith("-->")):
            if not stripped:
                header = None
            continue
        if stripped.startswith("|"):
            if TABLE_SEP.match(stripped):
                continue
            cells = split_row(line)
            is_header = n + 1 < len(lines) and TABLE_SEP.match(lines[n + 1].strip())
            if generated and not is_header:
                continue  # generated rows are official text, rebuilt by fill_fields.py
            if is_header:
                header = [c.strip().strip("`").lower() for c in cells]
            for i, cell in enumerate(cells):
                text = cell.strip()
                if not text or not is_prose(text):
                    continue
                column = header[i] if header and i < len(header) else ""
                if is_header or column not in KEEP_COLUMNS or HANGUL.search(text):
                    yield n, i, None, text, None, []
            continue
        header = None
        if generated and not HANGUL.search(stripped):
            continue
        prefix = LINE_PREFIX.match(line).group(1)
        rest = line[len(prefix):]
        tag = HEADING_ID.search(rest)
        suffix = tag.group(0) if tag else ""
        body = rest[: len(rest) - len(suffix)] if suffix else rest
        trailing = re.search(r"\s*$", body).group(0)  # Markdown line-break spaces stay
        text = body[: len(body) - len(trailing)]
        if not text:
            continue
        if prefix.lstrip().startswith("#"):
            if is_prose(text):
                yield n, None, prefix, text, trailing + suffix, []
            continue
        para = [n, prefix, [text], trailing, []]
    yield from close()


def protected(text):
    """Parts a translation must keep exactly (as multisets)."""
    return {
        "code": Counter(INLINE_CODE.findall(text)),
        "links": Counter(LINK_TARGET.findall(text)),
        "tags": Counter(HTML_TAG.findall(text)),
        "bold": text.count("**"),
    }


def entry_problems(src, dst):
    p, q = protected(src), protected(dst)
    out = [k for k in ("code", "links", "tags", "bold") if p[k] != q[k]]
    if dst.count("|") != src.count("|") or len(PIPE.findall(dst)) != len(PIPE.findall(src)):
        out.append("pipes")
    nums = lambda s: Counter(re.findall(r"\d+(?:\.\d+)?", INLINE_CODE.sub("", LINK_TARGET.sub("", s))))
    if nums(src) != nums(dst):
        out.append("numbers")
    return out


TERMS_PATH = os.path.join(os.path.dirname(__file__), "i18n_terms.json")


@lru_cache(maxsize=None)
def load_terms():
    """i18n_terms.json, read once per run (term_problems runs for every memory entry)."""
    with open(TERMS_PATH, encoding="utf-8") as f:
        return json.load(f)


def term_problems(lang, text):
    """Terms of the other Chinese variant inside a zh-CN / zh-TW translation (i18n_terms.json)."""
    terms = load_terms()
    bare = INLINE_CODE.sub(" ", text)
    if lang == "en":
        return ["Hangul left"] if HANGUL.search(bare) else []
    table = {"zh-CN": terms["taiwan_terms_not_in_zh_CN"], "zh-TW": terms["mainland_terms_not_in_zh_TW"]}.get(lang, {})
    return [f"{wrong}→{right}" for wrong, right in table.items() if wrong in bare]


def to_taiwan(text, terms):
    """zh-CN text -> zh-TW draft: OpenCC s2tw on the prose only (code, link targets and tags are kept),
    characters OpenCC must not touch restored, then Taiwan wording from zh_TW_phrases."""
    import opencc  # only needed here
    keep = set(terms["opencc_keep_chars_zh_TW"])
    phrases = {k: v for k, v in terms["zh_TW_phrases"].items() if not k.startswith("_")}
    protect = re.compile(r"`[^`]*`|\]\([^)\s]+\)|<[^>]+>")
    parts, out = protect.split(text), []
    kept = protect.findall(text)
    converter = opencc.OpenCC("s2tw")
    for i, part in enumerate(parts):
        conv = converter.convert(part)
        if len(conv) == len(part):
            conv = "".join(s if s in keep else c for s, c in zip(part, conv))
        for wrong in sorted(phrases, key=len, reverse=True):
            conv = conv.replace(wrong, phrases[wrong])
        out.append(conv)
        if i < len(kept):
            out.append(kept[i])
    return "".join(out)


def tm_path(lang):
    return os.path.join(MANUAL, lang, "translation_memory.json")


def load_tm(lang):
    if not os.path.exists(tm_path(lang)):
        return {}
    with open(tm_path(lang), encoding="utf-8") as f:
        return json.load(f)["entries"]


def save_tm(lang, entries):
    os.makedirs(os.path.dirname(tm_path(lang)), exist_ok=True)
    data = {
        "_note": "Source segment -> translation for docs/manual/" + lang + "/. Edit here, then run "
                 "translate_manual.py build. See docs/MULTILINGUAL_PLAN.md.",
        "entries": dict(sorted(entries.items())),
    }
    with open(tm_path(lang), "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


def read_lines(path):
    with open(path, "rb") as f:
        raw = f.read()
    return raw.decode("utf-8").replace("\r\n", "\n").split("\n"), b"\r\n" in raw


def chapter_files():
    return sorted(os.path.basename(p) for p in glob.glob(os.path.join(MANUAL, "[0-9]*.md")))


def relink(target, lang, translated):
    """Point a relative link of a translated copy at the right file."""
    if re.match(r"[a-z]+:", target) or target.startswith("#"):
        return target
    file, sep, anchor = target.partition("#")
    if not file:
        return target
    if "/" not in file and file in translated:
        return target  # sibling translation exists
    return "../" + target


def render(name, lang, tm, translated):
    """(text, missing source segments) for one translated chapter."""
    lines, crlf = read_lines(os.path.join(MANUAL, name))
    out, missing = render_lines(lines, lang, tm, translated)
    h1 = next((i for i, l in enumerate(out) if l.startswith("# ")), -1)
    out[h1 + 1:h1 + 1] = ["", NOTICE[lang].format(name=name)]
    text = "\n".join(out)
    return (text.replace("\n", "\r\n") if crlf else text), missing


def render_lines(lines, lang, tm, translated):
    """(translated lines, missing source segments): segments replaced from the memory, joined
    continuation lines dropped, links re-pointed for the language folder."""
    out = list(lines)
    missing = []
    cells = {}
    dropped = set()
    for n, cell, prefix, text, suffix, cont in segments(lines):
        dropped |= set(cont)
        dst = text if already_target(lang, text) else tm.get(text)
        if dst is None:
            missing.append(text)
            dst = text
        if cell is None:
            out[n] = prefix + dst + suffix
        else:
            cells.setdefault(n, split_row(lines[n]))
            original = cells[n][cell]
            lead = original[: len(original) - len(original.lstrip())]
            trail = original[len(original.rstrip()):]
            cells[n][cell] = lead + dst + trail
    for n, row in cells.items():
        start = lines[n][: len(lines[n]) - len(lines[n].lstrip())]
        out[n] = start + "|" + "|".join(row) + ("|" if lines[n].rstrip().endswith("|") else "")
    # links: chapters translated in this language stay siblings, everything else goes up one level
    for n, (line, in_code) in enumerate(zip(out, fence_mask(lines))):
        if not in_code:
            out[n] = LINK_TARGET.sub(lambda m: f"]({relink(m.group(1), lang, translated)})", line)
    return [l for i, l in enumerate(out) if i not in dropped], missing


def cmd_missing(args):
    tm = load_tm(args.lang)
    files = args.file or chapter_files()
    todo = {}
    for name in files:
        lines, _ = read_lines(os.path.join(MANUAL, name))
        for _n, _c, _p, text, _s, _x in segments(lines):
            if text not in tm and not already_target(args.lang, text):
                todo.setdefault(text, "")
    print(f"{len(todo)} segment(s) without a {args.lang} translation in {', '.join(files) if args.file else 'all chapters'}")
    if args.out:
        # a numbered list: translators answer {"<number>": "<translation>"} and never retype the source
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            json.dump({str(i): src for i, src in enumerate(todo)}, f, ensure_ascii=False, indent=1)
    return 0


def cmd_merge(args):
    tm = load_tm(args.lang)
    with open(args.source, encoding="utf-8") as f:
        new = json.load(f)
    if args.todo:  # answers keyed by the numbers of a `missing --out` list
        with open(args.todo, encoding="utf-8") as f:
            todo = json.load(f)
        unknown = [k for k in new if k not in todo]
        if unknown:
            print(f"numbers not in {args.todo}: {unknown[:10]}")
            return 1
        new = {todo[k]: v for k, v in new.items()}
    added = bad = 0
    for src, dst in new.items():
        if not dst:
            continue
        problems = entry_problems(src, dst)
        if problems and not args.force:
            print(f"rejected ({', '.join(problems)}): {src[:70]!r} -> {dst[:70]!r}")
            bad += 1
            continue
        problems = term_problems(args.lang, dst)
        if problems and not args.force:
            print(f"rejected (other variant's term {', '.join(problems)}): {src[:70]!r} -> {dst[:70]!r}")
            bad += 1
            continue
        tm[src] = dst
        added += 1
    if not args.dry_run:
        save_tm(args.lang, tm)
    print(f"{'would merge' if args.dry_run else 'merged'} {added} translation(s) into {args.lang}; rejected {bad}")
    return 1 if bad else 0


def cmd_derive(args):
    """Fill the zh-TW memory from zh-CN (to_taiwan). Existing zh-TW entries are kept unless --refresh."""
    terms = load_terms()
    source, target = load_tm("zh-CN"), load_tm("zh-TW")
    added = 0
    for src, dst in source.items():
        if src in target and not args.refresh:
            continue
        target[src] = to_taiwan(dst, terms)
        added += 1
    save_tm("zh-TW", target)
    flagged = {s: p for s, d in target.items() if (p := term_problems("zh-TW", d))}
    print(f"zh-TW: derived {added} entr{'y' if added == 1 else 'ies'} from zh-CN; {len(flagged)} still use mainland terms")
    for src, problems in list(flagged.items())[:20]:
        print(f"   {', '.join(problems)}: {target[src][:70]!r}")
    return 1 if flagged else 0


def cmd_build(args):
    langs = [args.lang] if args.lang else [l for l in LANGS if os.path.exists(tm_path(l))]
    failed = False
    for lang in langs:
        tm = load_tm(lang)
        files = [args.file] if args.file else chapter_files()
        ready = [n for n in files if not render(n, lang, tm, set())[1]]
        targets = set(ready) | {n for n in chapter_files() if os.path.exists(os.path.join(MANUAL, lang, n))}
        for name in ready:
            text, _ = render(name, lang, tm, targets)
            with open(os.path.join(MANUAL, lang, name), "wb") as f:
                f.write(text.encode("utf-8"))
        skipped = [n for n in files if n not in ready]
        print(f"{lang}: wrote {len(ready)} chapter(s)" + (f"; {len(skipped)} incomplete, not written" if skipped else ""))
        for name in skipped:
            # the old copy stays and the landing page keeps opening it: translate, then build again
            print(f"   not written (segments without translation, run `missing`): {lang}/{name}")
        failed = failed or bool(skipped)
    return 1 if failed else 0


def cmd_check(_args):
    failures = 0
    for lang in LANGS:
        if not os.path.exists(tm_path(lang)):
            continue
        tm = load_tm(lang)
        bad_entries = {s: p for s, d in tm.items() if (p := entry_problems(s, d))}
        existing = [n for n in chapter_files() if os.path.exists(os.path.join(MANUAL, lang, n))]
        used = set()
        for name in existing:
            text, missing = render(name, lang, tm, set(existing))
            lines, _ = read_lines(os.path.join(MANUAL, name))
            used |= {seg[3] for seg in segments(lines)}
            with open(os.path.join(MANUAL, lang, name), "rb") as f:
                current = f.read().decode("utf-8")
            stale = current != text
            status = "ok"
            if missing:
                status = f"{len(missing)} segment(s) need translation"
            elif stale:
                status = "stale (run build)"
            failures += status != "ok"
            print(f"{lang}/{name}: {status}")
        for src, problems in list(bad_entries.items())[:20]:
            print(f"   {lang} entry keeps different {', '.join(problems)}: {src[:80]!r}")
        wrong_terms = {s: p for s, d in tm.items() if (p := term_problems(lang, d))}
        for src, problems in list(wrong_terms.items())[:20]:
            print(f"   {lang} entry uses the other variant's term ({', '.join(problems)}): {src[:70]!r}")
        failures += bool(wrong_terms)
        unused = [s for s in tm if s not in used]
        print(f"{lang}: {len(existing)} chapter(s), {len(tm)} entries, {len(bad_entries)} with protected-part "
              f"differences, {len(wrong_terms)} with the other variant's terms, {len(unused)} unused")
        failures += bool(bad_entries)
    return 1 if failures else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("missing")
    m.add_argument("--file", action="append", help="chapter file name; repeat for several")
    m.add_argument("--lang", required=True, choices=LANGS)
    m.add_argument("--out")
    g = sub.add_parser("merge")
    g.add_argument("--lang", required=True, choices=LANGS)
    g.add_argument("--force", action="store_true", help="accept entries whose protected parts differ")
    g.add_argument("--todo", help="numbered list from `missing --out`; answers are keyed by its numbers")
    g.add_argument("--dry-run", action="store_true", help="check the answers, change nothing")
    g.add_argument("source")
    b = sub.add_parser("build")
    b.add_argument("--lang", choices=LANGS)
    b.add_argument("--file")
    sub.add_parser("check")
    d = sub.add_parser("derive", help="zh-CN memory -> zh-TW memory (OpenCC s2tw + Taiwan wording)")
    d.add_argument("--refresh", action="store_true", help="re-derive entries that already exist")
    args = ap.parse_args()
    return {"missing": cmd_missing, "merge": cmd_merge, "build": cmd_build, "check": cmd_check,
            "derive": cmd_derive}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
