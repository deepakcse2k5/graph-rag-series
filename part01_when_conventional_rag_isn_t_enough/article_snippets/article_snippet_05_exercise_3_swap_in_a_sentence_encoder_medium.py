# Graph RAG Part 1: When Conventional RAG Isn't Enough
# Section: Exercise 3: swap in a sentence encoder (medium)
# Status: illustrative excerpt as published in the article (not a standalone script).

from sentence_transformers import SentenceTransformer

_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def embed(texts):
    return _model.encode(texts, normalize_embeddings=True)
