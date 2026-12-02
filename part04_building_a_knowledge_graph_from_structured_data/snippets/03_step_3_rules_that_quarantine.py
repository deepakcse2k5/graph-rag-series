# Graph RAG Part 4: Building a Knowledge Graph from Structured Data
# Section: Step 3: rules that quarantine
# Status: illustrative excerpt as published in the article (not a standalone script).

for iid, cid, cause, minutes, src in q("SELECT incident_id, component_id, root_cause, duration_minutes, postmortem_chunk FROM incident"):
    if cid not in comps:
        L.reject("incident", iid, "unknown component_id"); continue
    if minutes is not None and minutes <= 0:
        L.reject("incident", iid, "duration_minutes must be positive"); continue
    if not cause or not cause.strip():
        L.reject("incident", iid, "missing root_cause"); continue
    src = src or f"incident:{iid}"                 # provenance falls back to table:key
    inc = L.node("Incident", iid, name=iid, source=src, **({} if minutes is None else {"duration_minutes": minutes}))
    c = L.node("Cause", norm_cause(cause), name=norm_cause(cause))
    L.edge(inc, comps[cid], "INVOLVED", src)
    L.edge(inc, c, "CAUSED_BY", src)
