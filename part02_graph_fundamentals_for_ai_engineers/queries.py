"""Part 2: ask the hand-built graph the questions Part 1's baseline struggled with.

Illustrative code: plain Python loops over a NetworkX graph. Real graph databases
do this with query languages (Part 7).
"""
from collections import Counter, defaultdict

from corpus import CORPUS, QUESTIONS
from meridian_graph import build_graph, nid

G = build_graph()
CHUNK_TEXT = {d["id"]: d["text"] for d in CORPUS}


def out_edges(node, etype):
    return [(v, d) for _, v, d in G.out_edges(node, data=True) if d["type"] == etype]


def in_edges(node, etype):
    return [(u, d) for u, _, d in G.in_edges(node, data=True) if d["type"] == etype]


# ---- CQ2 / Q2: customers affected by incidents on a team's components ------
def customers_for_team(team):
    """Walk Team -OWNS-> Component <-INVOLVED- Incident -AFFECTED-> Customer."""
    customers, evidence = defaultdict(set), set()
    for comp, e1 in out_edges(nid("Team", team), "OWNS"):
        evidence.add(e1["source"])
        for inc, e2 in in_edges(comp, "INVOLVED"):
            for cust, e3 in out_edges(inc, "AFFECTED"):
                evidence |= {e2["source"], e3["source"]}
                customers[G.nodes[cust]["name"]].add(G.nodes[inc]["name"])
    return dict(customers), evidence


# ---- CQ3 / Q3: recurring causes, counted over ALL incidents ---------------
def cause_counts():
    counts, evidence = Counter(), set()
    for cause in [n for n, d in G.nodes(data=True) if d["label"] == "Cause"]:
        for inc, e in in_edges(cause, "CAUSED_BY"):
            counts[G.nodes[cause]["name"]] += 1
            evidence.add(e["source"])
    return counts, evidence


# ---- CQ4: which team's components were involved in the most incidents? ----
def incidents_per_team():
    totals = Counter()
    for team in [n for n, d in G.nodes(data=True) if d["label"] == "Team"]:
        for comp, _ in out_edges(team, "OWNS"):
            totals[G.nodes[team]["name"]] += len(in_edges(comp, "INVOLVED"))
    return totals


# ---- CQ5: which incidents share a root cause with a given incident? -------
def same_cause_as(incident):
    (cause, _), = out_edges(nid("Incident", incident), "CAUSED_BY")
    return sorted(G.nodes[i]["name"] for i, _ in in_edges(cause, "CAUSED_BY")
                  if G.nodes[i]["name"] != incident)


# ---- Graph quality: does each edge's source chunk really mention its ends? -
def provenance_violations(graph=G):
    """An edge is suspect if its source chunk does not mention both endpoints."""
    def surface(n):                      # the words we expect to see in the chunk
        d = graph.nodes[n]
        return {"Team": d["name"], "Component": d["name"], "Incident": d["name"],
                "Customer": d["name"]}.get(d["label"])
    bad = []
    for u, v, d in graph.edges(data=True):
        if d["type"] not in {"OWNS", "INVOLVED", "AFFECTED"}:
            continue
        text = CHUNK_TEXT[d["source"]]
        missing = [surface(n) for n in (u, v) if surface(n) and surface(n) not in text]
        if missing:
            bad.append((graph.nodes[u]["name"], d["type"], graph.nodes[v]["name"],
                        d["source"], missing))
    return bad


if __name__ == "__main__":
    print(f"Graph: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")
    print("Nodes by label:", dict(Counter(d["label"] for _, d in G.nodes(data=True))))
    print("Edges by type :", dict(Counter(d["type"] for _, _, d in G.edges(data=True))))

    gold = {q["qid"]: q["gold"] for q in QUESTIONS}

    custs, ev = customers_for_team("Atlas")
    print("\nQ2: customers affected via Team Atlas's components")
    for c, incs in sorted(custs.items()):
        print(f"  {c}: {sorted(incs)}")
    print(f"  evidence chunks : {sorted(ev)}")
    print(f"  equals Part 1 gold set: {ev == gold['Q2']}")

    counts, ev3 = cause_counts()
    print("\nQ3: incidents per root cause")
    for cause, n in counts.most_common():
        print(f"  {cause}: {n}")
    print(f"  evidence chunks : {len(ev3)} post-mortems; equals Part 1 gold set: {ev3 == gold['Q3']}")

    print("\nCQ4: incidents on each team's components:", dict(incidents_per_team().most_common()))
    print("CQ5: incidents sharing INC-2041's root cause:", same_cause_as("INC-2041"))

    rel = G.nodes[nid("Release", "4.2")]
    print(f"\nCQ1: release {rel['name']} supports_rollback = {rel['supports_rollback']} "
          f"(source {rel['source']})")

    print("\nProvenance check on the graph as built:", len(provenance_violations()), "violations")
    G2 = build_graph()
    for u, v, k, d in G2.edges(keys=True, data=True):          # corrupt one edge on purpose
        if d["type"] == "AFFECTED" and G2.nodes[v]["name"] == "Helix Health":
            d["source"] = "IMP-2057"                            # wrong chunk
            break
    print("After corrupting one edge's source:")
    for bad in provenance_violations(G2):
        print("  ", bad)
