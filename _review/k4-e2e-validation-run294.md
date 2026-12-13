# K4 end-to-end validation, run 294

Purpose: the second round after run 293 (58.3%). Runs 293 and 294 are not a pair, because run 293 is below 80%.

Method: the candidate files were chosen with `random.Random(294).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, in `_review/k4-questions-run294.md`. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence caveat: the answering agent's first grep matched lines from `_review/k4-questions-*` and `_review/k4-e2e-validation-*`. The agent says it used none of them as a source. The result is not fully independent of the question file for that reason.

Chosen files: `src/default-driver.ts`, `src/bootstrap.ts`, `src/namespaced-entries.ts`, `src/digest-failures.ts`, `src/status.ts`, `src/code-knowledge-recall.ts`, `src/manifest-schema.ts`, `src/skill-health.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 21_Module_Index_Root_A.md:72 | `default-driver.ts` resolves the default driver, defaulting to `local`. | Matches `src/default-driver.ts:32-42`. | CORRECT |
| 2 | 1 | 32_Module_Detail_Root_A.md:218 | `bootstrap.ts`. The KB does not say what it previews. | `previewSelfBootstrap` is a dry run of self-mode bootstrap that returns the planned config (`src/bootstrap.ts:229-248`). The KB lacks this. | PARTIAL |
| 3 | 1 | 33_Module_Detail_Root_B.md:746 | `entryFilePath` builds `<dir>/<file>` or `<dir>/<namespace>/<file>`. | Matches `src/namespaced-entries.ts:90-94`. | CORRECT |
| 4 | 1 | 32_Module_Detail_Root_A.md:722-724 | `digest-failures.ts`; `read` uses a 30-day window. | Matches `src/digest-failures.ts:23`. | CORRECT |
| 5 | 2 | 34_Module_Detail_Root_C.md:450-456 | No caller recorded. | The only caller of `calculateSkillHealth` is `src/skill-health.ts:82` itself. The correct answer is "none outside the file". The KB does not say this. | NOT_IN_KB |
| 6 | 2 | 33_Module_Detail_Root_B.md:625 | Only `push.ts:145` is recorded; the list is incomplete. | Four more modules call it: `contribute.ts:52, 409`, `namespaced-entries.ts:842`, and `manifest-schema.ts:172`. The KB was incomplete and is fixed in 33. | INCORRECT (KB defect) |
| 7 | 3 | 33_Module_Detail_Root_B.md:620 | No. `..` is rejected. | Matches `src/manifest-schema.ts:32, 55-60`: a trailing dot is refused. | CORRECT |
| 8 | 4 | 33_Module_Detail_Root_B.md:748 | `ENTRY_NOUN` at `namespaced-entries.ts:45` maps each entry type to its noun. | Matches `src/namespaced-entries.ts:45`. | CORRECT |
| 9 | 5 | 32_Module_Detail_Root_A.md:211 | `readSelfModeMarker` returns `null` when there is no marker. | Matches `src/bootstrap.ts:48-56`. | CORRECT |
| 10 | 5 | 32_Module_Detail_Root_A.md:382-392 | Returns `[]` when no wiki page loads. The KB does not say how a missing evidence directory behaves. | Returns `[]` when no pages load (`src/code-knowledge-recall.ts:643-645`). The directory read sits in a try/catch. The KB does not say so. | PARTIAL |
| 11 | 6 | README.md:93-94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 34_Module_Detail_Root_C.md:450-456 | Cannot be proven from the repository. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        6 / 12   (Q1, Q3, Q4, Q7, Q8, Q9)
PARTIAL:        2 / 12   (Q2, Q10)
INCORRECT:      1 / 12   (Q6; KB defect, fixed)
NOT_IN_KB:      1 / 12   (Q5)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (6 + 2) / 12 = 66.7%
```

Fixes made in this run: `33_Module_Detail_Root_B.md` (the full caller list of `isSafeNamespaceSegment`).
