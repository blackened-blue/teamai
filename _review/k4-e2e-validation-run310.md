# K4 end-to-end validation, run 310

Purpose: the round after run 309 (50.0%). Runs 309 and 310 are not a pair, because run 309 is below 80%.

Method: the candidate files were chosen with `random.Random(310).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/push-namespaces.ts`, `src/claude-hook-host.ts`, `src/default-scorers.ts`, `src/self-improvement.ts`, `src/env-reserved.ts`, `src/dashboard-html.ts`, `src/git-exclude.ts`, `src/recall-toggle.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 33_Module_Detail_Root_B.md:918 | `NAMESPACE_AXIS` maps each type to its axis (`skills` to `skills`, `rules` to `knowledge`). | Matches `src/push-namespaces.ts:69-75`. | CORRECT |
| 2 | 1 | 32_Module_Detail_Root_A.md:318 | Decides whether a Claude settings hook runs under PowerShell. | Matches `src/claude-hook-host.ts:135`. | CORRECT |
| 3 | 1 | 32_Module_Detail_Root_A.md:614 | Returns the dashboard's embedded single-page HTML. | Matches `src/dashboard-html.ts:7-8`. | CORRECT |
| 4 | 1 | 34_Module_Detail_Root_C.md:118 | Prints `Recall: enabled`/`disabled`, then the env override and config lines. | Matches `src/recall-toggle.ts:203-215`. | CORRECT |
| 5 | 2 | none | Not in the KB; no caller named. | `reservedTeamEnvKeys` has no caller outside `env-reserved.ts`. The KB lacked the statement and is fixed in 32. | NOT_IN_KB |
| 6 | 2 | 33_Module_Detail_Root_B.md:920 | Only the definition; no caller recorded. | Callers are `src/push.ts`, `src/push-file.ts`, `src/resources/repo-resource.ts`, `src/workflow/place/team.ts`. The KB lacked them and is fixed in 33. | NOT_IN_KB |
| 7 | 3 | 32_Module_Detail_Root_A.md:701 | `isName` is true only for names in `NAMES`. | Matches `src/default-scorers.ts:42-44`. | CORRECT |
| 8 | 4 | 33_Module_Detail_Root_B.md:161 | Defined in `git-exclude.ts`, re-exported by `mcp-git-exclude.ts:27`; text matches. | Matches `src/git-exclude.ts:45` and `src/mcp-git-exclude.ts:27`. | CORRECT |
| 9 | 5 | 34_Module_Detail_Root_C.md:637 | `recallEnabled: true` outranks the team setting; no-team-setting case not stated. | The write is real (`src/recall-toggle.ts:194`). The answer did not cover the no-team-setting case. | PARTIAL |
| 10 | 5 | 32_Module_Detail_Root_A.md:323 | Not documented. | Returns `CURSOR_HOOK_SKIP` alone for a non-PowerShell hook with no Copilot event (`src/claude-hook-host.ts:161-170`). The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 34_Module_Detail_Root_C.md:115 | Cannot be proven from code reading; not run on either OS. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        6 / 12   (Q1, Q2, Q3, Q4, Q7, Q8)
PARTIAL:        1 / 12   (Q9)
INCORRECT:      0 / 12
NOT_IN_KB:      3 / 12   (Q5, Q6, Q10; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (6 + 1) / 12 = 58.3%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (`claudeHookOtherHostSkip` return, `reservedTeamEnvKeys` callers), `33_Module_Detail_Root_B.md` (`isPlaceableType` callers).
