# Graph RAG Part 6: Graph Quality and Entity Resolution
# Section: Auditing.
# Status: illustrative excerpt as published in the article (not a standalone script).

import math

def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z*z/n
    c = p + z*z/(2*n)
    a = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n))
    return (c - a)/d, (c + a)/d
