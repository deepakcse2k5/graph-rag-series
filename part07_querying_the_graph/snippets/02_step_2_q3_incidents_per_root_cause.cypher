// Graph RAG Part 7: Querying the Graph
// Section: Step 2: Q3, incidents per root cause
// Status: illustrative excerpt as published in the article (not a standalone script).

MATCH (i:Incident)-[:CAUSED_BY]->(c:Cause) RETURN c.name AS cause, count(i) AS n ORDER BY n DESC, cause
