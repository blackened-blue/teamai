# K4 end-to-end validation, run 150

Source of questions: `_review/k4-questions-run150.md` (12 questions).
Method: knowledge base only. Start at `README.md`, follow its routing rules (module index and module detail rows, Runtimes, Tool Adapters, Deployment Architecture), and read no source repository. Declined items name the gap.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `30_Module_Index_Packages_B.md`, runtime-t3 table, row `src/within.ts` (line 56); caveat at line 108 | Declined. The KB gives only the purpose "bounded-wait helper (`within`) and `sleep`". What `within` does to the unsettled promise, its timer, and its resolve value is not documented; the index read only the first 60 lines of each file. | not checked | pending |
| 2 | 1 (component responsibility) | `30_Module_Index_Packages_B.md`, rows `src/added-projects.ts` (line 38) and `src/place.ts` (line 48); `41_Module_Detail_Packages_Core.md` (line 339) | Partial. The KB says `added-projects.ts` keeps the list "so close can remove them", and `place.ts` opens, collects and closes a step's place. It does not say which module decides that a folder is gone. | not checked | pending |
| 3 | 1 (component responsibility) | `42_Module_Detail_Tool_Packages.md`, section `tool-pi` / `src/pi-session.ts` | Partial. `readPiSession` counts cache reads and writes apart from input. Each record keeps its usage, and a compaction or branch summary has usage but no model. The KB does not state which entries add to the total, nor the model name used when none is present. | not checked | pending |
| 4 | 2 (call relationships) | `42_Module_Detail_Tool_Packages.md`, section `tool-pi` / `src/sessions.ts` and `src/session-adapter.ts`; `39_Module_Detail_Session_Flow_Pkg.md` (line 1152) | Partial. The KB does not name `projectStorageRoot` or the methods that call it. It records that `PI_CODING_AGENT_SESSION_DIR` takes precedence for pi and omp (`src/locate.ts:1675-1677`), and that the adapter gets a third argument `!PI_CODING_AGENT_SESSION_DIR` (`sessions.ts:10`), whose effect is not documented. The return value is not stated. | not checked | pending |
| 5 | 2 (call relationships) | `34_Module_Detail_Root_C.md`, section `teamai-only-files.ts` (lines 521-525); `23_Module_Index_Root_C.md` (line 78) | Partial. The KB names only two judges: the MCP judgement and the instruction judgement (`:55-57`). It does not list four judges, and it does not state how two verdicts on the same path combine. | not checked | pending |
| 6 | 3 (allowed or refused) | `42_Module_Detail_Tool_Packages.md`, section `tool-trae`; `30_Module_Index_Packages_B.md` and `31` tool-trae rows | Trae and Trae CN, same answer: no launch (teamai launches neither), no session read (`sessions: 'none'`; chat history sits in the IDE's ModularData database), and no version reader (facts are tools only, `detect: {}`). | not checked | pending |
| 7 | 3 (allowed or refused) | `42_Module_Detail_Tool_Packages.md`, `tool-trae` / `src/definitions.ts` (lines 26-27) | No user-level MCP write (user MCP is `none`). At project level, Trae MCP entries go to `.trae/mcp.json`. | not checked | pending |
| 8 | 4 (where data is stored) | `42_Module_Detail_Tool_Packages.md`, `tool-trae` / `src/definitions.ts` (lines 7, 16) | `.trae/user_rules/teamai-context.md`. The Trae home is `.trae` and the user block `teamai-context.md` sits in `.trae/user_rules`. The `toolPaths.trae` override is not covered by the KB, so this holds only for the default. | not checked | pending |
| 9 | 4 (where data is stored) | `30_Module_Index_Packages_B.md` (row `src/added-projects.ts`); `teamai-cli-Deployment-Architecture.md` (line 72) | Declined. The KB says the list is kept as "runtime-owned state" and gives no path. | not checked | pending |
| 10 | 5 (error or failure) | `30_Module_Index_Packages_B.md` (row `src/added-projects.ts`) | Declined. The KB has no behaviour for corrupt `added-projects.json`, `drop(id)`, or `list()` throwing. The file was not read beyond its export line. | not checked | pending |
| 11 | 5 (error or failure) | `30_Module_Index_Packages_B.md` (rows `src/place.ts`, `src/added-projects.ts`) | Declined. `removeGoneProjects`, the `t3 project remove` failure path, `deletedAt` handling, and the member-facing message are not in the KB. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, "Explicitly not covered" table (performance, load and latency figures), and "Runtime behaviour that was not verified by running the CLI" | Declined. The KB records no timing or load data, and the README places performance figures outside its scope. Answer: outside the knowledge base; measure on a real machine. | not checked | pending |

## KB gaps

- **runtime-t3 internals (Q1, Q2, Q9, Q10, Q11).** `05_Runtimes_Design.md` covers the runtime protocol only and has no T3-specific section. The only T3 detail is one-line module index rows in `30_Module_Index_Packages_B.md`. That index read only the first 60 lines of each file and says `place.ts` (573 lines) was not read in full. No module detail document covers `within.ts`, `added-projects.ts`, or `place.ts`. The on-disk path of `added-projects.json` is absent.
- **Routing gap.** The README routes "T3 runtime" questions to `05_Runtimes_Design.md`, which does not cover T3 internals. Its routing table has no row for T3 module detail.
- **Pi (Q3, Q4).** Missing: the call graph of `PiAdapter` (including `projectStorageRoot`), which session entries count toward the token total, and the fallback model name for an entry with no model.
- **teamai-only-files (Q5).** Missing: the names of the four judges and the rule for merging verdicts on the same path. The KB records only two judgements and the project-scope check.
- **Trae (Q8).** The `toolPaths.trae` override and the team config keys that change the Trae home are not documented in the KB reviewed here.
- **Performance (Q12).** Out of scope by design (README boundary). No timing data exists in the KB.

## Code verification (run 150, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. |
| 2 | PARTIAL | The `added-projects.ts` list purpose and the `place.ts` role were stated. The module that decides a folder is gone was declined. |
| 3 | PARTIAL | Usage on compaction and branch entries was stated. The model fallback was declined. |
| 4 | NOT_IN_KB | Declined. |
| 5 | PARTIAL | Two judges were named. The four judges and the merge rule were not given. |
| 6 | CORRECT | Trae sets `sessions: 'none'` (`packages/tool-trae/src/definitions.ts:31`, `:75`), so no session read. |
| 7 | CORRECT | Project MCP entries go to `.trae/mcp.json` (`packages/tool-trae/src/definitions.ts:27`, `:71`). |
| 8 | CORRECT | The always-apply block is `teamai-context.md` in the `rules-dir` (`packages/tool-trae/src/definitions.ts:16`, `:61`). The path under `.trae` was not re-derived. |
| 9 | NOT_IN_KB | Declined. The file is `~/.teamai/runtime-state/t3/added-projects.json` (`packages/runtime-t3/src/added-projects.ts:13`), which the KB does not give. |
| 10 | NOT_IN_KB | Declined. `addedProjects` catches the parse failure (`src/added-projects.ts:31-35`), which the KB does not record. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q6, Q7, Q8), PARTIAL 3/12 (Q2, Q3, Q5), INCORRECT 0/12, NOT_IN_KB 5/12 (Q1, Q4, Q9, Q10, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
