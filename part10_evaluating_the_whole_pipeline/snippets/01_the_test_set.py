# Graph RAG Part 10: Evaluating the Whole Pipeline
# Section: The test set
# Status: illustrative excerpt as published in the article (not a standalone script).

for team in teams:
    comps = [c for t, c, _ in OWNS if t == team]
    incs  = [i for i, (c, _) in inc_comp.items() if c in comps]
    gold  = {s for t, c, s in OWNS if t == team} | {PM(i) for i in incs} | {IMP(i) for i in incs if i in inc_cust}
    Q.append(dict(kind="multi-hop", gold=gold,
                  text=f"Which customers were affected by incidents involving components owned by Team {team}?"))
