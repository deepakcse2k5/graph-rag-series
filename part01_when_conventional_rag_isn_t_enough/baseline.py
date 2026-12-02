"""Part 1 baseline: plain retrieval over the Meridian corpus.

Dependencies: numpy, spacy (+ the en_core_web_md model), rank-bm25.
Illustrative code, not production: an in-memory matrix, one chunk per document,
no reranking, no metadata filters.

Embedder note: `embed()` averages spaCy's static word vectors. That is a *weaker*
embedder than a modern sentence encoder (for example all-MiniLM-L6-v2 from the
sentence-transformers library). It keeps this Part runnable with a small install.
Swapping the encoder is a three-line change inside `embed()`; see Exercise 3.
"""
import re

import numpy as np
import spacy
from rank_bm25 import BM25Okapi

from corpus import CORPUS

# We only need the word-vector table, not the parser, tagger or NER.
_nlp = spacy.load("en_core_web_md", exclude=["parser", "ner", "lemmatizer", "attribute_ruler", "tagger"])


def embed(texts: list[str]) -> np.ndarray:
    """One unit-length vector per text (the mean of its word vectors)."""
    vecs = np.vstack([_nlp(t).vector for t in texts])
    norms = np.linalg.norm(vecs, axis=1, keepdims=True)
    return vecs / np.clip(norms, 1e-9, None)   # unit vectors: dot product = cosine


DOC_IDS = [d["id"] for d in CORPUS]
DOC_VECS = embed([d["text"] for d in CORPUS])  # shape: (n_chunks, 300)


def retrieve_dense(query: str, k: int = 5) -> list[tuple[str, float]]:
    """Ids and cosine scores of the k chunks most similar to the query."""
    q = embed([query])[0]
    scores = DOC_VECS @ q                       # cosine similarity per chunk
    top = np.argsort(-scores)[:k]               # indices of the k best scores
    return [(DOC_IDS[i], float(scores[i])) for i in top]


# --- A keyword baseline, to show the failures are not specific to dense vectors ---
def _tokens(text: str) -> list[str]:
    return re.findall(r"[a-z0-9\.\-]+", text.lower())


_bm25 = BM25Okapi([_tokens(d["text"]) for d in CORPUS])


def retrieve_bm25(query: str, k: int = 5) -> list[tuple[str, float]]:
    scores = _bm25.get_scores(_tokens(query))
    top = np.argsort(-scores)[:k]
    return [(DOC_IDS[i], float(scores[i])) for i in top]


retrieve = retrieve_dense                       # the default baseline


def build_prompt(question: str, hits: list[tuple[str, float]]) -> str:
    """Assemble the context an LLM would receive (the generation call itself is omitted)."""
    by_id = {d["id"]: d["text"] for d in CORPUS}
    context = "\n".join(f"[{cid}] {by_id[cid]}" for cid, _ in hits)
    return (
        "Answer using only the context below. Cite chunk ids in brackets. "
        "If the context is insufficient, say so.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
    )
