# Graph RAG Part 7: Querying the Graph
# Section: The part that actually protects the data.
# Status: illustrative excerpt as published in the article (not a standalone script).

ro_db  = kuzu.Database(path, read_only=True)
ro_con = kuzu.Connection(ro_db)
ro_con.execute("MATCH (t:Team {name:'Atlas'}) DETACH DELETE t")
# -> error: cannot execute write operations in a read-only database
