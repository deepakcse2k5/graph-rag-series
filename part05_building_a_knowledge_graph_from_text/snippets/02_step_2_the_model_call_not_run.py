# Graph RAG Part 5: Building a Knowledge Graph from Text
# Section: Step 2: the model call (not run)
# Status: illustrative excerpt as published in the article (not a standalone script).

resp = client.messages.create(
    model=MODEL, max_tokens=1024, system=SYSTEM,
    messages=[{"role": "user", "content": f"Chunk:\n{chunk_text}"}],
    output_config={"format": {"type": "json_schema", "schema": SCHEMA}},
)
if resp.stop_reason in ("refusal", "max_tokens"):   # documented exceptions to schema compliance
    return None, resp.stop_reason
