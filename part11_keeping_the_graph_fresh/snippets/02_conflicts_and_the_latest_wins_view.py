# Graph RAG Part 11: Keeping the Graph Fresh
# Section: Conflicts and the latest-wins view:
# Status: illustrative excerpt as published in the article (not a standalone script).

    def conflicts(self):
        # group facts of a functional relation by the side that must be unique;
        # any group with more than one fact is a conflict
        ...
    def resolved(self):
        keep = set(self.facts)
        for g in self.conflicts():
            newest = max(g, key=lambda f: max(self.facts[f].values()))
            keep -= set(g) - {newest}
        return keep
