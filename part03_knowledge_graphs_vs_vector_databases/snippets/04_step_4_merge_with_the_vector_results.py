# Graph RAG Part 3: Knowledge Graphs vs. Vector Databases
# Section: Step 4: merge with the vector results
# Status: illustrative excerpt as published in the article (not a standalone script).

def run_hybrid(question, k=5, hops=3):
    g, v = run_graph(question, hops), run_vector(question, k)
    chunks = list(dict.fromkeys(g["chunks"] + v["chunks"]))   # graph first, de-duplicated
    text = "\n".join(TEXT[c] for c in chunks) + "\n" + g["text"]
    return dict(chunks=chunks, text=text, seeds=g["seeds"], edges=g["edges"])
