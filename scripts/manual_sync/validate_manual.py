"""Validate manual JSON, heading anchors and section ids, internal links and README index counts. No AI involved — run
after any AI-assisted patch to catch mistakes before committing.

Exit code 0 -> all clean. Exit code 1 -> problems found (printed to stdout).
"""
import glob
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

from common import fence_mask, heading_id, section_id_files, strip_heading_id

REPO_ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
TARGET_DIRS = [
    os.path.join(REPO_ROOT, "docs", "manual"),
    os.path.join(REPO_ROOT, "docs", "plugin"),
]


def gh_anchor(h):
    """Reproduce GitHub's heading-to-anchor algorithm (space-per-hyphen, not collapsed).
    A section id tag at the end of the heading is markup and not part of the text."""
    h = strip_heading_id(h).strip().lower()
    h = h.replace("`", "")
    h = re.sub(r"[^\w\s\-가-힣]", "", h)
    h = re.sub(r"\s", "-", h)
    return h


def validate_file(path):
    text = open(path, encoding="utf-8").read()

    blocks = re.findall(r"```json\n(.*?)\n```", text, re.DOTALL)
    bad_snippets = []
    for b in blocks:
        try:
            json.loads(b)
        except Exception as e:
            bad_snippets.append(str(e)[:80])

    headers = re.findall(r"^#{1,6} (.*)$", text, re.MULTILINE)
    anchors = set()
    seen_count = {}
    ids = [heading_id(h) for h in headers if heading_id(h)]
    anchors |= set(ids)
    duplicate_ids = sorted({i for i in ids if ids.count(i) > 1})
    for h in headers:
        a = gh_anchor(h)
        if a in seen_count:
            seen_count[a] += 1
            a = f"{a}-{seen_count[a]}"
        else:
            seen_count[a] = 0
        anchors.add(a)

    toc_links = re.findall(r"\[.*?\]\(#(.*?)\)", text)
    missing = [l for l in toc_links if l not in anchors]

    return {
        "json_blocks": len(blocks),
        "bad_json": bad_snippets,
        "toc_links": len(toc_links),
        "missing_anchors": missing,
        "duplicate_ids": duplicate_ids,
    }


def heading_anchors(path, _cache={}):
    if path not in _cache:
        text = re.sub(r"```.*?```", "", open(path, encoding="utf-8").read(), flags=re.S)
        anchors, seen = set(), {}
        for h in re.findall(r"^#{1,6} (.*)$", text, re.MULTILINE):
            if heading_id(h):
                anchors.add(heading_id(h))
            a = gh_anchor(h)
            seen[a] = seen.get(a, -1) + 1
            anchors.add(f"{a}-{seen[a]}" if seen[a] else a)
        _cache[path] = anchors
    return _cache[path]


def tracked_markdown():
    """Markdown files in git (local-only folders are not checked); every .md on disk without git."""
    try:
        out = subprocess.run(["git", "ls-files", "-z", "*.md"], cwd=REPO_ROOT, capture_output=True,
                             text=True, encoding="utf-8", check=True).stdout.split("\0")
        # a file moved or deleted in the working tree is still listed until the change is staged
        paths = [os.path.join(REPO_ROOT, p) for p in out if p]
        return [p for p in paths if os.path.isfile(p)]
    except (OSError, subprocess.CalledProcessError):
        return glob.glob(os.path.join(REPO_ROOT, "**", "*.md"), recursive=True)


def broken_links():
    """Relative links between Markdown files: the target file must exist and, if an anchor is
    given, the heading too. validate_file() only sees links inside one file."""
    bad = []
    for path in tracked_markdown():
        with open(path, encoding="utf-8") as f:
            # links inside code blocks and inline code are examples, not links
            text = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```|~~~.*?~~~", "", f.read(), flags=re.S))
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if re.match(r"[a-z]+:", target) or target.startswith("#"):
                continue
            file_part, _, anchor = unquote(target).partition("#")
            dest = os.path.normpath(os.path.join(os.path.dirname(path), file_part))
            if not os.path.exists(dest):
                bad.append((os.path.relpath(path, REPO_ROOT), target, "missing file"))
            elif anchor and dest.endswith(".md") and anchor not in heading_anchors(dest):
                bad.append((os.path.relpath(path, REPO_ROOT), target, "missing anchor"))
    return bad


def index_count_error(root):
    readme = (root / "README.md").read_text(encoding="utf-8")
    match = re.search(r"^\| AI 검색용 색인 \| .*?엔드포인트 ([\d,]+)개, 문서화 ([\d,]+)개, 청크 ([\d,]+)개",
                      readme, re.M)
    if not match:
        return "README.md is missing the AI index counts row."
    index_dir = root / "docs/index"
    try:
        endpoints = json.loads((index_dir / "endpoints.json").read_text(encoding="utf-8"))["endpoints"]
        with (index_dir / "chunks.jsonl").open(encoding="utf-8") as stream:
            chunk_count = sum(1 for line in stream if line.strip())
    except (OSError, ValueError, KeyError) as error:
        return f"Cannot read generated index counts: {error}"
    expected = len(endpoints), sum(record["documented"] for record in endpoints), chunk_count
    actual = tuple(int(value.replace(",", "")) for value in match.groups())
    if actual != expected:
        return f"README.md index counts (endpoints, documented, chunks): {actual}; generated index: {expected}."
    return None


def missing_section_ids():
    """Level-2 headings of docs/manual chapters without a language-neutral id
    (run assign_section_ids.py), and index links that use a heading's text anchor instead."""
    missing = []
    for path in section_id_files(os.path.join(REPO_ROOT, "docs", "manual")):
        with open(path, encoding="utf-8") as f:
            lines = f.read().splitlines()
        for n, (line, code) in enumerate(zip(lines, fence_mask(lines)), 1):
            if not code and line.startswith("## ") and not heading_id(line):
                missing.append(f"{os.path.basename(path)}:{n}")
    text_refs = []
    site = os.path.join(REPO_ROOT, "docs", "index", "site.json")
    if os.path.exists(site):
        ids = {}
        for path in section_id_files(os.path.join(REPO_ROOT, "docs", "manual")):
            with open(path, encoding="utf-8") as f:
                ids[os.path.basename(path)] = {heading_id(l) for l in f if l.startswith("#") and heading_id(l)}
        with open(site, encoding="utf-8") as f:
            for ep in json.load(f)["endpoints"]:
                for a in ep["a"]:
                    for ref in a["d"]:
                        file, _, anchor = ref.partition("#")
                        if anchor and anchor not in ids.get(file, set()):
                            text_refs.append(ref)
    return missing, sorted(set(text_refs))


def main():
    files = []
    for d in TARGET_DIRS:
        files += glob.glob(os.path.join(d, "**", "*.md"), recursive=True)
    files = sorted(set(files), key=lambda p: os.path.relpath(p, REPO_ROOT))
    total_bad = 0
    total_missing = 0
    total_dup_ids = 0
    print(f"{'file':55} {'json':>5} {'bad':>4} {'links':>6} {'miss':>5}")
    for f in files:
        r = validate_file(f)
        total_bad += len(r["bad_json"])
        total_missing += len(r["missing_anchors"])
        total_dup_ids += len(r["duplicate_ids"])
        flag = " <<<" if r["bad_json"] or r["missing_anchors"] or r["duplicate_ids"] else ""
        rel = os.path.relpath(f, REPO_ROOT)
        print(f"{rel:55} {r['json_blocks']:>5} {len(r['bad_json']):>4} "
              f"{r['toc_links']:>6} {len(r['missing_anchors']):>5}{flag}")
        if r["bad_json"]:
            print("   bad json:", r["bad_json"][:3])
        if r["missing_anchors"]:
            print("   missing anchors:", r["missing_anchors"][:5])
        if r["duplicate_ids"]:
            print("   duplicate section ids:", r["duplicate_ids"][:5])

    print()
    print("TOTAL bad json blocks:", total_bad)
    print("TOTAL missing toc anchors:", total_missing)
    print("TOTAL duplicate section ids:", total_dup_ids)
    no_id, text_refs = missing_section_ids()
    for where in no_id[:10]:
        print(f"   level-2 heading without section id: {where}")
    print("TOTAL level-2 headings without section id:", len(no_id))
    for ref in text_refs[:10]:
        print(f"   index link uses a text anchor: {ref}")
    print("TOTAL index links without section id:", len(text_refs))
    if text_refs:
        # docs/index/site.json is generated: after removing or merging a section it still holds
        # the old links until build_index.py runs
        print("   (docs/index/site.json is generated; if you just removed or merged a section, "
              "run build_index.py and validate again)")
    links = broken_links()
    for source, target, why in links:
        print(f"   broken link ({why}): {source} -> {target}")
    print("TOTAL broken cross-file links:", len(links))
    counts_error = index_count_error(Path(REPO_ROOT))
    print(f"README index counts: {counts_error or 'OK'}")
    sys.exit(1 if (total_bad or total_missing or total_dup_ids or no_id or text_refs or links or counts_error) else 0)


if __name__ == "__main__":
    main()
