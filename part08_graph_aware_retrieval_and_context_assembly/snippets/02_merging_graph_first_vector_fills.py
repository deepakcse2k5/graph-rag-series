# Graph RAG Part 8: Graph-Aware Retrieval and Context Assembly
# Section: Merging: graph first, vector fills.
# Status: illustrative excerpt as published in the article (not a standalone script).

def graph_first_fill(question, max_hops=4):
    g, _ = graph_ranked(question, max_hops)
    return list(dict.fromkeys(g + dense_list(question)))     # dedupe, keep order
