"""Part 2: the same Meridian facts as RDF triples (illustrative).

Dependencies: rdflib. Provenance uses one *named graph* per source chunk, so each
triple is stored as a quad (subject, predicate, object, graph). Query languages are
the subject of Part 7; the SPARQL here is only to show the two models agree.
"""
from rdflib import RDF, RDFS, Dataset, Literal, Namespace, URIRef

from meridian_graph import IMPACTS, INCIDENTS, OWNS

MER = Namespace("http://example.org/meridian/")


def slug(text: str) -> str:
    return text.replace(" ", "_")


def build_dataset() -> Dataset:
    ds = Dataset(default_union=True)             # queries outside GRAPH see all quads
    for team, comp, src in OWNS:
        g = ds.graph(MER["chunk/" + src])
        g.add((MER[slug("Team " + team)], MER.owns, MER[slug(comp)]))
        g.add((MER[slug(comp)], RDFS.label, Literal(comp)))
    for inc, comp, cause, _ in INCIDENTS:
        src = "PM-" + inc.split("-")[1]
        g = ds.graph(MER["chunk/" + src])
        g.add((MER[inc], MER.involved, MER[slug(comp)]))
        g.add((MER[inc], MER.causedBy, MER[slug(cause)]))
    for inc, cust, credits in IMPACTS:
        src = "IMP-" + inc.split("-")[1]
        g = ds.graph(MER["chunk/" + src])
        # A triple cannot carry a property, so the impact becomes a node of its own.
        impact = MER[f"impact/{inc}/{slug(cust)}"]
        g.add((impact, RDF.type, MER.Impact))
        g.add((impact, MER.incident, MER[inc]))
        g.add((impact, MER.customer, MER[slug(cust)]))
        g.add((MER[slug(cust)], RDFS.label, Literal(cust)))
        if credits is not None:
            g.add((impact, MER.serviceCredits, Literal(credits)))
    return ds


Q2_SPARQL = """
PREFIX mer: <http://example.org/meridian/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT DISTINCT ?name ?g1 ?g2 ?g3 WHERE {
  GRAPH ?g1 { mer:Team_Atlas mer:owns ?comp }
  GRAPH ?g2 { ?inc mer:involved ?comp }
  GRAPH ?g3 { ?impact mer:incident ?inc ; mer:customer ?cust }
  ?cust rdfs:label ?name .
}
"""

if __name__ == "__main__":
    ds = build_dataset()
    print("quads:", len(list(ds.quads((None, None, None, None)))))
    print("\nSample triples in the named graph for chunk IMP-2041 (Turtle):")
    print(ds.graph(MER["chunk/IMP-2041"]).serialize(format="turtle").strip())

    rows = list(ds.query(Q2_SPARQL))
    names = sorted({str(r.name) for r in rows})
    chunks = sorted({str(g).rsplit("/", 1)[1] for r in rows for g in (r.g1, r.g2, r.g3)})
    print("\nSPARQL Q2 customers:", names)
    print("SPARQL Q2 evidence chunks:", chunks)
