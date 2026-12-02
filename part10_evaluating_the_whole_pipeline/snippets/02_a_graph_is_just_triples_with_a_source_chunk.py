# Graph RAG Part 10: Evaluating the Whole Pipeline
# Section: A graph is just triples with a source chunk,
# Status: illustrative excerpt as published in the article (not a standalone script).

class Index:
    def __init__(self, triples):                     # (subject, relation, object, source_chunk)
        self.U = nx.Graph(); self.edges = []
        for s, r, o, c in triples:
            if c not in TEXT: continue
            self.U.add_edge(s, o); self.edges.append((s, o, c))
    def link(self, q):                               # exact, case-insensitive substring match
        return [n for n in self.U.nodes if len(n) > 2 and n.lower() in q.lower()]
    def ranked(self, q, max_hops=4): ...             # hop-ranked chunks, as in Part 8
