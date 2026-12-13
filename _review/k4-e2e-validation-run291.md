# K4 end-to-end validation, run 291

Purpose: a fresh confirmation round after run 290 (75.0%). Runs 290 and 291 are not a pair, because run 291 is below 80%. The next pair candidate is runs 292 and 293.

Method: the candidate files were chosen by a fixed seed (`random.seed(291)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run291.md`, from export and file names only. The knowledge base was read after the questions were fixed. All eight chosen files produced questions: `section-patcher.ts` (rows 1, 7, 11), `mr-hint.ts` (rows 2, 9), `stats.ts` (row 3), `scope-selection.ts` (rows 4, 8), `opencode-version.ts` (row 5), `workflow-drive.ts` (row 6), `installations.ts` (row 10), and `code-knowledge-recall.ts` (row 12, a boundary question).

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (lines 503, 571); 23_Module_Index_Root_C.md (line 53) | The KB says the module splits a Markdown file into anchored managed sections and merges patches into them. The KB explicitly did not read `patchManagedSection`, and does not name it in the index. | `patchManagedSection` (`src/section-patcher.ts`). | NOT_IN_KB |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 724) | `takePendingMrHint` takes the pending hint for a session and moves its file aside before reading it, so it is shown at most once; it returns null when nothing waits. | `takePendingMrHint` (`src/mr-hint.ts:620-632`). | CORRECT |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 506); 23_Module_Index_Root_C.md (line 72) | `aggregateUsage` folds usage events into skill statistics. | `aggregateUsage` (`src/stats.ts:24`), called by `showStats`. | CORRECT |
| 4 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 47) | `saveScopeSelection` writes a role or project selection to its scope and makes the next pull a full sync, without running pull itself. | `saveScopeSelection` (`src/scope-selection.ts:15-25`). | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for callers of `opencodeMajorVersion`; the KB describes the fallback (`33_Module_Detail_Root_B.md`, line 788) and names no caller. | Not in the KB: the KB names no module that calls `opencodeMajorVersion`. | Callers: `src/doctor-delivery.ts:905` and `src/opencode-hooks.ts:524`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 41_Module_Detail_Packages_Core.md (line 1247) | `driveRun` is reached through `withPassScoring` in `workflow-commands.ts`. The KB does not name `score-drain.ts`, which also calls it. | Callers: `src/workflow-commands.ts:28` (import, and use through `withPassScoring`) and `src/score-drain.ts:26` (import), `:275` (call). | PARTIAL |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (line 308) | The KB says `hashBody` gives each managed section its body hash. It does not describe the whitespace normalisation. | `hashBody` (`src/section-patcher.ts:64-72`): each line's trailing whitespace is trimmed, the body is trimmed, and a SHA-1 prefix is returned. So trailing-space differences give the same hash; other whitespace differences do not. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 19_CLI_Behaviour_Workflows_and_Scoring.md (line 256); 17_CLI_Behaviour_Sync_and_Setup.md (line 571) | `saveScopeSelection` writes the scope's local config: the project config for project scope with a root, otherwise the user config. It also resets the pull state's `lastPullRev`. | `saveScopeSelection` (`src/scope-selection.ts:15-25`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 723) | `stashMrHint` writes the hint to `<session state dir>/<sessionId>.mr-hint.pending.json`; with no hint it removes that file. | `stashMrHint` (`src/mr-hint.ts:603-612`). | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (lines 493–497) | The KB says the inventory is read and rewritten, and names the CLI entry that calls it. It does not say what happens when the write fails. | `registerRunningInstallation` (`src/installations.ts:135-168`): a failure is caught, logged at debug level as diagnostic only, and null is returned, so the command continues. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for split throughput on a 50 MB file; none. | Declined: the KB records no rate for that input. | Nothing to verify: no throughput figure in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | Searched the KB for recall result equality across machines and CI; none. | Declined: the KB records no cross-machine guarantee for recall results. | Nothing to verify in the repository: results on a member's machine are a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 2, 3, 4, 8, 9)
- PARTIAL: 1 (row 6)
- INCORRECT: 0
- NOT_IN_KB: 4 (rows 1, 5, 7, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3%.

## KB gaps

- **`patchManagedSection` (row 1).** The KB says it was not read (`20_CLI_Behaviour_Knowledge_and_Dashboard.md`, line 503) and does not name it in the index (`src/section-patcher.ts`).
- **Callers of `opencodeMajorVersion` (row 5).** Not in the KB (`src/doctor-delivery.ts:905`, `src/opencode-hooks.ts:524`).
- **Callers of `driveRun` (row 6).** The KB names `workflow-commands.ts` only. `src/score-drain.ts:275` also calls it.
- **Whitespace normalisation of `hashBody` (row 7).** Not in the KB (`src/section-patcher.ts:64-72`).
- **Failure path of `registerRunningInstallation` (row 10).** Not in the KB (`src/installations.ts:135-168`).

## Stop rule

This run is valid. It scored 58.3%, below 80%.

Run 290 (75.0%) came immediately before it, so runs 290 and 291 do not form a pair. The stop rule stays recorded at runs 280 and 281, at runs 283 to 286, at the pair 250 and 251, and at runs 232 to 235.

The next pair candidate is runs 292 and 293. It forms only if both are at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 290 (see the quality report), which this run did not change.
