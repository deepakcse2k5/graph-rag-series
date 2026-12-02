"""Does the toy-corpus result hold as the archive grows?

We add synthetic incidents (a post-mortem chunk plus a customer-impact chunk each)
owned by teams OTHER than Atlas, so the gold evidence for Q2 never changes.
For each corpus size we average over 10 random seeds.

The extra chunks are templated and therefore easier to confuse with each other than
real documents would be, so read the trend, not the exact numbers.
"""
import random

import numpy as np

from baseline import _bm25, _tokens, embed  # noqa: F401  (embed reused as-is)
from corpus import CORPUS, CUSTOMERS, QUESTIONS
from rank_bm25 import BM25Okapi

EXTRA_CUSTOMERS = ["Globex Telecom", "Initech Bank", "Umbrella Pharma", "Stark Freight",
                   "Wayne Marine", "Hooli Media"]
ALL_CUSTOMERS = CUSTOMERS + EXTRA_CUSTOMERS
OTHER_COMPONENTS = ["Config Sync Agent", "Telemetry Collector", "License Service", "Portal Gateway"]
CAUSES = ["configuration drift", "certificate expiry", "capacity exhaustion", "unvalidated rollout"]


def make_corpus(n_extra: int, seed: int):
    rng = random.Random(seed)
    corpus = list(CORPUS)
    for i in range(n_extra):
        inc = 3000 + i
        comp = rng.choice(OTHER_COMPONENTS)
        cause = rng.choice(CAUSES)
        hours = rng.choice([1, 2, 3, 4, 6])
        custs = rng.sample(ALL_CUSTOMERS, rng.choice([1, 2, 3]))
        corpus.append({"id": f"PM-{inc}", "kind": "post_mortem", "cause": cause,
                       "text": f"Post-mortem INC-{inc}. The {comp} was degraded for {hours} hours. "
                               f"Root cause: {cause}. Fix: follow-up actions agreed."})
        corpus.append({"id": f"IMP-{inc}", "kind": "impact",
                       "text": f"Customer impact summary for INC-{inc}. Affected customers: "
                               f"{' and '.join(custs)}."})
    return corpus


def run(n_extra: int, seed: int, k: int):
    corpus = make_corpus(n_extra, seed)
    by_id = {d["id"]: d for d in corpus}
    vecs = embed([d["text"] for d in corpus])
    bm25 = BM25Okapi([_tokens(d["text"]) for d in corpus])
    ids = [d["id"] for d in corpus]
    q2 = next(q for q in QUESTIONS if q["qid"] == "Q2")
    out = {}
    for name in ("dense", "bm25"):
        if name == "dense":
            scores = vecs @ embed([q2["text"]])[0]
        else:
            scores = bm25.get_scores(_tokens(q2["text"]))
        hits = [ids[i] for i in np.argsort(-scores)[:k]]
        found = set(hits) & q2["gold"]
        seen = {c for cid in hits for c in ALL_CUSTOMERS if c in by_id[cid]["text"]}
        want = q2["expected_customers"]
        out[name] = {
            "recall": len(found) / len(q2["gold"]),
            "answerable": found == q2["gold"],
            "wrong_visible": len(seen - want),
        }
    return out


if __name__ == "__main__":
    SEEDS = range(10)
    print("Q2 on growing archives (mean over 10 seeds)")
    print(f"{'extra incidents':>15} {'chunks':>6} {'k':>3} {'retriever':<9} "
          f"{'recall':>7} {'answerable':>11} {'wrong customers in context':>27}")
    for n_extra in (0, 20, 100):
        for k in (5, 10):
            res = [run(n_extra, s, k) for s in SEEDS]
            for name in ("dense", "bm25"):
                rec = np.mean([r[name]["recall"] for r in res])
                ans = np.mean([r[name]["answerable"] for r in res])
                wrong = np.mean([r[name]["wrong_visible"] for r in res])
                print(f"{n_extra:>15} {20 + 2 * n_extra:>6} {k:>3} {name:<9} "
                      f"{rec:>7.2f} {ans:>10.0%} {wrong:>27.1f}")
