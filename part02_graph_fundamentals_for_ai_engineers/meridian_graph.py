"""Part 2: a hand-built property graph of the Meridian corpus (illustrative).

The facts below are typed in by hand, as if they came from structured sources.
Extracting them automatically from text is the job of Part 5, and it is harder.
Every edge records `source`: the id of the Part 1 chunk that supports it.

Dependencies: networkx. Reuses corpus.py from Part 1.
"""
import networkx as nx

from corpus import CORPUS

# ---- Facts: (subject, ..., source chunk id) -------------------------------
OWNS = [  # (team, component, source)
    ("Atlas", "Edge Scheduler", "OWN-1"),
    ("Cirrus", "Config Sync Agent", "OWN-1"),
    ("Borealis", "Telemetry Collector", "OWN-2"),
    ("Delta", "License Service", "OWN-2"),
    ("Delta", "Portal Gateway", "OWN-2"),
]

INCIDENTS = [  # (incident, component, cause, duration_minutes or None)
    ("INC-2041", "Edge Scheduler", "configuration drift", 240),
    ("INC-2049", "License Service", "certificate expiry", 120),
    ("INC-2057", "Telemetry Collector", "capacity exhaustion", 360),
    ("INC-2063", "Config Sync Agent", "configuration drift", None),
    ("INC-2070", "Edge Scheduler", "unvalidated rollout", 90),
    ("INC-2078", "Portal Gateway", "certificate expiry", 180),
    ("INC-2085", "Telemetry Collector", "configuration drift", None),
    ("INC-2088", "License Service", "capacity exhaustion", 60),
    ("INC-2092", "Config Sync Agent", "certificate expiry", None),
    ("INC-2095", "Portal Gateway", "unvalidated rollout", 45),
]

IMPACTS = [  # (incident, customer, service_credits True/False/None=unknown)
    ("INC-2041", "Northwind Logistics", True),
    ("INC-2041", "Helix Health", True),
    ("INC-2049", "Fabrikam Energy", None),
    ("INC-2057", "Contoso Retail", None),
    ("INC-2057", "Fabrikam Energy", None),
    ("INC-2063", "Contoso Retail", None),
    ("INC-2070", "Northwind Logistics", False),
    ("INC-2078", "Contoso Retail", None),
    ("INC-2078", "Fabrikam Energy", None),
]

RELEASES = [  # (version, supports_rollback, source)
    ("4.1", False, "REL-4.1"),
    ("4.2", True, "REL-4.2"),
]


def nid(label: str, name: str) -> str:
    """Node id = 'Label:name', so a Team and a Component can never collide."""
    return f"{label}:{name}"


def build_graph() -> nx.MultiDiGraph:
    G = nx.MultiDiGraph()

    for d in CORPUS:                                   # one Document node per chunk
        G.add_node(nid("Document", d["id"]), label="Document", name=d["id"], kind=d["kind"])

    for team, comp, src in OWNS:
        G.add_node(nid("Team", team), label="Team", name=f"Team {team}")
        G.add_node(nid("Component", comp), label="Component", name=comp)
        G.add_edge(nid("Team", team), nid("Component", comp), type="OWNS", source=src)

    for inc, comp, cause, minutes in INCIDENTS:
        src = "PM-" + inc.split("-")[1]                # post-mortem chunk id
        props = {"duration_minutes": minutes} if minutes is not None else {}
        G.add_node(nid("Incident", inc), label="Incident", name=inc, source=src, **props)
        G.add_node(nid("Cause", cause), label="Cause", name=cause)
        G.add_edge(nid("Incident", inc), nid("Component", comp), type="INVOLVED", source=src)
        G.add_edge(nid("Incident", inc), nid("Cause", cause), type="CAUSED_BY", source=src)

    for inc, cust, credits in IMPACTS:
        src = "IMP-" + inc.split("-")[1]               # impact-summary chunk id
        G.add_node(nid("Customer", cust), label="Customer", name=cust)
        props = {} if credits is None else {"service_credits": credits}
        G.add_edge(nid("Incident", inc), nid("Customer", cust),
                   type="AFFECTED", source=src, **props)

    G.add_node(nid("Product", "MX-series gateways"), label="Product", name="MX-series gateways")
    for version, rollback, src in RELEASES:
        G.add_node(nid("Release", version), label="Release", name=f"v{version}",
                   supports_rollback=rollback, source=src)
        G.add_edge(nid("Release", version), nid("Product", "MX-series gateways"),
                   type="OF_PRODUCT", source=src)
    return G
