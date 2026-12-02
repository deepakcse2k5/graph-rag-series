# Graph RAG Part 9: Grounded Generation and Citations
# Section: The verifier core.
# Status: illustrative excerpt as published in the article (not a standalone script).

for c in claims:
    t, cites = c["text"], c.get("cites", [])
    if not cites:                      probs.append("no citation"); continue
    bad = [x for x in cites if x not in ctx_text_by_id]
    if bad:                            probs.append(f"cites ids not in context {bad}"); continue
    cited = " ".join(ctx_text_by_id[x] for x in cites).lower()
    miss = [e for e in ENTS if e.lower() in t.lower() and e.lower() not in cited]
    if miss:                           probs.append(f"names {miss[:2]} not in the cited text")
    for n, _ in UNITNUM.findall(t):    # e.g. '4 hours'
        if n not in cited:             probs.append(f"number {n} not in the cited text")
    if NEG.search(t) and not sufficient and not re.search(r"\bunknown|not (stated|shown|in the context)", t, re.I):
        probs.append("states an absence, but the context is incomplete")
if status == "answered" and not sufficient: probs.append("answered although the evidence is incomplete")
if status == "insufficient" and sufficient: probs.append("over-refusal")
