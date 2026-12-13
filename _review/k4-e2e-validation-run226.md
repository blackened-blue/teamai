# K4 end-to-end validation, run 226

Purpose: a fresh confirmation round after run 225.

Method: the candidate files were chosen by a fixed seed (`random.seed(226)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run226.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 744–748); 22_Module_Index_Root_B.md (line 82) | `entryLayout` gives the layout of an entry type: its folder `<type>/`, its file `<type>.yaml`, and the setting that activates it. | `entryLayout` (`src/namespaced-entries.ts:74-78`). | CORRECT |
| 2 | 1 (component responsibility) | Searched the KB for `previewSelfBootstrap`; the KB names it only as an export and a caller (21_Module_Index_Root_A.md, line 35; 32_Module_Detail_Root_A.md, line 218). | Not in the KB for what it previews. | `previewSelfBootstrap` (`src/bootstrap.ts:229`) runs `findPendingBootstrap` for a directory. | NOT_IN_KB |
| 3 | 1 (component responsibility) | 09_Sessions_and_Scoring_Design.md (line 53); 09_Sessions_and_Scoring_Design.md (line 126) | `Drain` runs the work left before an unattended job ends: it starts `teamai-finished-sessions` and reports usage. | `Drain` (`src/score-drain.ts:551`). | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 881) | `isFilePush` is true when `--file` or `--path` is given. | `isFilePush` (`src/push-file.ts:47-48`). | CORRECT |
| 5 | 2 (call relationships) | 49_Deep_Branches_Round5.md (line 100) | `removeRecallAgentAndRule` is called by `pull.ts`, which imports it dynamically. | Called at `src/pull.ts:1030-1031` and `src/recall-toggle.ts:78` (same file). | CORRECT |
| 6 | 2 (call relationships) | 02_Default_Resources_Design.md (line 137); 32_Module_Detail_Root_A.md (line 271) | `deployBuiltinRules` is called by `pull.ts` and by `recall-toggle.ts`. | Called from `src/pull.ts` and `src/recall-toggle.ts:127`. | CORRECT |
| 7 | 3 (allowed or refused) | Searched the KB for `isDeployedRecallRule`; no match. | Not in the KB. | `isDeployedRecallRule` returns true only when the content's SHA-256 is in `DEPLOYED_RECALL_RULE_HASHES` (`src/builtin-rules.ts:197-199`). | NOT_IN_KB |
| 8 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md (line 816) | The context rule's name is `teamai-context`, the value of `TEAMAI_CONTEXT_RULE_NAME`. | `TEAMAI_CONTEXT_RULE_NAME = 'teamai-context'` (`src/builtin-rules.ts:47`). | CORRECT |
| 9 | 4 (where data is stored) | 21_Module_Index_Root_A.md (line 103); 06_Codebase_Knowledge_Design.md (lines 26, 85); 32_Module_Detail_Root_A.md (line 876) | Its results go to the evidence folder `evidence/code/<slug>/`, as `_manifest.json` and `_domains.json`. | Evidence checks in `src/deep-enrich.ts`; the write is through `writeEnrichResult` (`src/enrich-with-ai.ts:303-315`). | CORRECT |
| 10 | 5 (error or failure) | Searched the KB for the not-installed branch of `remove`; the KB covers the removal flow and its callers only (14_Uncovered_Modules_Design.md, lines 306, 339). | Not in the KB. | `remove` (`src/remove.ts:16-82`, core `:93-399`); the not-installed branch was not traced in this run. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai recall enable` timing with 1,000 tool instances; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (lines 114–116) | Declined: the repository shows the removal code, not whether each AI tool drops the rule from its context. | Nothing to verify in the repository: what a tool loads is a runtime fact of that tool. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 3, 4, 5, 6, 8, 9)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 2, 7, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **`previewSelfBootstrap` (row 2).** The KB does not say what it previews (`src/bootstrap.ts:229`).
- **`isDeployedRecallRule` (row 7).** The KB does not name it. It matches the content's SHA-256 against `DEPLOYED_RECALL_RULE_HASHES` (`src/builtin-rules.ts:197-199`).
- **Not-installed branch of `remove` (row 10).** The KB does not describe it (`src/remove.ts:16-82`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. The rule was recorded as met at runs 220 and 221. Runs 222 to 226 are all below 80%, so the recorded pair has not held in the five rounds since.

Open from earlier runs, not fixed: the backlog from runs 218 to 225 (see the quality report), which this run did not change.
