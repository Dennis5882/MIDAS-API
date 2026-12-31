"""Build docs/civil-designer/ from the provider's HTML export of the midas Civil Designer API manual.

  python -X utf8 convert.py <export folder> [output folder]

The export folder is the one that holds the manual's top page; the output folder defaults to
docs/civil-designer/. Everything in it is generated: chapters, INDEX.md, site.json (same shape as
docs/index/site.json) and images/. The text is carried over as is, in Simplified Chinese, except for
the provider-confirmed corrections in corrections.json. To take in a new revision, run this again and
then check.py; do not edit the output by hand. A correction whose text the source no longer has as
often as listed stops the run, so that someone looks at it again.

Images are published only when images.json lists them by content hash, with the regions to cover or
the reason to leave them out. An image it does not list stops the run, so that a new screenshot is
looked at before it reaches this public repository. Pillow is the only dependency.
"""
import hashlib
import html
import io
import json
import random
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "docs" / "civil-designer"
PRODUCT = "midas Civil Designer"
BASE_URL = "https://moa-engineers.midasit.cn:443/cdn"
NOTICE = "非官方参考资料，内容的权利归 MIDASIT 所有，仅适用于 midas Civil Designer。"

# Chapter title in the source -> output file (numbers follow the area codes of docs/manual).
CHAPTERS = {
    "DOC 文档": "001_DOC.md", "DB 数据库": "101_DB.md", "OPRT 操作": "201_OPRT.md",
    "VIEW 视图": "301_VIEW.md", "POST 后处理": "401_POST.md", "入门学习": "601_Getting_Started.md",
}
# Pages without an endpoint need a language-neutral section id.
GUIDE_IDS = {
    "总体概况": "overview", "MIDAS API运行原理": "how-midas-api-works",
    "第一次尝试MIDAS CIVIL Designer API": "first-try", "Base URL and API-Key": "base-url-and-api-key",
    "API 补充知识": "api-background", "API": "api", "REST API": "rest-api",
    "WebSocket API": "websocket-api", "JSON (JavaScript Object Notation)": "json",
}
# Links to the authoring site, by link text where it differs from the title of the page meant.
LINK_TITLES = {
    "WebSocket": "WebSocket API", "JSON": "JSON (JavaScript Object Notation)",
    "MAPI-Key": "Base URL and API-Key",
}
KEY_HEADERS = ("参数名", "数名")  # first header cell of a parameter table, as written in the source
TYPE_HEADER = "数据类型"       # its second header cell
METHODS = ("GET", "POST", "PUT", "DELETE")
# Never to appear in the output: tokens, home folders, e-mail addresses, authoring-site links.
FORBIDDEN = re.compile(r"eyJ[\w-]{8,}|[A-Za-z]:\\+Users\\|[\w.+-]+@[\w-]+\.\w+|wolai\.com", re.I)

# Struck-out text (s, del, strike) is left out on purpose: it stops the run as an unhandled element,
# because plain text would no longer show that the provider withdrew it.
INLINE = {"span", "b", "strong", "i", "em", "u", "a", "code"}
VOID = {"br", "img", "hr"}


# ---------------------------------------------------------------- HTML -> tree

class Node:
    def __init__(self, tag, attrs=None):
        self.tag, self.attrs, self.children = tag, attrs or {}, []

    def text(self):
        return "".join(c if isinstance(c, str) else c.text() for c in self.children)

    def find(self, tag):
        for child in self.children:
            if isinstance(child, Node):
                if child.tag == tag:
                    yield child
                else:
                    yield from child.find(tag)


class Tree(HTMLParser):
    """The <article> of one page, plus its title."""

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.title, self.article, self.stack = "", Node("article"), []
        self.feed(source)
        self.close()
        if self.stack:
            raise ValueError(f"unclosed <{self.stack[-1].tag}>")

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "data-title" in attrs:
            self.title = clean(attrs["data-title"])
        if tag == "article":
            self.stack = [self.article]
        elif self.stack:
            node = Node(tag, attrs)
            self.stack[-1].children.append(node)
            if tag not in VOID:
                self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if self.stack and tag not in VOID:
            self.stack.pop()

    def handle_endtag(self, tag):
        if self.stack and tag not in VOID:
            if self.stack[-1].tag != tag:
                raise ValueError(f"</{tag}> closes <{self.stack[-1].tag}>")
            self.stack.pop()

    def handle_data(self, data):
        if self.stack:
            self.stack[-1].children.append(data)


def clean(text):
    return re.sub(r"[ \t]+", " ", text.replace("\xa0", " ")).strip()


# ---------------------------------------------------------------- tree -> blocks

def blocks(node):
    """[(kind, ...)] for the content of a node. Inline content becomes ("p", runs), where a run is
    (text, bold, code, href)."""
    out, runs = [], []

    def flush():
        if any(r[0].strip() for r in runs):
            out.append(("p", list(runs)))
        runs.clear()

    def inline(child, bold=False, code=False, href=None):
        if isinstance(child, str):
            runs.append((child.replace("\xa0", " "), bold, code, href))
        elif child.tag == "br":
            runs.append(("\n", bold, code, href))
        elif child.tag in INLINE:
            if child.attrs.get("class") == "jill":  # the gap shown between Chinese and Latin text
                runs.append((" ", bold, code, href))
            for c in child.children:
                inline(c, bold or child.tag in ("b", "strong"), code or child.tag == "code",
                       child.attrs.get("href") if child.tag == "a" else href)
        else:
            block(child)

    def block(child):
        flush()
        tag = child.tag
        if re.fullmatch(r"h[1-6]", tag) or tag == "details":
            if tag == "details":
                summary = next(child.find("summary"))
                rest = Node("div")
                rest.children = [c for c in child.children if c is not summary]
                out.append(("details", blocks(summary)[0][1], blocks(rest)))
            else:
                inner = blocks(child)
                out.append(("h", int(tag[1]), inner[0][1]))
                out.extend(inner[1:])
        elif tag == "code-block":
            lang = next((c.attrs["data-lang"] for c in child.find("div") if "data-lang" in c.attrs), None)
            if lang is None:  # the marker sits inside the wolai-pre div
                lang = next(m.attrs["data-lang"] for w in child.find("div") for m in w.find("div"))
            out.append(("code", lang.lower(), next(child.find("pre")).text().replace("\xa0", " ").strip()))
        elif tag == "table":
            out.append(("table", [[blocks(c) for c in row.children if isinstance(c, Node)]
                                  for row in child.find("tr")]))
        elif tag in ("ul", "ol"):
            out.append((tag, [blocks(c) for c in child.children if isinstance(c, Node)]))
        elif tag in ("aside", "blockquote"):
            out.append(("quote", blocks(child)))
        elif tag == "img":
            out.append(("img", child.attrs["src"]))
        elif tag == "svg":
            pass  # decoration of the page icons and callouts
        elif tag == "hr":
            out.append(("hr",))
        elif tag in ("div", "figure"):
            if "wolai-sub-page" in child.attrs.get("class", ""):
                out.append(("page", next(child.find("a")).attrs["href"]))
            else:
                out.extend(blocks(child))
        else:
            raise ValueError(f"unhandled element <{tag}>")

    for child in node.children:
        inline(child)
    flush()
    return out


def plain(runs):
    return clean("".join(r[0] for r in runs))


def walk(items):
    """Every block, nested ones included."""
    for b in items:
        yield b
        if b[0] == "details":
            yield from walk(b[2])
        elif b[0] == "quote":
            yield from walk(b[1])
        elif b[0] in ("ul", "ol"):
            for item in b[1]:
                yield from walk(item)


# ---------------------------------------------------------------- blocks -> Markdown

def esc(text):
    text = re.sub(r"([\\*`~|<])", r"\\\1", text)
    text = re.sub(r"(?<!\w)_|_(?!\w)", r"\\_", text)
    return re.sub(r"&(?=#?\w+;)", "&amp;", text)


def esc_start(line):
    """A line of text must not turn into a list, heading, quote or task box."""
    line = re.sub(r"^(\d+)([.)])(?=\s|$)", r"\1\\\2", line)
    return re.sub(r"^([#>+\-\[])", r"\\\1", line)


def is_punct(ch):
    return unicodedata.category(ch)[0] in "PS"


class Renderer:
    def __init__(self, link, image):
        self.link, self.image = link, image

    def inline(self, runs, bold=True):
        """Markdown for a run list; line breaks inside the text become <br>."""
        merged = []
        for text, b, code, href in runs:
            b = b and bold
            if merged and merged[-1][1:] == [b, code, href]:
                merged[-1][0] += text
            else:
                merged.append([text, b, code, href])
        # Spaces and punctuation at the edge of a bold span go outside it where Markdown would
        # otherwise not see the ** next to a letter (**标题：**正文).
        out, i = "", 0
        while i < len(merged):
            j = i
            while j < len(merged) and merged[j][1]:
                j += 1
            if j == i:
                out += self.run(*merged[i])
                i += 1
                continue
            group = [list(r) for r in merged[i:j]]
            before, after = "", ""
            nxt = merged[j][0][:1] if j < len(merged) else ""
            first, last = group[0], group[-1]
            stripped = first[0].lstrip()
            before, first[0] = first[0][:len(first[0]) - len(stripped)], stripped
            stripped = last[0].rstrip()
            after, last[0] = last[0][len(stripped):], stripped
            follows = (after + nxt)[:1]
            if follows and not follows.isspace() and not is_punct(follows):
                if last[3] is None and last[0] and is_punct(last[0][-1]):
                    after, last[0] = last[0][-1] + after, last[0][:-1]
            precedes = (out + before)[-1:]
            if precedes and not precedes.isspace() and not is_punct(precedes):
                if first[3] is None and first[0] and is_punct(first[0][0]):
                    before, first[0] = before + first[0][0], first[0][1:]
            body = "".join(self.run(*r) for r in group)
            out += esc(before) + (f"**{body}**" if body else "") + esc(after)
            i = j
        lines = [re.sub(r"[ \t]+", " ", part).strip() for part in out.split("\n")]
        return "<br>".join(line for line in lines if line)

    def run(self, text, bold, code, href):
        if not text.strip():
            return text
        body = f"`{text.strip()}`" if code else esc(text)
        if href is None:
            return body
        lead, tail = text[:len(text) - len(text.lstrip())], text[len(text.rstrip()):]
        target = self.link(href, clean(text))
        return f"{lead}[{body.strip()}]({target}){tail}"

    def cell(self, items):
        parts = []
        for b in items:
            if b[0] != "p":
                raise ValueError(f"unexpected {b[0]} in a table cell")
            parts.append(self.inline(b[1], bold=False))
        return "<br>".join(p for p in parts if p)

    def table(self, rows):
        if len(rows) == 1 and len(rows[0]) == 1:  # the boxes around the URL and the methods
            text = plain(rows[0][0][0][1])
            return f"`{text}`" if text.startswith("{base url}") else esc_start(esc(text))
        width = len(rows[0])
        if any(len(r) != width for r in rows):
            raise ValueError("table rows of different length")
        lines = ["| " + " | ".join(self.cell(c) for c in row) + " |" for row in rows]
        lines.insert(1, "| " + " | ".join(["---"] * width) + " |")
        return "\n".join(lines)

    def render(self, items, level, top):
        """Markdown for a block list. level: heading level given to the page's top heading level."""
        out = []
        for b in items:
            kind = b[0]
            if kind == "h":
                out.append("#" * (level + b[1] - top) + " " + self.inline(b[2], bold=False))
            elif kind == "p":
                out.append(esc_start(self.inline(b[1])))
            elif kind == "code":
                code, caption = split_caption(b[1], b[2])
                if caption:
                    out.append(f"**{esc(caption)}**")
                out.append(f"```{b[1]}\n{code}\n```")
            elif kind == "table":
                out.append(self.table(b[1]))
            elif kind in ("ul", "ol"):
                entries = []
                for n, item in enumerate(b[1], 1):
                    mark = f"{n}. " if kind == "ol" else "- "
                    entries.append(mark + indent(self.render(item, level, top), len(mark)).lstrip(" "))
                loose = any("\n" in e and "\n\n" in e for e in entries)
                out.append(("\n\n" if loose else "\n").join(entries))
            elif kind == "quote":
                body = self.render(b[1], level, top)
                out.append("\n".join(("> " + line).rstrip() for line in body.split("\n")))
            elif kind == "details":
                summary = html.escape(plain(b[1]), quote=False)
                out.append(f"<details>\n<summary>{summary}</summary>\n\n"
                           f"{self.render(b[2], level, top)}\n\n</details>")
            elif kind == "img":
                image = self.image(b[1])
                if image:
                    out.append(image)
            elif kind == "hr":
                out.append("---")
            else:
                raise ValueError(f"unexpected {kind}")
        return "\n\n".join(x for x in out if x)


def indent(text, width):
    return "\n".join(" " * width + line if line else "" for line in text.split("\n"))


def split_caption(lang, text):
    """(code, caption). The export keeps the caption of an example behind the JSON value."""
    if lang != "json":
        return text, ""
    _, end = json.JSONDecoder().raw_decode(text)
    return text[:end], clean(text[end:])


# ---------------------------------------------------------------- pages

class Page:
    def __init__(self, path):
        tree = Tree(path.read_text(encoding="utf-8"))
        self.path, self.title, self.blocks = path, tree.title, blocks(tree.article)
        self.children = [Page(path.parent.joinpath(*unquote(b[1]).split("/")))
                         for b in self.blocks if b[0] == "page"]
        self.uri = self.file = self.anchor = None
        self.methods, self.keys = [], []
        for prev, b in zip([None] + self.blocks, self.blocks):
            if b[0] == "table" and len(b[1]) == 1 and len(b[1][0]) == 1 and prev and prev[0] == "h":
                text, heading = plain(b[1][0][0][0][1]), plain(prev[2])
                if "URL" in heading:
                    self.uri = re.fullmatch(r"\{base url\} \+ ?(/[A-Z]+/[A-Z]+)", text).group(1)
                elif "方法" in heading:
                    self.methods = [m.strip().upper() for m in re.split(r"[、,，]", text)]
        if self.uri:
            if not self.methods or set(self.methods) - set(METHODS):
                raise ValueError(f"{self.title}: methods {self.methods}")
            self.keys = self.parameter_keys()

    def parameter_keys(self):
        """Keys in document order: parameter tables first, then any only the examples have."""
        keys = []

        def collect(value):
            if isinstance(value, dict):
                keys.extend(value)
            for v in value.values() if isinstance(value, dict) else value if isinstance(value, list) else ():
                collect(v)

        for b in walk(self.blocks):
            if b[0] != "table":
                continue
            header = [plain(cell[0][1]) if cell else "" for cell in b[1][0]]
            if header[0] in KEY_HEADERS:
                keys.extend(plain(row[0][0][1]) for row in b[1][1:])
            elif header[1:2] == [TYPE_HEADER]:
                raise ValueError(f"{self.title}: parameter table with an unknown first header "
                                 f"{header[0]!r}; add it to KEY_HEADERS")
        for b in walk(self.blocks):
            if b[0] == "code" and b[1] == "json":
                collect(json.loads(split_caption(*b[1:])[0]))
        return list(dict.fromkeys(keys))


def section_ids(pages):
    """db-node for /DB/NODE. When two pages give the same URI, the first keeps the plain id and the
    others add their first own parameter key (db-leng, db-leng-ky)."""
    taken = {}
    for p in pages:
        base = p.uri.strip("/").lower().replace("/", "-") if p.uri else GUIDE_IDS[p.title]
        if base in taken:
            own = next(k for k in p.keys if k not in taken[base].keys)
            base += "-" + re.sub(r"[^a-z0-9]+", "-", own.lower())
        if base in taken:
            raise ValueError(f"duplicate section id {base}")
        taken[base] = p
        p.anchor = base


# ---------------------------------------------------------------- images

class Images:
    def __init__(self):
        self.rules = json.loads((HERE / "images.json").read_text(encoding="utf-8"))
        self.used, self.unknown = {}, []

    def publish(self, path, title):
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()[:16]
        rule = self.rules.get(digest)
        if rule is None:
            self.unknown.append(f"{digest}  {path}")
        elif "skip" not in rule:
            self.used[rule["name"]] = (path, rule.get("mask", []))
            return f"![{title}](images/{rule['name']})"
        return ""

    def render(self):
        """{file name: PNG bytes}, with the listed regions covered."""
        from PIL import Image
        out = {}
        for name, (path, regions) in sorted(self.used.items()):
            with Image.open(path) as source:
                image = Image.new("RGB", source.size)  # a new image carries no metadata
                image.paste(source.convert("RGB"))
            for region in regions:
                cover(image, region)
            data = io.BytesIO()
            image.save(data, format="PNG", optimize=True)
            out[name] = data.getvalue()
        return out


def cover(image, region, tile=6):
    """Paint a mosaic-looking pattern over the region. The tiles come from a fixed seed, not from the
    pixels below, so nothing of the covered text is left."""
    left, top, right, bottom = region
    rng = random.Random(20261229)
    for y in range(top, bottom, tile):
        for x in range(left, right, tile):
            shade = 150 + int(rng.random() * 80)
            image.paste((shade, shade, min(255, shade + 8)),
                        (x, y, min(x + tile, right), min(y + tile, bottom)))


# ---------------------------------------------------------------- corrections

class Corrections:
    def __init__(self):
        self.items = json.loads((HERE / "corrections.json").read_text(encoding="utf-8"))["corrections"]
        self.problems, self.sections = [], set()

    def apply(self, section, text):
        """The Markdown of a section with its corrections, in the order they are listed."""
        self.sections.add(section)
        for c in self.items:
            if section in c["sections"]:
                find, replace = (v if isinstance(v, str) else "\n".join(v) for v in (c["find"], c["replace"]))
                if text.count(find) != c["count"]:
                    self.problems.append(f"{c['ids']} {section}: found {text.count(find)} times, "
                                         f"expected {c['count']}: {find[:60]!r}")
                text = text.replace(find, replace)
        return text

    def finish(self):
        unknown = {s for c in self.items for s in c["sections"]} - self.sections
        self.problems += [f"no section {s}" for s in sorted(unknown)]
        if self.problems:
            raise SystemExit("corrections.json does not fit the source. Look at each one, then change or "
                             "remove it:\n  " + "\n  ".join(self.problems))


def section_keys(text):
    """Keys in the Markdown of a section: parameter tables and JSON examples."""
    keys = set()

    def collect(value):
        if isinstance(value, dict):
            keys.update(value)
        for v in value.values() if isinstance(value, dict) else value if isinstance(value, list) else ():
            collect(v)

    for rows in re.findall(rf"^\| [^|\n]+ \| {TYPE_HEADER} \|.*\n\|.*\n((?:\|.*(?:\n|$))*)", text, re.M):
        keys.update(re.sub(r"\\(.)", r"\1", row.split(" | ")[0].removeprefix("| ")) for row in rows.splitlines())
    for example in re.findall(r"^```json\n(.*?)\n```$", text, re.M | re.S):
        collect(json.loads(example))
    return keys


# ---------------------------------------------------------------- output

def build(source):
    tops = sorted(source.glob("*.html"))
    if len(tops) != 1:
        raise SystemExit(f"expected one top page in the export folder, found {len(tops)}")
    root = Page(tops[0])
    sections = {c.title: [(str(n), p, 2) for n, p in enumerate(c.children, 1)] for c in root.children}
    for rows in sections.values():  # a page that only lists further pages: 5 -> 5.1, 5.2 ...
        for number, page, _ in list(rows):
            at = next(i for i, r in enumerate(rows) if r[1] is page) + 1
            rows[at:at] = [(f"{number}.{n}", p, 3) for n, p in enumerate(page.children, 1)]
    by_path, by_title = {}, {}
    for chapter in root.children:
        pages = [p for _, p, _ in sections[chapter.title]]
        section_ids(pages)
        for p in pages:
            p.file = CHAPTERS[chapter.title]
            by_path[p.path.resolve()] = by_title[p.title] = p

    images, corrections, files = Images(), Corrections(), {}
    for chapter in root.children:
        file = CHAPTERS[chapter.title]
        rows = sections[chapter.title]
        api = all(p.uri for _, p, _ in rows)
        toc = ["| 序号 | 接口 | 名称 | 支持的方法 |", "| --- | --- | --- | --- |"] if api else \
              ["| 序号 | 名称 |", "| --- | --- |"]
        body = []
        for number, page, level in rows:
            def link(href, text, page=page):
                path = unquote(href).partition("#")[0]
                if path.startswith("http") or path.startswith("/"):
                    target = by_title[LINK_TITLES.get(text, text)]
                else:
                    target = by_path[page.path.parent.joinpath(*path.split("/")).resolve()]
                return ("" if target.file == file else target.file) + "#" + target.anchor

            def image(src, page=page):
                return images.publish(page.path.parent.joinpath(*unquote(src).split("/")), page.title)

            ref = f"[{esc(page.uri or page.title)}](#{page.anchor})"
            toc.append(f"| {number} | {ref} | {esc(page.title)} | {', '.join(page.methods)} |" if api
                       else f"| {number} | {ref} |")
            label = f"{number}. " if level == 2 else f"{number} "
            name = f"{page.uri} — {page.title}" if page.uri else page.title
            content = [b for b in page.blocks if b[0] != "page"]
            top = min([b[1] for b in walk(content) if b[0] == "h"], default=1)
            text = corrections.apply(page.anchor, Renderer(link, image).render(content, level + 1, top))
            page.keys = section_keys(text)
            body.append(f"{'#' * level} {label}{esc(name)}<a id=\"{page.anchor}\"></a>" + (f"\n\n{text}" if text else ""))
        files[file] = f"# {chapter.title}\n\n" + "\n".join(toc) + "\n\n" + "\n\n".join(body) + "\n"
    if images.unknown:
        raise SystemExit("images.json does not list these images. Look at each one, then add its "
                         "regions to cover or a reason to skip it:\n  " + "\n  ".join(images.unknown))

    corrections.finish()

    index = [f"# {root.title}", "", f"> {NOTICE}", "", "| 文件 | 章节 | 页数 |", "| --- | --- | --- |"]
    index += [f"| [{CHAPTERS[c.title]}](./{CHAPTERS[c.title]}) | {c.title} | {len(sections[c.title])} |"
              for c in root.children]
    files["INDEX.md"] = "\n".join(index) + "\n"

    endpoints = {}
    for c in root.children:
        for _, p, _ in sections[c.title]:
            if p.uri:
                endpoints.setdefault(p.uri.strip("/"), []).append(p)
    site = {
        "_note": "Generated by scripts/civil_designer/convert.py. Do not edit.",
        "product": PRODUCT, "baseUrl": BASE_URL,
        "stats": {
            "articles": sum(len(v) for v in endpoints.values()), "articles_en": 0, "articles_ko": 0,
            "chapters": len(root.children), "endpoints": len(endpoints), "documented": len(endpoints),
            "chunks": 0, "plugin": None,
        },
        "chapters": [{"file": CHAPTERS[c.title], "name": c.title} for c in root.children],
        "translations": {},
        "endpoints": [
            {"e": uri, "m": sorted({m for p in pages for m in p.methods}), "jp": False, "doc": True,
             "a": [{"id": p.anchor, "t": p.title, "l": "zh-cn", "s": "current", "m": sorted(p.methods),
                    "k": sorted(p.keys), "d": [f"{p.file}#{p.anchor}"]} for p in pages]}
            for uri, pages in sorted(endpoints.items())
        ],
    }
    files["site.json"] = json.dumps(site, ensure_ascii=False, separators=(",", ":")) + "\n"
    return files, images


def main(source, folder=OUT):
    files, images = build(Path(source).resolve())
    for name, text in files.items():
        found = FORBIDDEN.search(text)
        if found:
            raise SystemExit(f"{name}: text that must not be published: {found.group(0)[:12]}...")
    # Everything is ready in memory before the first change on disk, so an error above this line
    # leaves the previous output as it was.
    output = {folder / name: text.encode("utf-8") for name, text in files.items()}
    output |= {folder / "images" / name: data for name, data in images.render().items()}
    (folder / "images").mkdir(parents=True, exist_ok=True)
    changed = 0
    for path, data in output.items():
        if not path.is_file() or path.read_bytes() != data:
            path.write_bytes(data)
            changed += 1
    for old in [*folder.glob("*.md"), *(folder / "images").glob("*.png")]:  # from an earlier revision
        if old not in output:
            old.unlink()
            changed += 1
    print(f"{len(files) - 2} chapters, {len(images.used)} images, {changed} files changed -> {folder}")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1], *(Path(a).resolve() for a in sys.argv[2:]))
