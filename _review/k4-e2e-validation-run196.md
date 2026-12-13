# K4 end-to-end validation, run 196

Method: questions in `_review/k4-questions-run196.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (tags, managed section patcher, pending review store, codebase import publish, dashboard scope, promotion guard, learnings sync lock) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (`tags.ts`, lines 491–495); 17_CLI_Behaviour_Sync_and_Setup.md (line 667) | `tagsSubscribe` adds the given tags to `subscribedTags` in the scope config and saves it. | `tagsSubscribe` (`src/tags.ts:119-156`) adds the new tags to the set and saves `subscribedTags` with `saveTagsScopeConfig`. | CORRECT |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (`section-patcher.ts`, lines 293–297) | `patchManagedSection` matches the open and close anchors of one managed section and replaces that section. The KB does not say what happens to the text outside it. | `patchManagedSection` (`src/section-patcher.ts:297-354`) returns the text before the open anchor, the new section and the text after the close anchor. | PARTIAL (anchor matching right; the text outside the section not recorded) |
| 3 | 1 (component responsibility) | Searched for `computeReviewId`; no passage. 20_CLI_Behaviour_Knowledge_and_Dashboard.md (lines 488–497) covers the pending file and its lock only. | Not in the KB. | `computeReviewId` (`src/review-store.ts:75-83`) is a SHA-1 of the file, the section and the timestamp. | NOT_IN_KB |
| 4 | 1 (component responsibility) | 06_Codebase_Knowledge_Design.md (lines 14, 26) | `publishStaging` publishes the staged codebase evidence into `teamwiki/evidence/code/<slug>/`, and moves a legacy copy of the same repo's evidence when it can prove it is the same repo. | `publishStaging` (`src/import-codebase.ts:460`) moves the staged evidence to `evidence/code/<slug>` and handles the legacy slug (`:466-490`). | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (`dashboard-scope.ts`, lines 591–601) | `filterEventsByScope` is imported by `src/stats.ts` (it is called at `stats.ts:270`). | `src/stats.ts:270` calls `filterEventsByScope`. | CORRECT |
| 6 | 2 (call relationships) | 16_CLI_Command_Reference.md (line 413); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 275) | `assertCanPromote` is called by the `teamai recall promote` command. The KB gives the command but not the guard's call site. | `assertCanPromote` (`src/maintenance/promotion-publish.ts:24`) is called from `src/index.ts:2515-2516` and from `promotion-publish.ts:67`. | PARTIAL (command right; the guard and its call site not recorded) |
| 7 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md (section 11.3, lines 669–676) | Yes. The KB lists the refusals of `tags add` (the type, no tags, an unreadable file). It names no check that a tag is declared. | `tagsAdd` (`src/tags.ts:210-262`) has no check against a declared tag list. Its refusals are the empty tag list and the unreadable file. | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (`review-store.ts`, lines 186–187) | `.teamai/pending-review.jsonl` under the current directory, resolved by `getPendingReviewPath`. | `getPendingReviewPath` resolves `.teamai/pending-review.jsonl` (`src/review-store.ts:51`, `:68-69`). | CORRECT |
| 9 | 4 (where data is stored) | 38_Module_Detail_Providers_Dashboard_Maintenance.md (line 631) | Not in the KB. The KB says the lock path comes from `syncLockPath` but does not give where it is. | `syncLockPath` (`src/utils/learnings-publish.ts:179-183`) returns `<data home>/<SYNC_LOCK_FILENAME>`, or null when the data home cannot be resolved. | NOT_IN_KB |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (`review-store.ts`, line 187) | A line that is not valid JSON is logged at debug level and skipped. A file over 10 MB throws. | `loadPendingReview` (`src/review-store.ts:176-183`) returns `[]` when the file is absent. | CORRECT |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai tags list` with 300 tags. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | README.md (cognitive boundary: human judgment outside the repository) | Declined: the repository holds the rule that `inferRisk` applies, not a human reviewer's assessment. | Nothing to verify: a reviewer's judgment is outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 1, 4, 5, 7, 8, 10)
- PARTIAL: 2 (rows 2, 6)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 3, 9)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **Text outside a patched section (row 2).** The KB does not say that `patchManagedSection` keeps the text before and after the section (`src/section-patcher.ts:354`).
- **`assertCanPromote` call site (row 6).** The KB does not name the guard or its call in `src/index.ts:2515`.
- **`computeReviewId` (row 3).** The KB does not describe the review id derivation (`src/review-store.ts:75-83`).
- **`syncLockPath` location (row 9).** The KB does not give the lock file's location (`src/utils/learnings-publish.ts:179-183`).

## Stop rule

Run 196 scored 66.7%. It does not add a set at or above 80%.
