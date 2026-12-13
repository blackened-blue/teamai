# K4 end-to-end validation, run 302

Purpose: the round after run 301 (41.7%). Runs 301 and 302 are not a pair, because run 301 is below 80%.

Method: the candidate files were chosen with `random.Random(302).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/push.ts`, `src/projects-cmd.ts`, `src/push-namespaces.ts`, `src/launch-context.ts`, `src/mr-hint.ts`, `src/default-scorers.ts`, `src/votes.ts`, `src/bridged-team-hooks.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 70_Deep_Branches_Round26.md:30 | `collectUnsafeDirtyPaths` keeps dirty paths teamai does not own. | Matches `src/push.ts:652-661`. | CORRECT |
| 2 | 1 | 33_Module_Detail_Root_B.md:868 | `projectsMembers` lists members from the teamai-reports branch. | Matches `src/projects-cmd.ts:169-180`. | CORRECT |
| 3 | 1 | 33_Module_Detail_Root_B.md:731 | Returns null for an unrecognised remote URL. | Matches `src/mr-hint.ts:165-196`. | CORRECT |
| 4 | 1 | none | Not in the KB. | `isBridgedTeamHookTool` is true when the tool has a bridge (`src/bridged-team-hooks.ts:91-93`). The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 5 | 2 | 23_Module_Index_Root_C.md:93 | No caller named. | No caller outside `votes.ts`. The KB lacked the statement and is fixed in 34. | NOT_IN_KB |
| 6 | 2 | none | Not in the KB. | The caller is `src/hook-handlers.ts`. The KB lacked it and is fixed in 33. | NOT_IN_KB |
| 7 | 3 | 33_Module_Detail_Root_B.md:910-911 | Returns false; `skills` is placeable but not nested. | Matches `src/push-namespaces.ts:100, 103-105`. | CORRECT |
| 8 | 4 | 33_Module_Detail_Root_B.md:550 | `RUN_MODE_ENV` in `src/launch-context.ts:27` holds `TEAMAI_MODE`. | Matches. | CORRECT |
| 9 | 5 | 33_Module_Detail_Root_B.md:917 | Not stated what it returns when no branch is given. | `explicitBranchRefusal` returns a refusal string for the default branch and other cases (`src/push.ts:1230-1238`). The KB did not state the no-branch result. | PARTIAL |
| 10 | 5 | 49_Deep_Branches_Round5.md:166 | Not stated for a missing file. | `readUserVotes` parses the file (`src/votes.ts:203-205`). The missing-file case is not stated in the KB. | PARTIAL |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | README.md:93 | Cannot be proven from static reading. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        5 / 12   (Q1, Q2, Q3, Q7, Q8)
PARTIAL:        2 / 12   (Q9, Q10)
INCORRECT:      0 / 12
NOT_IN_KB:      3 / 12   (Q4, Q5, Q6; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (5 + 2) / 12 = 58.3%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (`isBridgedTeamHookTool`), `33_Module_Detail_Root_B.md` (callers of `computeMrHintOutput`), `34_Module_Detail_Root_C.md` (callers of `withVotesLock`).
