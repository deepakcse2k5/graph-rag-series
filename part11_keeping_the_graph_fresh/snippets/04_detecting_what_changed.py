# Graph RAG Part 11: Keeping the Graph Fresh
# Section: Detecting what changed
# Status: illustrative excerpt as published in the article (not a standalone script).

def h(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
def norm(s): return re.sub(r"\s+", " ", s).strip().lower()
changed = [c for c in ids if c not in old or c not in new or h(norm(old[c])) != h(norm(new[c]))]
