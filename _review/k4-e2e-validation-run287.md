# K4 end-to-end validation, run 287

Purpose: a fresh confirmation round after run 286 (83.3%). Runs 286 and 287 are not a pair if run 287 is below 80%; see the stop-rule section.

Method: the candidate files were chosen by a fixed seed (`random.seed(287)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run287.md`, from export and file names only. The knowledge base was read after the questions were fixed. Seven of the eight chosen files produced questions: `push.ts` (rows 1, 12), `autocompact-reconcile.ts` (rows 2, 8, 11), `hook-dispatch-cli.ts` (row 3), `codebuddy-team-hooks.ts` (rows 4, 7), `dashboard-scope.ts` (row 5), `lint-resource-graph.ts` (row 6), and `role-assignments.ts` (rows 9, 10). `src/env-resolution.ts` was chosen but contributed no question.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 101); 33_Module_Detail_Root_B.md (line 905) | `explicitBranchRefusal` refuses an explicit branch as a push destination. The KB says "refusals for ... explicit branches" but does not say the refused branch is the default branch. | `explicitBranchRefusal` (`src/push.ts:1230-1234`) refuses when the branch equals the team repo's default branch. | PARTIAL |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 33) | `reconcileAutoCompactForConfig` translates the team's auto-compact threshold into each installed tool's config and reconciles it, with a record of what was written. | `reconcileAutoCompactForConfig` (`src/autocompact-reconcile.ts:537`). | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 291); 10_Hooks_Design.md (line 237) | `sweepStalePayloads` deletes `teamai-hook-*.json` files older than 10 minutes on the next background pass. It does nothing outside Windows. | `sweepStalePayloads` (`src/hook-dispatch-cli.ts:342-357`). | CORRECT |
| 4 | 1 (component responsibility) | Searched the KB for `codebuddyTeamHookPayload`; no hit. The index row (`21_Module_Index_Root_A.md`, line 57) describes the module, not this function. | Not in the KB: the KB does not name `codebuddyTeamHookPayload`. | `codebuddyTeamHookPayload` (`src/codebuddy-team-hooks.ts:75-78`) decodes the base64url gate in a rendered command back to its payload text. | NOT_IN_KB |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 621) | `filterEventsByScope` is called from `stats.ts`. | Callers: `src/stats.ts:273`, `src/team-push.ts:226`, `src/team-push.ts:1116`. The KB names only `stats.ts`. | PARTIAL |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 562); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 435) | `lintResourceGraph` is reached from the `codebase --lint` path, which the KB places in `src/codebase-cmd.ts` at `:349-353`. | Caller: `src/codebase-cmd.ts:352`. No other caller in `src`. | CORRECT |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (lines 471–473) | No. The KB says `runCodebuddyTeamHook` does nothing outside the selected project. It does not name `isCodebuddyTeamGateForProject`. | `isCodebuddyTeamGateForProject` (`src/codebuddy-team-hooks.ts:111-115`) returns false when the gate's root differs from the given root. | NOT_IN_KB |
| 8 | 4 (where data is stored) | Searched the KB for `autocompact-managed`; no hit. | Not in the KB: the KB does not name the record path. | `autoCompactRecordPath` (`src/autocompact-reconcile.ts:99-101`) returns `~/.teamai/autocompact-managed.json`. | NOT_IN_KB |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 205); 74_Deep_Branches_Round30.md (line 28) | `ROLE_ASSIGNMENTS_FILE` points at `manifest/members.yaml`. | `ROLE_ASSIGNMENTS_FILE` (`src/role-assignments.ts:13`). | CORRECT |
| 10 | 5 (error or failure) | 74_Deep_Branches_Round30.md (lines 43–46) | `loadRoleAssignments` throws `RoleAssignmentsNotFoundError` when the file is missing; the `IfPresent` variant returns null instead. | `loadRoleAssignments` (`src/role-assignments.ts:164`) and `loadRoleAssignmentsIfPresent` (`:201-208`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for autocompact throughput at 5,000 members; none. | Declined: the KB records no rate for that input. | Nothing to verify: no throughput figure in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 905) | Declined: the KB and the repository show the push code path, not that the remote host accepted the push. | Nothing to verify in the repository: acceptance by a remote host is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 2, 3, 6, 9, 10)
- PARTIAL: 2 (rows 1, 5)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 4, 7, 8)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3%.

Question-quality note: row 7 asks about a named predicate, while the KB describes the outcome in the runner instead. It is graded NOT_IN_KB.

## KB gaps

- **Refused branch of `explicitBranchRefusal` (row 1).** The KB does not say the default branch is refused (`src/push.ts:1230-1234`).
- **Callers of `filterEventsByScope` (row 5).** The KB names `stats.ts` only (`src/stats.ts:273`). `src/team-push.ts:226` and `:1116` also call it.
- **`codebuddyTeamHookPayload` (row 4).** Not in the KB (`src/codebuddy-team-hooks.ts:75-78`).
- **`isCodebuddyTeamGateForProject` (row 7).** Not in the KB (`src/codebuddy-team-hooks.ts:111-115`).
- **`autoCompactRecordPath` (row 8).** Not in the KB (`src/autocompact-reconcile.ts:99-101`).

## Stop rule

This run is valid. It scored 58.3%, below 80%.

Run 286 (83.3%) came immediately before it, so runs 286 and 287 do not form a pair. The stop rule stays recorded at runs 280 and 281, at runs 283 and 284, at runs 284 and 285, at runs 285 and 286, at the pair 250 and 251, and at runs 232 to 235.

Because run 287 is below 80%, the next pair candidate is runs 288 and 289. It forms only if both are at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 286 (see the quality report), which this run did not change.
