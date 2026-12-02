# Graph RAG Part 10: Evaluating the Whole Pipeline
# Section: The metric:
# Status: illustrative excerpt as published in the article (not a standalone script).

answerable = gold <= set(context_chunks)               # every gold chunk is inside the context
recall     = len(gold & set(context_chunks)) / len(gold)
