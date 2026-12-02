# Graph RAG Part 1: When Conventional RAG Isn't Enough
# Section: Step 2: the retrievers
# Status: illustrative excerpt as published in the article (not a standalone script).

def build_prompt(question, hits):
    by_id = {d["id"]: d["text"] for d in CORPUS}
    context = "\n".join(f"[{cid}] {by_id[cid]}" for cid, _ in hits)
    return ("Answer using only the context below. Cite chunk ids in brackets. "
            "If the context is insufficient, say so.\n\n"
            f"Context:\n{context}\n\nQuestion: {question}\nAnswer:")
