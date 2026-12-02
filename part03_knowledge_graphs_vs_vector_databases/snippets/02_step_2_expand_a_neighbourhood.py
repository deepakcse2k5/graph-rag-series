# Graph RAG Part 3: Knowledge Graphs vs. Vector Databases
# Section: Step 2: expand a neighbourhood
# Status: illustrative excerpt as published in the article (not a standalone script).

def neighbourhood(seeds, hops):
    U = G.to_undirected(as_view=True)        # walk edges in either direction
    ball = set()
    for s in seeds:
        ball |= set(nx.single_source_shortest_path_length(U, s, cutoff=hops))
    edges = [(u, v, d) for u, v, d in G.edges(data=True) if u in ball and v in ball]
    return ball, edges
