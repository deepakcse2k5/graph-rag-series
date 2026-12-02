# Graph RAG Part 8: Graph-Aware Retrieval and Context Assembly
# Section: Packing under a word budget.
# Status: illustrative excerpt as published in the article (not a standalone script).

def pack(question, budget_words, fact_share=0.4):
    facts = fact_lines(question)                # e.g. "Team Atlas -OWNS-> Edge Scheduler [OWN-1]"
    used, parts, chosen = 0, [], []
    for f in facts:
        w = len(f.split())
        if used + w <= budget_words * fact_share:
            parts.append(f); used += w
    for c in graph_first_fill(question):
        w = len(TEXT[c].split()) + 2
        if used + w > budget_words:
            continue
        parts.append(f"[{c}] {TEXT[c]}"); chosen.append(c); used += w
    return "\n".join(parts), chosen, used
