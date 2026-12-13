# K4 end-to-end validation, run 298

Purpose: the round after run 297 (58.3%). Runs 297 and 298 are not a pair, because run 297 is below 80%.

Method: the candidate files were chosen with `random.Random(298).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/doctor-agent-models.ts`, `src/push-namespaces.ts`, `src/score-verbs.ts`, `src/post-pull.ts`, `src/default-drivers.ts`, `src/roles-cmd.ts`, `src/default-driver.ts`, `src/hook-dispatch.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 32_Module_Detail_Root_A.md:743 | `heldAgentNames` collects agents whose model cannot be resolved for a tool. | Matches `src/doctor-agent-models.ts:95-104`. | CORRECT |
| 2 | 1 | none | Not in the KB. | `isNestedPlaceableType` returns membership in `NESTED_PLACEABLE_TYPES` (`src/push-namespaces.ts:103-105`). The KB lacked it and is fixed in 33. | NOT_IN_KB |
| 3 | 1 | 33_Module_Detail_Root_B.md:842 | `COLD_PULL_WORST_CASE_MS = 25_000`; only a test reads it. | Matches `src/post-pull.ts:40`; the only reader is `src/__tests__/post-pull.test.ts:82`. | CORRECT |
| 4 | 1 | 32_Module_Detail_Root_A.md:675 | Reads the `package.json` bin entry; the success value is not stated. | Returns the bin entry path after the checks (`src/default-drivers.ts:37-47`). The KB lacked the success value. | PARTIAL |
| 5 | 2 | 34_Module_Detail_Root_C.md:218 | No other caller recorded. | No module outside `roles-cmd.ts` calls `effectiveRoles`. The KB lacked the statement and is fixed in 34. | NOT_IN_KB |
| 6 | 2 | 32_Module_Detail_Root_A.md:662 | No caller of `drivesHere` recorded. | Its caller is `src/workflow-commands.ts`. The KB was incomplete and is fixed in 32. | NOT_IN_KB (KB gap) |
| 7 | 3 | 22_Module_Index_Root_B.md:100 | Return logic not recorded. | `isPlaceableType` is `PLACEABLE_TYPES.some(...)` (`src/push-namespaces.ts:59-61`). The KB lacked it and is fixed in 33. | NOT_IN_KB |
| 8 | 4 | 64_Deep_Branches_Round20.md:114 | Definition file not recorded. | Defined at `src/push-namespaces.ts:41`. The KB lacked the location. | PARTIAL |
| 9 | 5 | 33_Module_Detail_Root_B.md:843 | Any error is logged as skipped; the timeout case not described. | On timeout the child is detached, logged as orphaned, and the function returns without error (`src/post-pull.ts:190-204`). The KB lacked this and is fixed in 33. | PARTIAL |
| 10 | 5 | 34_Module_Detail_Root_C.md:815 | Prints effective roles as JSON; `none` source; exact output for no roles not recorded. | With `--json` it prints the effective roles as JSON, with source `none` when nothing is assigned; without it, it prints the manifest roles (`src/roles-cmd.ts:216-240`). The KB did not record this split. | PARTIAL |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | README.md:94 | Cannot be proven; the 25 s constant is test-only. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        2 / 12   (Q1, Q3)
PARTIAL:        4 / 12   (Q4, Q8, Q9, Q10)
INCORRECT:      0 / 12
NOT_IN_KB:      4 / 12   (Q2, Q5, Q6, Q7; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (2 + 4) / 12 = 50.0%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (callers of `drivesHere`), `33_Module_Detail_Root_B.md` (`isPlaceableType`, `isNestedPlaceableType`, the timeout branch of `runPostPull`), `34_Module_Detail_Root_C.md` (callers of `effectiveRoles`).
