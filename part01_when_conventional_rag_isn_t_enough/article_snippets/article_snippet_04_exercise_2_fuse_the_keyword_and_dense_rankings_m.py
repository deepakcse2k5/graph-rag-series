# Graph RAG Part 1: When Conventional RAG Isn't Enough
# Section: Exercise 2: fuse the keyword and dense rankings (medium)
# Status: illustrative excerpt as published in the article (not a standalone script).

def rrf(rankings, k=5, c=60):
    """Each ranking is a list of (id, score). Score of an id = sum of 1 / (c + rank)."""
    fused = {}
    for ranking in rankings:
        for rank, (cid, _) in enumerate(ranking, start=1):
            fused[cid] = fused.get(cid, 0.0) + 1.0 / (c + rank)
    return sorted(fused.items(), key=lambda kv: -kv[1])[:k]
