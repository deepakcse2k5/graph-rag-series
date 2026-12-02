# Graph RAG Part 14: Production Architecture
# Section: The serve function
# Status: illustrative excerpt as published in the article (not a standalone script).

def serve(role, q, k=5, graph_up=True, dense_up=True, acl_up=True, fail_closed=True):
    trace = {}
    if not acl_up:
        if fail_closed: return "refused", [], trace          # cannot tell what the user may read: say nothing
        role = "support"                                      # fail OPEN: the dangerous design, kept to measure it
    allowed = {c for c in CHUNKS if can_read(role, c)}
    vf = visible_facts(role, "any")
    g = [c for c in hop_ranked(vf, q) if c in allowed] if graph_up else []
    d = [c for c in dense_all(q) if c in allowed] if dense_up else []
    chunks = graph_first(g, d, k)
    status = "ok" if graph_up and dense_up else ("degraded_dense_only" if dense_up else "degraded_graph_only" if graph_up else "refused")
    return status, chunks, trace
