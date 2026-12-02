# Graph RAG Part 5: Building a Knowledge Graph from Text
# Section: Step 1: the contract
# Status: illustrative excerpt as published in the article (not a standalone script).

RELATIONS = {                       # relation: (source type, target type)
    "OWNS": ("Team", "Component"),
    "INVOLVED": ("Incident", "Component"),
    "CAUSED_BY": ("Incident", "Cause"),
    "AFFECTED": ("Incident", "Customer"),
}
CANONICAL_CAUSES = ["configuration drift", "certificate expiry",
                    "capacity exhaustion", "unvalidated rollout"]
