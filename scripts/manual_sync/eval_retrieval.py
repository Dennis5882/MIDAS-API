"""Evaluate BM25 retrieval and offline article lookup on fixed English and Korean questions.

  python eval_retrieval.py
  python eval_retrieval.py --index <archived-index-folder> --json
"""
import argparse
import collections
import json
import math
from pathlib import Path
import re
import sys

from lookup import lookup, normalized_uri

INDEX = Path(__file__).resolve().parents[2] / "docs" / "index"
QUESTION_FILES = ("eval_questions.json", "eval_tasks_ko.json")
KS = (1, 5, 10)
LOOKUP_OUTCOMES = ("correct", "wrong", "ambiguous", "not_found")


def tokens(text):
    out = []
    for word in re.findall(r"[A-Za-z0-9_\-가-힣]+", text):
        low = word.lower()
        out.append(low)
        if "_" in low or "-" in low:
            out += [p for p in re.split(r"[_\-]", low) if p]
    return out


class BM25:
    def __init__(self, docs, k1=1.5, b=0.75):
        self.k1, self.b = k1, b
        self.tf = [collections.Counter(d) for d in docs]
        self.len = [len(d) for d in docs]
        self.avg = sum(self.len) / len(docs)
        df = collections.Counter(t for d in self.tf for t in d)
        n = len(docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}
        self.inv = collections.defaultdict(list)
        for i, d in enumerate(self.tf):
            for t in d:
                self.inv[t].append(i)

    def top(self, query, k=10):
        score = collections.defaultdict(float)
        for t in set(query):
            idf = self.idf.get(t)
            if not idf:
                continue
            for i in self.inv[t]:
                f = self.tf[i][t]
                score[i] += idf * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.len[i] / self.avg))
        return sorted(score, key=score.get, reverse=True)[:k]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def article_locations(index):
    locations = collections.defaultdict(list)
    for record in index["endpoints"]:
        for article in record["articles"]:
            locations[article["id"]].append((record["endpoint"], article))
    return locations


def with_lookup_context(question, locations):
    """Attach a URI and only unambiguous selectors supported by request example evidence."""
    entries = locations.get(question["article"], ())
    if len(entries) != 1:
        return question
    uri, article = entries[0]
    selectors = {}
    for key, items in article.get("variant_evidence", {}).items():
        values = [item["value"] for item in items if "request_example" in item["sources"]]
        if len(values) == 1:
            selectors[key] = values[0]
    return {**question, "uri": "/" + uri, **({"selectors": selectors} if selectors else {})}


def load_questions(question_dir=INDEX, *, context_index=None):
    english, tasks = (question_dir / name for name in QUESTION_FILES)
    data = read_json(english)
    questions = {kind: data[kind] for kind in ("endpoint", "key")}
    if context_index is not None:
        locations = article_locations(context_index)
        questions = {kind: [with_lookup_context(q, locations) for q in rows] for kind, rows in questions.items()}
    # Korean-locale official titles and Specifications are in English, so use only hand-written task_ko questions.
    questions["task_ko"] = read_json(tasks)
    return questions


def load_corpus(index_dir):
    with (index_dir / "chunks.jsonl").open(encoding="utf-8") as stream:
        chunks = [json.loads(line) for line in stream if line.strip()]
    endpoints = index_dir / "endpoints.json"
    index = read_json(endpoints) if endpoints.exists() else {}
    return chunks, index if index.get("schema_version") == 2 else None


def lookup_question(index, question, expected):
    if index is None or "uri" not in question:
        return None
    code, result = lookup(index, normalized_uri(question["uri"]), set(question.get("selectors", {}).items()))
    candidates = [article["id"] for article in result["matches"]]
    selected = result["selected_article_id"]
    # URI-only discovery returns code 0 and a list. A singleton is unambiguous.
    resolved = candidates[0] if selected is None and code == 0 and len(candidates) == 1 else selected
    if resolved is not None:
        outcome = "correct" if resolved in expected else "wrong"
    else:
        outcome = "ambiguous" if candidates else "not_found"
    return {"outcome": outcome, "exit_code": code, "resolved_article_id": resolved, "candidates": candidates}


def question_result(kind, question, ranked, index):
    expected = set(question["articles"]) if "articles" in question else {question["article"]}
    key = question.get("key")
    first = exact = None
    for rank, chunk in enumerate(ranked, 1):
        sources = set(chunk["articles"])
        if not (expected & sources) or (key is not None and f'"{key}"' not in chunk["text"]):
            continue
        if first is None:
            first = rank
        if sources <= expected and (kind == "task_ko" or len(sources) == 1):
            exact = rank
            break
    miscitation = (bool(ranked and f'"{key}"' in ranked[0]["text"]
                        and not expected.intersection(ranked[0]["articles"])) if key is not None else None)
    return {"question": question, "rank": first, "exact_rank": exact, "miscitation_at_1": miscitation,
            "lookup": lookup_question(index, question, expected),
            "top": [{field: chunk[field] for field in ("id", "source", "articles", "candidate_articles",
                                                        "file", "heading") if field in chunk} for chunk in ranked]}


def summarize(results, lookup_available):
    n = len(results)
    top = [chunk for result in results for chunk in result["top"][:5]]
    miscitations = [result["miscitation_at_1"] for result in results if result["miscitation_at_1"] is not None]
    lookups = collections.Counter(result["lookup"]["outcome"] for result in results if result["lookup"] is not None)
    return {
        "n": n,
        **{label: {str(k): sum(r[field] is not None and r[field] <= k for r in results) / n if n else None
                   for k in KS} for label, field in (("hit", "rank"), ("exact_hit", "exact_rank"))},
        "miscitation_at_1": sum(miscitations) / len(miscitations) if miscitations else None,
        "mean_articles_at_5": sum(len(c["articles"]) for c in top) / len(top) if top else None,
        "mean_candidate_articles_at_5": sum(len(c.get("candidate_articles", [])) for c in top) / len(top) if top else None,
        "repo_example_at_5": sum(c["source"] == "repo-example" for c in top) / len(top) if top else None,
        "lookup": {**{outcome: lookups[outcome] for outcome in LOOKUP_OUTCOMES},
                   "n": sum(lookups.values())} if lookup_available and n else None,
        "results": results,
    }


def evaluate(chunks, questions, index):
    # Keep the baseline's query scoring, field order and Key-match rule.
    docs = [tokens(c["heading"] + " " + " ".join(c["endpoints"]) + " " + c["text"]) for c in chunks]
    bm = BM25(docs)
    sets = {}
    for kind, rows in questions.items():
        results = [question_result(kind, q, [chunks[i] for i in bm.top(tokens(q["query"]), 10)], index) for q in rows]
        sets[kind] = summarize(results, index is not None)
    return {"chunks": len(chunks), "sets": sets}


def hit_line(kind, data, metric="hit", label="hit"):
    return (f"{kind:9s} n={data['n']:4d}  "
            + "  ".join(f"{label}@{k} {metric_text(data[metric][str(k)], '6.1%')}" for k in KS))


def metric_text(value, format_spec):
    return "n/a" if value is None else format(value, format_spec)


def display(report):
    sets = report["sets"]
    print(f"chunks: {report['chunks']}")
    for kind in ("endpoint", "key"):
        print(hit_line(kind, sets[kind]))
    miss = [item["question"] for item in sets["key"]["results"] if item["rank"] is None]
    print("\nkey questions without a hit in the top 10 (sample):")
    for q in miss[:8]:
        print(f"  {q['article']} {q['key']:28s} {q['query'][:80]}")

    print()
    print(hit_line("task_ko", sets["task_ko"]))
    print()
    for kind, data in sets.items():
        print(hit_line(kind, data, "exact_hit", "exact hit"))
        print(f"  miscitation@1: {metric_text(data['miscitation_at_1'], '.1%')}"
              f"  mean articles@5: {metric_text(data['mean_articles_at_5'], '.2f')}"
              f"  mean candidates@5: {metric_text(data['mean_candidate_articles_at_5'], '.2f')}"
              f"  repo-example@5: {metric_text(data['repo_example_at_5'], '.1%')}")
        counts = data["lookup"]
        print("  lookup: " + ("n/a" if counts is None else
                              ", ".join(f"{name} {counts[name]}" for name in ("n", *LOOKUP_OUTCOMES))))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", type=Path, help="read retrieval chunks and lookup metadata from this folder")
    parser.add_argument("--json", action="store_true", help="emit results and per-question evidence as JSON")
    args = parser.parse_args(argv)
    chunks, index = load_corpus(args.index or INDEX)
    canonical_index = index if args.index is None else read_json(INDEX / "endpoints.json")
    questions = load_questions(INDEX, context_index=canonical_index)
    report = evaluate(chunks, questions, index)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        display(report)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
