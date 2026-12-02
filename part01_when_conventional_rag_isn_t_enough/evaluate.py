"""Measure what the baseline retrieves, with no LLM involved.

Metrics (computed from chunk ids, so they are cheap and reproducible):
  recall@k    fraction of the gold chunks found in the top k
  answerable  True only if *every* gold chunk was retrieved
"""
from collections import Counter

from baseline import retrieve_bm25, retrieve_dense
from corpus import CORPUS, CUSTOMERS, QUESTIONS

BY_ID = {d["id"]: d for d in CORPUS}


def recall_at_k(hits, gold):
    found = {cid for cid, _ in hits} & gold
    return len(found) / len(gold), found


def detail(retriever, k):
    """Print the ranked hits for each question, plus question-specific diagnostics."""
    for q in QUESTIONS:
        hits = retriever(q["text"], k=k)
        recall, found = recall_at_k(hits, q["gold"])
        print(f"\n{q['qid']} ({q['type']}): {q['text']}")
        for rank, (cid, score) in enumerate(hits, 1):
            mark = "GOLD" if cid in q["gold"] else "    "
            print(f"  {rank:>2}. {mark} {cid:<9} score={score:.3f}")
        print(f"  recall@{k} = {recall:.2f} ({len(found)}/{len(q['gold'])} gold)"
              f"  answerable = {found == q['gold']}")

        if q["qid"] == "Q2":   # which customers could a generator name from this context?
            seen = {c for cid, _ in hits for c in CUSTOMERS if c in BY_ID[cid]["text"]}
            want = q["expected_customers"]
            print(f"  customers visible in context: {sorted(seen)}")
            print(f"    correct and visible: {sorted(seen & want)}")
            print(f"    wrong but visible  : {sorted(seen - want)}")
            print(f"    correct but missing: {sorted(want - seen)}")

        if q["qid"] == "Q3":   # how skewed is the picture the generator would see?
            got = Counter(BY_ID[cid]["cause"] for cid, _ in hits
                          if BY_ID[cid]["kind"] == "post_mortem")
            true = Counter(d["cause"] for d in CORPUS if d["kind"] == "post_mortem")
            print(f"  post-mortems seen: {sum(got.values())} of {len(q['gold'])}")
            print(f"  cause counts in context: {dict(got)}")
            print(f"  true cause counts      : {dict(true)}")


def summary():
    """recall@k for each retriever and each k, for every question."""
    print("\n\nSUMMARY: recall@k (fraction of gold chunks retrieved)")
    print(f"{'retriever':<8} {'k':>3}  " + "  ".join(f"{q['qid']:>5}" for q in QUESTIONS))
    for name, fn in [("dense", retrieve_dense), ("bm25", retrieve_bm25)]:
        for k in (3, 5, 10):
            row = [recall_at_k(fn(q["text"], k=k), q["gold"])[0] for q in QUESTIONS]
            print(f"{name:<8} {k:>3}  " + "  ".join(f"{r:>5.2f}" for r in row))


if __name__ == "__main__":
    print("=== dense retriever, k=5 ===")
    detail(retrieve_dense, k=5)
    summary()
