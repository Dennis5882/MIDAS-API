"""Offline regressions for fill_fields, eval_retrieval, check_diff and build_index anchors."""
import collections
import contextlib
import io
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

import assign_section_ids as asi
import build_index
import build_llms
import build_site
import check_diff
import check_fields as cf
import eval_retrieval
import fill_fields
import lookup
import translate_manual as tm
import common
from spec_source import load_json

BODY = ('<h3>Specifications</h3><table><tr><td>1</td><td>Name</td><td>"NAME"</td>'
        '<td>String</td><td>-</td><td>Required</td></tr></table>')
DOC = "# 99. Test\n\n## 1. `/db/X` — X\n\nText.\n"


def run_fill(folder, articles, ko_ids=(), argv=(), spec_rows=None):
    """Run fill_fields.main on a temporary docs folder; every article covers section 1."""
    def analyze(articles_, sections, shared, mapping, skipped):
        host = next(s for s in sections if s["heading"].startswith("## 1."))
        return [dict(id=aid, title="T", missing=["NAME"], sections=[host]) for aid in sorted(articles_)], [], 0, 0

    with patch.object(cf, "_DOCS", folder), \
         patch.object(fill_fields, "fetch_bodies", return_value=articles), \
         patch.object(cf, "analyze", side_effect=analyze), \
         patch.object(cf, "mapped_headings", return_value={}), \
         patch.object(sys, "argv", ["fill_fields.py", *argv]), \
         contextlib.ExitStack() as stack:
        if spec_rows is not None:
            stack.enter_context(patch.object(fill_fields, "spec_rows", side_effect=spec_rows))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            fill_fields.main()
        return out.getvalue()


def article(locale):
    return dict(body=BODY, locale=locale, html_url=f"https://x/hc/{locale}/articles/1")


class FillFieldsTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.path = os.path.join(self.folder, "99_test.md")
        with open(self.path, "w", encoding="utf-8", newline="\n") as f:
            f.write(DOC)

    def text(self):
        with open(self.path, encoding="utf-8") as f:
            return f.read()

    def test_second_ko_only_twin_does_not_repeat_rows(self):
        run_fill(self.folder, {"801": article("ko"), "802": article("ko")})
        blocks = re.findall(r"<!-- om-fields:(\d+) -->", self.text())
        self.assertEqual(blocks, ["801"])

    def test_failure_after_strip_leaves_existing_blocks(self):
        run_fill(self.folder, {"801": article("en-us")})
        before = self.text()
        self.assertIn("om-fields:801", before)

        def broken(body):
            raise ValueError("bad table")

        with self.assertRaises(ValueError):
            run_fill(self.folder, {"801": article("en-us")}, spec_rows=broken)
        self.assertEqual(self.text(), before)

    def test_dry_run_counts_what_a_real_run_writes_and_changes_nothing(self):
        run_fill(self.folder, {"801": article("en-us")})
        before = self.text()
        dry = run_fill(self.folder, {"801": article("en-us")}, argv=["--dry-run"])
        self.assertEqual(self.text(), before)
        real = run_fill(self.folder, {"801": article("en-us")})
        count = lambda out: re.search(r"table keys copied: (\d+)", out).group(1)
        self.assertEqual(count(dry), count(real))
        self.assertEqual(count(dry), "1")
        self.assertEqual(self.text(), before)


class EvalRetrievalTests(unittest.TestCase):
    def test_metrics_distinguish_mixed_sources_and_key_miscitation(self):
        def chunk(articles, source="om", candidate_articles=()):
            return {"articles": articles, "text": '"K"', "source": source,
                    "candidate_articles": candidate_articles}

        question = {"article": "1", "key": "K"}
        ranked = [chunk(["2"], "repo-example", ["1"]), chunk(["1", "2"]), chunk(["1"])]
        result = eval_retrieval.question_result("key", question, ranked, None)
        self.assertEqual((result["rank"], result["exact_rank"], result["miscitation_at_1"]), (2, 3, True))
        summary = eval_retrieval.summarize([result], False)
        self.assertEqual(summary["hit"], {"1": 0, "5": 1, "10": 1})
        self.assertEqual(summary["miscitation_at_1"], 1)
        self.assertAlmostEqual(summary["mean_articles_at_5"], 4 / 3)
        self.assertAlmostEqual(summary["mean_candidate_articles_at_5"], 1 / 3)
        self.assertAlmostEqual(summary["repo_example_at_5"], 1 / 3)
        self.assertIsNone(summary["lookup"])

        task = eval_retrieval.question_result("task_ko", {"articles": ["1", "2"]}, ranked, None)
        self.assertEqual(task["exact_rank"], 1)
        self.assertIsNone(task["miscitation_at_1"])
        task = eval_retrieval.question_result("task_ko", {"articles": ["1", "2"]}, [ranked[1]], None)
        self.assertEqual(task["exact_rank"], 1)

    def test_lookup_metrics_preserve_raw_exit_codes_and_resolve_discovery(self):
        one = dict(id="1", status="current", variants={"TABLE_TYPE": ["FORCE"]})
        two = dict(id="2", status="current", variants={"TABLE_TYPE": ["FORCE"]})
        index = {"endpoints": [{"endpoint": "POST/TABLE", "articles": [one, two]},
                               {"endpoint": "DB/NODE", "articles": [one]}]}
        cases = [("DB/NODE", {}, {"1"}, "correct", 0),
                 ("DB/NODE", {}, {"2"}, "wrong", 0),
                 ("POST/TABLE", {}, {"1"}, "ambiguous", 0),
                 ("POST/TABLE", {"TABLE_TYPE": "FORCE"}, {"1"}, "ambiguous", 3),
                 ("POST/TABLE", {"TABLE_TYPE": "OTHER"}, {"1"}, "not_found", 1)]
        for uri, selectors, expected, outcome, exit_code in cases:
            with self.subTest(uri=uri, selectors=selectors, expected=expected):
                result = eval_retrieval.lookup_question(index, {"uri": uri, "selectors": selectors}, expected)
                self.assertEqual((result["outcome"], result["exit_code"]), (outcome, exit_code))

    def test_only_fixed_question_sets_are_loaded(self):
        with tempfile.TemporaryDirectory() as folder:
            index = Path(folder)
            (index / "eval_questions.json").write_text('{"seed": 1, "endpoint": [], "key": []}', encoding="utf-8")
            (index / "eval_tasks_ko.json").write_text('[{"article": "1", "query": "모델 열기"}]', encoding="utf-8")
            before = {path.name: path.read_bytes() for path in index.iterdir()}
            questions = eval_retrieval.load_questions(index)
            self.assertEqual(set(questions), {"endpoint", "key", "task_ko"})
            self.assertEqual(questions["task_ko"], [{"article": "1", "query": "모델 열기"}])
            self.assertEqual({path.name: path.read_bytes() for path in index.iterdir()}, before)


class CheckDiffTests(unittest.TestCase):
    def note(self, url, moved):
        entry = {"id": "1", "html_url": url, "old_updated_at": "2026-01-01"}
        with patch.object(check_diff, "locales_changed_since", return_value=(moved, {})):
            check_diff.annotate_locales([entry])
        return entry["locale_note"]

    def test_ko_only_article_change_is_a_normal_review(self):
        self.assertEqual(self.note("https://x/hc/ko/articles/1-a", ["ko"]), "ko changed — normal review")

    def test_ko_edit_of_an_en_us_article_is_still_flagged(self):
        self.assertIn("en-us did NOT", self.note("https://x/hc/en-us/articles/1-a", ["ko"]))


class AnchorTests(unittest.TestCase):
    def test_repeated_headings_get_github_suffixes(self):
        text = "# T\n\n## Input\n\n```\n## Input\n```\n\n## Input\n\n### Input\n"
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "20_test.md")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            build_index._ANCHORS.clear()
            lines = text.splitlines()
            anchors = [build_index.anchor(dict(path=path, start=n, heading=line))
                       for n, line in enumerate(lines) if line.startswith("##") and n != 5]
            build_index._ANCHORS.clear()
        self.assertEqual(anchors, ["input", "input-1", "input-2"])

    def test_section_id_replaces_text_anchor_and_keeps_suffix_counting(self):
        text = '# T\n\n## Input<a id="first"></a>\n\n## Input\n\n## 1. `/db/X` — X 설명<a id="db-x"></a>\n'
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "101_test.md")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            build_index._ANCHORS.clear()
            lines = text.splitlines()
            anchors = [build_index.anchor(dict(path=path, start=n, heading=line))
                       for n, line in enumerate(lines) if line.startswith("##")]
            build_index._ANCHORS.clear()
        # the tagged heading still counts for GitHub's -1 suffix of the untagged twin
        self.assertEqual(anchors, ["first", "input-1", "db-x"])
        self.assertEqual(build_index.slug('## 1. `/db/X` — X 설명<a id="db-x"></a>'), "1-dbx--x-설명")


class SectionIdTests(unittest.TestCase):
    def test_id_rules(self):
        cases = {
            "4. /db/BMLD — Beam Loads": "db-bmld",
            "54. `DESIGN/RC/KDS-41-20-2022/BC-ANAL` — RC Beam Check Perform (RC 보 검토 수행)":
                "design-rc-kds-41-20-2022-bc-anal",
            "6. /db/LLANop – Traffic Line Lanes": "db-llanop",
            "13. `TABLE` · `PSC_STRESS_CS` — Check stress": "table-psc_stress_cs",
            "30. `BC-ANAL` — Beam Checking Perform": "bc-anal",
            "그룹 B. Inelastic Hinge 시간이력 결과 테이블 (`post/TABLE`)": "group-b",
            "12-A. SECT — DB/User (`\"SECTTYPE\": \"DBUSER\"`)": "sect-db-user-secttype-dbuser",
            "2. Plate Force (Global)": "plate-force-global",
            "ADDITIONAL — `SEIS_CODE = \"USER TYPE\"` 변형 (2026-08-07 공식 반영)": "additional-seis-code-user-type",
            "전체 워크플로우 예제 — 3경간 × 5층 RC 라멘 골조 + 슬래브": "workflow-example",
            "공통 사항 (Design Forces 테이블, #3~#10)": "common",
        }
        for text, expected in cases.items():
            self.assertEqual(asi.base_id(text)[0], expected, text)
        self.assertIsNone(asi.base_id("새로운 한국어 제목")[0])

    def test_duplicates_collisions_and_existing_ids(self):
        text = ("# T\n\n## 목차<a id=\"contents\"></a>\n\n"
                "## 1. `DESIGN/RC/X/TABLE` — Column Forces\n\n## 2. `DESIGN/RC/X/TABLE` — Beam Forces\n\n"
                "## Overview\n\n### Overview\n\n## 개요\n\n## 이전\n\n### 이전 한국어 원문\n")
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "999_test.md")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            proposals, _, problems = asi.plan_file(path, {(asi.repo_key(path), "이전-한국어-원문")})
        ids = list(proposals.values())
        self.assertIn("design-rc-x-table-column-forces", ids)
        self.assertIn("design-rc-x-table-beam-forces", ids)
        self.assertNotIn("contents", ids)            # existing ids are kept, not re-added
        self.assertIn("overview-section", ids)       # "## 개요" would collide with "## Overview"
        # an unknown Korean heading is reported, and so is its "이전 한국어 원문" child (no parent id)
        self.assertEqual(problems, ["999_test.md:15 no id for heading: 이전",
                                    "999_test.md:17 no parent id for heading: 이전 한국어 원문"])
        self.assertEqual(len(ids), len(set(ids)))

    def plan(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "999_test.md")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            key = asi.repo_key(path)
            proposals, slugs, problems = asi.plan_file(path, {(key, "이전-한국어-원문"), (key, "이전-한국어-원문-1")})
        self.assertEqual(problems, [])
        return proposals, slugs

    def test_child_follows_final_parent_id(self):
        proposals, _ = self.plan("# T\n\n## /db/X\n\n### 이전 한국어 원문\n\n## /db/X\n\n### 이전 한국어 원문\n")
        self.assertEqual(proposals, {2: "db-x", 4: "db-x-previous-ko", 6: "db-x-2", 8: "db-x-2-previous-ko"})

    def test_numbered_id_never_takes_a_github_anchor(self):
        # `Z` is taken by an existing id, and z-2 is the GitHub anchor of "### Z 2"
        proposals, slugs = self.plan("# T\n\n## Other<a id=\"z\"></a>\n\n### Z 2\n\n## `Z`\n")
        self.assertEqual(slugs[4], "z-2")
        self.assertEqual(proposals, {6: "z-3"})

    def test_links_are_matched_by_path(self):
        root = asi.ROOT
        plugin_index = os.path.join(root, "docs", "plugin", "INDEX.md")
        self.assertEqual(asi.link_key(plugin_index, ""), "docs/plugin/INDEX.md")
        self.assertEqual(asi.link_key(plugin_index, "INDEX.md"), "docs/plugin/INDEX.md")
        self.assertEqual(asi.link_key(plugin_index, "../manual/INDEX.md"), "docs/manual/INDEX.md")
        self.assertEqual(asi.link_key(os.path.join(root, "README.md"), "docs/manual/INDEX.md"),
                         "docs/manual/INDEX.md")


class FetchByIdsTests(unittest.TestCase):
    def test_deleted_article_is_left_out_and_reported_removed(self):
        import urllib.error

        def fake_get(url):
            if "/111.json" in url:
                return {"article": {"id": 111, "title": "Kept", "updated_at": "t1", "html_url": "u"}}
            raise urllib.error.HTTPError(url, 404, "Not Found", None, None)

        with patch.object(common, "_get_json", side_effect=fake_get), \
                contextlib.redirect_stderr(io.StringIO()) as err:
            got = common.fetch_articles_by_ids(["111", "222"])
        self.assertEqual(list(got), ["111"])
        self.assertIn("222", err.getvalue())
        old = {"111": {"title": "Kept", "updated_at": "t1", "html_url": "u"},
               "222": {"title": "Gone", "updated_at": "t0", "html_url": "v"}}
        self.assertEqual([a["id"] for a in common.diff_articles(old, got)["removed"]], ["222"])

    def test_other_http_errors_still_stop(self):
        import urllib.error

        def fake_get(url):
            raise urllib.error.HTTPError(url, 500, "Server Error", None, None)

        with patch.object(common, "_get_json", side_effect=fake_get):
            with self.assertRaises(urllib.error.HTTPError):
                common.fetch_articles_by_ids(["111"])


class FenceTests(unittest.TestCase):
    def test_fence_mask(self):
        lines = ["## a", "- item", "    ```python", "    ## comment", "    ```", "> ```", "> ## quoted", "> ```",
                 "~~~", "```", "## in tilde", "~~~", "## after"]
        self.assertEqual(common.fence_mask(lines),
                         [False, False, True, True, True, True, True, True, True, True, True, True, False])

    def test_headings_skip_indented_fences(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "999_test.md")
            with open(path, "w", encoding="utf-8") as f:
                f.write("# T\n\n1. step\n\n   ```python\n   ## comment\n   ```\n\n## Real\n")
            _, heads = asi.headings(path)
        self.assertEqual([line for _, _, line in heads], ["# T", "## Real"])


class TranslateTests(unittest.TestCase):
    DOC = "\n".join([
        "# 999. DB – Test",
        "",
        "## 1. /db/X — Thing<a id=\"db-x\"></a>",
        "",
        "> 첫 줄이",
        "> 이어집니다.",
        "",
        "문단 첫 줄",
        "둘째 줄 [링크](101_DB_Project_Structure.md#db-unit).",
        "",
        "| No. | 설명 | Key | Value 타입 | 기본값 | 필수 |",
        "| --- | --- | --- | --- | --- | --- |",
        "| 1 | Load Case Name | `\"NAME\"` | String | - | Required |",
        "",
        "```python",
        "x = 1  # 주석",
        "```",
        "<!-- om-fields:1 -->",
        "| No. | 설명 | Key |",
        "| --- | --- | --- |",
        "| (1) | Official text | `\"K\"` |",
        "<!-- /om-fields -->",
    ])

    def test_segments(self):
        texts = [s[3] for s in tm.segments(self.DOC.split("\n"))]
        self.assertEqual(texts, ["DB – Test", "/db/X — Thing", "첫 줄이 이어집니다.",
                                 "문단 첫 줄 둘째 줄 [링크](101_DB_Project_Structure.md#db-unit).",
                                 "No.", "설명", "Key", "Value 타입", "기본값", "필수", "Load Case Name",
                                 "No.", "설명", "Key"])

    def test_render_keeps_structure(self):
        memory = {s[3]: "译" + s[3] for s in tm.segments(self.DOC.split("\n"))}
        with tempfile.TemporaryDirectory() as folder, patch.object(tm, "MANUAL", folder):
            with open(os.path.join(folder, "999_DB_Test.md"), "w", encoding="utf-8") as f:
                f.write(self.DOC)
            text, missing = tm.render("999_DB_Test.md", "zh-CN", memory, {"999_DB_Test.md"})
        self.assertEqual(missing, [])
        self.assertIn('## 1. 译/db/X — Thing<a id="db-x"></a>', text)
        self.assertIn("](../101_DB_Project_Structure.md#db-unit)", text)
        self.assertIn("x = 1  # 주석", text)
        self.assertIn("| (1) | Official text |", text)        # generated rows stay
        self.assertIn('| 1 | 译Load Case Name | `"NAME"` | String | - | Required |', text)
        self.assertIn("> 译첫 줄이 이어집니다.", text)
        self.assertNotIn("이어집니다.\n> 이어", text)
        self.assertIn("非官方参考译文", text)

    def test_paragraph_joining_stops_at_blocks_and_keeps_hard_breaks(self):
        lines = ["가 첫 줄", "나 둘째 줄  ", "다 셋째 줄", "", "라 문단", "<details>", "", "마 제목", "---"]
        segs = [(s[0], s[3], s[4]) for s in tm.segments(lines)]
        self.assertEqual(segs, [(0, "가 첫 줄 나 둘째 줄", "  "), (2, "다 셋째 줄", ""), (4, "라 문단", ""),
                                (7, "마 제목", "")])
        out, _ = tm.render_lines(lines, "zh-CN", {"가 첫 줄 나 둘째 줄": "A B", "다 셋째 줄": "C",
                                                  "라 문단": "D", "마 제목": "E"}, set())
        self.assertEqual(out, ["A B  ", "C", "", "D", "<details>", "", "E", "---"])

    def test_entry_problems(self):
        self.assertEqual(tm.entry_problems("Use `A` 2 **x**", "使用 `A` 2 **x**"), [])
        self.assertIn("code", tm.entry_problems("Use `A`", "使用 `B`"))
        self.assertIn("numbers", tm.entry_problems("Zone 2", "Zone 3"))
        self.assertIn("pipes", tm.entry_problems("a | b", "a b"))
        self.assertIn("bold", tm.entry_problems("**a**", "a"))

    def test_to_taiwan(self):
        with open(tm.TERMS_PATH, encoding="utf-8") as f:
            terms = json.load(f)
        self.assertEqual(tm.to_taiwan("静力荷载工况", terms), "靜力載重狀況")
        self.assertEqual(tm.to_taiwan("梁截面的刚度", terms), "梁斷面的勁度")
        self.assertEqual(tm.to_taiwan("X 方向力系数", terms), "X 方向力係數")
        # code, link targets and tags are not converted
        self.assertEqual(tm.to_taiwan("见 `荷载` [说明](a.md#荷载) <a id=\"x\"></a>", terms),
                         "見 `荷载` [說明](a.md#荷载) <a id=\"x\"></a>")

    def test_variant_terms(self):
        self.assertEqual(tm.term_problems("zh-CN", "静力荷载工况"), [])
        self.assertEqual(tm.term_problems("zh-CN", "載重"), [])            # traditional text is not zh-CN's concern
        self.assertIn("载重→荷载", tm.term_problems("zh-CN", "静力载重"))
        self.assertIn("截面→斷面", tm.term_problems("zh-TW", "梁截面"))
        self.assertEqual(tm.term_problems("zh-TW", "`截面` 斷面"), [])   # inline code is not checked

    def test_english_copy(self):
        self.assertTrue(tm.already_target("en", "Beam End Release"))       # official English stays
        self.assertTrue(tm.already_target("en", "Set `이름` here"))         # Hangul only inside code
        self.assertFalse(tm.already_target("en", "보 하중"))
        self.assertFalse(tm.already_target("zh-CN", "Beam End Release"))   # Chinese copies translate English too
        self.assertEqual(tm.term_problems("en", "Beam loads"), [])
        self.assertEqual(tm.term_problems("en", "보 loads"), ["Hangul left"])


class GeneratedIndexTests(unittest.TestCase):
    def test_json_fences_in_generated_chunks_parse(self):
        path = Path(build_index.OUT) / "chunks.jsonl"
        checked, errors = 0, []
        with path.open(encoding="utf-8") as stream:
            for chunk in map(json.loads, stream):
                block = None
                for line in chunk["text"].splitlines():
                    if block is None:
                        if build_index.JSON_FENCE.match(line):
                            block = []
                    elif line.rstrip() == "```":
                        checked += 1
                        raw = "\n".join(block)
                        try:
                            json.loads(raw)
                        except json.JSONDecodeError as error:
                            # Copied EXPORT_PATH examples can contain literal Windows separators.
                            value, note = load_json(raw) if '"EXPORT_PATH"' in raw else (None, "")
                            if value is None or note != "불법 역슬래시 복구":
                                errors.append((chunk["id"], str(error)))
                        block = None
                    else:
                        block.append(line)
                if block is not None:
                    errors.append((chunk["id"], "unclosed JSON fence"))
        self.assertGreater(checked, 0)
        self.assertEqual(errors, [])

    def test_generated_chunks_fit_size_limit(self):
        path = Path(build_index.OUT) / "chunks.jsonl"
        with path.open(encoding="utf-8") as stream:
            oversize = [(c["id"], len(c["text"])) for c in map(json.loads, stream)
                        if len(c["text"]) > 2 * build_index.MAX_CHARS]
        self.assertEqual(oversize, [])

    def test_fragments_preserve_wrappers_labels_and_values(self):
        records = {str(i): {"NAME": "value with spaces", "X": i} for i in range(30)}
        rows = [[i, f"Name {i}"] for i in range(30)]
        head = ["Index", "Name"]
        examples = [({"Assign": records}, "Assign", records), ({"Result": {"HEAD": head, "DATA": rows}}, "Result", rows)]
        for original, wrapper, expected in examples:
            with self.subTest(wrapper=wrapper):
                text = f"```json\n{json.dumps(original, indent=2)}\n```"
                parts = build_index.split_text(text.splitlines(), limit=105)
                self.assertGreater(len(parts), 1)
                members = []
                for i, part in enumerate(parts, 1):
                    self.assertLessEqual(len(part), 210)
                    self.assertTrue(part.startswith(f"(일부: {i}/{len(parts)})\n"))
                    fragment = json.loads(build_index.JSON_BLOCK.search(part)["body"])[wrapper]
                    if wrapper == "Result":
                        self.assertEqual(fragment["HEAD"], head)
                        self.assertTrue(fragment["DATA"])
                        members.extend(fragment["DATA"])
                    else:
                        members.extend(fragment.items())
                self.assertEqual(members, expected if wrapper == "Result" else list(expected.items()))

    def test_generated_chunks_have_content(self):
        path = Path(build_index.OUT) / "chunks.jsonl"
        with path.open(encoding="utf-8") as stream:
            empty = [c["id"] for c in map(json.loads, stream) if build_index.trivial(c["text"])]
        self.assertEqual(empty, [])

    def test_heading_and_caption_stay_with_split_json(self):
        body = json.dumps({"Assign": {str(i): {"NAME": f"value {i}"} for i in range(30)}}, indent=2)
        text = f"### JSON Schema\n\n```json\n{body}\n```\n\n> 끝 주석"
        parts = list(build_index.split_oversized_chunk(text, 400))
        self.assertGreater(len(parts), 1)
        self.assertTrue(parts[0].startswith("### JSON Schema\n\n(일부: 1/"))
        self.assertTrue(parts[-1].endswith("> 끝 주석"))
        self.assertTrue(all(len(part) <= 400 for part in parts))

    def test_array_of_large_objects_is_split(self):
        raw = json.dumps([{f"K{k}": "v" * 40 for k in range(6)}] * 5, indent=2)
        parts = build_index.partition_json(raw, 200)
        self.assertGreater(len(parts), 1)
        self.assertTrue(all(len(part) <= 200 for part in parts))
        for part in parts:
            json.loads(part)

    def test_data_rows_stay_whole(self):
        raw = json.dumps({"HEAD": ["A", "B"], "DATA": [[i, "x" * 40] for i in range(20)]}, indent=2)
        for part in build_index.partition_json(raw, 200):
            value = json.loads(part)
            self.assertEqual(value["HEAD"], ["A", "B"])
            self.assertTrue(all(len(row) == 2 for row in value["DATA"]))

    def test_unparseable_json_falls_back_to_lines(self):
        body = "{\n" + "\n".join(f'  "K{i}": "{"v" * 30}", // note' for i in range(40)) + "\n  ...\n}"
        text = f"```json\n{body}\n```"
        with contextlib.redirect_stderr(io.StringIO()) as err:
            parts = list(build_index.split_oversized_chunk(text, 500))
        self.assertIn("split by line", err.getvalue())
        self.assertGreater(len(parts), 1)
        self.assertTrue(all(len(part) <= 500 and part.endswith("```") for part in parts))

    def test_legacy_article_uses_every_successor(self):
        locations = collections.defaultdict(lambda: collections.defaultdict(list))
        locations["A"]["a.md#x", "section"].append("a:0")
        locations["B"]["b.md#y", "section"].append("b:0")
        found = build_index.article_locations({"id": "L", "legacy_of": ["A", "B"]}, locations)
        self.assertEqual([(loc["ref"], loc["source_article_id"]) for loc in found],
                         [("a.md#x", "A"), ("b.md#y", "B")])
        self.assertTrue(all(loc["kind"] == "legacy-reference" for loc in found))

    def test_readme_counts_are_written(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "README.md")
            with open(path, "w", encoding="utf-8") as f:
                f.write("| AI 검색용 색인 | 엔드포인트 1개, 문서화 1개, 청크 1개. 끝 |\n")
            with contextlib.redirect_stdout(io.StringIO()):
                build_index.update_readme_counts(path, 583, 582, 2650)
            with open(path, encoding="utf-8") as f:
                self.assertEqual(f.read(), "| AI 검색용 색인 | 엔드포인트 583개, 문서화 582개, 청크 2,650개. 끝 |\n")

    def test_articles_with_candidates_have_confirmed_chunks(self):
        index_dir = Path(build_index.OUT)
        index = json.loads((index_dir / "endpoints.json").read_text(encoding="utf-8"))
        records = [a for endpoint in index["endpoints"] for a in endpoint["articles"]]
        self.assertEqual([a["id"] for a in records if a.get("doc_candidates") and not a["locations"]], [])
        articles = {a["id"]: a for a in records}
        legacy = {"49510398353945": "44613910309401", "57871845685401": "59236057502873",
                  "57871862778009": "59236057502873"}
        for aid, source in {"35958367637273": "35958367637273", **legacy}.items():
            with self.subTest(article=aid):
                article = articles[aid]
                self.assertTrue(article["locations"])
                self.assertEqual({loc.get("source_article_id", aid) for loc in article["locations"]}, {source})
                chunks = lookup.selected_chunks(index_dir / "chunks.jsonl", article)
                self.assertTrue(chunks)
                self.assertTrue(all(source in chunk["articles"] for chunk in chunks))


class SiteTests(unittest.TestCase):
    def test_site_data_matches_index(self):
        index_dir = Path(build_index.OUT)
        site = json.loads((index_dir / "site.json").read_text(encoding="utf-8"))
        endpoints = json.loads((index_dir / "endpoints.json").read_text(encoding="utf-8"))["endpoints"]
        self.assertEqual(site, json.loads(json.dumps(build_site.build(index_dir))))
        self.assertEqual([e["e"] for e in site["endpoints"]], [e["endpoint"] for e in endpoints])
        stats = site["stats"]
        self.assertEqual(stats["endpoints"], len(endpoints))
        self.assertEqual(stats["articles"], stats["articles_en"] + stats["articles_ko"])
        self.assertLessEqual(stats["plugin"]["written"], stats["plugin"]["total"])
        self.assertTrue(any("v" in a for e in site["endpoints"] for a in e["a"]))

    def test_page_reads_every_field_it_needs(self):
        page = (Path(build_index.ROOT) / "index.html").read_text(encoding="utf-8")
        self.assertIn('fetch("docs/index/site.json")', page)
        for lang in ("ko", "en", "zh-TW", "zh-CN"):
            self.assertIn(f'value="{lang}"', page)
        keys = re.findall(r'data-i18n(?:-html|-list)?="([^"]+)"', page)
        for lang in ("ko", "en", '"zh-TW"', '"zh-CN"'):
            block = page.split(f"  {lang}: {{", 1)[1].split("\n  }", 1)[0]
            missing = [k for k in keys if f'"{k}"' not in block]
            self.assertEqual(missing, [], lang)


class LlmsTests(unittest.TestCase):
    def test_benchmark_summary_uses_the_given_index_and_questions(self):
        q = {"article": "1", "query": "절점"}
        chunks = [{"id": "1", "source": "om", "heading": "절점", "endpoints": ["DB/NODE"],
                   "articles": ["1"], "text": '"X"'}]
        index = {"schema_version": 2, "endpoints": [{"endpoint": "DB/NODE",
                 "articles": [{"id": "1", "status": "current", "variants": {}}]}]}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            (path / "eval_questions.json").write_text(
                json.dumps({"endpoint": [q], "key": [{**q, "key": "X"}]}), encoding="utf-8")
            (path / "eval_tasks_ko.json").write_text(json.dumps([q]), encoding="utf-8")
            summary = build_llms.benchmark_summary(path, index, chunks)
        self.assertIn("`endpoint` 100.0%, `key` 100.0%.", summary)
        self.assertIn("`endpoint` 1/1, `key` 1/1 correct", summary)
        self.assertNotIn("task_ko", summary)  # llms.txt reports the English sets only

    def test_benchmark_summary_survives_empty_or_malformed_question_sets(self):
        q = {"article": "1", "query": "절점"}
        chunks = [{"id": "1", "source": "om", "heading": "절점", "endpoints": ["DB/NODE"],
                   "articles": ["1"], "text": '"X"'}]
        index = {"schema_version": 2, "endpoints": [{"endpoint": "DB/NODE",
                 "articles": [{"id": "1", "status": "current", "variants": {}}]}]}
        cases = [({"endpoint": [q], "key": []}, [q], "`endpoint` 100.0%. URI lookup · `endpoint` 1/1 correct."),
                 ({"endpoint": [], "key": []}, [q], None),
                 ({"endpoint": [q], "key": []}, [{"article": "1", "querry": "typo"}], None)]
        for fixed, tasks, expected in cases:
            with self.subTest(fixed=fixed, tasks=tasks), tempfile.TemporaryDirectory() as folder:
                path = Path(folder)
                (path / "eval_questions.json").write_text(json.dumps(fixed), encoding="utf-8")
                (path / "eval_tasks_ko.json").write_text(json.dumps(tasks), encoding="utf-8")
                with contextlib.redirect_stderr(io.StringIO()):
                    summary = build_llms.benchmark_summary(path, index, chunks)
                if expected is None:
                    self.assertIsNone(summary)
                else:
                    self.assertTrue(summary.endswith(expected), summary)

    def test_llms_reports_index_figures_and_chapter_map(self):
        endpoints = [dict(endpoint="DESIGN/RC/KDS-41-20-2022/DCO", documented=True,
                          doc=["502_Design_RC_KDS41202022.md#1-dco"]),
                     dict(endpoint="DB/NODE", documented=False, doc=[])]
        chunks = [dict(source="om"), dict(source="om"), dict(source="repo-example")]
        with tempfile.TemporaryDirectory() as folder:
            with open(os.path.join(folder, "endpoints.json"), "w", encoding="utf-8") as f:
                json.dump({"endpoints": endpoints}, f)
            with open(os.path.join(folder, "chunks.jsonl"), "w", encoding="utf-8") as f:
                f.write("\n".join(json.dumps(c) for c in chunks) + "\n")
            out = os.path.join(folder, "llms.txt")
            with contextlib.redirect_stdout(io.StringIO()):
                build_llms.main(index_dir=folder, out=out)
            with open(out, encoding="utf-8") as f:
                text = f.read()
        self.assertIn("2 endpoints indexed (1 documented), 3 retrieval chunks", text)
        self.assertIn("| `om` | 2 |", text)
        self.assertRegex(text, r"\| \[502_Design_RC_KDS41202022\.md\]\(.*\) \|.*`DESIGN/RC/KDS-41-20-2022/` \|")
        self.assertIn("[001_DOC.md]", text)


if __name__ == "__main__":
    unittest.main()
