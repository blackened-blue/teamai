# K4 end-to-end validation, run 309

Purpose: the round after run 308 (66.7%). Runs 308 and 309 are not a pair, because run 308 is below 80%.

Method: the candidate files were chosen with `random.Random(309).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/checkout-roles.ts`, `src/graph-aggregate.ts`, `src/agent-observation.ts`, `src/command-shell.ts`, `src/digest-failures.ts`, `src/enrich-with-ai.ts`, `src/doctor-agent-models.ts`, `src/dry-run-guard.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 14_Uncovered_Modules_Design.md:117 | `clearCheckoutRole` removes this copy's key; reads first, takes the lock only when an entry exists. | Matches `src/checkout-roles.ts:80-84`. | CORRECT |
| 2 | 1 | 33_Module_Detail_Root_B.md:226 | `buildAggregatedGraph` takes a teamwiki root path. | Signature `buildAggregatedGraph(teamwikiRoot)` at `src/graph-aggregate.ts:21`. | CORRECT |
| 3 | 1 | none | Not in the KB. | `ObservedEffortSchema` has optional `requested` and `reported` labels (`src/agent-observation.ts:51`). The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 4 | 1 | 32_Module_Detail_Root_A.md:729-730 | `WINDOW_DAYS` is 30. | Matches `src/digest-failures.ts:23`. | CORRECT |
| 5 | 2 | none | Not in the KB. | Callers are `src/codebase-extract.ts` and `src/enrich-with-ai.ts`. The KB lacked them and is fixed in 32. | NOT_IN_KB |
| 6 | 2 | 32_Module_Detail_Root_A.md:751-759 | Says no caller other than the two documented ones. | `aliasNamespaceNotes` is called from `src/doctor.ts:1271`, which the KB did not list. The answer's "no other caller" is wrong. The KB is fixed in 32. | INCORRECT |
| 7 | 3 | 32_Module_Detail_Root_A.md:861 | Returns the refusal text for any command string; no membership check. | Matches `src/dry-run-guard.ts:192-194`. | CORRECT |
| 8 | 4 | 32_Module_Detail_Root_A.md:859 | `DRY_RUN_PREVIEW` is a `Set` defined at line 14, with entries such as `skill exclude add`. | Matches `src/dry-run-guard.ts:14-27`. | CORRECT |
| 9 | 5 | none | Not in the KB. | `loadFailure` returns undefined when the aliases load and nothing is dropped, otherwise a message (`src/doctor-agent-models.ts:172-182`). The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 10 | 5 | 32_Module_Detail_Root_A.md:307 | Returns `unreadable` and `busy`; no return documented for a failed write. | A failed write throws (`src/checkout-roles.ts:59-70`); it is not returned. The answer was right that the KB did not say so; the KB is fixed in 32. | PARTIAL |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 32_Module_Detail_Root_A.md:523-525 | Cannot be proven: the code was read, not run. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        5 / 12   (Q1, Q2, Q4, Q7, Q8)
PARTIAL:        1 / 12   (Q10)
INCORRECT:      1 / 12   (Q6)
NOT_IN_KB:      3 / 12   (Q3, Q5, Q9; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (5 + 1) / 12 = 50.0%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (`aliasNamespaceNotes` callers, `loadFailure`, `describeEvidenceManifest` callers, `ObservedEffortSchema`, `recordCheckoutRole` failed write).
