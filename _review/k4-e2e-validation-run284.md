# K4 end-to-end validation, run 284

Purpose: a fresh confirmation round after run 283 (83.3%). Runs 283 and 284 are consecutive and both at or above 80%, so they form a pair.

Method: the candidate files were chosen by a fixed seed (`random.seed(284)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run284.md`, from export and file names only. The knowledge base was read after the questions were fixed. Seven of the eight chosen files produced questions: `bootstrap.ts` (row 1), `webhook.ts` (rows 2, 7, 11, 12), `git-exclude-delivered.ts` (rows 3, 8), `import-repo.ts` (rows 4, 9), `codebase-freshness.ts` (row 5), `graph-aggregate.ts` (row 6), and `workflow-drive.ts` (row 10). `src/member-env.ts` was chosen but contributed no question.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 35); 32_Module_Detail_Root_A.md (lines 214–218) | `previewSelfBootstrap` returns the local config that a self-mode bootstrap would write, or null, without writing. The KB gives only its caller (`src/config.ts:1382-1383`). | `previewSelfBootstrap` (`src/bootstrap.ts:229-240`) finds the pending bootstrap and plans it in dry-run mode, logging what it would do. | NOT_IN_KB |
| 2 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 95); 38_Module_Detail_Providers_Dashboard_Maintenance.md (line 1243) | `sendWebhook` sends an HMAC-signed event payload to each configured endpoint that subscribes to the event (or to `*`). | `sendWebhook` (`src/webhook.ts:11`); endpoint filter at `:35-37`. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 122) | `deliveredOwnerElsewhere` names the delivered block `delivered/<partition id>`, so projects that share a tool home each keep their own lines. | `deliveredOwnerElsewhere` (`src/git-exclude-delivered.ts:133-135`). | CORRECT |
| 4 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 53) | `detectCrossRepoEdges` performs cross-repository edge detection. The KB does not name the relation; the code uses `DEPENDS_ON`. | `detectCrossRepoEdges` (`src/import-repo.ts:51-54`) returns `DEPENDS_ON` edges. | CORRECT (the relation name comes from the code only; the KB's stated purpose matches) |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 435) | `annotateCodebaseSourceFreshness` is called from `recall.ts` (at `:1507`). | Caller: `src/recall.ts:1507`. No other caller in `src`. | CORRECT |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 219) | `scopeGlobalGraph` is called from `code-knowledge-recall.ts` (at `:625`). | Caller: `src/code-knowledge-recall.ts:625`. No other caller in `src`. | CORRECT |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (line 742); 18_CLI_Behaviour_Machine_and_Hooks.md (lines 524–526) | Yes, unless `--dry-run` is set: `testWebhook` sends a test request to each endpoint it keeps, and with `--dry-run` it only counts the endpoints. | `testWebhook` (`src/webhook.ts:170-204`), dry-run branch at `:177-179`. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 119); 22_Module_Index_Root_B.md (line 30) | `createDeliveryRecorder` keeps its sets in memory for the run, and the delivered block of `.git/info/exclude` is synced from them. The question says "folders"; the recorder takes files (`report(writer, file)`). | `createDeliveryRecorder` (`src/git-exclude-delivered.ts:78-92`). | CORRECT (false premise on "folders" disclosed) |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 435) | `recordRepoSync` writes the last sync SHA into the cache directory and touches the cache index entry. | `recordRepoSync` (`src/import-repo.ts:371-377`). | CORRECT |
| 10 | 5 (error or failure) | 14_Uncovered_Modules_Design.md (line 293); 19_CLI_Behaviour_Workflows_and_Scoring.md (line 140) | `unsupportedDriver` returns a failure with code `unsupported_driver` and the message `Driver "<name>" is not available. Use --driver local or --driver skill.` | `unsupportedDriver` (`src/workflow-drive.ts:44-46`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for a webhook count limit; the KB gives per-endpoint `timeout` and `retries` only. | Declined: the KB records no maximum number of webhooks and no slowdown threshold. | Nothing to verify: no such limit in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 71_Deep_Branches_Round27.md (line 128); 34_Module_Detail_Root_C.md (line 740) | Declined: the KB and the repository show the retry and timeout logic, not that the receiver accepted the payload. | Nothing to verify in the repository: acceptance by a remote receiver is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 9 (rows 2, 3, 4, 5, 6, 7, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 1 (row 1)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (9 + 2) / 12 = 91.7%.

Question-quality note: row 8 used the word "folders", but the recorder takes files. The answer was graded on where the recorder keeps its data. Row 4 is graded on the KB's stated purpose; the relation name `DEPENDS_ON` is not in the KB.

## KB gaps

- **`previewSelfBootstrap` behaviour (row 1).** The KB names only its callers (`src/config.ts:1382-1383`). The dry-run plan it returns (`src/bootstrap.ts:229-240`) is not described.

## Stop rule

This run is valid. It scored 91.7%, at or above 80%.

Run 283 (83.3%) came immediately before it. Runs 283 and 284 are consecutive, both at or above 80%, so they form a pair. The stop rule is met again. The stop rule was already recorded at runs 280 and 281, at the pair 250 and 251, and at runs 232 to 235.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 283 (see the quality report), which this run did not change.
