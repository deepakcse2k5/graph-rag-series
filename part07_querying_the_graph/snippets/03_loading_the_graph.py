# Graph RAG Part 7: Querying the Graph
# Section: Loading the graph.
# Status: illustrative excerpt as published in the article (not a standalone script).

SCHEMA = [
 "CREATE NODE TABLE Team(name STRING PRIMARY KEY)",
 "CREATE NODE TABLE Component(name STRING PRIMARY KEY)",
 "CREATE NODE TABLE Incident(name STRING PRIMARY KEY, duration_minutes INT64)",
 "CREATE NODE TABLE Cause(name STRING PRIMARY KEY)",
 "CREATE NODE TABLE Customer(name STRING PRIMARY KEY)",
 "CREATE REL TABLE OWNS(FROM Team TO Component, source STRING)",
 "CREATE REL TABLE INVOLVED(FROM Incident TO Component, source STRING)",
 "CREATE REL TABLE CAUSED_BY(FROM Incident TO Cause, source STRING)",
 "CREATE REL TABLE AFFECTED(FROM Incident TO Customer, source STRING, service_credits BOOLEAN)",
]
con.execute("CREATE (:Incident {name:$n, duration_minutes:$d})", {"n": "INC-2063", "d": None})
