# K4 end-to-end validation, run 313

Purpose: the round after run 312 (66.7%). Runs 312 and 313 are not a pair, because run 312 is below 80%.

Method: the candidate files were chosen with `random.Random(313).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/read-only.ts`, `src/dashboard-html.ts`, `src/session-analytics.ts`, `src/machine-id.ts`, `src/namespace-resolver.ts`, `src/agy-hooks.ts`, `src/default-workflows.ts`, `src/workflow-published-runs.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 34_Module_Detail_Root_C.md:330 | Per-repo analytics; grouping key not described. | Export at `src/session-analytics.ts:32`; the grouping key was not stated in the KB. | PARTIAL |
| 2 | 1 | 18_CLI_Behaviour_Machine_and_Hooks.md:632 | `removeAll` removes teamai's entries; the branch not described. | `removeAll` deletes teamai's named hook and returns when absent (`src/agy-hooks.ts:62-78`). The answer did not describe the branch. | PARTIAL |
| 3 | 1 | 33_Module_Detail_Root_B.md:748 | 1-based position in the active list; 0 for root or inactive. | Matches `src/namespace-resolver.ts:48-59`. | CORRECT |
| 4 | 1 | 33_Module_Detail_Root_B.md:614 | Takes a `platform` parameter. | Matches `src/machine-id.ts:45`. | CORRECT |
| 5 | 2 | 34_Module_Detail_Root_C.md:330-331 | No caller recorded. | `renderHourSparkline` is called from `src/stats.ts:444`. The KB lacked it and is fixed in 34. | NOT_IN_KB |
| 6 | 2 | none | Not in any indexed document. | Callers are `push-namespaces.ts`, `resources/desired.ts`, `resources/agents.ts`, `resources/skills.ts`. The KB lacked them and is fixed in 33. | NOT_IN_KB |
| 7 | 3 | 18_CLI_Behaviour_Machine_and_Hooks.md:33 | Yes; throws for an `http` repo. | Matches `src/read-only.ts:10-16`. | CORRECT |
| 8 | 4 | 32_Module_Detail_Root_A.md:160 | Defined at `src/agy-hooks.ts:13-14`; returns `hooks.json` in the adapter dir. | Matches `src/agy-hooks.ts:13-15`. | CORRECT |
| 9 | 5 | 66_Deep_Branches_Round22.md:55 | Not stated for a missing file. | `hasAgyHooks` returns false for a missing or non-object file (`src/agy-hooks.ts:80-83`). The KB is fixed in 32. | PARTIAL |
| 10 | 5 | 34_Module_Detail_Root_C.md:330 | Not recorded for empty input. | `timeAnalytics([])` returns zeros, `peakHour: -1`, `totalEvents: 0` (`src/session-analytics.ts:136-144`). The KB is fixed in 34. | NOT_IN_KB |
| 11 | 6 | 33_Module_Detail_Root_B.md:751 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 33_Module_Detail_Root_B.md:613-617 | Cannot be proven: reboot stability never run. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        4 / 12   (Q3, Q4, Q7, Q8)
PARTIAL:        3 / 12   (Q1, Q2, Q9)
INCORRECT:      0 / 12
NOT_IN_KB:      3 / 12   (Q5, Q6, Q10; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (4 + 3) / 12 = 58.3%
```

Fixes made in this run: `34_Module_Detail_Root_C.md` (`renderHourSparkline` caller, `timeAnalytics` empty input), `33_Module_Detail_Root_B.md` (`declaredDirectories` callers), `32_Module_Detail_Root_A.md` (`hasAgyHooks` missing file, `reconcileAgyHooks` removeAll).
