# Graph RAG Part 12: Security and Access Control
# Section: Labels and visibility
# Status: illustrative excerpt as published in the article (not a standalone script).

def label(chunk):                      # chunk -> set of roles allowed to read it
    if chunk.startswith(("OWN", "REL")): return set(ROLES)
    if chunk.startswith("PM"):  return {"engineer", "support"}
    if chunk.startswith("IMP"): return {"support", "account_mgr"}

def visible_facts(role, rule="any"):
    pick = any if rule == "any" else all
    return {f for f, sup in FACTS.items() if pick(can_read(role, c) for c in sup)}
