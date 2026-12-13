# K4 end-to-end validation, run 228

Purpose: a fresh confirmation round after run 227.

Method: the candidate files were chosen by a fixed seed (`random.seed(228)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run228.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 78); 34_Module_Detail_Root_C.md (line 564) | `judgeTeamaiOnlyFiles` judges each delivered file as teamai-only, mixed, tracked or unknown in git. | `judgeTeamaiOnlyFiles` (`src/teamai-only-files.ts:52-57`). | CORRECT |
| 2 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 53) | `patchManagedSection` patches one anchored managed section of a Markdown file, by merging the patch into its body. | `patchManagedSection` (`src/section-patcher.ts:297`). | CORRECT |
| 3 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 83); 32_Module_Detail_Root_A.md (line 794) | `scorerNotes` gives doctor notes on scoring in this scope: isolation, session judging policy, and whether judge tools can run each scorer. | `scorerNotes` (`src/doctor-scorers.ts:98`). | CORRECT |
| 4 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 31) | `creditAdoptedDocs` credits a recalled doc as adopted when the session that ran the recall opens it within 24 hours, and turns the credit into votes. | `creditAdoptedDocs` (`src/recall-adoption.ts:346-348`). | CORRECT |
| 5 | 2 (call relationships) | 62_Deep_Branches_Round18.md (line 134) | `runMigration` is called by `maybeMigrate` in `migrate.ts`. | Called at `src/migrate.ts:581` only, inside `maybeMigrate`. | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (lines 57–58) | `rebuildWikiIndex` is called by `import-from-mr.ts` and `import-codebase.ts`. | Called at `src/import-from-mr.ts:345` and `src/import-codebase.ts:692`. | CORRECT |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 946); 34_Module_Detail_Root_C.md (line 409) | The KB says `skillShow` resolves the team repo's skill first, then namespace skills. It does not say what happens when no skill matches. | `skillShow` resolution is at `src/skill-cmd.ts:52-59`; the not-found branch was not traced in this run. | NOT_IN_KB |
| 8 | 4 (where data is stored) | Searched the KB for `opencodeV1Leftovers`; no match. | Not in the KB. | `opencodeV1Leftovers` (`src/teamai-only-files.ts:199-207`) looks at the OpenCode server entries and instruction entries from v1. | NOT_IN_KB |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 702–706) | The question assumes `planMigration` records its plan. The KB says it returns the plan, or `null` when no anchors resolve, and that a dry run adopts no partition. | `planMigration` (`src/migrate.ts:202-212`) returns the plan to its caller. | CORRECT (premise corrected from the KB) |
| 10 | 5 (error or failure) | Searched the KB for `formatCheckResult`; no match. | Not in the KB. | `formatCheckResult` (`src/doctor.ts:1167-1172`) prints `✔` for a pass, `⚠` or `✖` for a warning or failure, and the fix line when one exists. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai doctor` timing with 3,000 resource files; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (lines 73–76) | Declined: the repository shows the adoption rule, not what the AI tool used. | Nothing to verify in the repository: tool use is a runtime fact of the member's tool. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 5, 6, 9)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 7, 8, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Not-found branch of `skillShow` (row 7).** The KB does not say what happens when no skill matches (`src/skill-cmd.ts:52-59`).
- **`opencodeV1Leftovers` (row 8).** Not in the KB. It reads the OpenCode v1 server entries and instruction entries (`src/teamai-only-files.ts:199-207`). Its caller is `src/doctor-delivery.ts:3103`.
- **`formatCheckResult` (row 10).** Not in the KB (`src/doctor.ts:1167-1172`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. The rule was recorded as met at runs 220 and 221. Runs 222 to 228 are all below 80%, so the recorded pair has not held in the seven rounds since.

Open from earlier runs, not fixed: the backlog from runs 218 to 227 (see the quality report), which this run did not change.
