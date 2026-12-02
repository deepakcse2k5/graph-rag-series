# Graph RAG Part 2: Graph Fundamentals for AI Engineers
# Section: Step 4: check the graph against its rules
# Status: illustrative excerpt as published in the article (not a standalone script).

CHECKS = {
    "every Component has exactly one owning Team":
        lambda: [name(c) for c in nodes("Component") if len(in_edges(c, "OWNS")) != 1],
    "every Incident has exactly one root Cause":
        lambda: [name(i) for i in nodes("Incident") if len(out_edges(i, "CAUSED_BY")) != 1],
    "every Incident has at least one AFFECTED Customer":
        lambda: [name(i) for i in nodes("Incident") if not out_edges(i, "AFFECTED")],
    # ... 3 more
}
