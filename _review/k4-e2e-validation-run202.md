# K4 end-to-end validation, run 202

Method: questions in `_review/k4-questions-run202.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (branch review, session migration preview, token cost summary, Copilot hook claims, codebase freshness, builtin agents, reserved team env names) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (`review-branch.ts`, line 164); 47_Deep_Branches_Round3.md (line 88) | `materializeRef` materialises the branch tree into a `mkdtemp` directory under `os.tmpdir()`, which the caller removes afterwards. | `materializeRef` (`src/review-branch.ts:1868`) writes the tree at the ref into `destDir`, recreates symlinks, and copies any linked path outside the roots it names. | CORRECT |
| 2 | 1 (component responsibility) | 39_Module_Detail_Session_Flow_Pkg.md (line 729, `:191-205`) | `previewMigration` returns the source and target platforms, session id, title, cwd, message count and fidelity for a session copy. It writes nothing. | `previewMigration` (`src/session-flow/migrate.ts:191`) builds and returns the preview object with no write. | CORRECT |
| 3 | 1 (component responsibility) | 38_Module_Detail_Providers_Dashboard_Maintenance.md (lines 951–952); 27_Module_Index_Providers_Dashboard_Maintenance.md (line 127) | `summarizeTokenCosts` summarises the cost and tokens of a member's requests over a window of days. | `summarizeTokenCosts` (`src/dashboard/token-costs.ts:62`) totals the records over the window; the `/api/tokens` route calls it (`src/dashboard.ts:617`). | CORRECT |
| 4 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 65); 32_Module_Detail_Root_A.md (lines 555–559) | `claimCopilotHookEvent` lets only the first of several loaded copies of a built-in Copilot hook run each event; the others exit. | `claimCopilotHookEvent` (`src/copilot-hook-claim.ts:60`) returns true when it creates the claim file, or when no claim can be made; an existing claim returns false. | CORRECT |
| 5 | 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 238); 32_Module_Detail_Root_A.md (line 422) | `annotateCodebaseSourceFreshness` is called by recall, after the `--check` early return. | Called only from `src/recall.ts:1507`, which catches a failure (`:1507`). | CORRECT |
| 6 | 2 (call relationships) | 21_Module_Index_Root_A.md (line 37); 02_Default_Resources_Design.md (line 136) | `deployBuiltinAgents` deploys the shipped `teamai-recall` agent on pull, unless a team replaces it by name. The KB does not name the other caller. | Called from `src/pull.ts:2404` and from `src/recall-toggle.ts:129`. | PARTIAL (pull caller right; the recall toggle caller not recorded) |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (lines 123–124); 32_Module_Detail_Root_A.md (lines 903–904) | The KB gives the reserved names and the warning text. It does not say whether a reserved name is refused or accepted with a warning. | `envSet` (`src/env-commands.ts:89-91`) logs the reserved-name warning and continues; it does not return. | PARTIAL (list and warning right; refuse-or-warn behaviour not recorded) |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 164); 47_Deep_Branches_Round3.md (line 88) | The checkout is a `teamai-review-` directory under `os.tmpdir()`, created by `mkdtemp` and removed in `finally`. | `materializeRef` is called on the directory created at `src/review-branch.ts:1966`, removed in `finally`. | CORRECT |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 559) | The record is a file named by a SHA-256 of the session, event, matcher and payload, created with `wx`. The KB does not give the directory. | `claimCopilotHookEvent` (`src/copilot-hook-claim.ts:60-70`) creates the file under `copilot-hook-claims/<day>` in the teamai home (`CLAIMS_DIR`, `:21`). | PARTIAL (file name and creation right; the directory not recorded) |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 164) | The command refuses first: if the branch is not found locally or as `origin/<branch>`, it sets the exit code to 1. The KB does not describe `materializeRef`'s own behaviour on an unresolved ref. | The refusal is at `src/review-branch.ts:1957-1964`, before `materializeRef` is called. `materializeRef` itself was not traced for an unresolved ref. | PARTIAL (command refusal right; the function's own behaviour not recorded) |
| 11 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (line 162) | Declined: the KB records no timing for `teamai review branch`. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (line 164) | Declined: the repository shows what the checks look for, not whether a review's findings are correct. | Nothing to verify in the repository: accuracy of a review is not something the source can prove. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 1, 2, 3, 4, 5, 8)
- PARTIAL: 4 (rows 6, 7, 9, 10)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **Recall's caller of `deployBuiltinAgents` (row 6).** `src/recall-toggle.ts:129` is not recorded.
- **Reserved-name behaviour in `envSet` (row 7).** The KB does not say a reserved name is accepted with a warning (`src/env-commands.ts:89-91`).
- **Copilot claim directory (row 9).** The KB does not name `copilot-hook-claims` under the teamai home (`src/copilot-hook-claim.ts:21`).
- **`materializeRef` on an unresolved ref (row 10).** Not recorded.

## Stop rule

Run 202 scored 66.7%. It does not add a set at or above 80%.
