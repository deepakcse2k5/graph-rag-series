# Graph RAG Part 10: Evaluating the Whole Pipeline
# Section: The attribution rule,
# Status: illustrative excerpt as published in the article (not a standalone script).

def attribute(index, q, gold, k, reference=None):
    g, seeds = index.ranked(q)
    if gold <= set(graph_first(index, q, k)): return "ok"
    if len(gold) > k:  return "budget < gold size"
    if not seeds:      return "no seed linked"
    if reference is not None:
        ref_g, _ = reference.ranked(q)
        if (gold & set(ref_g)) - set(g): return "graph gap"
    if not gold <= set(g) | set(dense(q)): return "evidence not retrieved"
    return "cut by budget"
