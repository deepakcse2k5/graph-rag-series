# Graph RAG Part 5: Building a Knowledge Graph from Text
# Section: Step 3: validate before loading
# Status: illustrative excerpt as published in the article (not a standalone script).

for r in rels:
    if r["relation"] not in RELATIONS:        reject("relation not in ontology")
    if (r["source_type"], r["target_type"]) != RELATIONS[r["relation"]]:
                                              reject("endpoint types violate the signature")
    if norm(r["evidence"]) not in norm(chunk_text):
                                              reject("evidence is not a verbatim quotation")
    # names must appear in the chunk; a Cause must be one of CANONICAL_CAUSES
