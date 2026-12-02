# Graph RAG Part 8: Graph-Aware Retrieval and Context Assembly
# Section: Measuring.
# Status: illustrative excerpt as published in the article (not a standalone script).

rec = len(set(chosen) & gold) / len(gold)
found = sum(s.lower() in context.lower() for s in required) / len(required)
