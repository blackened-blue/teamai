# K4 end-to-end validation, run 243

Purpose: a fresh confirmation round after run 242.

Method: the candidate files were chosen by a fixed seed (`random.seed(243)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run243.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 93) | The module is `src/plugin-lifecycle.ts`. The KB lists `commandFingerprint` as an export but does not say what it fingerprints. | `commandFingerprint` (`src/plugin-lifecycle.ts:95-100`) hashes the install, update and run commands with SHA-256. | PARTIAL (module correct; the content of the fingerprint is not in the KB) |
| 2 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 712); 33_Module_Detail_Root_B.md (line 290); 62_Deep_Branches_Round18.md (line 87) | The module is `src/hook-dispatch-cli.ts`. On Windows, the WMI launch starts a detached background hook child and returns once it has started. | `trySpawnDetachedViaWmi` (`src/hook-dispatch-cli.ts:191`), called from `:61`. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 594–596) | `deliveryPlaceOf` returns the scope, the team's tool paths, and the member's tool roots, with `toolRoots` defaulting to `{}`. | `deliveryPlaceOf` (`src/locate.ts:60-61`). | CORRECT |
| 4 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 40); 49_Deep_Branches_Round5.md (line 120) | `pruneLegacyBuiltinSkills` prunes legacy built-in skills, using its default name set. | `pruneLegacyBuiltinSkills` (`src/builtin-skills.ts`), as the KB cites at `:390`. | CORRECT |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 241); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (lines 168, 365) | `save-session.ts`, `contribute` and `import-from-mr` refuse a read-only team repo through the guard. | Callers: `src/push.ts:1297`, `src/save-session.ts:146`, `src/contribute.ts:396`, `src/push-file.ts:131`, `src/import-from-mr.ts:414`, `src/remove.ts:46`, `src/maintenance/promotion-publish.ts:25`, `src/pkg/commands.ts:239`. | PARTIAL (the KB names three of the eight callers) |
| 6 | 2 (call relationships) | Searched the KB for `untrackResolvedMcpFiles`; no passage. | The KB does not describe `untrackResolvedMcpFiles` or its callers. | Caller: `src/mcp-reconcile.ts:3887`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (line 49); 18_CLI_Behaviour_Machine_and_Hooks.md (line 33) | No flag exists. `assertNotReadOnly` refuses only when the team repo kind is `http`; any other kind passes. | `assertNotReadOnly` (`src/read-only.ts:10-15`) takes `localConfig` and `op`, and checks `repo.kind`. | CORRECT (premise corrected from the KB) |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 669) | `resolvedMcpFilesPath` returns null unless the scope is `project` with a project root; otherwise `managed-mcp-files.json` beside the managed MCP manifest. | `resolvedMcpFilesPath` (`src/mcp-resolved-files.ts:64-66`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 249); 22_Module_Index_Root_B.md (line 37) | `HERMES_INSTRUCTIONS_PLUGIN` is `teamai-instructions`, the name registered for the instructions plugin in Hermes's `config.yaml`. | `HERMES_INSTRUCTIONS_PLUGIN = 'teamai-instructions'` (`src/hermes-hooks.ts:34`). | CORRECT |
| 10 | 5 (error or failure) | Searched the KB for `removeHermesA2aControl` behaviour; no passage. | The KB does not describe what it does without its control record. | `removeHermesA2aControl` (`src/hermes-hooks.ts:226-234`) returns when the hook directory is missing, and removes a file only when it carries teamai's marker. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `reconcilePlugins` throughput with 500 members; none. | Declined: the KB records no rate for that input. | Nothing to verify: no throughput figure in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 32_Module_Detail_Root_A.md (line 617) | Declined: the repository shows the filter rule, not what a viewer's browser displayed. | Nothing to verify in the repository: a browser's render is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 2, 3, 4, 7, 8, 9)
- PARTIAL: 2 (rows 1, 5)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 6, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7%.

## KB gaps

- **`commandFingerprint` (row 1).** The KB names it without describing it (`src/plugin-lifecycle.ts:95-100`).
- **Callers of `assertNotReadOnly` (row 5).** The KB names three of the eight callers. The other five are in `push.ts`, `push-file.ts`, `remove.ts`, `maintenance/promotion-publish.ts` and `pkg/commands.ts`.
- **`untrackResolvedMcpFiles` and its caller (row 6).** The KB does not describe it (`src/mcp-reconcile.ts:3887`).
- **`removeHermesA2aControl` with no hook directory (row 10).** The KB does not describe it (`src/hermes-hooks.ts:226-234`).

## Stop rule

This run is valid. It scored 66.7%, below 80%. Runs 239 to 242 were 91.7%, 75.0%, 75.0% and 75.0%, so no consecutive pair at or above 80% exists after run 239. The stop rule remains recorded as met at runs 232 to 235. A new consecutive pair needs runs 243 and 244 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 242 (see the quality report), which this run did not change.
