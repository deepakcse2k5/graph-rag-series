# Graph RAG Part 11: Keeping the Graph Fresh
# Section: The update step.
# Status: illustrative excerpt as published in the article (not a standalone script).

store.retract_chunk(chunk_id)
if not deleted: store.add(chunk_id, now, extract(new_text))
