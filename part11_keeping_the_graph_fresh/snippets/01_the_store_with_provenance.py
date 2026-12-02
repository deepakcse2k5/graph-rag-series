# Graph RAG Part 11: Keeping the Graph Fresh
# Section: The store with provenance
# Status: illustrative excerpt as published in the article (not a standalone script).

FUNCTIONAL = {"OWNS": "object", "CAUSED_BY": "subject"}  # one owner per component; one cause per incident

class FactStore:
    def __init__(self): self.facts = defaultdict(dict)
    def add(self, chunk, ts, triples):
        for s, r, o in triples: self.facts[(s, r, o)][chunk] = ts
    def retract_chunk(self, chunk):
        for f in list(self.facts):
            self.facts[f].pop(chunk, None)
            if not self.facts[f]: del self.facts[f]      # no support left
