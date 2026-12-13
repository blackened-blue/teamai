# K4 end-to-end validation, run 295

Purpose: the round after run 294 (66.7%). Runs 294 and 295 are not a pair, because run 294 is below 80%.

Method: the candidate files were chosen with `random.Random(295).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. It was told not to grep `_review/`, but the tool cannot enforce that, so the answers are not fully independent.

Chosen files: `src/workflow-drive.ts`, `src/git-exclude-notices.ts`, `src/viz-render.ts`, `src/skill-directory.ts`, `src/models-cmd.ts`, `src/hook-dispatch.ts`, `src/uninstall.ts`, `src/recall-toggle.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 34_Module_Detail_Root_C.md:764 | `driveRun` drives a run by named driver or an opened one, disposing the named one afterward. | Matches `src/workflow-drive.ts:19-31`. | CORRECT |
| 2 | 1 | 33_Module_Detail_Root_B.md:145 | `readGitExcludeNotices` reads without a lock and returns the owner's slice. | Matches `src/git-exclude-notices.ts:98-102`. | CORRECT |
| 3 | 1 | 34_Module_Detail_Root_C.md:441-442 | `findSkillDirectoryBlock` returns null or the reason delivery is blocked. | Matches the module's contract (`src/skill-directory.ts:21`). | CORRECT |
| 4 | 1 | 34_Module_Detail_Root_C.md:699 | `renderReport` renders the standalone HTML report string with no I/O. | Matches `src/viz-render.ts:824`. | CORRECT |
| 5 | 2 | 34_Module_Detail_Root_C.md:439, 444 | No caller named. | The caller is `uninstall.ts:824`. The KB named only the import. The KB was incomplete and is fixed in 34. | NOT_IN_KB (KB defect) |
| 6 | 2 | 33_Module_Detail_Root_B.md:144, 150-153 | No caller of `isBackgroundPull` named. | Callers are in `pull.ts:4316, :4325, :4584`. The KB was incomplete and is fixed in 33. | NOT_IN_KB (KB defect) |
| 7 | 3 | 33_Module_Detail_Root_B.md:144 | Yes; `silent` false with `gitHook` true counts as background. | Matches `src/git-exclude-notices.ts:61-63`. | CORRECT |
| 8 | 4 | 33_Module_Detail_Root_B.md:282 | `CURSOR_HOOK_CONTEXT_LIMIT` is `10_000` in `src/hook-dispatch.ts:74`. | Matches. | CORRECT |
| 9 | 5 | 20_CLI_Behaviour_Knowledge_and_Dashboard.md:248 | `recallStatus` writes nothing; the KB does not say what it prints when recall was never set. | Prints `Recall: disabled` when not enabled (`src/recall-toggle.ts:203-215`). The KB lacks this. | PARTIAL |
| 10 | 5 | 49_Deep_Branches_Round5.md:102 | Returns a count; the KB does not state the value when nothing exists. | Returns `removed`, which starts at 0 (`src/recall-toggle.ts:30-74`), so 0. The KB lacks this. | PARTIAL |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | README.md:93 | Cannot be proven from the repository; the KB does not show a real home run or Windows runtime. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        6 / 12   (Q1, Q2, Q3, Q4, Q7, Q8)
PARTIAL:        2 / 12   (Q9, Q10)
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q5, Q6; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (6 + 2) / 12 = 66.7%
```

Fixes made in this run: `33_Module_Detail_Root_B.md` (callers of `isBackgroundPull`), `34_Module_Detail_Root_C.md` (caller of `describeSkillDirectoryBlock`).
