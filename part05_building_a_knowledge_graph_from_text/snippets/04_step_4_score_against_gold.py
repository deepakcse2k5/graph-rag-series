# Graph RAG Part 5: Building a Knowledge Graph from Text
# Section: Step 4: score against gold
# Status: illustrative excerpt as published in the article (not a standalone script).

tp = len(pred & gold)
precision = tp / len(pred)
recall = tp / len(gold)
