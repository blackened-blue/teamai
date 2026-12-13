# K4 end-to-end validation, run 232

Purpose: a fresh confirmation round after run 231.

Method: the candidate files were chosen by a fixed seed (`random.seed(232)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. `src/cli.ts` has no export, so its question was written from the file name only. The questions were written first, in `_review/k4-questions-run232.md`. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 13_CLI_Core_Design.md (lines 14, 37) | `cli.ts` loads the CLI bundle `index.js`, or runs the fleet guardian when its environment variable is set. | `src/cli.ts:1-19`: `import('./index.js')` unless `FLEET_GUARDIAN_ENV` is set. | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 119–120) | `createDeliveryRecorder` returns a recorder that records which paths a pull delivered, with `report`, `succeeded`, `failed` and `fullSync`. | `createDeliveryRecorder` (`src/git-exclude-delivered.ts:78-92`). | CORRECT |
| 3 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md (line 219) | `codexTrustFix` writes the manual fix text for an untrusted Codex project. | `codexTrustFix` (`src/codex-project-trust.ts:65`). | CORRECT |
| 4 | 1 (component responsibility) | 13_CLI_Core_Design.md (line 93) | `dryRunRefusal` refuses `--dry-run` on a command that has no preview. | `dryRunRefusal` (`src/dry-run-guard.ts:197`), refusing paths not in `DRY_RUN_PREVIEW`. | CORRECT |
| 5 | 2 (call relationships) | 12_Dashboard_Design.md (line 173) | `parseIntOption` is called from `index.ts`, for the dashboard port. | Calls: `src/index.ts:1456`, `:1578`. | CORRECT |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (lines 977–981) | `excludeAdd` is called from `index.ts`. | Call: `src/index.ts:385`. | CORRECT |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (lines 196, 201) | The KB says the exclude list is per-user `excludedSkills`, and that `excludeRemove` writes `undefined` when the list is empty. It does not describe how names are matched. | `excludeRemove` (`src/exclude.ts:80-103`) removes any listed name in `excludedSkills`; the code has no check on who added it. | PARTIAL (the list and the write are in the KB; the matching rule is not) |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 121) | `DELIVERED_FOLDERS_OWNER` is `delivered-folders`. | `src/git-exclude-delivered.ts:167`. | CORRECT |
| 9 | 4 (where data is stored) | 14_Uncovered_Modules_Design.md (line 211); 21_Module_Index_Root_A.md (line 58) | The question assumes `codexProjectTrust` records a grant. The KB says it is read-only and that granting is in `codex-trust.ts`, so it records nothing. | `codexProjectTrust` is a read-only verdict (`src/codex-project-trust.ts:26-31`). | CORRECT (premise corrected from the KB) |
| 10 | 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 521) | `listWebhooks` returns no endpoints; the `list` command prints `No webhook endpoints configured.` | `listWebhooks` (`src/webhook.ts:162-165`) returns the endpoints; the message is at `src/index.ts:1250`. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai exclude list` timing on 10,000 files; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 12_Dashboard_Design.md (lines 10, 25) | Declined: the repository shows that the dashboard pushes events over SSE on `127.0.0.1`, not what a given user sees. | Nothing to verify in the repository: what a user sees is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 9 (rows 1, 2, 3, 4, 5, 6, 8, 9, 10)
- PARTIAL: 1 (row 7)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (9 + 2) / 12 = 91.7%.

## KB gaps

- **Matching rule of `excludeRemove` (row 7).** The KB does not say how names are matched (`src/exclude.ts:80-103`).
- **Callers of `parseIntOption` (row 5).** The KB names only the dashboard port call (`src/index.ts:1456`). The second call is `src/index.ts:1578`.

## Stop rule

This run is valid. It scored 91.7%, at or above 80%. It is the first run at or above 80% since run 221. The stop rule needs two consecutive valid sets at or above 80%, and run 231 (66.7%) comes before this run, so this run is one set toward the rule, not a met pair. The earlier pair at runs 220 and 221 is recorded as meeting the rule, not reproduced. Both are from the same session and are not independent.

Open from earlier runs, not fixed: the backlog from runs 218 to 231 (see the quality report), which this run did not change.
