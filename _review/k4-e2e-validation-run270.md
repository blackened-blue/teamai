# K4 end-to-end validation, run 270

Purpose: a fresh confirmation round after run 269.

Method: the candidate files were chosen by a fixed seed (`random.seed(270)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. `src/cli.ts` has no export, so its question is about its top-level behaviour. The questions were written first, in `_review/k4-questions-run270.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 72); 02_Default_Resources_Design.md (line 170) | `resolveDefaultDriver` resolves the driver that `teamai score` and finished-session runs start on. The first config level that sets `workflows.driver` wins, and the default is `local`. | `resolveDefaultDriver` (`src/default-driver.ts:23-43`). | CORRECT |
| 2 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 50); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 380) | `fetchMR` fetches a merge request through its provider's fetcher, routed by the host of the URL. | `fetchMR` (`src/import-mr.ts:19`). | CORRECT |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 721) | `pruneUpvoteLedger` drops upvote-ledger entries older than one day, or with a non-finite time, under the votes lock. | `pruneUpvoteLedger` (`src/votes.ts:109-116`), `pruneLedger` (`:91-97`), `LEDGER_TTL_MS` (`:75`). | CORRECT |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 506) | `aggregateUsage` folds usage events into skill statistics. | `aggregateUsage` (`src/stats.ts:24`). | CORRECT |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 636) | The KB says `parseInstallScope` maps a string to a scope, and does not name any caller. | Callers in other modules: `src/save-session.ts:118`, `src/init.ts:737`, `src/contribute.ts:367`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 229) | `aggregateGlobalGraph` is called by the codebase import in `import-codebase.ts`. | Caller: `src/import-codebase.ts:685`. | CORRECT |
| 7 | 3 (allowed or refused) | 13_CLI_Core_Design.md (lines 53, 160–164) | No. When the fleet guardian variable is set, `cli.ts` runs the guardian and does not import `index.js`, so the command table is not loaded. | `src/cli.ts:6-15`: the `else` branch calls `runFleetGuardian` and does not import `./index.js`. | CORRECT |
| 8 | 4 (where data is stored) | 23_Module_Index_Root_C.md (line 93); 15_Additional_Modules_Design.md (line 81) | `withVotesLock` takes the votes lock, but the KB does not say which path the lock file uses. | `withVotesLock` (`src/votes.ts:45-51`) takes `${votePath}.lock`. | PARTIAL (the function and the lock are named; the lock path is not) |
| 9 | 4 (where data is stored) | 13_CLI_Core_Design.md (line 204); 25_Module_Index_Workflow_Runtime.md (line 64) | `FLEET_GUARDIAN_ENV` is defined in `fleet/guardian-mode.ts`. | `FLEET_GUARDIAN_ENV` (`src/workflow/fleet/guardian-mode.ts:6`), the value `TEAMAI_FLEET_GUARDIAN`. | CORRECT |
| 10 | 5 (error or failure) | Searched the KB for `loadUserVotes`; none. | The KB does not describe `loadUserVotes` or what it does when the votes file cannot be read. | `loadUserVotes` (`src/votes.ts:213-219`) calls `parseUserVotes`; the unreadable-file branch was not traced. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai stats` timing with 10,000 sessions; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 15_Additional_Modules_Design.md (line 80) | Declined: the repository shows the vote being recorded locally and read back, not whether the dashboard counted it. | Nothing to verify in the repository: what the dashboard counted at view time is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 6, 7, 9)
- PARTIAL: 1 (row 8)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 5, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `parseInstallScope` (row 5).** The KB names none (`src/save-session.ts:118`, `src/init.ts:737`, `src/contribute.ts:367`).
- **The lock path of `withVotesLock` (row 8).** The KB does not state it (`src/votes.ts:50`).
- **`loadUserVotes` with an unreadable file (row 10).** Not in the KB (`src/votes.ts:213-219`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 269 (50.0%) came immediately before it, so runs 269 and 270 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 271 and 272 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 269 (see the quality report), which this run did not change.
