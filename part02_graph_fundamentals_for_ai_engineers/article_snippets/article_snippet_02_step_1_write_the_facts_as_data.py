# Graph RAG Part 2: Graph Fundamentals for AI Engineers
# Section: Step 1: write the facts as data
# Status: illustrative excerpt as published in the article (not a standalone script).

OWNS = [  # (team, component, source)
    ("Atlas", "Edge Scheduler", "OWN-1"),
    ("Cirrus", "Config Sync Agent", "OWN-1"),
    # ... 3 more rows
]

INCIDENTS = [  # (incident, component, cause, duration_minutes or None)
    ("INC-2041", "Edge Scheduler", "configuration drift", 240),
    ("INC-2063", "Config Sync Agent", "configuration drift", None),
    # ... 8 more rows
]

IMPACTS = [  # (incident, customer, service_credits True/False/None=unknown)
    ("INC-2041", "Northwind Logistics", True),
    ("INC-2070", "Northwind Logistics", False),
    # ... 7 more rows
]
