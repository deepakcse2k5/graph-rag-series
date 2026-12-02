// Graph RAG Part 7: Querying the Graph
// Section: Step 1: Q2, customers via Team Atlas
// Status: illustrative excerpt as published in the article (not a standalone script).

MATCH (t:Team {name:$team})-[:OWNS]->(c:Component)<-[:INVOLVED]-(i:Incident)-[:AFFECTED]->(k:Customer)
RETURN k.name AS customer, collect(DISTINCT i.name) AS incidents ORDER BY customer
