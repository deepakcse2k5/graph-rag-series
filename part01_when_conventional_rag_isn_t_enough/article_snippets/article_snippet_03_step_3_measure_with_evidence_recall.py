# Graph RAG Part 1: When Conventional RAG Isn't Enough
# Section: Step 3: measure with evidence recall
# Status: illustrative excerpt as published in the article (not a standalone script).

def recall_at_k(hits, gold):
    found = {cid for cid, _ in hits} & gold
    return len(found) / len(gold), found

# For Q2: which customers could a generator name from this context?
seen = {c for cid, _ in hits for c in CUSTOMERS if c in BY_ID[cid]["text"]}
want = q["expected_customers"]
print("correct and visible:", sorted(seen & want))
print("wrong but visible  :", sorted(seen - want))
print("correct but missing:", sorted(want - seen))
