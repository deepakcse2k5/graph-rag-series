# Graph RAG Part 3: Knowledge Graphs vs. Vector Databases
# Section: Step 5: measure
# Status: illustrative excerpt as published in the article (not a standalone script).

recall = len(set(r["chunks"]) & q["gold"]) / len(q["gold"])
found  = sum(s.lower() in r["text"].lower() for s in q["required"])
