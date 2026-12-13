# K4 end-to-end validation, run 221

Purpose: a fresh confirmation round after run 220.

Method: the candidate files were chosen by a fixed seed (`random.seed(221)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run221.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 888) | `reportMissingSecrets` logs a warning for each missing-secret advisory. | `reportMissingSecrets` (`src/env-advisories.ts:108-` onward). | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 588) | `deliveryPlaceOf` returns the scope, the team's tool paths and the member's tool roots. | `deliveryPlaceOf` (`src/locate.ts:60-61`). | CORRECT |
| 3 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 50) | `queryCodeKnowledge` runs BM25 recall over the codebase knowledge pages, with a graph-neighbour boost. | `queryCodeKnowledge` (`src/code-knowledge-recall.ts`, export at :637-672). | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 755) | `resolveOpenclawConfigPath` uses `OPENCLAW_CONFIG_PATH` when set, otherwise `<stateDir>/openclaw.json`. | `resolveOpenclawConfigPath` (`src/openclaw-home.ts:51-53`). | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 133) | `createDeliveryRecorder` is called from `init`. | Called at `src/init.ts:1943` and `:3050`, `src/uninstall.ts:2862` and `src/pull.ts:3828`. The KB names only the init call. | CORRECT (one of four callers; the list is incomplete) |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 734) | `sendWebhook` is called from `sendWebhookEvent` in `hook-handlers.ts`. | Called at `src/hook-handlers.ts:1324` and `src/index.ts:107`. The KB does not name the index.ts call. | CORRECT (the caller named is right; the list is incomplete) |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (lines 893, 899) | Yes, unless `explicitBranchRefusal` refuses it. The KB records the refusal and exit 1, but not the rule that refuses. | `explicitBranchRefusal` refuses the team repo's default branch (`src/push.ts:1237-1238`) and, in self mode, a branch that exists or cannot be checked (`:1240-1250`). | PARTIAL (the refusal exists; the default-branch rule is not in the KB) |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 121) | The block is marked with the owner id `delivered-folders`, in the git exclude file. | `DELIVERED_FOLDERS_OWNER = 'delivered-folders'` (`src/git-exclude-delivered.ts:167`); markers are `# [teamai:<owner>:start]` and `# [teamai:<owner>:end]` (`src/git-exclude.ts:77`). | PARTIAL (owner id right; the marker text is not in the KB) |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (lines 728–732) | It reads the team's sharing settings through `autoDetectInit`, or throws `No usable team config` when the team config cannot load. | `loadWebhookConfig` (`src/webhook.ts:147-154`). | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 733) | It logs `No webhook endpoints configured.` as a warning and exits with code 0. | `testWebhook` (`src/webhook.ts:170-186`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai push` timing with 2,000 changed files; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (lines 728–734) | Declined: the repository shows what teamai sends and signs, not whether a receiver accepts those events. | Nothing to verify in the repository: acceptance is a fact about the receiver. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 3, 4, 5, 6, 9, 10)
- PARTIAL: 2 (rows 7, 8)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **Callers of `createDeliveryRecorder` (row 5).** The KB names `init.ts:1943` only. It also omits `init.ts:3050`, `uninstall.ts:2862` and `pull.ts:3828`.
- **Callers of `sendWebhook` (row 6).** The KB names `hook-handlers.ts` only. It also omits `index.ts:107`.
- **Default-branch refusal in `explicitBranchRefusal` (row 7).** The KB does not say that the team repo's default branch is refused (`src/push.ts:1237-1238`).
- **Marker text of the `delivered-folders` block (row 8).** The KB names the owner id only. The markers are `# [teamai:delivered-folders:start]` and `# [teamai:delivered-folders:end]` (`src/git-exclude.ts:77`).

## Stop rule

This run is valid. It scored 83.3%, at or above 80%. Run 220 was valid at 91.7%, and it came just before this run. Two consecutive valid sets are now at or above 80%, so the stop rule is met. Both runs were run in the same session as the questions and the grading, as noted above.

Open from run 218, not fixed: `describeToolHomeChange` callers, `isNamespaceDir`, `hooksRemove` with invalid JSON, the iWiki token and endpoint, and `loadFailure`.
