# Graph RAG Part 3: Knowledge Graphs vs. Vector Databases
# Section: Step 1: link entities
# Status: illustrative excerpt as published in the article (not a standalone script).

LINKABLE = {"Team", "Component", "Incident", "Customer", "Cause", "Release"}

def link_entities(question):
    q = question.lower()
    return [n for n, d in G.nodes(data=True)
            if d["label"] in LINKABLE and G.nodes[n]["name"].lower() in q]
