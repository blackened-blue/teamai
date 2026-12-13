# K4 end-to-end validation, run 316

Purpose: the round after run 315 (75.0%). Runs 315 and 316 are not a pair, because run 315 is below 80%.

Method: the candidate files were chosen with `random.Random(316).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/autocompact-reconcile.ts`, `src/viz-render.ts`, `src/agy-hook-io.ts`, `src/viz.ts`, `src/hook-dispatch.ts`, `src/agent-version.ts`, `src/votes.ts`, `src/doctor.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 32_Module_Detail_Root_A.md:190 | Return value not stated. | `autoCompactRecordPath()` returns `~/.teamai/autocompact-managed.json` (`src/autocompact-reconcile.ts:99-101`). The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 2 | 1 | 34_Module_Detail_Root_C.md:710-712 | `renderReport` returns a standalone HTML document string. | Export at `src/viz-render.ts:824`; returns a string built from escaped sections. Caveat: the full document shape was not re-checked. | CORRECT |
| 3 | 1 | none | Not in the KB. | `stdinString` returns the field when it is a string, else undefined (`src/hook-dispatch.ts:32-36`). The KB lacked it and is fixed in 33. | NOT_IN_KB |
| 4 | 1 | 32_Module_Detail_Root_A.md:135 | `clearVersionCache` empties the version cache. | Matches `src/agent-version.ts:84`. | CORRECT |
| 5 | 2 | 34_Module_Detail_Root_C.md:734-735 | Not stated. | `migrateV1ToV2` has no caller outside `votes.ts`. The KB lacked it and is fixed in 34. | NOT_IN_KB |
| 6 | 2 | 32_Module_Detail_Root_A.md:195 | `src/pull.ts` calls `reconcileAutoCompactLocked`. | Callers are `autocompact-reconcile.ts` and `src/pull.ts`. | CORRECT |
| 7 | 3 | 32_Module_Detail_Root_A.md:144-145 | Not established. | The answer gave the relevant facts but not a conclusion. | PARTIAL |
| 8 | 4 | 33_Module_Detail_Root_B.md:287 | `CURSOR_HOOK_CONTEXT_LIMIT` is 10,000 in `hook-dispatch.ts`. | Matches `src/hook-dispatch.ts:74`. | CORRECT |
| 9 | 5 | none | Not in the KB. | `loadAutoCompactRecord` returns `{}` when the file is missing (`src/autocompact-reconcile.ts:103-106`). The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 10 | 5 | 23_Module_Index_Root_C.md:93 | Not stated; inferred from the related parser. | The result is empty votes when parsing fails (`src/votes.ts:192-194`). The answer inferred the cause but did not state the value. | PARTIAL |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | README.md:93 | Cannot be proven. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        4 / 12   (Q2, Q4, Q6, Q8)
PARTIAL:        2 / 12   (Q7, Q10)
INCORRECT:      0 / 12
NOT_IN_KB:      4 / 12   (Q1, Q3, Q5, Q9; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (4 + 2) / 12 = 50.0%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (`autoCompactRecordPath`, `loadAutoCompactRecord`), `33_Module_Detail_Root_B.md` (`stdinString`), `34_Module_Detail_Root_C.md` (`migrateV1ToV2` callers, `readUserVotesFromContent`).
