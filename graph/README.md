# teamai-cli Graph Document Set (Graph RAG)
<!-- search-anchor: graph documents, Graph RAG, relationship index, cross-component relationships, triples, dependency matrix -->

## Relationship to the main document system
These graph documents do not replace the component documents (01 to 13). They are a structured index of the relationships between components, extracted from those documents and checked against the code at commit 56fabd9e. Use them to find which component to read; read the component document and the cited code before changing anything.

Every relationship carries a label: `EXTRACTED` (stated in a component document or read in code, score 1.0), `INFERRED` (structural or naming evidence, score 0.6 to 0.9), or `AMBIGUOUS` (documents or code conflict, score 0.1 to 0.3). Rows marked AMBIGUOUS are open questions, not facts.

## Document directory
| File | Size | Core content |
|---|---|---|
| `G1_teamai-cli_Component_Dependency_Matrix.md` | 21 KB | 13 x 13 call matrix with labels, forward and reverse dependency indexes, external service dependencies, confidence counts (83 cells: 59 EXTRACTED, 19 INFERRED, 5 AMBIGUOUS), and deviations between documents and code |
| `G2_teamai-cli_Component_Call_Chain_Overview.md` | 16 KB | Ten core call chains, four state machines (workflow run inferred, runtime child, session copy, dashboard session inferred), operation-state matrices in ✅ / ❌ / ⚠️ form, and a decision tree for workflow leases |
| `G3_teamai-cli_Data_Flow_and_Storage_Dependencies.md` | 18 KB | Storage matrix (no database, cache, queue, or object store), catalog of 32 file stores with writers and readers, message topology (file event log and SSE), and cache strategy with TTLs |
| `G4_teamai-cli_Error_Code_Component_Map.md` | 22 KB | Error styles and their owners, owner table for every documented code, class and message, external-to-internal mapping, failure reporting policy per component |
| `G5_teamai-cli_Cross_Component_Interaction_Scenarios.md` | 22 KB | 13 scenarios with mermaid sequence diagrams, normal flow, and exception branches (write and read operations) |
| `G6_teamai-cli_Knowledge_Graph_Triples.md` | 36 KB | 189 explicit triples (168 EXTRACTED, 16 INFERRED, 5 AMBIGUOUS), each with score and basis; ontology; multi-hop path index; reverse reachability index |
| `G7_teamai-cli_Architecture_Risks_and_Impact_Analysis.md` | 18 KB | Component risk levels (five high), blast radius for C2, C3, C9 and C12, cluster analysis (one strongly connected core), critical paths, change risk matrix, 15 unenforced invariants and implicit states |
| `G8_teamai-cli_Core_Config_Parameter_Index.md` | 22 KB | Configuration layers (defaults, team root, member, environment, code constants), every core parameter with default, behaviour, risk and effect mode, and a change-impact table with rollback |
| `G9_teamai-cli_Business_Rule_Constraint_Matrix.md` | 15 KB | Operation preconditions (state, hardware, billing, quota, other), instance-type restrictions, decision tree for one operation, layer-by-layer reasoning order |

## Look up by question type
| Question type | Example question | Document to consult |
|---|---|---|
| Dependencies | "Who depends on C2 Resource sync?" | G1 Component Dependency Matrix, reverse index |
| Call chains | "Which modules does `teamai pull` pass through?" | G2 Call Chain Overview, chain 1 |
| Data location | "Where is the workflow run written?" | G3 Data Flow, store S03 |
| Error troubleshooting | "Which module owns `copy_busy`?" | G4 Error Code Component Map |
| Scenario handbook | "What happens when the session-start hook runs pull?" | G5 Cross-Component Scenarios, scenario 2 |
| Multi-hop reasoning | "What does a session-start hook ultimately write?" | G6 Knowledge Graph Triples, multi-hop index |
| Risk assessment | "How big is the impact if C9 Tool adapters breaks?" | G7 Architecture Risks, blast radius |
| Config changes | "How do I change `GITLAB_URL`?" | G8 Core Config Parameter Index, worked example A |
| Operation constraints | "Can I run `teamai score` from an agent session?" | G9 Business Rule Constraint Matrix, operation matrix |

## Suggested retrieval routing rules
| Keyword in the question | Document to search first |
|---|---|
| depends on, who uses, calls, imports | G1 |
| chain, passes through, state, lease, runtime child | G2 |
| stored, writes to, cache, TTL, file, events.jsonl, MQ | G3 |
| error, code, refused, message, exit, status | G4 |
| sequence, scenario, step by step, flow | G5 |
| indirectly, transitively, reaches, path, reachable | G6 |
| risk, blast radius, impact, critical, cycle, invariant | G7 |
| config, parameter, env, timeout, default, change how | G8 |
| can I, allowed, refused, precondition, quota, billing | G9 |
| AMBIGUOUS, unconfirmed, deviation | G1 (deviations D1 to D7), G6 (AMBIGUOUS rows) |

## Maintenance notes
- Graph documents are derived. When a component document changes its claims (for example after a K2 correction), update the affected rows here in the same change. Do not append a new account next to the old one.
- A new relationship needs a basis: a component document section or a `path:line` in the repository. A relationship without a basis is labelled `AMBIGUOUS` until checked, never `EXTRACTED`.
- The counts in G1 (confidence statistics) and G6 (summary) are checked by script against their tables. Recount after any row is added or removed.
- AMBIGUOUS rows listed in G1 deviations D2 to D7 and G6 (T026, T027, T061, T065, T189) are the first to resolve. Each one needs either a document correction or a code check.
- Ownership conflicts (`src/workflow/runtimes/` claimed by C3 and C10; `src/workflow-commands.ts` claimed by C3 and root C1) are recorded in G1 and G7 (R07). Resolve them in the component documents, then update G1 and G6.
- The graph reflects commit 56fabd9e. A later code change that touches a cited `path:line` makes the citation stale. Check the citation before relying on it.
