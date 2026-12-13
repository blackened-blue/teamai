# K4 end-to-end validation, run 255

Purpose: a fresh confirmation round after run 254.

Method: the candidate files were chosen by a fixed seed (`random.seed(255)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run255.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (lines 831–840, WorkBuddy Node bullet) | `resolveWorkbuddyNode` returns the WorkBuddy bundled Node: the first version directory that has a node binary. | `resolveWorkbuddyNode` (`src/bundled-runtime.ts:84-88`). | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 310) | `buildAdoptedSummary` builds the line `[teamai] Adopted team knowledge this session: <ids>`. | `buildAdoptedSummary` (`src/hook-handlers.ts:668-670`) returns that string. | CORRECT |
| 3 | 1 (component responsibility) | 09_Sessions_and_Scoring_Design.md (lines 16, 28, 50) | `scoreCommand` is the entry for scoring. It judges work through a `teamai-score` run per subject and stores the label, with a drain route. | `scoreCommand` (`src/score-commands.ts:252-258`) takes the drain route when no scorer or option is given. | CORRECT |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 664) | `restoreInterruptedBins` puts back the shims an interrupted update left out, and returns their names. | `restoreInterruptedBins` (`src/update.ts:237-249`). | CORRECT |
| 5 | 2 (call relationships) | 48_Deep_Branches_Round4.md (line 150) | The KB names one caller, the install inside `doUpdate` at `src/update.ts:1396`. It does not list callers in other modules. | Callers: `src/update.ts:330`, `:1151`, `:1396`. All are in `update.ts`; none is in another module. | NOT_IN_KB (the KB does not say that no other module calls it) |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 248) | The KB describes `resolveCliEntry` and gives no caller. | Callers: `src/doctor.ts`, `hermes-hooks.ts`, `omp-hooks.ts`, `hook-dispatch-cli.ts`, `hook-handlers.ts`, `openclaw-hooks.ts`, `pi-hooks.ts`, `opencode-hooks.ts`, `workflow/drivers/skill/skill-driver.ts`, `workflow/drivers/skill/skill-runner.ts`, `workflow/place/clone.ts`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | Searched the KB for `isCacheValid`; no passage. | The KB does not describe `isCacheValid`. | `isCacheValid` (`src/update.ts:353-364`) returns true when the last check is less than `CACHE_TTL_MS` old. `CACHE_TTL_MS` is 12 hours (`src/update.ts:54`), not one hour. The premise is wrong, but the KB does not show it. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 17_CLI_Behaviour_Sync_and_Setup.md (line 571) | `saveScopeSelection` writes the scope's config: `primaryRole`, `additionalRoles` and `resourceProfileVersion`. It then resets `lastPullRev`. | `saveScopeSelection` (`src/scope-selection.ts:15-27`). | CORRECT |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 252) | `TEAMAI_BIN_DIR` is the relative path `.teamai/bin`, used under `$HOME` in hook commands. | `TEAMAI_BIN_DIR` (`src/builtin-hooks.ts:39`) is `'.teamai/bin'`. | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 106) | `readRecallQuality` returns `null` when no hits or misses were recorded. | `readRecallQuality` (`src/recall-quality.ts:151-156`) returns `null` when both counts are zero. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai update` timing on a slow network; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 32_Module_Detail_Root_A.md (lines 831–840) | Declined: the repository shows how the bundled runtime is located, not whether it starts on a given Windows machine. | Nothing to verify in the repository: starting a binary on one machine is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 5, 6, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `resolveNpmCommand` (row 5).** The KB names one caller, and it is in `update.ts`. It does not say that no other module calls it (`src/update.ts:330`, `:1151`, `:1396`).
- **Callers of `resolveCliEntry` (row 6).** The KB gives no caller. Eleven files call it.
- **`isCacheValid` (row 7).** The KB does not describe it. The TTL is 12 hours (`src/update.ts:54`), so a one-hour-old check is still valid. The premise in the question was wrong.

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 254 (66.7%) came immediately before it, so runs 254 and 255 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 256 and 257 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 254 (see the quality report), which this run did not change.
