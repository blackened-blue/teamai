# K3 Cross-Document Consistency Check: teamai-cli

Scope: Level 1 only, meaning the "Upstream components" and "Downstream components" rows of the AI Quick Reference tables in documents 01 to 13. Level 2 (call descriptions in the body sections) was not checked in full. The counts below are therefore a lower bound on problems, not a complete audit.

Method: for each pair of components, a claim "A calls B" in A's downstream row must be matched by "B is called by A" in B's upstream row, and the reverse. Edge counts are not re-derived; they come from the K1 matrix.

## Contradictions (must fix)

None found at Level 1. Every direction that appears in one document is consistent with the matching document, with two notes:
- Runtimes (05) lists CLI core as upstream with 2 edges, and states that the edge runs CLI core → Runtimes. This matches the K1 correction; the K1 matrix cell has been corrected.
- Tool adapters (04) lists Runtimes as downstream (1 edge), but Runtimes (05) does not list Tool adapters as upstream. This is an omission, not a contradiction. See below.

## Omissions (recommended additions)

One-sided references, where a document claims an edge that the other document does not list back.

| Claimant | Referenced | Claim | Missing in |
|---|---|---|---|
| 06 Codebase knowledge | 03 Git providers | C7 → C6 (7 edges, `src/import-mr.ts`) | 03 upstream does not list C7 |
| 06 Codebase knowledge | 08 Workflow engine | C7 → C3 (10 edges, `runShortcut`) | 08 upstream does not list C7 |
| 04 Tool adapters | 05 Runtimes | C9 → C10 (1 edge) | 05 upstream does not list C9 |
| 12 Dashboard | 09 Sessions and scoring | C4 → C8 (`src/dashboard/scorers.js`, `benchmarks.js`, `session-sharing.js`) | 09 upstream does not list C4 |
| 12 Dashboard | 08 Workflow engine | C4 → C3 (`src/dashboard/workflow-runs.js`) | 08 upstream does not list C4 |
| 12 Dashboard | 07 Resource sync | C4 → C2 (`src/dashboard/resources.js` and related) | 07 upstream does not list C4 |
| 05 Runtimes | 13 CLI core | C1 → C10 (2 edges) | 13 downstream does not list C10 |
| 04 Tool adapters | 13 CLI core | C1 → C9 (`src/launch-registry.ts`) | 13 downstream does not list C9 |
| 03 Git providers | 13 CLI core | C1 → C6 (`src/init.ts`, `src/bootstrap.ts`, and others) | 13 downstream does not list C6 |
| 02 Default resources | 13 CLI core | C1 reads C11 (`deployBuiltinRules`, `deployBuiltinAgents`, and others) | 13 downstream does not list C11 |
| 02 Default resources | 10 Hooks | C5 reads C11 hook parameters (`src/default-folders.ts:395`) | 10 upstream does not list C11 |
| 10 Hooks | 13 CLI core | the hook path enters through `teamai hook-dispatch` (`src/index.ts:1473`) | 10 upstream does not list C1 |

## G1 Matrix Deviations (recommended alignment)

Source: the G1 matrix and its deviation list (D2 to D7) in `graph/G1_teamai-cli_Component_Dependency_Matrix.md`.

| G1 cell | Matrix value | Component document says | Status |
|---|---|---|---|
| C2 → C8 | A:0.2 (CALL) | Not stated in 07; no session-flow import in `src/pull.ts` | AMBIGUOUS, not reproduced in code |
| C3 → C5 | A:0.2 (CALL) | Engine has no hook import in `src/workflow/engine.ts` | AMBIGUOUS, not reproduced in code |
| C3 → C1 | A:0.3 (CALL) | 08 assigns `src/workflow-commands.ts` to C3; K1 assigns root modules to C1 | AMBIGUOUS, ownership conflict |
| C9 → C10 | A:0.3 | 04 says 1 edge, C9 → C10; 05 says C10 → C9 (34 edges) | AMBIGUOUS, direction conflict across 04 and 05 |
| C10 → C1 | A:0.3 | 05 says the edge is CLI core → Runtimes (2 edges); `cancelled.ts:3` is cited for the reverse | AMBIGUOUS, direction unclear |
| C13 → C11 | E (verified) | Not in K1 matrix | Deviation: K1 missed it. `scripts/agent-context-budget.ts:12-13` imports `src/builtin-rules.js` and `src/default-workflows.js` |
| `src/workflow/runtimes/` ownership | n/a | 08 lists `stdio.ts` under C3; 05 scopes the folder to C10 | Ownership conflict (D6) |

Action: no matrix cell was changed. The five AMBIGUOUS edges and the ownership conflict need a maintainer decision before a change relies on them. C13 → C11 should be added to the K1 matrix when K1 is next revised.

## Statistics

- Contradictions: 0 (must fix)
- Omissions: 12 (recommended additions)
- G1 deviations: 7 (5 AMBIGUOUS edges, 1 missed edge, 1 folder ownership conflict)
- Consistent relationships (Level 1, both sides listed): not counted exhaustively in this pass
- Consistency rate: not computed. Level 1 shows no contradictions; the omission count is 12.

## Action

Step 3D says: when there are no contradictions, skip fixing. The G1 AMBIGUOUS edges are open questions, not contradictions, and were not changed. The omissions are recorded here and are not applied to the component documents. Applying them is a documentation completeness task, to be decided with the user.
