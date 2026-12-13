# K4 end-to-end validation, run 300

Purpose: the round after run 299 (58.3%). Runs 299 and 300 are not a pair, because run 299 is below 80%.

Method: the candidate files were chosen with `random.Random(300).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/resource-namespaces.ts`, `src/import-mr.ts`, `src/import-from-repo.ts`, `src/agent-observation.ts`, `src/openclaw-home.ts`, `src/post-pull.ts`, `src/webhook.ts`, `src/locate.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 34_Module_Detail_Root_C.md:151 | `usesMemberFilters` is true when the config has no `stepRole`. | Matches `src/resource-namespaces.ts:46-48`. | CORRECT |
| 2 | 1 | 22_Module_Index_Root_B.md:50 | Not documented. | `extractRepoUrlFromMrUrl` maps a GitHub PR URL to its repo URL (`src/import-mr.ts:178-181`). The KB lacked it and is fixed in 33. | NOT_IN_KB |
| 3 | 1 | 33_Module_Detail_Root_B.md:767 | Uses `OPENCLAW_CONFIG_PATH` if set (trimmed, made absolute), else `<stateDir>/openclaw.json`. | Matches `src/openclaw-home.ts:49-57`. | CORRECT |
| 4 | 1 | 33_Module_Detail_Root_B.md:596 | Builds the delivery place from team `toolPaths` and member `toolRoots` (default `{}`), plus the scope. | Matches `src/locate.ts:60-62`. | CORRECT |
| 5 | 2 | 73_Deep_Branches_Round29.md:38 | `src/projects.ts` (lines 297-301). | Caller is `src/projects.ts:301`. | CORRECT |
| 6 | 2 | 34_Module_Detail_Root_C.md:744 | `hook-handlers.ts` and `index.ts`. | Matches the callers found by search (`src/hook-handlers.ts`, `src/index.ts`). | CORRECT |
| 7 | 3 | 34_Module_Detail_Root_C.md:151 | Yes; true when there is no `stepRole`. | Matches `src/resource-namespaces.ts:47`. | CORRECT |
| 8 | 4 | 33_Module_Detail_Root_B.md:766 | Defined at `src/openclaw-home.ts:38` as `teamai-team-hooks`. | Matches. | CORRECT |
| 9 | 5 | 22_Module_Index_Root_B.md:50 | Not documented. | `formatMrThreads` returns an empty string when there are no threads (`src/import-mr.ts:147` join). The KB lacked it and is fixed in 33. | NOT_IN_KB |
| 10 | 5 | 34_Module_Detail_Root_C.md:743 | Logs `No webhook endpoints configured.`, sends nothing, returns with exit 0. | Matches `src/webhook.ts:177-186`. | CORRECT |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | README.md:93 | Cannot be proven from the repository; no Windows run. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        8 / 12   (Q1, Q3, Q4, Q5, Q6, Q7, Q8, Q10)
PARTIAL:        0 / 12
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q2, Q9; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (8 + 0) / 12 = 66.7%
```

Fixes made in this run: `33_Module_Detail_Root_B.md` (`extractRepoUrlFromMrUrl` and the empty result of `formatMrThreads`).
