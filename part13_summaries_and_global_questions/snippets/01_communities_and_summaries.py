# Graph RAG Part 13: Summaries and Global Questions
# Section: Communities and summaries
# Status: illustrative excerpt as published in the article (not a standalone script).

def graph(facts):
    G = nx.Graph()
    for s, r, o in sorted(facts): G.add_edge(s, o)      # sorted: set order varies between Python runs
    return G

def detect(facts, seed=0, resolution=1.0):
    return [frozenset(c) for c in sorted(louvain_communities(graph(facts), seed=seed, resolution=resolution), key=lambda c: sorted(c))]

def community_facts(comm, facts):                       # facts that touch the community
    return sorted(f for f in facts if f[0] in comm or f[2] in comm)

def summary_text(comm, facts):                          # stand-in for an LLM-written summary
    return "; ".join(f"{s} {r} {o}" for s, r, o in community_facts(comm, facts))
