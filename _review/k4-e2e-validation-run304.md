# K4 end-to-end validation, run 304

Purpose: the round after run 303 (66.7%). Runs 303 and 304 are not a pair, because run 303 is below 80%.

Method: the candidate files were chosen with `random.Random(304).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/command-shell.ts`, `src/doctor-delivery.ts`, `src/machine-id.ts`, `src/opencode-version.ts`, `src/mcp-resolved-files.ts`, `src/bundled-runtime.ts`, `src/dry-run-guard.ts`, `src/update.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 32_Module_Detail_Root_A.md:519-525 | Git Bash on Windows, else the platform shell with a warning; `{ shell: true, env }` elsewhere. | Matches `src/command-shell.ts:12-23`. | CORRECT |
| 2 | 1 | 32_Module_Detail_Root_A.md:761 | One check per gate: pass when met, warn when unanswered, fail when blocked. | Matches `src/doctor-delivery.ts:256-263`. | CORRECT |
| 3 | 1 | 33_Module_Detail_Root_B.md:603-611 | Says only that instance ids derive from the machine id. | `deriveInstanceId` combines the agent type and the last six characters of the local agent id (`src/machine-id.ts:125-127`). The answer described the wrong function. The KB was fixed in 33. | PARTIAL |
| 4 | 1 | 33_Module_Detail_Root_B.md:674 | `null` unless the scope is project and a project root is set. | Matches `src/mcp-resolved-files.ts:63-68`. The KB lacked the exact condition and is fixed in 33. | PARTIAL |
| 5 | 2 | 32_Module_Detail_Root_A.md:840 | Only `_resetShellCache` in `builtin-hooks.ts` references it. | The only caller is `src/builtin-hooks.ts:82`, inside `_resetShellCache`. | CORRECT |
| 6 | 2 | 48_Deep_Branches_Round4.md:150 | No other module calls it. | Only `src/update.ts` calls it. | CORRECT |
| 7 | 3 | 17_CLI_Behaviour_Sync_and_Setup.md:94 | No; `pull` is on the preview allowlist. | `pull` is in `DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:17`), so no refusal. | CORRECT |
| 8 | 4 | 33_Module_Detail_Root_B.md:779 | `teamai-status-report` in `openclaw-hooks.ts`. | Matches `src/openclaw-hooks.ts:58`. | CORRECT |
| 9 | 5 | 33_Module_Detail_Root_B.md:607-608 | Falls back to `os.hostname()`, then an empty string. | Matches the KB description of `src/machine-id.ts`. | CORRECT |
| 10 | 5 | 32_Module_Detail_Root_A.md:842 | Not stated what it returns when no runtime is found. | Returns `null` (`src/bundled-runtime.ts:84-88`). The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 11 | 6 | none | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 33_Module_Detail_Root_B.md:603-611 | Cannot be proven from the KB. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        7 / 12   (Q1, Q2, Q5, Q6, Q7, Q8, Q9)
PARTIAL:        2 / 12   (Q3, Q4)
INCORRECT:      0 / 12
NOT_IN_KB:      1 / 12   (Q10; KB gap, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (7 + 2) / 12 = 75.0%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (`resolveWorkbuddyNode`), `33_Module_Detail_Root_B.md` (`deriveInstanceId`, `resolvedMcpFilesPath`).
