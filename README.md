# Graph RAG Series: From Intuition to Production

Code for the 15-Part Medium series on Graph RAG, built around one running example: **Meridian Networks**, a fictional company with teams, components, incidents, root causes and customers.

> **Status: illustrative, not production-ready.** The code teaches the ideas in each Part on a tiny constructed corpus (20 chunks). No language model is called anywhere; numbers in the articles come from deterministic code.

## Parts

| Part | Title | What's here | Article |
| --- | --- | --- | --- |
| 1 | [When Conventional RAG Isn't Enough](part01_when_conventional_rag_isn_t_enough/) | Runnable scripts + excerpts | _add link_ |
| 2 | [Graph Fundamentals for AI Engineers](part02_graph_fundamentals_for_ai_engineers/) | Runnable scripts + excerpts | _add link_ |
| 3 | [Knowledge Graphs vs. Vector Databases](part03_knowledge_graphs_vs_vector_databases/) | Article excerpts | _add link_ |
| 4 | [Building a Knowledge Graph from Structured Data](part04_building_a_knowledge_graph_from_structured_data/) | Article excerpts | _add link_ |
| 5 | [Building a Knowledge Graph from Text](part05_building_a_knowledge_graph_from_text/) | Article excerpts | _add link_ |
| 6 | [Graph Quality and Entity Resolution](part06_graph_quality_and_entity_resolution/) | Article excerpts | _add link_ |
| 7 | [Querying the Graph](part07_querying_the_graph/) | Article excerpts | _add link_ |
| 8 | [Graph-Aware Retrieval and Context Assembly](part08_graph_aware_retrieval_and_context_assembly/) | Article excerpts | _add link_ |
| 9 | [Grounded Generation and Citations](part09_grounded_generation_and_citations/) | Article excerpts | _add link_ |
| 10 | [Evaluating the Whole Pipeline](part10_evaluating_the_whole_pipeline/) | Article excerpts | _add link_ |
| 11 | [Keeping the Graph Fresh](part11_keeping_the_graph_fresh/) | Article excerpts | _add link_ |
| 12 | [Security and Access Control](part12_security_and_access_control/) | Article excerpts | _add link_ |
| 13 | [Summaries and Global Questions](part13_summaries_and_global_questions/) | Article excerpts | _add link_ |
| 14 | [Production Architecture](part14_production_architecture/) | Article excerpts | _add link_ |
| 15 | [Advanced Approaches and Open Research Challenges](part15_advanced_approaches_and_open_research_challenges/) | Article excerpts | _add link_ |

Each Part folder has its own README, the code from the article, and the Mermaid diagram sources in `diagrams/`.

- **Parts 1 and 2** contain complete, runnable scripts.
- **Parts 3 to 15** contain the code excerpts exactly as published in the articles. They show the core logic but use names defined in scripts not included here, so they are not standalone. Each Part's README lists the full scripts the article mentions.

## Quick start (Parts 1 and 2)

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_md

cd part01_when_conventional_rag_isn_t_enough
python evaluate.py           # baseline retrieval and evidence recall
python scale_experiment.py

cd ../part02_graph_fundamentals_for_ai_engineers
python queries.py            # competency questions on the property graph
python rdf_version.py        # the same facts as RDF + SPARQL
python modeling_demo.py
```

Tested with Python 3.13, networkx 3.x, spaCy 3.x (`en_core_web_md`), rank-bm25 and rdflib.

## Notes

- Graph RAG here is a **pattern**, distinct from Microsoft's GraphRAG implementation.
- Part 4 and Part 7 excerpts use Kuzu 0.11.3, which was archived in October 2025. Use it only to reproduce the demos.
- Part 5's model call (`llm_extract.py`) is an untested sketch; it needs `anthropic` and an API key.
- The corpus, questions and gold labels are fictional and hand-written.

## License

Add a license of your choice (for example MIT) before publishing.
