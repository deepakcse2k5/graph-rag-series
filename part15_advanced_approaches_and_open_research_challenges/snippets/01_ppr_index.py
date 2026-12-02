# Graph RAG Part 15: Advanced Approaches and Open Research Challenges
# Section: Status: illustrative.
# Status: illustrative excerpt as published in the article (not a standalone script).

# ppr.py (core of the experiment)
class PPRIndex(Index):
    def __init__(self, triples):
        super().__init__(triples)
        self.chunk_nodes = defaultdict(set)
        for s, o, c in self.edges:
            self.chunk_nodes[c] |= {s, o}
        n_chunks = len(self.chunk_nodes); df = defaultdict(int)
        for c, ns in self.chunk_nodes.items():
            for n in ns: df[n] += 1
        self.spec = {n: math.log((1 + n_chunks) / (1 + d)) + 1.0 for n, d in df.items()}

    def ppr_ranked(self, q, alpha=0.85, specificity=False):
        seeds = self.link(q)
        if not seeds: return [], seeds          # nothing to spread from
        pers = {n: 1.0 / len(seeds) for n in seeds}
        pr = nx.pagerank(self.U, alpha=alpha, personalization=pers,
                         max_iter=1000, tol=1e-10)
        score = {c: sum(pr.get(n, 0.0) * (self.spec[n] if specificity else 1.0)
                        for n in ns) for c, ns in self.chunk_nodes.items()}
        return sorted(score, key=lambda c: (-score[c], c)), seeds
