# K4 end-to-end validation, run 299

Purpose: the round after run 298 (50.0%). Runs 298 and 299 are not a pair, because run 298 is below 80%.

Method: the candidate files were chosen with `random.Random(299).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/import-repo-list.ts`, `src/recall.ts`, `src/skill-recommend.ts`, `src/default-scorers.ts`, `src/agy-hook-io.ts`, `src/member-settings-report.ts`, `src/pid-monitor.ts`, `src/tool-registry.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 33_Module_Detail_Root_B.md:430 | Imports every repository in a whitelist YAML, with concurrency 3 by default. | Matches `src/import-repo-list.ts:61-70`. | CORRECT |
| 2 | 1 | 34_Module_Detail_Root_C.md:126 | Decides relevant or not from the score. | Matches `src/recall.ts:125-134`: codebase hits use one threshold, learnings use the ratio and floor. | CORRECT |
| 3 | 1 | 34_Module_Detail_Root_C.md:470-474 | Suggests unused team skills; the KB does not describe what it prints. | The KB lacked the output format. | PARTIAL |
| 4 | 1 | 32_Module_Detail_Root_A.md:145 | Parses with `AgentToolListSchema`; the KB does not say it maps. | `agyToolsFor` parses and then maps Claude tool names to agy tool names (`src/agy-hook-io.ts:53-59`). The mapping was missing and is fixed in 32. | PARTIAL |
| 5 | 2 | 33_Module_Detail_Root_B.md:684-689 | No other caller recorded. | `memberSettingRows` is called by `src/dashboard/member-settings.ts`. The KB was incomplete and is fixed in 33. | NOT_IN_KB (KB gap) |
| 6 | 2 | 33_Module_Detail_Root_B.md:820-829 | No other caller recorded. | `getProcessComm` has no caller outside `pid-monitor.ts`. The KB lacked the statement and is fixed in 33. | NOT_IN_KB |
| 7 | 3 | 32_Module_Detail_Root_A.md:692-699 | Not recorded whether `isName` accepts unknown names. | `isName` returns true only for names in `NAMES` (`src/default-scorers.ts:42-44`). The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 8 | 4 | 34_Module_Detail_Root_C.md:128 | Defined at `src/recall.ts:105`; value 4.0. | Matches `src/recall.ts:105`. | CORRECT |
| 9 | 5 | 32_Module_Detail_Root_A.md:143 | Returns a payload or `null`; the events that produce `null` are not stated. | `null` only for `prompt-submit` with `invocationNum > 0` (`src/agy-hook-io.ts:92-104`). The KB lacked it and is fixed in 32. | PARTIAL |
| 10 | 5 | 34_Module_Detail_Root_C.md:618 | Returns `undefined`. | Matches the `toolOf` type in `src/tool-registry.ts:69`. | CORRECT |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | README.md:93 | Cannot be proven from the repository; no Windows run. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        4 / 12   (Q1, Q2, Q8, Q10)
PARTIAL:        3 / 12   (Q3, Q4, Q9)
INCORRECT:      0 / 12
NOT_IN_KB:      3 / 12   (Q5, Q6, Q7; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (4 + 3) / 12 = 58.3%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (`agyHookPayload` nulls, `agyToolsFor` mapping, `isName`), `33_Module_Detail_Root_B.md` (callers of `memberSettingRows` and `getProcessComm`).
