# Graph RAG Part 4: Building a Knowledge Graph from Structured Data
# Section: Step 2: one normaliser for free text
# Status: illustrative excerpt as published in the article (not a standalone script).

CAUSE_ALIASES = {"config drift": "configuration drift"}

def norm_cause(text, aliases=CAUSE_ALIASES):
    t = " ".join(text.split()).lower()     # collapse whitespace, ignore case
    return aliases.get(t, t)
