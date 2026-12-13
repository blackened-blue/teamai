# K4 end-to-end validation, run 238

Purpose: a fresh confirmation round after run 237.

Method: the candidate files were chosen by a fixed seed (`random.seed(238)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run238.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 48_Deep_Branches_Round4.md (line 150) | The KB says `doUpdate` calls `resolveNpmCommand()` for the install. It does not say what the function resolves. | `resolveNpmCommand` (`src/update.ts:116-135`) picks the npm command next to the running `node`, including bundled runtimes. | PARTIAL (the call site is in the KB; the resolution is not) |
| 2 | 1 (component responsibility) | 06_Codebase_Knowledge_Design.md (line 54) | `importCmd` dispatches to `ImportFromRepo.start`, `ImportLearnings.startRules`, and the iWiki and MR paths. | `importCmd` (`src/import.ts:96`). | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 620) | `isSafeNamespaceSegment` rejects an empty segment, an unsafe character, a trailing dot or space, and a Windows device name. | `isSafeNamespaceSegment` (`src/manifest-schema.ts:57-62`). | CORRECT |
| 4 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 69); 34_Module_Detail_Root_C.md (lines 469–473) | `displayRecommendations` shows the team skills a member has not tried yet, from usage history. | `skill-recommend.ts` holds `getRecommendations` and `displayRecommendations`. | CORRECT |
| 5 | 2 (call relationships) | 14_Uncovered_Modules_Design.md (line 105) | `recordCheckoutRole` is called from `src/workflow/place/clone.ts` and `src/workflow/place/role-copy.ts`. | Calls: `src/workflow/place/clone.ts:681`, `src/workflow/place/role-copy.ts:358`. | CORRECT |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (lines 372–378) | `reconcileCoAuthorForConfig` is called from `pull.ts`. | Call: `src/pull.ts:5184`. | CORRECT |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 620) | No: a segment ending in a dot is rejected, so `..` is refused. | `isSafeNamespaceSegment` (`src/manifest-schema.ts:57-62`) with `TRAILING_DOT_OR_SPACE`. | CORRECT |
| 8 | 4 (where data is stored) | 14_Uncovered_Modules_Design.md (lines 102–105) | The role of a checkout is recorded per copy in `checkout-roles.json`. | `recordCheckoutRole` (`src/checkout-roles.ts:59-68`). | CORRECT |
| 9 | 4 (where data is stored) | Searched the KB for `coAuthorLocalSettingsFiles`; only the module index row names it. | Not in the KB. | `coAuthorLocalSettingsFiles` is in `src/coauthor-reconcile.ts`. The KB does not describe the files it lists. | NOT_IN_KB |
| 10 | 5 (error or failure) | 09_Sessions_and_Scoring_Design.md (lines 50, 89) | The KB names `scoreCommand` and its entry, but not what it does without a scorer. | `scoreCommand` (`src/score-commands.ts:252-255`) takes a drain route when no scorer is given and no other option is set. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai recommend` timing with 2,000 skills; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 32_Module_Detail_Root_A.md (lines 367–376) | Declined: the repository shows the splice and write rules, not whether a commit received the trailer. | Nothing to verify in the repository: a commit's content is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 2, 3, 4, 5, 6, 7, 8)
- PARTIAL: 1 (row 1)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 9, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **What `resolveNpmCommand` resolves (row 1).** The KB names the call site only (`src/update.ts:116-135`).
- **`coAuthorLocalSettingsFiles` (row 9).** Not in the KB (`src/coauthor-reconcile.ts`).
- **`scoreCommand` without a scorer (row 10).** Not in the KB. The drain route is at `src/score-commands.ts:252-255`.

## Stop rule

This run is valid. It scored 75.0%, below 80%. The stop rule remains recorded as met at runs 232 to 235 (same session, not independent). Run 238 breaks the run of 80% sets, so it does not extend it.

Open from earlier runs, not fixed: the backlog from runs 218 to 237 (see the quality report), which this run did not change.
