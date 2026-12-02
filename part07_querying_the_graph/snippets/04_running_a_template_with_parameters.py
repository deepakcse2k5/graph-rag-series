# Graph RAG Part 7: Querying the Graph
# Section: Running a template with parameters:
# Status: illustrative excerpt as published in the article (not a standalone script).

def run(con, name, params):
    cypher, needed = TEMPLATES[name]
    assert set(params) == set(needed), "fill exactly the declared slots"
    res = con.execute(cypher, params)           # parameters are bound, never spliced into the text
    rows = []
    while res.has_next():
        rows.append(tuple(res.get_next()))
    return rows
