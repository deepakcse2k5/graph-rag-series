# Graph RAG Part 12: Security and Access Control
# Section: The static status
# Status: illustrative excerpt as published in the article (not a standalone script).

NEEDS = {"OWNS": "OWN", "INVOLVED": "PM", "AFFECTED": "IMP"}   # relation -> the chunk type that states it
def readable_relations(role):
    return all(any(can_read(role, c) for c in CHUNKS if c.startswith(p)) for p in NEEDS.values())
# if not readable_relations(role): return status "insufficient", no detail
