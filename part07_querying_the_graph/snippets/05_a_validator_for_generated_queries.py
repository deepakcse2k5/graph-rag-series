# Graph RAG Part 7: Querying the Graph
# Section: A validator for generated queries.
# Status: illustrative excerpt as published in the article (not a standalone script).

NODE = {"Team", "Component", "Incident", "Cause", "Customer"}
RELS = {"OWNS": ("Team", "Component"), "INVOLVED": ("Incident", "Component"),
        "CAUSED_BY": ("Incident", "Cause"), "AFFECTED": ("Incident", "Customer")}
WRITE = {"CREATE", "MERGE", "DELETE", "DETACH", "SET", "REMOVE", "DROP", "ALTER", "COPY", "LOAD", "INSTALL", "ATTACH", "CALL"}
# check(q) -> list of problems; an empty list means "passed the form checks", NOT "correct"
