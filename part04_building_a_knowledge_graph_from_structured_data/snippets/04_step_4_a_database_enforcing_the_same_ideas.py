# Graph RAG Part 4: Building a Knowledge Graph from Structured Data
# Section: Step 4: a database enforcing the same ideas
# Status: illustrative excerpt as published in the article (not a standalone script).

con.execute("CREATE NODE TABLE Team(name STRING PRIMARY KEY)")
con.execute("CREATE NODE TABLE Component(name STRING PRIMARY KEY)")
con.execute("CREATE REL TABLE OWNS(FROM Team TO Component, source STRING)")
