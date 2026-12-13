# K4 end-to-end validation, run 254

Purpose: a fresh confirmation round after run 253.

Method: the candidate files were chosen by a fixed seed (`random.seed(254)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run254.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 06_Codebase_Knowledge_Design.md (line 54) | `importCmd` dispatches an import to the matching path: repo, learnings rules, iWiki or merge request. | `importCmd` (`src/import.ts:96`). | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 787) | `opencodeMajorVersion` returns the OpenCode binary's major version. It probes once per binary and caches the result for the process. It falls back to V2 when the binary gives no answer. | `opencodeMajorVersion` (`src/opencode-version.ts:16-25`). | CORRECT |
| 3 | 1 (component responsibility) | Searched the KB for `terminalReachesCommand`; no passage. The KB describes exit codes and signals (18_CLI_Behaviour_Machine_and_Hooks.md, line 255) but not this check. | The KB does not describe `terminalReachesCommand`. | `terminalReachesCommand` (`src/env-exec.ts:74-80`) returns true on Windows; elsewhere it checks that the process group is the terminal's foreground group. | NOT_IN_KB |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 548) | `agreedRunMode` returns a mode only when all the given modes are the same and defined. | `agreedRunMode` (`src/launch-context.ts:58-63`). | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 793) | `buildSandboxProfileChecks` is called from `src/doctor.ts:999`. | Call: `src/doctor.ts:999`. No other caller. | CORRECT |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 923) | `envExec` is called from the CLI entry, `src/index.ts:870-874`. | Call: `src/index.ts:874`. | CORRECT |
| 7 | 3 (allowed or refused) | Searched the KB for a merge-state refusal in `ImportFromMr`; 33_Module_Detail_Root_B.md (line 379) covers only a missing merge request. | The KB does not say whether an unmerged merge request is refused. | `src/import-from-mr.ts:112` uses `mergedAt` only for the learning's date, and falls back to today. No merge-state refusal was found. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (lines 920–921) | `stepEnvironment` builds the step's environment from the scope's env overlay. The KB gives the entry point and the wrapper folder, not where the base environment comes from. | `stepEnvironment` (`src/env-exec.ts:414-426`) starts from `inheritedEnvironment()`, removes the withheld keys, and adds the provided workflow values. | PARTIAL (entry and overlay covered; the base environment and the provide and withhold steps are missing) |
| 9 | 4 (where data is stored) | 21_Module_Index_Root_A.md (line 27); 32_Module_Detail_Root_A.md (line 107) | Premise corrected from the KB: `AgentObservationSchema` is a zod schema that describes what a step pass ran as. It stores nothing itself. | `AgentObservationSchema` (`src/agent-observation.ts:61`) is a schema definition. | CORRECT (premise corrected from the KB) |
| 10 | 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 255) | `exitLike` sets the process exit code from the child's exit code, and for a signal it uses 128 plus the signal number. The KB does not cover a non-number code. | `exitLike` (`src/env-exec.ts:127-140`). The outcome type is typed, so a non-number code is not a case the code handles. | PARTIAL (the mapping is covered; the non-number case is not) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai import` timing with 2,000 learnings; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 787) | Declined: the repository shows how the version is probed, not which binary is installed on a machine at a given time. | Nothing to verify in the repository: the installed binary is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 1, 2, 4, 5, 6, 9)
- PARTIAL: 2 (rows 8, 10)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 3, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7%.

## KB gaps

- **`terminalReachesCommand` (row 3).** The KB does not describe it (`src/env-exec.ts:74-80`).
- **Merge state in `ImportFromMr` (row 7).** The KB does not say whether an unmerged merge request is refused (`src/import-from-mr.ts:112`).
- **Base environment of `stepEnvironment` (row 8).** The KB does not say where the base environment comes from (`src/env-exec.ts:414-426`).
- **`exitLike` for a non-number code (row 10).** The KB covers the exit code and signal mapping, not the non-number case (`src/env-exec.ts:127-140`).

## Stop rule

This run is valid. It scored 66.7%, below 80%. Run 253 (91.7%) came immediately before it, so runs 253 and 254 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. Run 254 is below 80%, so a new consecutive pair needs runs 255 and 256 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 253 (see the quality report), which this run did not change.
