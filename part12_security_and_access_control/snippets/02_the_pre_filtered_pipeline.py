# Graph RAG Part 12: Security and Access Control
# Section: The pre-filtered pipeline
# Status: illustrative excerpt as published in the article (not a standalone script).

vf = visible_facts(role, "any")
g = [c for c in hop_ranked(vf, q) if c in allowed]            # graph ranking on the visible graph only
chunks = graph_first(g, [c for c in dense_all(q) if c in allowed], k)   # dense ranking over readable chunks only
facts = {t for t in TRIPLES if t[3] in chunks and t[:3] in vf}
