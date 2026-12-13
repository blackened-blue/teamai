# K4 end-to-end validation, run 306

Purpose: the round after run 305 (41.7%). Runs 305 and 306 are not a pair, because run 305 is below 80%.

Method: the candidate files were chosen with `random.Random(306).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/manifest-edit.ts`, `src/plugin-lifecycle.ts`, `src/uninstall.ts`, `src/default-scorers.ts`, `src/git-exclude-delivered.ts`, `src/tool-home-record.ts`, `src/roles-cmd.ts`, `src/doctor-delivery.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 33_Module_Detail_Root_B.md:620 | `pullLatest` runs `pullRepo`; a non-detached failure is a warning. | Matches `src/manifest-edit.ts:9-19`. | CORRECT |
| 2 | 1 | 33_Module_Detail_Root_B.md:846 | `commandFingerprint` hashes `installCmd`, `updateCmd` (empty if unset) and `runCmd` with SHA-256 joined by NUL. | Matches `src/plugin-lifecycle.ts:95-100`. | CORRECT |
| 3 | 1 | 33_Module_Detail_Root_B.md:119-128 | The recorder holds each writer's files and three sets: `reports`, `succeeded`, `failed`. | Matches `src/git-exclude-delivered.ts:78-84`. | CORRECT |
| 4 | 1 | none | Not in the KB. | `describeToolHomeChange` returns the log sentence for a cleared or recorded home (`src/tool-home-record.ts:146-150`). The KB lacked it and is fixed in 34. | NOT_IN_KB |
| 5 | 2 | none | Not in the KB. | The only caller is `src/local-agent.ts:7274`. The KB lacked it and is fixed in 33. | NOT_IN_KB |
| 6 | 2 | 34_Module_Detail_Root_C.md:589-590 | No outside caller of `nextToolHomes`. | Correct: `nextToolHomes` is used only in `tool-home-record.ts`. The KB's `recordToolHomes` caller lines were wrong (`init.ts:257`, `pull.ts:41`) and are fixed in 34 to `init.ts:1120`, `:1841`, `:2940` and `pull.ts:1987`. | CORRECT |
| 7 | 3 | 32_Module_Detail_Root_A.md:699 | `isName` is true only for names in `NAMES`. | Matches `src/default-scorers.ts:42-44`. | CORRECT |
| 8 | 4 | 33_Module_Detail_Root_B.md:121 | `DELIVERED_OWNER = 'delivered'` in `src/git-exclude-delivered.ts:45`. | Matches. | CORRECT |
| 9 | 5 | 33_Module_Detail_Root_B.md:848-849 | Cooldown: a failed attempt is not retried for 10 minutes; the KB does not say what state or error is recorded. | Cooldown is `FAILURE_COOLDOWN_MS = 10 * 60 * 1000` (`src/plugin-lifecycle.ts:79`). The recorded state was not in the answer. | PARTIAL |
| 10 | 5 | 34_Module_Detail_Root_C.md:588 | Returns `[]`. | Matches `src/tool-home-record.ts:124`, `:136`, `:142`. | CORRECT |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 34_Module_Detail_Root_C.md:217, :647 | Cannot be proven: the code was read, not run, and Windows CI covers a subset. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        7 / 12   (Q1, Q2, Q3, Q6, Q7, Q8, Q10)
PARTIAL:        1 / 12   (Q9)
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q4, Q5; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (7 + 1) / 12 = 66.7%
```

Fixes made in this run: `34_Module_Detail_Root_C.md` (`recordToolHomes` caller lines, `nextToolHomes` no outside caller, `describeToolHomeChange`), `33_Module_Detail_Root_B.md` (`teardownAllPlugins` caller).
