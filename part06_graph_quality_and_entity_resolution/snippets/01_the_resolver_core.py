# Graph RAG Part 6: Graph Quality and Entity Resolution
# Section: The resolver core.
# Status: illustrative excerpt as published in the article (not a standalone script).

import itertools, re
from difflib import SequenceMatcher
import networkx as nx

LEGAL = {"ltd", "inc", "co", "corp", "llc"}
STOP = {"team", "the"}

def norm(s):
    t = re.sub(r"[^a-z0-9 ]", " ", s.lower().replace("-", " "))
    return " ".join(w for w in t.split() if w not in LEGAL | STOP)

def m_norm(a, b):   return norm(a) == norm(b)
def sim(a, b):      return SequenceMatcher(None, norm(a), norm(b)).ratio()
def m_sim(th):      return lambda a, b: sim(a, b) >= th
def m_alias(table):
    return lambda a, b: table.get(norm(a), norm(a)) == table.get(norm(b), norm(b))

def clusters(surfaces_by_type, match):
    out = []
    for typ, ss in surfaces_by_type.items():      # blocking: same type only
        g = nx.Graph(); g.add_nodes_from((typ, s) for s in ss)
        for a, b in itertools.combinations(ss, 2):
            if match(a, b): g.add_edge((typ, a), (typ, b))
        out += [frozenset(c) for c in nx.connected_components(g)]
    return out

def pairs(cl):
    return {frozenset(p) for c in cl for p in itertools.combinations(sorted(c), 2)}

def prf(pred, truth):
    P, T = pairs(pred), pairs(truth)
    tp = len(P & T)
    p = tp / len(P) if P else 1.0
    r = tp / len(T) if T else 1.0
    return p, r, (2*p*r/(p+r) if p + r else 0.0), len(P - T), len(T - P)
