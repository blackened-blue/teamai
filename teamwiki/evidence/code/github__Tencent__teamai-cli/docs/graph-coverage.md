# github__Tencent__teamai-cli — G-document comparison and coverage
<!-- search-anchor: G1 G2 G3 G4 G5 G6 G7 G8 G9 method comparison coverage -->

| G | Wiki method meaning | CLI output | Match | Evidence / gap |
|---|---------------------|------------|-------|----------------|
| G1 | Component Dependency Matrix | [graph-g1-relations.md](./graph-g1-relations.md) | partial | Edges are rendered with confidence; full N×N matrix is not available. |
| G2 | Call Chain + state machines | [graph-g2-dataflow.md](./graph-g2-dataflow.md) | partial | Call-chain evidence is rendered; state-machine extraction is unavailable. |
| G3 | Data Flow and Storage Dependencies | [graph-g3-interfaces.md](./graph-g3-interfaces.md) | partial | Interface evidence is rendered; storage/MQ fields are not guaranteed. |
| G4 | Error Code Component Map | [graph-g4-errors.md](./graph-g4-errors.md) | partial | Explicit ranges/docs are indexed; unknown ownership remains visible. |
| G5 | Cross-Component Interaction Scenarios | [graph-g5-scenarios.md](./graph-g5-scenarios.md) | partial | AI output exists; scenario coverage still needs review. |
| G6 | Knowledge Graph Triples | [graph-g6-triples.md](./graph-g6-triples.md) | partial | Triples, confidence, scores, and path indexes are deterministic; no fabricated 100-triple minimum. |
| G7 | Architecture Risks and Impact Analysis | [graph-g7-risks.md](./graph-g7-risks.md) | partial | Direct structural indicators are generated; runtime risk is not claimed. |
| G8 | Core Config Parameter Index | [graph-g8-config.md](./graph-g8-config.md) | partial | Explicit config references are indexed; defaults/effect modes remain unverified. |
| G9 | Business Rule Constraint Matrix | [graph-g9-constraints.md](./graph-g9-constraints.md) | deferred | No product-rule evidence or standardised K4 questions were available. |

The table is intentionally conservative: a generated placeholder or partial index is not reported as a full methodology match.
