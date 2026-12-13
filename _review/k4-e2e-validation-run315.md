# K4 end-to-end validation, run 315

Purpose: the round after run 314 (50.0%). Runs 314 and 315 are not a pair, because run 314 is below 80%.

Method: the candidate files were chosen with `random.Random(315).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/launch-context.ts`, `src/shared-instruction-source.ts`, `src/launch-registry.ts`, `src/hooks.ts`, `src/agy-hook-io.ts`, `src/import.ts`, `src/recall-quality.ts`, `src/score-drain.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 33_Module_Detail_Root_B.md:557 | `RUN_MODES` lists `attended` and `unattended`. | Matches `src/launch-context.ts:20`. | CORRECT |
| 2 | 1 | 33_Module_Detail_Root_B.md:565 | `LAUNCH_ORDER` decides which tool is tried first. | Export at `src/launch-registry.ts:45`. Use described in KB; not re-checked line by line. | CORRECT |
| 3 | 1 | 32_Module_Detail_Root_A.md:146 | `agyToolsFor` maps Claude tool names to agy names via `CLAUDE_TOOL`. | Export at `src/agy-hook-io.ts:53`. | CORRECT |
| 4 | 1 | 34_Module_Detail_Root_C.md:102 | Reads the per-session recall cache. | Matches `src/recall-quality.ts:151-153`. | CORRECT |
| 5 | 2 | 34_Module_Detail_Root_C.md:408 | Only `src/doctor-delivery.ts`. | Matches `src/doctor-delivery.ts:2935`. | CORRECT |
| 6 | 2 | 34_Module_Detail_Root_C.md:108 | Only `src/recall.ts`. | `recordRecallQuality` is called from `src/recall.ts` and the file itself. | CORRECT |
| 7 | 3 | 32_Module_Detail_Root_A.md:144 | Returns null for `prompt-submit` with `invocationNum > 0`. | Matches `src/agy-hook-io.ts:95`. | CORRECT |
| 8 | 4 | 33_Module_Detail_Root_B.md:342 | Defined at `src/hooks.ts:80`; lists four tools. | Matches `src/hooks.ts:80`. | CORRECT |
| 9 | 5 | 34_Module_Detail_Root_C.md:102 | `null` for a missing cache or no hits or misses. | Matches `src/recall-quality.ts:152-156`. | CORRECT |
| 10 | 5 | 34_Module_Detail_Root_C.md:269 | Not stated what it returns. | `drainsUnattendedRun` returns a boolean from the unattended session policy and scoring state (`src/score-drain.ts:424-431`). The KB lacked it and is fixed in 34. | NOT_IN_KB |
| 11 | 6 | README.md:93-94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 33_Module_Detail_Root_B.md:357-362 | Cannot be proven: no Windows run. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        9 / 12   (Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9)
PARTIAL:        0 / 12
INCORRECT:      0 / 12
NOT_IN_KB:      1 / 12   (Q10; KB gap, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (9 + 0) / 12 = 75.0%
```

Fixes made in this run: `34_Module_Detail_Root_C.md` (`drainsUnattendedRun` return).
Caveat: Q2 grade covers the export and the KB's description of use; the order logic was not re-checked line by line.
