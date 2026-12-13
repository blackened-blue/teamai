# K4 end-to-end validation, run 209

Method: questions in `_review/k4-questions-run209.md`. **Method breach:** the candidate modules were checked against the knowledge base before the questions were written, so the questions were not written from export names alone. The round is recorded, but it does not count toward the stop rule.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 15_Additional_Modules_Design.md (line 97); 34_Module_Detail_Root_C.md (lines 94–100) | It records the session's run count, top score, hit and miss counts and recent queries. | `recordRecallQuality` (`src/recall-quality.ts:114`) updates `queries`, `count`, `topScore`, `hitCount` and `missCount`. | CORRECT |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 100) | It returns `null` when no hits or misses were recorded. | `readRecallQuality` (`src/recall-quality.ts:151-156`) returns `null` when both counts are zero. | CORRECT |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 108) | Each one saves the member's local config with `recallEnabled` set. | `recallEnable` and `recallDisable` write `recallEnabled` through the local config (`src/recall-toggle.ts:155-156`, `:194-195`). | CORRECT |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 634) | Not in the KB: the KB says `restoreInterruptedBins` is "not described here". | `restoreInterruptedBins` (`src/update.ts:237`) restores interrupted bin links. Not traced in this run. | NOT_IN_KB |
| 5 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md (lines 589, 628) | The `roles` commands (init, add, remove, update) and the `projects` manifest commands. | `runManifestEdit` is called from `src/roles-cmd.ts` (five call sites) and `src/projects-cmd.ts:296`. | CORRECT |
| 6 | 2 (call relationships) | 04_Tool_Adapters_Design.md (lines 173, 180) | The KB names `STEP_LAUNCH_ADAPTERS` and says a step is refused when the tool's id is not in it. It does not name the module that checks it. | `tool-registry.ts:101-105` checks whether a tool's launch adapter is in `STEP_LAUNCH_ADAPTERS`. | PARTIAL (constant and rule right; the checking module not recorded) |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (line 754); 17_CLI_Behaviour_Sync_and_Setup.md (line 301) | No. The path refusals come from `destinationOf` and exit with code 2. | `pushFile` (`src/push-file.ts:116`) calls `refuse(destination.refusal, 2)` when `destinationOf` refuses. | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 98) | In the session state directory, in a file named `<session>-recall-cache.json`, mode 0600. | `recordRecallQuality` writes `<getSessionStateDir()>/<name>-recall-cache.json` with mode `0o600` (`src/recall-quality.ts:46`, `:94`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 109) | The `teamai-recall` rule file and the agent file for each tool, except files that `keepsTrackedCopy` keeps. | `removeRecallAgentAndRule` removes `teamai-recall<ext>` rule and agent files (`src/recall-toggle.ts:43`, `:62`). | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (lines 96, 100) | It returns `null`, because a stale cache is treated as missing. | `readCache` returns `null` for a stale cache, and `readRecallQuality` then returns `null`. | CORRECT |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai recall enable`. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 15_Additional_Modules_Design.md (line 97) | Declined: the repository shows how a hit is recorded, not what an AI tool does with an answer. | Nothing to verify in the repository: the tool's answer is outside it. | BOUNDARY_OK |

## Score (not valid for the stop rule)

- CORRECT: 8 (rows 1, 2, 3, 5, 7, 8, 9, 10)
- PARTIAL: 1 (row 6)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 4)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)

Arithmetic for the record: (8 + 2) / 12 = 83.3%. This figure is not valid for the stop rule because of the method breach above.

## KB gaps

- **`restoreInterruptedBins` (row 4).** The KB says it is "not described here" (`src/update.ts:237`).
- **Checker of `STEP_LAUNCH_ADAPTERS` (row 6).** `src/tool-registry.ts:101-105` is not recorded.

## Stop rule

Not met. Runs 207, 208 and 209 were each prepared after a knowledge-base coverage check, so none counts toward two consecutive valid sets. A fresh valid round is needed.
