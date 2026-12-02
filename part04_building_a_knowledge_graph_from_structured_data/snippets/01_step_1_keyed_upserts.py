# Graph RAG Part 4: Building a Knowledge Graph from Structured Data
# Section: Step 1: keyed upserts
# Status: illustrative excerpt as published in the article (not a standalone script).

class Loader:
    def node(self, label, key, **props):
        nid = f"{label}:{key}"
        if nid in self.G:
            self.merged.append(nid)          # matched an existing node
            self.G.nodes[nid].update({k: v for k, v in props.items() if k not in self.G.nodes[nid]})
        else:
            self.G.add_node(nid, label=label, **props)
        return nid

    def edge(self, u, v, etype, source, **props):
        if not self.G.has_edge(u, v, key=etype):   # (u, v, type) is the edge's identity
            self.G.add_edge(u, v, key=etype, type=etype, source=source, **props)
