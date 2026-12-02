# Graph RAG Part 6: Graph Quality and Entity Resolution
# Section: The merge step.
# Status: illustrative excerpt as published in the article (not a standalone script).

def mapper_from(clus):
    rep = {}
    for c in clus:
        r_ = sorted(c, key=lambda x: (-len(x[1]), x[1]))[0]   # longest name wins; a real system should choose deliberately
        for m in c:
            rep[m] = r_[1]
    return lambda typ, s: rep.get((typ, s), s)
