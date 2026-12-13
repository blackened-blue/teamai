# K4 end-to-end validation, run 305

Purpose: the round after run 304 (75.0%). Runs 304 and 305 are not a pair, because run 304 is below 80%.

Method: the candidate files were chosen with `random.Random(305).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/default-drivers.ts`, `src/recall-log.ts`, `src/rebuild-wiki-index.ts`, `src/instruction-targets.ts`, `src/save-session.ts`, `src/self-improvement.ts`, `src/git-exclude-notices.ts`, `src/pid-monitor.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 32_Module_Detail_Root_A.md:676 | `shippedDriverFile` returns `<package>/drivers/<name>.yaml`. | Matches `src/default-drivers.ts:25-27`. | CORRECT |
| 2 | 1 | 34_Module_Detail_Root_C.md:57-61 | Rebuilds `router.md` and `index.md`; creates `hot.md` only if missing. | Matches `src/rebuild-wiki-index.ts:201-203` and `:252-253`. | CORRECT |
| 3 | 1 | none | Not in the KB. | `instructionHookText` joins the culture, CLAUDE.md and recall blocks (`src/instruction-targets.ts:155-158`). The KB lacked it and is fixed in 33. | NOT_IN_KB |
| 4 | 1 | 14_Uncovered_Modules_Design.md:205 | `pick` decides which failures a regression task starts from, checking the start commit is in the checkout. | Matches `src/self-improvement.ts:80-115` and `:237`. | CORRECT |
| 5 | 2 | none | Not in the KB. | Callers: `hook-handlers.ts`, `local-agent.ts`, `cursor-user-rules.ts`, `doctor-delivery.ts`, `pull.ts`. The KB lacked them and is fixed in 33. | NOT_IN_KB |
| 6 | 2 | none; closest is `noticeGitExclude` | Not in the KB under that name. | Callers: `doctor-git-exclude.ts`, `local-agent.ts`, `pull.ts`. The KB lacked them and is fixed in 33. | NOT_IN_KB |
| 7 | 3 | 33_Module_Detail_Root_B.md:144 | Yes; `isBackgroundPull` is true for `silent` or a git hook. | Matches `src/git-exclude-notices.ts:61-63`. | CORRECT |
| 8 | 4 | none | `RelatedRef` not in the KB. | The interface exists at `src/recall-log.ts:34`. The KB has no entry, and this round did not add one. | NOT_IN_KB |
| 9 | 5 | 32_Module_Detail_Root_A.md:677 | `undefined` on parse error, missing `bin`, outside the package, or non-file; unreadable manifest not covered. | All four cases return `undefined`, and an unreadable manifest hits the same `catch` (`src/default-drivers.ts:37-52`). The KB lacked the list and is fixed in 32. | PARTIAL |
| 10 | 5 | 33_Module_Detail_Root_B.md:829 | Not documented. | Returns `undefined` when the process is absent or unreadable (`src/pid-monitor.ts:168-180`). The KB lacked it and is fixed in 33. | NOT_IN_KB |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | README.md:93-94 | Cannot answer; `walkToNonShell` is not in the KB. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        4 / 12   (Q1, Q2, Q4, Q7)
PARTIAL:        1 / 12   (Q9)
INCORRECT:      0 / 12
NOT_IN_KB:      5 / 12   (Q3, Q5, Q6, Q8, Q10; KB gaps, Q8 not fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
```
E2E accuracy = (4 + 1) / 12 = 41.7%

Fixes made in this run: `33_Module_Detail_Root_B.md` (`deliversInstructionsByHook`, `instructionHookText`, `localAgentGitExcludeNotices`, `isBackgroundPull`, `getProcessComm`), `32_Module_Detail_Root_A.md` (`teamaiBin`). Not fixed: `RelatedRef` (Q8), a KB entry for `recall-log.ts` that explains the interface.
