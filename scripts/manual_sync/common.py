"""Shared helpers for MIDAS API manual sync scripts. No AI calls here — pure HTTP + diff logic."""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

_DOCS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "docs")

# Language-neutral section ids (docs/MULTILINGUAL_PLAN.md). The id is written once at the end of a
# heading line with no space before it: `## 4. /db/BMLD — Beam Loads<a id="db-bmld"></a>`.
# GitHub still derives its own anchor from the heading text, so old links keep working, and a
# translated heading keeps the same id. assign_section_ids.py writes them; links use the id.
HEADING_ID_RE = re.compile(r'<a id="([a-z0-9][a-z0-9_\-]*)"></a>\s*$')


def heading_id(line):
    """The explicit section id at the end of a heading line, or None."""
    m = HEADING_ID_RE.search(line)
    return m.group(1) if m else None


def section_id_files(manual_dir):
    """Files whose headings carry section ids: the chapters and INDEX.md (not GLOSSARY.md or
    the translated copies in language folders)."""
    import glob
    chapters = sorted(glob.glob(os.path.join(manual_dir, "[0-9]*.md")))
    index = os.path.join(manual_dir, "INDEX.md")
    return chapters + ([index] if os.path.exists(index) else [])


def strip_heading_id(line):
    """The heading line without its explicit id tag (what GitHub shows and slugs)."""
    return HEADING_ID_RE.sub("", line)


# A fence line: ``` or ~~~, indented (inside a list item) or inside a blockquote (> ```).
FENCE_RE = re.compile(r"^(?:\s*>)*\s*(`{3,}|~{3,})")


def fence_marker(line):
    """"```" or "~~~" when the line opens or closes a fenced code block, else None."""
    m = FENCE_RE.match(line)
    return m.group(1)[0] * 3 if m else None


def fence_mask(lines):
    """[bool] per line: True for fence lines and the lines inside a fenced code block. A block opened
    with ``` closes only with ```, one opened with ~~~ only with ~~~. Shared by every tool that skips
    code blocks (section ids, validation, translation), so they agree on what is code."""
    mask, open_mark = [], None
    for line in lines:
        mark = fence_marker(line)
        if open_mark is None:
            mask.append(bool(mark))
            open_mark = mark
        else:
            mask.append(True)
            if mark == open_mark:
                open_mark = None
    return mask

SYNC_LOCALE = "en-us"  # the locale whose bodies this repo mirrors
BASE = f"https://support.midasuser.com/api/v2/help_center/{SYNC_LOCALE}"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

# The "Plug-in" Zendesk section (id 35681419399961) does NOT list its member articles via
# sections/{id}/articles.json — that endpoint returns exactly 1 article (the "Plug-in Online
# Manual" landing page). The other 56 articles are just <a href> links inside that landing
# page's body HTML, each living in its own auto-generated section_id that isn't otherwise
# discoverable. So unlike "manual" (real section listing), "plugin" is tracked as an explicit
# article-id allowlist, fetched one by one via articles/{id}.json. If the landing page's own
# updated_at changes, that's the signal to re-scrape it and check whether the link list
# (docs/plugin/INDEX.md) itself needs updating (tool added/removed/renamed).
_PLUGIN_LANDING_ID = "35639730101529"  # Plug-in Online Manual (catalog page)
_PLUGIN_GUIDE_IDS = [
    "35693347852569",   # Introduction to MIDAS Plug-in
    "35694950947353",   # How to use MIDAS Plug-ins
    "44321576105497",   # Guiding for writing Python Code
    "44321750649369",   # A Guide to Creating Plug-in for Developers
]
_PLUGIN_TOOL_IDS = [
    "35651992652441", "60307252076441", "35679369131289", "40709970824729",
    "35656036758937", "35650468767385", "46935970426905", "46857988729753",
    "52564358801049", "35661003551385", "35845551989401", "45536334603161",
    "60341711486361", "45496104876313", "41509743351193", "56841756166681",
    "60340982021529", "35639906272025", "45543036560921", "35649982873625",
    "49393118303897", "45352026157593", "35681919947673", "56728677543321",
    "45354275911321", "40706127836953", "50959239482393", "60469083421593",
    "35649669387289", "45537498601881", "35651585867801", "47130265330841",
    "45548001795865", "35654598923161", "52596776672537", "60470400396953",
    "35649267067545", "45716286965273", "35651417232025", "35658068066841",
    "45545604010521", "35824220762521", "58178248491161", "60317101122329",
    "52808991968665", "40708129121817", "40663607747737", "45306728128921",
    "60315550956825", "52715682940313", "35655721814937", "40645303004697",
    "60848073556633", "60848423734169",
    "60997850893209", "60998764028185",
    "61258768334233", "61259043302041", "61259174909849", "61259225090329",
    "61259382041369", "61486703401753", "61655350763289",
    # 2026-09-15 정기 점검에서 랜딩 페이지 재스크래핑으로 발견 (신규 2건, 삭제 0건)
    "61971621469849", "62123537156889",
    # 2026-09-21 원문 생성, 2026-09-24 정기 점검에서 발견 (ko/en-us 양쪽 존재)
    "62470497136665", "62470891196825", "62471186426649",
    # 2026-08-30에 "삭제됨"으로 오판해 제외했던 2건 — 실제로는 ko 전용 아티클로 살아 있다.
    # 당시 /en-us/ 경로로 404를 확인하고 삭제로 단정했는데, 이 두 아티클은 ko 랜딩에만 링크되고
    # en-us 번역본이 없을 뿐이었다. 아래 fetch_articles_by_ids()가 로케일 무관 엔드포인트를 쓰는
    # 이유가 정확히 이것. 2026-09-24 재확인(ko 200 / en-us 404, 본문 updated_at 2026-07-27).
    "49475987573657", "49504449511705",
    # 2026-10-06 원문 생성, 2026-10-11 정기 점검에서 발견 (ko/en-us 양쪽 존재)
    "62950495480217",
    # 2026-10-23 원문 생성, 2026-11-16 정기 점검에서 ko 랜딩 재스크래핑으로 발견 (ko 전용, en-us 번역 없음)
    "63531591309465", "63531619915801",
    # 2026-12-02 정기 점검에서 랜딩 재스크래핑으로 발견: Section Designer for MIDAS CIVIL NX
    # (2026-11-30 생성, ko/en-us 양쪽) + Wind Exposure (2026-11-26 생성, ko 전용, en-us 404)
    "64859092578201", "64742694160153",
    # 2026-12-08 정기 점검에서 랜딩 재스크래핑으로 발견: Assign Floor Loads(v2) (2026-11-30 생성, ko/en-us 양쪽)
    "64876026002329",
    # 2026-12-11 정기 점검에서 랜딩 재스크래핑으로 발견: Cracked Section Stiffness (2026-12-08 생성,
    # en-us 전용, ko 404) + Flood Elevation Map (2026-12-02 생성, ko 전용, en-us 404)
    "65165646251417", "64946078328729",
    # 2026-12-17 정기 점검에서 랜딩 재스크래핑으로 발견: TH 4건 (2026-12-14 생성, en-us 전용, ko 404)
    # + [SPE] 3건 (2026-10-23 생성, 2026-12-16 ko 랜딩에 추가, ko 전용, en-us 404)
    "65363969093017", "65363875349785", "65362914258201", "65363697833369",
    "63531518979353", "63531567651737", "63531575816345",
]
PLUGIN_ARTICLE_IDS = [_PLUGIN_LANDING_ID] + _PLUGIN_GUIDE_IDS + _PLUGIN_TOOL_IDS  # 90 ids

# Zendesk resources tracked by this repo. "manual" = JSON Manual section (REST endpoint
# schema reference, docs/manual/*), "plugin" = Plug-in article-id allowlist (GUI-embedded
# automation tools, docs/plugin/*).
SECTIONS = {
    "manual": {
        "mode": "section",
        "id": "30087500371097",
        "manifest": os.path.join(_DOCS_DIR, "manual", ".sync_manifest.json"),
    },
    "plugin": {
        "mode": "id_list",
        "ids": PLUGIN_ARTICLE_IDS,
        "manifest": os.path.join(_DOCS_DIR, "plugin", ".sync_manifest.json"),
    },
}
DEFAULT_SECTION = "manual"

# Backward-compat aliases (old single-section scripts/callers).
SECTION_ID = SECTIONS[DEFAULT_SECTION]["id"]
MANIFEST_PATH = SECTIONS[DEFAULT_SECTION]["manifest"]


def _get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_translations(article_id, retries=4):
    """Fetch {locale: {"updated_at": ..., "len": ...}} for one article.

    The article-level ``updated_at`` returned by the section listing is the MAX over all
    locale translations, so a bump can come from a locale we never read. ``BASE`` above is
    the en-us Help Center, meaning a ko-only or ja-only edit shows up in check_diff.py as a
    "changed" article whose en-us body is byte-identical — which reads as a cosmetic bump
    and gets waved through. This endpoint is what tells the two apart.

    Verified 2026-09-06: 719 tracked articles carry ko/en-us/ja in various combinations;
    /ope/MEMB's 2026-07-30 bump was the *Japanese* translation, while its ko and en-us
    bodies disagree on the request key and have not been touched since 2025.
    """
    url = f"https://support.midasuser.com/api/v2/help_center/articles/{article_id}/translations.json"
    for attempt in range(retries):
        try:
            data = _get_json(url)
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(2 * (attempt + 1))  # Zendesk returns 429 under light concurrency
            continue
        return {
            t["locale"]: {
                "updated_at": t["updated_at"],
                "len": len(t.get("body") or ""),
            }
            for t in data.get("translations", [])
        }
    return {}


def locales_changed_since(article_id, old_updated_at):
    """Which locales' bodies moved after ``old_updated_at``.

    Returns (changed_locales, all_locales). An empty ``changed_locales`` means no
    translation body is newer than the previous snapshot — i.e. a genuine metadata-only
    bump. ``SYNC_LOCALE`` not being in the list means our fetched body will look unchanged.
    """
    locales = fetch_translations(article_id)
    changed = sorted(
        loc for loc, meta in locales.items() if meta["updated_at"] > old_updated_at
    )
    return changed, locales


# Locales whose section listing is read. A listing only returns articles that have a translation in
# that locale, and some manual articles exist in ko only (16 on 2026-11-26, e.g. "Concurrent
# Reaction - Analysis Result Table"). Reading en-us alone made them invisible to every check.
LISTING_LOCALES = (SYNC_LOCALE, "ko")


def fetch_section_bodies(section_id=SECTION_ID, locales=LISTING_LOCALES):
    """{id: full article dict incl. body} for a section, merged over ``locales``. The first locale
    that has an article wins, so an article in en-us keeps its en-us body and only articles
    missing there are taken from the next locale (their ``locale`` field says which)."""
    articles = {}
    for locale in locales:
        page = 1
        while True:
            data = _get_json(
                f"https://support.midasuser.com/api/v2/help_center/{locale}/sections/{section_id}"
                f"/articles.json?per_page=100&page={page}"
            )
            for a in data.get("articles", []):
                articles.setdefault(str(a["id"]), a)
            if not data.get("next_page"):
                break
            page += 1
    return articles


def fetch_all_articles(section_id=SECTION_ID):
    """Fetch {id: {title, updated_at, html_url}} for every article in the given section
    (via sections/{id}/articles.json listing — only works for sections that actually list
    their member articles through the API; see PLUGIN_ARTICLE_IDS for the "plugin" exception).
    """
    return {
        aid: {"title": a["title"], "updated_at": a["updated_at"], "html_url": a["html_url"]}
        for aid, a in fetch_section_bodies(section_id).items()
    }


def fetch_articles_by_ids(ids):
    """Fetch {id: {title, updated_at, html_url}} one article at a time via the locale-agnostic
    articles/{id}.json endpoint (no /en-us/ prefix — some Plug-in articles, e.g. the Python
    coding guide, only exist under the ko locale and 404 under /en-us/). Used for sections
    (like "plugin") whose member articles aren't listable through the section API.

    An article that is 404 under every locale has been deleted (or unpublished): it is left out
    with a warning on stderr, so check_diff reports it as "removed" instead of stopping.
    """
    articles = {}
    for aid in ids:
        data = None
        # 로케일 무관 엔드포인트는 기본 로케일(ko) 번역이 없는 en-us 전용 글에서 404가 난다
        # (2026-12-11 "Cracked Section Stiffness"). 그 경우 en-us, ko 순으로 대체 조회한다.
        for prefix in ("", "en-us/", "ko/"):
            try:
                data = _get_json(
                    f"https://support.midasuser.com/api/v2/help_center/{prefix}articles/{aid}.json"
                )
                break
            except urllib.error.HTTPError as e:
                if e.code != 404:
                    raise
        if data is None:
            print(f"warning: article {aid} is 404 under every locale; treated as removed", file=sys.stderr)
            continue
        a = data["article"]
        articles[str(a["id"])] = {
            "title": a["title"],
            "updated_at": a["updated_at"],
            "html_url": a["html_url"],
        }
    return articles


def fetch_section(name):
    """Dispatch to the right fetch strategy based on SECTIONS[name]["mode"]."""
    cfg = SECTIONS[name]
    if cfg["mode"] == "id_list":
        return fetch_articles_by_ids(cfg["ids"])
    return fetch_all_articles(cfg["id"])


def load_manifest(path=MANIFEST_PATH):
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f).get("articles", {})


def save_manifest(articles, path=MANIFEST_PATH, section_id=SECTION_ID):
    payload = {"section_id": section_id, "article_count": len(articles), "articles": articles}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")


def diff_articles(old, new):
    """Pure comparison, no AI. Returns dict with added/removed/changed id lists."""
    old_ids, new_ids = set(old), set(new)
    added = sorted(new_ids - old_ids)
    removed = sorted(old_ids - new_ids)
    changed = sorted(
        i for i in (old_ids & new_ids) if old[i]["updated_at"] != new[i]["updated_at"]
    )
    return {
        "added": [{"id": i, **new[i]} for i in added],
        "removed": [{"id": i, **old[i]} for i in removed],
        "changed": [
            {"id": i, "title": new[i]["title"], "html_url": new[i]["html_url"],
             "old_updated_at": old[i]["updated_at"], "new_updated_at": new[i]["updated_at"]}
            for i in changed
        ],
    }
