"""Give manual sections language-neutral ids and point links at them. No AI involved.

A section id is written at the end of the heading line, with no space before the tag:

    ## 4. /db/BMLD — Beam Loads<a id="db-bmld"></a>

GitHub still builds its own anchor from the heading text, so existing links keep working, and a
translated copy of the heading keeps the same id (docs/MULTILINGUAL_PLAN.md). Line numbers do not
change, so line-based references elsewhere stay valid.

Which headings get an id (in docs/manual/*.md):
  - every level-2 heading, and level-3 headings before the first level-2 heading (chapter intro),
  - level-3/4 headings with a sub-section label (12-A., C-1.),
  - level-3/4 headings that a link or docs/index/site.json already points to.

How an id is made, from the heading text without its number label:
  1. "그룹 B." group headings -> group-b
  2. an endpoint URI (/db/BMLD, DESIGN/RC/KDS-41-20-2022/BC-ANAL) -> db-bmld, design-rc-...-bc-anal
  3. a short code in backticks at the start (`BC-ANAL`, `TABLE` · `PSC_STRESS_CS`) -> bc-anal, table-psc-stress-cs
  4. otherwise the ASCII words of the heading (parentheses holding non-ASCII text dropped), unless
     a WORDS phrase below is the heading or starts it ("전체 워크플로우 예제 — ..."); a mostly
     Korean heading with no WORDS phrase is reported
  5. "이전 한국어 원문" takes its parent's final id + -previous-ko
When two headings in a file would share an id, the URI/code ids get the ASCII words of the rest of
the heading appended, then -2, -3. An id never equals another heading's GitHub anchor in the file
(including the -1, -2 anchors of repeated headings).

Links are matched to the file they point at by path, so a link inside docs/plugin/INDEX.md is never
rewritten with the ids of docs/manual/INDEX.md.

Existing ids are never changed. Re-run after adding sections:

    python assign_section_ids.py            # write ids and rewrite links
    python assign_section_ids.py --dry-run  # report only
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from urllib.parse import unquote

from common import fence_mask, heading_id, section_id_files, strip_heading_id

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
MANUAL = os.path.join(ROOT, "docs", "manual")
SITE = os.path.join(ROOT, "docs", "index", "site.json")

# Sub-sections that are endpoints of their own (12-A., C-1.) always get an id.
SUBSECTION = re.compile(r"^(?:[A-H]-\d+|\d+-[A-Z])\.\s+")
LABEL = re.compile(r"^(?:[A-H]-)?\d+(?:-(?:[A-Z]|\d+))?\.\s+")
GROUP = re.compile(r"^그룹\s+([A-Z])\.\s+")
URI = re.compile(r"(?<![\w/])/?((?i:db|ope|view|post|doc|design|rating)(?:/[A-Z0-9]{2,}[A-Za-z0-9_\-]*)+)(?![A-Za-z0-9_\-])")
CODE = re.compile(r"^`([A-Z0-9][A-Z0-9_\-]*)`(?:\s*·\s*`([A-Z0-9][A-Z0-9_\-]*)`)?")
NON_ASCII_PARENS = re.compile(r"\([^()]*[^\x00-\x7f][^()]*\)")
WORDS = {
    "개요": "overview",
    "관련 문서": "related-docs",
    "목차": "contents",
    "목차 구조": "toc-structure",
    "Table of Contents": "contents",
    "Endpoint 목록": "endpoints",
    "전체 엔드포인트 요약": "endpoints",
    "Endpoint(테이블) 목록": "endpoints",
    "End-to-End 워크플로우 예제": "workflow-example",
    "전체 Boundary 설정 예제": "workflow-example",
    "공통 Request 구조 및 파라미터": "common-request",
    "40~49절 공통 파라미터": "common-parameters-40-49",
    "LCOM 타입별 비교 요약": "lcom-type-comparison",
    "POGD vs POGD-M1 / POLC vs POLC-M1 비교 요약": "pogd-polc-comparison",
    "공통 사항": "common",
    "공통 설정": "common-settings",
    "공통 개념": "common-concepts",
    "공통 헬퍼 함수": "python-helpers",
    "공통 Python 헬퍼": "python-helpers",
    "HTTP 상태 코드": "http-status-codes",
    "반복 제어 파라미터": "iteration-control",
    "테이블 목록": "tables",
    "결과 모드 목록": "result-modes",
    "전체 워크플로우 예제": "workflow-example",
    "전체 워크플로우 예제 — 재료·단면·두께 자동 설정": "workflow-example",
    "워크플로우 예제 — 프리스트레스트 콘크리트 보 모델링": "workflow-example",
    "이동하중 모델링 워크플로우 예제": "workflow-example",
    "전체 프로젝트 초기 설정 워크플로우": "project-setup-workflow",
    "시간이력 스마트 그래프 공통 사항": "th-smart-graph-common",
    "수화열 결과 모드 공통 사항": "hydration-result-common",
}
CHILD_WORDS = {"이전 한국어 원문": "previous-ko"}


def gh_slug(heading):
    """GitHub's anchor for a heading line (same rule as build_index.slug)."""
    text = re.sub(r"^#+\s*", "", strip_heading_id(heading)).lower().replace("`", "")
    return re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", text))


def ascii_words(text):
    text = NON_ASCII_PARENS.sub("", text)
    text = re.sub(r"[^\x00-\x7f]", " ", text.replace("`", ""))
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def headings(path):
    """[(line index, level, line)] outside fenced code blocks (common.fence_mask)."""
    out = []
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    for n, (line, code) in enumerate(zip(lines, fence_mask(lines))):
        if not code:
            m = re.match(r"(#{1,6}) ", line)
            if m:
                out.append((n, len(m.group(1)), line))
    return lines, out


def slug_map(heads):
    """{line index: GitHub anchor} with the -1, -2 suffix of repeated headings."""
    seen, out = {}, {}
    for n, _, line in heads:
        base = gh_slug(line)
        seen[base] = seen.get(base, -1) + 1
        out[n] = f"{base}-{seen[base]}" if seen[base] else base
    return out


def repo_key(path):
    """A file's repo-relative path with forward slashes: how links and ids name a file
    (the absolute path for a file outside the repo, e.g. on another drive)."""
    path = os.path.normpath(os.path.abspath(path))
    try:
        rel = os.path.relpath(path, ROOT)
    except ValueError:  # another Windows drive
        rel = path
    return rel.replace(os.sep, "/")


def link_key(source, file):
    """The repo key of the file a link in `source` points at ('' = the source file itself)."""
    if not file:
        return repo_key(source)
    return repo_key(os.path.join(os.path.dirname(source), unquote(file)))


def link_targets():
    """{(repo key, anchor)} that site.json or any tracked Markdown link points at."""
    targets = set()
    if os.path.exists(SITE):
        with open(SITE, encoding="utf-8") as f:
            for ep in json.load(f)["endpoints"]:
                for a in ep["a"]:
                    for ref in a["d"]:
                        file, _, anchor = ref.partition("#")
                        targets.add((repo_key(os.path.join(MANUAL, file)), anchor))
    for path, text in markdown_files():
        for target in re.findall(r"\]\(([^)\s]*#[^)\s]+)\)", text):
            file, _, anchor = target.partition("#")
            targets.add((link_key(path, file), unquote(anchor)))
    return targets


def markdown_files():
    try:
        out = subprocess.run(["git", "ls-files", "-z", "*.md"], cwd=ROOT, capture_output=True,
                             text=True, encoding="utf-8", check=True).stdout.split("\0")
        paths = [os.path.join(ROOT, p) for p in out if p]
    except (OSError, subprocess.CalledProcessError):
        paths = glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)
    for p in paths:
        if os.path.isfile(p):
            with open(p, encoding="utf-8") as f:
                yield p, f.read()


def base_id(text):
    """(id, kind, rest) for a heading text without '#'s; kind is group/uri/code/words/None."""
    g = GROUP.match(text)
    if g:
        return f"group-{g.group(1).lower()}", "group", ""
    text = LABEL.sub("", text)
    m = URI.search(text.replace("`", ""))
    if m:
        rest = text.replace("`", "")[m.end():]
        return m.group(1).lower().replace("/", "-"), "uri", rest
    m = CODE.match(text)
    if m:
        return "-".join(g.lower() for g in m.groups() if g), "code", text[m.end():]
    key = re.sub(r"\s*\([^()]*\)\s*$", "", text).strip()
    if key in CHILD_WORDS:
        return CHILD_WORDS[key], "child", ""
    for phrase in sorted(WORDS, key=len, reverse=True):
        if key == phrase or key.startswith(phrase + " —"):
            return WORDS[phrase], "words", ""
    words = ascii_words(text)
    letters = re.findall(r"[^\W\d_]", NON_ASCII_PARENS.sub("", text))
    mostly_ascii = letters and sum(c.isascii() for c in letters) * 2 >= len(letters)
    if words and mostly_ascii:
        return words, "words", ""
    return None, None, ""


def plan_file(path, targets):
    """{line index: new id} for headings in one chapter that need an id."""
    name, key = os.path.basename(path), repo_key(path)
    _, heads = headings(path)
    slugs = slug_map(heads)
    taken = {heading_id(line) for _, _, line in heads if heading_id(line)}
    picked = []
    first_l2 = next((n for n, level, _ in heads if level == 2), None)
    for n, level, line in heads:
        if heading_id(line) or level == 1:
            continue
        text = re.sub(r"^#+\s*", "", line)
        intro = level == 3 and (first_l2 is None or n < first_l2)
        if level == 2 or intro or SUBSECTION.match(text) or (key, slugs[n]) in targets:
            picked.append((n, level, text))
    problems, raw = [], {}
    for n, level, text in picked:
        ident, kind, rest = base_id(text)
        if not ident:
            problems.append(f"{name}:{n + 1} no id for heading: {text}")
            continue
        raw[n] = (ident, kind, rest, text)
    counts = Counter(i for i, k, _, _ in raw.values() if k != "child")
    other_slugs = defaultdict(set)
    for n, s in slugs.items():
        other_slugs[s].add(n)
    used = set(taken)
    proposals = {}

    def settle(n, ident):
        """Final id for line n: unique in the file and never another heading's GitHub anchor."""
        clash = lambda i: i in used or other_slugs.get(i, set()) - {n}
        if other_slugs.get(ident, set()) - {n}:
            ident = f"{ident}-section"
        final, k = ident, 1
        while clash(final):
            k += 1
            final = f"{ident}-{k}"
        used.add(final)
        proposals[n] = final

    for n, (ident, kind, rest, _) in sorted(raw.items()):
        if kind == "child":
            continue
        if counts[ident] > 1 and kind in ("uri", "code") and ascii_words(rest):
            ident = f"{ident}-{ascii_words(rest)}"
        settle(n, ident)
    # children after every parent id is final, so a parent renamed by -2 / -section is followed
    for n, (ident, kind, _, text) in sorted(raw.items()):
        if kind != "child":
            continue
        host_line = max((m for m, lv, _ in heads if lv == 2 and m < n), default=None)
        host = None
        if host_line is not None:
            host = heading_id(next(l for m, _, l in heads if m == host_line)) or proposals.get(host_line)
        if not host:
            problems.append(f"{name}:{n + 1} no parent id for heading: {text}")
            continue
        settle(n, f"{host}-{ident}")
    return proposals, slugs, problems


def write_ids(path, proposals):
    with open(path, "rb") as f:
        data = f.read()
    crlf = b"\r\n" in data
    lines = data.decode("utf-8").replace("\r\n", "\n").split("\n")
    for n, ident in proposals.items():
        lines[n] = lines[n].rstrip() + f'<a id="{ident}"></a>'
    text = "\n".join(lines)
    with open(path, "wb") as f:
        f.write((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))


def rewrite_links(anchor_to_id):
    """Point [..](file.md#old-anchor) and [..](#old-anchor) at the section id. Returns count."""
    changed = 0
    for path, text in list(markdown_files()):

        def fix(m):
            nonlocal changed
            file, anchor = m.group(2), m.group(3)
            new = anchor_to_id.get((link_key(path, file), unquote(anchor)))
            if not new or new == unquote(anchor):
                return m.group(0)
            changed += 1
            return f"{m.group(1)}{file}#{new})"

        new_text = re.sub(r"(\]\()([^)\s#]*)#([^)\s]+)\)", fix, text)
        if new_text != text:
            with open(path, "rb") as f:
                crlf = b"\r\n" in f.read()
            body = new_text.replace("\r\n", "\n")
            with open(path, "wb") as f:
                f.write((body.replace("\n", "\r\n") if crlf else body).encode("utf-8"))
    return changed


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true", help="report only, change nothing")
    args = ap.parse_args()

    targets = link_targets()
    all_problems, total = [], 0
    for path in section_id_files(MANUAL):
        proposals, _, problems = plan_file(path, targets)
        all_problems += problems
        total += len(proposals)
        if proposals and not args.dry_run:
            write_ids(path, proposals)
    if all_problems:
        print("\n".join(all_problems))
        print(f"{len(all_problems)} heading(s) need a WORDS entry; nothing was linked to them.")
    # map every heading's GitHub anchor to its id (after writing), then rewrite links
    anchor_to_id = {}
    for path in section_id_files(MANUAL):
        _, heads = headings(path)
        slugs = slug_map(heads)
        for n, _, line in heads:
            if heading_id(line):
                anchor_to_id[(repo_key(path), slugs[n])] = heading_id(line)
    links = 0 if args.dry_run else rewrite_links(anchor_to_id)
    verb = "would add" if args.dry_run else "added"
    print(f"{verb} {total} section id(s); rewrote {links} link(s); {len(anchor_to_id)} ids in total")
    return 1 if all_problems else 0


if __name__ == "__main__":
    sys.exit(main())
