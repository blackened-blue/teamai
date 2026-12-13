# K4 end-to-end validation, run 312

Purpose: the round after run 311 (66.7%). Runs 311 and 312 are not a pair, because run 311 is below 80%.

Method: the candidate files were chosen with `random.Random(312).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/script-commands.ts`, `src/contribute.ts`, `src/section-patcher.ts`, `src/init.ts`, `src/bootstrap.ts`, `src/status.ts`, `src/hook-handlers.ts`, `src/dry-run-guard.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 34_Module_Detail_Root_C.md:286 | `scriptRun` runs the team script for an event. | Matches `src/script-commands.ts:14-16`. | CORRECT |
| 2 | 1 | 34_Module_Detail_Root_C.md:309 | `hashBody` hashes each managed section's body. | Matches `src/section-patcher.ts:64`. | CORRECT |
| 3 | 1 | 17_CLI_Behaviour_Sync_and_Setup.md:125 | Names `init.ts` but not the return for an unknown provider. | `resolveInitProvider` throws `Invalid --provider` (`src/init.ts:815-826`). The answer did not state it; the KB is fixed in 33. | PARTIAL |
| 4 | 1 | 33_Module_Detail_Root_B.md:313 | `hook-handlers.ts`; returns the adopted-team-knowledge summary line. | Export at `src/hook-handlers.ts:668`. Text not re-checked. | CORRECT |
| 5 | 2 | none | Not in the KB. | `joinSections` has no caller outside `section-patcher.ts`. The KB lacked the statement and is fixed in 34. | NOT_IN_KB |
| 6 | 2 | none | Not in the KB. | `KEPT_UNTIL_CHECKOUT_SETTLED` is also used by `src/import-from-mr.ts`. The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 7 | 3 | 32_Module_Detail_Root_A.md:866 | No; a listed path passes; some sources are refused before the check. | Matches `src/dry-run-guard.ts:197-212`. | CORRECT |
| 8 | 4 | 48_Deep_Branches_Round4.md:57 | `all` at `src/init.ts:572`. | Matches `src/init.ts:572`. | CORRECT |
| 9 | 5 | 32_Module_Detail_Root_A.md:210 | `null` with no pending bootstrap or plan; missing marker not linked. | `previewSelfBootstrap` returns `null` when no pending bootstrap is found (`src/bootstrap.ts:229-236`). The KB is fixed in 32. | PARTIAL |
| 10 | 5 | 65_Deep_Branches_Round21.md:29 | `null` for a missing or empty file. | `readSelfModeMarker` returns null when the file has no content (`src/bootstrap.ts:48-52`). | CORRECT |
| 11 | 6 | 10_Hooks_Design.md:58 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 34_Module_Detail_Root_C.md:309 | Cannot be proven from the KB or by reading. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        6 / 12   (Q1, Q2, Q4, Q7, Q8, Q10)
PARTIAL:        2 / 12   (Q3, Q9)
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q5, Q6; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (6 + 2) / 12 = 66.7%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (`KEPT_UNTIL_CHECKOUT_SETTLED` caller, `dryRunRefusal`, `previewSelfBootstrap`), `33_Module_Detail_Root_B.md` (`resolveInitProvider`), `34_Module_Detail_Root_C.md` (`joinSections` callers).
Caveat: grades for Q1, Q2 and Q4 cover the export and location; the detail claims were not re-checked line by line.
