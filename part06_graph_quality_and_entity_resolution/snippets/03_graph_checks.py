# Graph RAG Part 6: Graph Quality and Entity Resolution
# Section: Graph checks.
# Status: illustrative excerpt as published in the article (not a standalone script).

from collections import defaultdict

owners = defaultdict(set)
for s, r, o in triples:
    if r == "OWNS":
        owners[o].add(s)
conflicts = {c: sorted(t) for c, t in owners.items() if len(t) > 1}   # one owner per component

with_cause  = {s for s, r, o in triples if r == "CAUSED_BY"}
with_impact = {s for s, r, o in triples if r == "AFFECTED"}
incidents   = {s for s, r, o in triples if r in ("INVOLVED", "CAUSED_BY", "AFFECTED")}
no_cause, no_impact = incidents - with_cause, incidents - with_impact   # unknown, not "none"
