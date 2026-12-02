# Graph RAG Part 3: Knowledge Graphs vs. Vector Databases
# Section: Step 3: run the graph branch
# Status: illustrative excerpt as published in the article (not a standalone script).

def run_graph(question, hops=3):
    seeds = link_entities(question)
    if not seeds:
        return dict(chunks=[], text="", seeds=[], edges=0)
    _, edges = neighbourhood(seeds, hops)
    chunks = sorted({d["source"] for _, _, d in edges})   # evidence the graph points to
    return dict(chunks=chunks, text=triples_text(edges), seeds=[...], edges=len(edges))   # seeds abbreviated here
