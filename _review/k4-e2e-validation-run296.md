# K4 end-to-end validation, run 296

Purpose: the round after run 295 (66.7%). Runs 295 and 296 are not a pair, because run 295 is below 80%.

Method: the candidate files were chosen with `random.Random(296).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/cli-int.ts`, `src/env-exec.ts`, `src/import.ts`, `src/opencode-version.ts`, `src/session-owners.ts`, `src/builtin-hooks.ts`, `src/save-session.ts`, `src/recall-adoption.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 32_Module_Detail_Root_A.md:328-329 | Throws `<name> must be an integer >= <min>` or a range message. | Matches `src/cli-int.ts:7-16`. | CORRECT |
| 2 | 1 | 32_Module_Detail_Root_A.md:916-920 | `envExec` runs the command after `--` with the env overlay and signal policy. | Matches `src/env-exec.ts:87`. | CORRECT |
| 3 | 1 | 33_Module_Detail_Root_B.md:355 | Lists six source options. | `importCmd` also reads `--from-claude` (`src/import.ts:280-288`), which the answer omits. | PARTIAL |
| 4 | 1 | 39_Module_Detail_Session_Flow_Pkg.md:1170 | `~/.teamai/dashboard/reported-<name>.json`. | Matches `src/session-owners.ts:41-43`. | CORRECT |
| 5 | 2 | 21_Module_Index_Root_A.md:91 | No caller named; only the export. | Callers are `src/workflow/drivers/local/local-driver.ts:1502, :1577`. The KB was incomplete and is fixed in 32. | NOT_IN_KB (KB defect) |
| 6 | 2 | 32_Module_Detail_Root_A.md:248 | No caller named. | The function has 11 callers, including `doctor.ts`, `hook-dispatch-cli.ts`, `hook-handlers.ts`, and the hook installers. The KB was incomplete and is fixed in 32. | NOT_IN_KB (KB defect) |
| 7 | 3 | 81_Deep_Branches_Round37.md:33 | True only when `channelsOf(tool).hooks.shell === 'bundled'`. The KB does not list those tools. | Matches `src/builtin-hooks.ts:50-52`. The answer is right; the KB does not say which tools have a bundled shell. | PARTIAL |
| 8 | 4 | 32_Module_Detail_Root_A.md:252 | `'.teamai/bin'`. | Matches `src/builtin-hooks.ts:39`. | CORRECT |
| 9 | 5 | 33_Module_Detail_Root_B.md:788-789 | Returns 2 (V2) when the binary prints nothing or exits non-zero. | Matches the code comment in `src/opencode-version.ts:3-9`. | CORRECT |
| 10 | 5 | 34_Module_Detail_Root_C.md:238-239 | Reads the session id from the option, environment, or the most recent session; otherwise prints the error and exits 1. | Matches `src/save-session.ts:58-69`. | CORRECT |
| 11 | 6 | README.md:93-94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | README.md:93 | Cannot be proven from the KB; the answer says so. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        6 / 12   (Q1, Q2, Q4, Q8, Q9, Q10)
PARTIAL:        2 / 12   (Q3, Q7)
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q5, Q6; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (6 + 2) / 12 = 66.7%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (callers of `resolveCliEntry` and `commandSignalPolicy`), `33_Module_Detail_Root_B.md` (the source precedence of `importCmd`).
