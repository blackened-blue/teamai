# K4 end-to-end validation, run 303

Purpose: the round after run 302 (58.3%). Runs 302 and 303 are not a pair, because run 302 is below 80%.

Method: the candidate files were chosen with `random.Random(303).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/bootstrap.ts`, `src/enrich-with-ai.ts`, `src/tags.ts`, `src/default-workflows.ts`, `src/code-knowledge-recall.ts`, `src/read-only.ts`, `src/roles-cmd.ts`, `src/env-reserved.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 32_Module_Detail_Root_A.md:883 | Groups non-relation facts by top-level directory. | Matches `src/enrich-with-ai.ts:123-135`. | CORRECT |
| 2 | 1 | 17_CLI_Behaviour_Sync_and_Setup.md:664-667 | Saves `subscribedTags` and resets `lastPullRev` to null. | Matches `src/tags.ts:146-155` and `src/tags.ts:30-50`. | CORRECT |
| 3 | 1 | 32_Module_Detail_Root_A.md:392 | Builds source anchors; output format not detailed. | The KB lacked the output format. | PARTIAL |
| 4 | 1 | 32_Module_Detail_Root_A.md:947 | Returns `null` when no key is reserved. | Matches `src/env-reserved.ts:50`. | CORRECT |
| 5 | 2 | 34_Module_Detail_Root_C.md:50 | Names `pkg/commands.ts` and several import sites; says about ten callers exist but does not list all. | Real callers include `hook-handlers.ts` (comment only, not a call), `import-from-mr.ts:414`, and the rest. The KB list was incomplete and is fixed in 34. | PARTIAL |
| 6 | 2 | 32_Module_Detail_Root_A.md:946-949 | No caller named outside the file. | Callers are `doctor-delivery.ts`, `env-advisories.ts`, `env-commands.ts`, `env-listing.ts`, `env-resolution.ts`, `mcp-reconcile.ts`, `resources/env.ts`. The KB lacked them and is fixed in 32. | NOT_IN_KB |
| 7 | 3 | 32_Module_Detail_Root_A.md:946 | Implied membership, case-insensitive, with prefix and marker rules. | Matches `src/env-reserved.ts:25-30`. The answer gives the rules but not as a plain membership test. | PARTIAL |
| 8 | 4 | 32_Module_Detail_Root_A.md:945 | Defined at `src/env-reserved.ts:17-23` with shell and folder names. | Matches. | CORRECT |
| 9 | 5 | 34_Module_Detail_Root_C.md:49 | Throws an `Error` naming the operation for `http`; other kinds pass. | Matches `src/read-only.ts:10-16`. | CORRECT |
| 10 | 5 | 32_Module_Detail_Root_A.md:207-219 | Not stated. | `previewSelfBootstrap` returns `null` when there is no pending bootstrap or no plan (`src/bootstrap.ts:229-248`). The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | README.md:93 | Cannot be proven from the KB. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        5 / 12   (Q1, Q2, Q4, Q8, Q9)
PARTIAL:        3 / 12   (Q3, Q5, Q7)
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q6, Q10; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (5 + 3) / 12 = 66.7%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (callers of `isReservedTeamEnvKey`, `previewSelfBootstrap`), `34_Module_Detail_Root_C.md` (callers of `assertNotReadOnly`).
