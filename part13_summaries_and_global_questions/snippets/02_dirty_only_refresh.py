# Graph RAG Part 13: Summaries and Global Questions
# Section: Dirty-only refresh
# Status: illustrative excerpt as published in the article (not a standalone script).

# keep the partition; attach new nodes to the community holding most of their neighbours
for n in sorted(set(G.nodes) - known):
    votes = count neighbours of n per community
    part[best].add(n)
# rewrite only summaries whose text (that is, whose fact set) changed
for k, c in part.items():
    new = summary_text(c, T)
    if stored[k] != new: stored[k] = new; regenerated += 1
