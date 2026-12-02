"""Part 2: root cause as a property (Engineer A) vs as a node (Engineer B).

Both designs answer "how many incidents per cause?" when the data is clean. We then
introduce one inconsistently worded record, a hypothetical typo-style variant that is
NOT in the Meridian corpus, to show how each design behaves.
"""
from collections import Counter

# (incident, raw cause text as it appears in the post-mortem)
RAW = [("INC-2041", "configuration drift"), ("INC-2063", "configuration drift"),
       ("INC-2085", "config drift"),                      # hypothetical variant wording
       ("INC-2049", "certificate expiry"), ("INC-2078", "certificate expiry")]

# --- Engineer A: cause is a string property of each incident -----------------
incidents_a = {inc: {"cause": text} for inc, text in RAW}
count_a = Counter(p["cause"] for p in incidents_a.values())
print("A (property), no normalisation:", dict(count_a))

# --- Engineer B: cause is a node; incidents link to it via a resolver --------
ALIASES = {"config drift": "configuration drift"}          # one explicit place to fix it


def resolve_cause(text: str) -> str:
    return ALIASES.get(text, text)


edges_b = [(inc, "CAUSED_BY", resolve_cause(text)) for inc, text in RAW]
count_b = Counter(c for _, _, c in edges_b)
print("B (node), resolved at load    :", dict(count_b))

# A "same cause" question is a lookup on a shared node in B:
drift_incidents = sorted(i for i, _, c in edges_b if c == "configuration drift")
print("B: incidents sharing the drift cause:", drift_incidents)
