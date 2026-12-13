# K2 Document List: teamai-cli

Status: waiting for confirmation ②. Spot-check two or three documents, then reply.
Code baseline: commit 56fabd9e8e7493efc140133ed095131e6ef26f8f.

| # | Document | Component | Size (KB) | Claims | [not verified] | Ratio |
|---|---|---|---|---|---|---|
| 01 | 01_Shared_Utilities_Design.md | Shared utilities (C12) | 21.0 | 56 | 2 | 3.6% |
| 02 | 02_Default_Resources_Design.md | Default resources (C11) | 21.7 | 70 | 4 | 5.7% |
| 03 | 03_Git_Providers_Design.md | Git providers (C6) | 24.0 | 83 | 4 | 4.8% |
| 04 | 04_Tool_Adapters_Design.md | Tool adapters (C9) | 20.4 | 46 | 3 | 6.5% |
| 05 | 05_Runtimes_Design.md | Runtimes (C10) | 18.4 | 55 | 3 | 5.5% |
| 06 | 06_Codebase_Knowledge_Design.md | Codebase knowledge (C7) | 19.0 | 52 | 2 | 3.8% |
| 07 | 07_Resource_Sync_Design.md | Resource sync (C2) | 14.3 | 71 | 2 | 2.8% |
| 08 | 08_Workflow_Engine_Design.md | Workflow engine (C3) | 17.0 | 89 | 4 | 4.5% |
| 09 | 09_Sessions_and_Scoring_Design.md | Sessions and scoring (C8) | 16.3 | 83 | 5 | 6.0% |
| 10 | 10_Hooks_Design.md | Hooks (C5) | 24.8 | 50 | 2 | 4.0% |
| 11 | 11_Dev_and_Verification_Design.md | Dev and verification (C13) | 19.7 | 62 | 3 | 4.8% |
| 12 | 12_Dashboard_Design.md | Dashboard (C4) | 21.2 | 61 | 2 | 3.3% |
| 13 | 13_CLI_Core_Design.md | CLI core (C1) | 20.3 | 71 | 5 | 7.0% |

Totals: 13 documents, 849 claims, 41 [not verified] (4.8%). No document is above the 20% low-confidence threshold.

Caveats:
- Claim counts for 01–03 were enumerated by hand by the agent. Claim counts for the other documents come from the agents' own tallies. They are not a machine count.
- Interface reconciliation: Dashboard documents 24 API routes against a baseline of 24 (gap 0). The other components are type NONE, so no reconciliation applies.
- The agents found errors in the K1 architecture map. They are recorded in `k1-architecture-map.md` under "Corrections found during K2".
- No document contains CJK characters.
- Type-1, 2 and 3 (overview documents), Type-8 (knowledge enhancement) and the graph (K3) have not been generated yet.
- Types 5, 6 and 7 were skipped: no product documentation was supplied.
