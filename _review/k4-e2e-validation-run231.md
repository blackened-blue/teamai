# K4 end-to-end validation, run 231

Purpose: a fresh confirmation round after run 230.

Method: the candidate files were chosen by a fixed seed (`random.seed(231)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run231.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (lines 176–178) | `saveApiKey` trims the key, rejects an empty one, and writes it to the key file with mode 0600. | `saveApiKey` (`src/api-key.ts:49-58`). | CORRECT |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 488) | The KB describes the dispatcher index's lock and clear, but not `codexDispatcherProjects`. | `codexDispatcherProjects` (`src/codex-team-hooks.ts:108-110`) returns the keys of the index's projects. | NOT_IN_KB |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 741) | `loadWebhookConfig` loads the webhook config from the team config. The KB covers only the failure when the team config cannot load. | `loadWebhookConfig` (`src/webhook.ts:147-157`) returns the webhook sharing of the team config. | PARTIAL (the failure path is in the KB; the return value is not) |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 458) | `resolveActiveProjects` splits the `--project` flag on commas, reads the team repo's projects, and handles `all` alone. | `resolveActiveProjects` (`src/init.ts:599-626`). | CORRECT |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 560) | `runTeamScript` is called from `script-commands.ts` and `pull.ts`. The KB lists only their import lines. | Calls: `src/init.ts:1251`, `src/script-commands.ts:49`, `src/pull.ts:4029`, `:4055`, `:4440`. | PARTIAL (two of the three callers are named; `init.ts` is missing, and the KB gives import lines, not call sites) |
| 6 | 2 (call relationships) | 62_Deep_Branches_Round18.md (line 88) | The KB says `mergeHookOutputs` is called by the dispatcher in `hook-dispatch.ts`. It does not name a caller in another file. | Other caller: `src/codex-team-hooks.ts:332`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (line 742) | No: `testWebhook` keeps only endpoints whose URL matches. With none left, it warns `No webhook endpoints configured.` and sends nothing. | `testWebhook` (`src/webhook.ts:170-186`). | CORRECT |
| 8 | 4 (where data is stored) | 69_Deep_Branches_Round25.md (line 79) | `codexTeamHookIndexPath` points to `codex-team-hooks.json` under the teamai home. | `codexTeamHookIndexPath` (`src/codex-team-hooks.ts:94-96`), using `getTeamaiHomeDir()`. | CORRECT |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 172) | `getApiKeyPath` points to `<user home>/.teamai/apikey`. | `getApiKeyPath` (`src/api-key.ts:22-23`). | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 559) | `runTeamScript` returns `absent` for a declared script that does not exist, not an error. | `runTeamScript` (`src/team-scripts.ts:216-223`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai init` timing with 10 AI tools; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 38_Module_Detail_Providers_Dashboard_Maintenance.md (line 1243) | Declined: the repository shows the send rule and the retries, not what the receiver got. | Nothing to verify in the repository: delivery to a remote receiver is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 1, 4, 7, 8, 9, 10)
- PARTIAL: 2 (rows 3, 5)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 2, 6)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7%.

## KB gaps

- **`codexDispatcherProjects` (row 2).** Not in the KB (`src/codex-team-hooks.ts:108-110`).
- **Return value of `loadWebhookConfig` (row 3).** The KB covers only the failure (`src/webhook.ts:147-157`).
- **Call sites of `runTeamScript` (row 5).** The KB lists two import lines, not the calls, and omits `src/init.ts:1251` (`src/pull.ts:4029`, `:4055`, `:4440`; `src/script-commands.ts:49`).
- **Other callers of `mergeHookOutputs` (row 6).** Not in the KB. `src/codex-team-hooks.ts:332` calls it.

## Stop rule

This run is valid. It scored 66.7%, below 80%. The rule was recorded as met at runs 220 and 221. Runs 222 to 231 have not reproduced it, so the recorded pair has not held in the ten rounds since.

Open from earlier runs, not fixed: the backlog from runs 218 to 230 (see the quality report), which this run did not change.
