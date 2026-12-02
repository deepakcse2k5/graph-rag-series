"""Meridian Networks: a tiny fictional corpus (20 chunks) for the Graph RAG series.

Each chunk is one short document, so "chunking" is trivial here. Real corpora need
a chunking strategy; see Part 5. The `cause` field is evaluation metadata only and
is never shown to the retriever.
"""

CORPUS = [
    # --- Release notes -----------------------------------------------------
    {"id": "REL-4.2", "kind": "release_note",
     "text": "Release notes v4.2. Firmware rollback is now supported on all MX-series "
             "gateways: administrators can revert to the previous firmware image from "
             "the console within 72 hours of an upgrade. Rollback keeps configuration "
             "but clears the local telemetry cache."},
    {"id": "REL-4.1", "kind": "release_note",
     "text": "Release notes v4.1. Adds staged firmware upgrades for MX-series gateways. "
             "Rollback is not available in this release; a failed upgrade needs "
             "support-assisted recovery."},

    # --- Component ownership registry ---------------------------------------
    {"id": "OWN-1", "kind": "registry",
     "text": "Component ownership registry. Edge Scheduler: owned by Team Atlas. "
             "Config Sync Agent: owned by Team Cirrus."},
    {"id": "OWN-2", "kind": "registry",
     "text": "Component ownership registry, continued. Telemetry Collector: owned by "
             "Team Borealis. License Service and Portal Gateway: owned by Team Delta."},

    # --- Post-mortems (10) ---------------------------------------------------
    {"id": "PM-2041", "kind": "post_mortem", "cause": "configuration drift",
     "text": "Post-mortem INC-2041. The Edge Scheduler stopped dispatching jobs for "
             "4 hours. Root cause: configuration drift between the primary and "
             "secondary regions. Fix: automated drift detection."},
    {"id": "PM-2049", "kind": "post_mortem", "cause": "certificate expiry",
     "text": "Post-mortem INC-2049. The License Service rejected activation requests "
             "for 2 hours. Root cause: a TLS certificate expired without a renewal "
             "alert. Fix: expiry alerting at 30 days."},
    {"id": "PM-2057", "kind": "post_mortem", "cause": "capacity exhaustion",
     "text": "Post-mortem INC-2057. The Telemetry Collector dropped data for 6 hours. "
             "Root cause: disk exhaustion on collector nodes. Fix: capacity alarms."},
    {"id": "PM-2063", "kind": "post_mortem", "cause": "configuration drift",
     "text": "Post-mortem INC-2063. The Config Sync Agent pushed a stale configuration "
             "to gateways. Root cause: configuration drift between its cache and the "
             "source of truth. Fix: cache invalidation on every deploy."},
    {"id": "PM-2070", "kind": "post_mortem", "cause": "unvalidated rollout",
     "text": "Post-mortem INC-2070. Edge Scheduler 3.8 entered a restart loop for "
             "90 minutes. Root cause: the release skipped the canary stage. Fix: "
             "mandatory canary rollout."},
    {"id": "PM-2078", "kind": "post_mortem", "cause": "certificate expiry",
     "text": "Post-mortem INC-2078. The Portal Gateway returned errors for 3 hours. "
             "Root cause: the load balancer's TLS certificate expired. Fix: a "
             "certificate inventory with owners."},
    {"id": "PM-2085", "kind": "post_mortem", "cause": "configuration drift",
     "text": "Post-mortem INC-2085. Telemetry Collector nodes reported inconsistent "
             "metrics. Root cause: configuration drift between collector nodes. "
             "Fix: configuration managed from one source."},
    {"id": "PM-2088", "kind": "post_mortem", "cause": "capacity exhaustion",
     "text": "Post-mortem INC-2088. The License Service timed out for 1 hour. Root "
             "cause: the database connection pool was exhausted. Fix: pool limits "
             "and load tests."},
    {"id": "PM-2092", "kind": "post_mortem", "cause": "certificate expiry",
     "text": "Post-mortem INC-2092. Config Sync Agent could not authenticate to "
             "gateways. Root cause: its signing certificate expired. Fix: automated "
             "certificate rotation."},
    {"id": "PM-2095", "kind": "post_mortem", "cause": "unvalidated rollout",
     "text": "Post-mortem INC-2095. A Portal Gateway release caused login failures "
             "for 45 minutes. Root cause: the change was deployed to all regions at "
             "once. Fix: staged regional rollout."},

    # --- Customer impact summaries (6). They name the incident ID only. -----
    {"id": "IMP-2041", "kind": "impact",
     "text": "Customer impact summary for INC-2041. Affected customers: Northwind "
             "Logistics and Helix Health. Service credits were issued."},
    {"id": "IMP-2049", "kind": "impact",
     "text": "Customer impact summary for INC-2049. Affected customers: Fabrikam "
             "Energy."},
    {"id": "IMP-2057", "kind": "impact",
     "text": "Customer impact summary for INC-2057. Affected customers: Contoso "
             "Retail and Fabrikam Energy."},
    {"id": "IMP-2063", "kind": "impact",
     "text": "Customer impact summary for INC-2063. Affected customers: Contoso "
             "Retail."},
    {"id": "IMP-2070", "kind": "impact",
     "text": "Customer impact summary for INC-2070. Affected customers: Northwind "
             "Logistics. No service credits were issued."},
    {"id": "IMP-2078", "kind": "impact",
     "text": "Customer impact summary for INC-2078. Affected customers: Contoso "
             "Retail and Fabrikam Energy."},
]

CUSTOMERS = ["Northwind Logistics", "Helix Health", "Contoso Retail", "Fabrikam Energy"]

# The three recurring benchmark questions, with the chunks a correct answer needs.
POSTMORTEM_IDS = {d["id"] for d in CORPUS if d["kind"] == "post_mortem"}

QUESTIONS = [
    {"qid": "Q1", "type": "lookup",
     "text": "What does the v4.2 release note say about firmware rollback?",
     "gold": {"REL-4.2"}},
    {"qid": "Q2", "type": "multi-hop",
     "text": "Which customers were affected by incidents involving components "
             "owned by Team Atlas?",
     # Atlas -> Edge Scheduler -> INC-2041, INC-2070 -> their customers
     "gold": {"OWN-1", "PM-2041", "PM-2070", "IMP-2041", "IMP-2070"},
     "expected_customers": {"Northwind Logistics", "Helix Health"}},
    {"qid": "Q3", "type": "global",
     "text": "What are the main recurring causes of outages across all post-mortems?",
     "gold": POSTMORTEM_IDS},
]
