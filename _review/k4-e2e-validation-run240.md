# K4 end-to-end validation, run 240

Purpose: a fresh confirmation round after run 239.

Method: the candidate files were chosen by a fixed seed (`random.seed(240)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run240.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | Searched the KB for `inferRisk`; no passage. | The KB does not describe `inferRisk`. | `inferRisk` (`src/review-store.ts:92-98`) returns `high` for a high-risk section or an `external-knowledge` file, else `medium`. | NOT_IN_KB |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 42); 32_Module_Detail_Root_A.md (line 287) | `cacheCmd` shows the import cache status and garbage-collects the cache by size and age, for `--cache-status` and `--cache-gc`. | `cacheCmd` (`src/cache-cmd.ts:72-80`) runs `runGc` when `gc` is set, else `runStatus`. | CORRECT |
| 3 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 36); 32_Module_Detail_Root_A.md (line 232) | The KB names `bridgedTeamHookEvents` only as a caller reference (`src/hermes-hooks.ts:378`). It does not say what the function returns. | `bridgedTeamHookEvents(tool)` (`src/bridged-team-hooks.ts:140`) returns a map of event to hook count from the tool's team hook file. The event set is `BRIDGED_TEAM_HOOK_EVENTS` (`:82`). | NOT_IN_KB |
| 4 | 1 (component responsibility) | 10_Hooks_Design.md (line 237); 33_Module_Detail_Root_B.md (line 291) | `sweepStalePayloads` removes `teamai-hook-*.json` payload files older than 10 minutes, on Windows only. | `sweepStalePayloads` (`src/hook-dispatch-cli.ts:342-360`); `PAYLOAD_FILE_PREFIX` (`:160`); `STALE_PAYLOAD_AGE_MS` (`:163`); returns 0 when `platform !== 'win32'` (`:343`). | CORRECT |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 209); 74_Deep_Branches_Round30.md (line 46) | `resolveAssignedRoles` is called from `init.ts` (`:503`) and `config.ts` (`:169`). | `src/init.ts:503`, `src/config.ts:169`. | CORRECT |
| 6 | 2 (call relationships) | 73_Deep_Branches_Round29.md (line 56) | The KB names only the call in `contribute.ts:473`. It names no caller in another file. | Call in another file: `src/import-from-mr.ts:271`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (line 576) | No: with no cache, it writes `hinted: true` and returns `false`, so the hint is shown. | `shouldSkipTodoWriteHint` (`src/todowrite-hint.ts:84-92`): `cache?.hinted` is falsy when the cache is missing, so it writes the cache and returns `false`. | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 194) | `<cwd>/.teamai/pending-review.jsonl`. | `getPendingReviewPath` (`src/review-store.ts:68-70`); `PENDING_REVIEW_PATH` (`:51`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 205) | `manifest/members.yaml`, relative to the team repo root. | `ROLE_ASSIGNMENTS_FILE` (`src/role-assignments.ts:13`). | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 207); 74_Deep_Branches_Round30.md (line 43) | It throws `RoleAssignmentsNotFoundError` when the file is absent. The `IfPresent` variant returns `null` for the same case. | `loadRoleAssignments` (`src/role-assignments.ts:182`); `loadRoleAssignmentsIfPresent` (`:201-208`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai contribute` timing with a 50 MB learning; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | Searched the KB for plugin install results on a member's machine; none. | Declined: the repository shows the reconcile code, not whether a member's install command finished. | Nothing to verify in the repository: a plugin's install result on a member's machine is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 2, 4, 5, 7, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 1, 3, 6)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **`inferRisk` (row 1).** The KB does not describe it (`src/review-store.ts:92-98`).
- **`bridgedTeamHookEvents` return value (row 3).** The KB cites only the caller (`src/hermes-hooks.ts:378`). The function is at `src/bridged-team-hooks.ts:140`.
- **Other callers of `rebuildIndexAfterContribute` (row 6).** The KB names only `contribute.ts:473`. The other call is at `src/import-from-mr.ts:271`.

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 239 (91.7%) came immediately before it, so runs 239 and 240 are not a consecutive pair at or above 80%. The stop rule remains recorded as met at runs 232 to 235. A new pair needs runs 240 and 241 both at or above 80%, and run 240 is not one of them.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 239 (see the quality report), which this run did not change.
