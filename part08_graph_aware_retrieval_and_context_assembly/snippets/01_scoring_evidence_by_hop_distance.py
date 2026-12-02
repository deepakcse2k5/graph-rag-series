# Graph RAG Part 8: Graph-Aware Retrieval and Context Assembly
# Section: Scoring evidence by hop distance:
# Status: illustrative excerpt as published in the article (not a standalone script).

def chunk_hops(seeds, max_hops=4):
    """Smallest 'edge hop' among the edges each chunk supports.
    edge hop = larger of its endpoints' distances from the nearest seed."""
    dist = {}
    for s in seeds:
        for n, d in nx.single_source_shortest_path_length(U, s, cutoff=max_hops).items():
            dist[n] = min(dist.get(n, 99), d)
    best = {}
    for u, v, e in G.edges(data=True):
        if u in dist and v in dist:
            h = max(dist[u], dist[v])
            best[e["source"]] = min(best.get(e["source"], 99), h)
    return best

def graph_ranked(question, max_hops=4):
    seeds = link_entities(question)
    h = chunk_hops(seeds, max_hops) if seeds else {}
    return [c for c, _ in sorted(h.items(), key=lambda kv: (kv[1], kv[0]))], h   # ties: by chunk id
