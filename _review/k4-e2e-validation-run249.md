# K4 end-to-end validation, run 249

Purpose: a fresh confirmation round after run 248.

Method: the candidate files were chosen by a fixed seed (`random.seed(249)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run249.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 106); 23_Module_Index_Root_C.md (line 34) | `readRecallQuality` reads the per-session recall signal (hit count, top score) that the Stop hook uses. | `readRecallQuality` (`src/recall-quality.ts:151`) reads the session cache and returns `null` when no hits or misses were recorded (`:156`). | CORRECT |
| 2 | 1 (component responsibility) | Searched the KB for `classifyTreePath`; no passage. | The KB does not describe `classifyTreePath`. | `classifyTreePath` (`src/resource-relations.ts:95-101`) maps a tree path to a resource kind by prefix, or `null`. | NOT_IN_KB |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 122) | `deliveredOwnerElsewhere` names the owner block `delivered/<partition id>`, so projects that share a tool home keep their own lines. It returns the owner name; it checks nothing. | `deliveredOwnerElsewhere` (`src/git-exclude-delivered.ts:133-135`) returns `partitionOwner(...)` for `delivered/<partition id>`. | CORRECT (premise narrowed from the KB: it returns an owner, it does not check) |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 227) | `loadRolesManifest` reads `<repo>/manifest/roles.yaml`. An absent file throws `RolesManifestNotFoundError`. | `loadRolesManifest` (`src/roles.ts:145-146`) reads `manifest/roles.yaml`. | CORRECT |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 250) | `saveScopeSelection` is called by `src/projects-cmd.ts:156` and `src/roles-cmd.ts:333`. | Callers: `src/projects-cmd.ts:156`, `src/roles-cmd.ts:333`, and `src/dashboard/distribution.ts:235, 241`. | PARTIAL (the KB names two callers; the dashboard caller is missing) |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 133) | `createDeliveryRecorder` is called from init (`src/init.ts:1943`). | Callers: `src/init.ts:1943`, `src/init.ts:3050`, `src/uninstall.ts:2862`, `src/pull.ts:3828`. | PARTIAL (the KB names one caller; three more exist) |
| 7 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md (line 514) | No. `excludeRemove` removes only names that are on the list. A name that is not listed gets the message `None of those were excluded.`, exit 0. | `excludeRemove` (`src/exclude.ts:80-103`) filters the names through the existing set; names that were not there are never removed. | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 194) | `getPendingReviewPath` resolves `.teamai/pending-review.jsonl` under the working directory. | `getPendingReviewPath` (`src/review-store.ts:68-70`) joins the cwd with `PENDING_REVIEW_PATH`. | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 161) | Nothing is read. `RESOURCE_RELATIONS` is a constant list: `MAPS_TO`, `REFERENCES`, `SUPERSEDES`, `CONFLICTS_WITH`. | `RESOURCE_RELATIONS` (`src/resource-relations.ts:25`) is a hard-coded `as const` array. | CORRECT (premise narrowed: a constant, not loaded data) |
| 10 | 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md (lines 81, 97) | A name that is not in the team repo is skipped with the warning `Not found (skipping): <names>`. If nothing is left, the command prints `No matching resources found to remove`. | `src/remove.ts:240` warns `Not found (skipping)`; `:253` prints `No matching resources found to remove`. | CORRECT (premise narrowed: "not installed" is "not found in the team repo") |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai exclude add` timing with 100,000 entries; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 122) | Declined: the repository shows the rules for roles, not whether a member's machine applied them. | Nothing to verify in the repository: applying roles on a machine is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 3, 4, 7, 8, 9, 10)
- PARTIAL: 2 (rows 5, 6)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 2)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **`classifyTreePath` (row 2).** The KB does not describe it (`src/resource-relations.ts:95-101`).
- **Callers of `saveScopeSelection` (row 5).** The KB names `projects-cmd.ts` and `roles-cmd.ts`. The dashboard caller, `src/dashboard/distribution.ts:235, 241`, is missing.
- **Callers of `createDeliveryRecorder` (row 6).** The KB names only `init.ts:1943`. The other callers are `src/init.ts:3050`, `src/uninstall.ts:2862` and `src/pull.ts:3828`.

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 248 (75.0%) came immediately before it. No consecutive pair at or above 80% exists after run 246.

The stop rule remains recorded as met at runs 232 to 235. A new consecutive pair needs runs 250 and 251 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 248 (see the quality report), which this run did not change.
