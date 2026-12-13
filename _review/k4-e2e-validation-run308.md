# K4 end-to-end validation, run 308

Purpose: the round after run 307 (66.7%). Runs 307 and 308 are not a pair, because run 307 is below 80%.

Method: the candidate files were chosen with `random.Random(308).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/default-folders.ts`, `src/contribute.ts`, `src/kiro-hooks.ts`, `src/import-local.ts`, `src/import.ts`, `src/version.ts`, `src/opencode-version.ts`, `src/env-sh-exports.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 32_Module_Detail_Root_A.md:562 | `resolveLearningsSubdir` resolves to the single active namespace, or none. | Matches `src/contribute.ts:45-47`. | CORRECT |
| 2 | 1 | 33_Module_Detail_Root_B.md:531 | With no team hooks, it removes the team-hook file; no-op if missing. | Matches `src/kiro-hooks.ts:65-74`. | CORRECT |
| 3 | 1 | 34_Module_Detail_Root_C.md:697 | Returns 0 for equal versions; the KB did not state this case. | Equal versions reach the final `return 0` (`src/version.ts:7-22`). The answer was right; the KB lacked the case and is fixed in 34. | CORRECT |
| 4 | 1 | 32_Module_Detail_Root_A.md:971 | Builds the record path from `envShPath`; exact construction not stated. | `path.join(path.dirname(envShPath), RECORD_FILE)` (`src/env-sh-exports.ts:87-89`). The KB lacked it and is fixed in 32. | PARTIAL |
| 5 | 2 | 32_Module_Detail_Root_A.md:568 | Only `src/utils/learnings-publish.ts`. | Callers are `src/import-from-mr.ts:259` and `src/utils/learnings-publish.ts:295`. The answer missed `import-from-mr.ts`; the KB is fixed in 32. | PARTIAL |
| 6 | 2 | 32_Module_Detail_Root_A.md:977 | `src/member-env.ts` (lines 83 and 86). | `markedAsExported` is used only in `src/member-env.ts`. | CORRECT |
| 7 | 3 | none | Not in the KB. | `isEnvShMarker` matches `TEAMAI_ENV_SH_` plus 64 hex digits, case-insensitively (`src/env-sh-exports.ts:43-48`). It is not a prefix test. The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 8 | 4 | none | Not in the KB. | `KEPT_FOR_ITS_INSTALL` is the text for a learning kept in the install's queue (`src/contribute.ts:120-121`). The KB lacked it and is fixed in 32. | NOT_IN_KB |
| 9 | 5 | 33_Module_Detail_Root_B.md:534 | `false` when the hook file is missing or cannot be parsed. | Matches `src/kiro-hooks.ts:85-102`. | CORRECT |
| 10 | 5 | 22_Module_Index_Root_B.md:87; 33_Module_Detail_Root_B.md:802 | `2` (V2) as the fallback; a binary that cannot launch is not named. | The result is `ASSUMED_OPENCODE_MAJOR` per the file comment, which covers an absent binary. The answer's `2` is right, but it did not cite the absent case. | PARTIAL |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 33_Module_Detail_Root_B.md:537 | Cannot be proven: the code was read, not run. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        5 / 12   (Q1, Q2, Q3, Q6, Q9)
PARTIAL:        3 / 12   (Q4, Q5, Q10)
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q7, Q8; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (5 + 3) / 12 = 66.7%
```

Fixes made in this run: `32_Module_Detail_Root_A.md` (`generateFilename` callers, `isEnvShMarker`, `envShExportsPath`, `KEPT_FOR_ITS_INSTALL`), `34_Module_Detail_Root_C.md` (`compareVersions` equal case).
