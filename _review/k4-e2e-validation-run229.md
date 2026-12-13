# K4 end-to-end validation, run 229

Purpose: a fresh confirmation round after run 228.

Method: the candidate files were chosen by a fixed seed (`random.seed(229)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run229.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 921) | `resolveLegacyRole` returns the config unchanged when an assignment is set. The KB does not describe the migration it does otherwise. | `resolveLegacyRole` (`src/config.ts:86-92`): an assignment returns the config; the migration branch is below that. | PARTIAL (the unchanged case is right; the migration is not in the KB) |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 846); 22_Module_Index_Root_B.md (line 95) | `seedInheritedCheckoutRoots` creates the inherited tool roots and returns `seeded`, or `not-needed` or `source-missing`. | `seedInheritedCheckoutRoots` (`src/project-agent-root.ts:152-163`). | CORRECT |
| 3 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md (line 594) | `pushManifestChange` branches from an unused name, commits only `manifest/`, pushes, and opens a pull request. | `pushManifestChange` (`src/manifest-edit.ts:68-113`). | CORRECT |
| 4 | 1 (component responsibility) | 15_Additional_Modules_Design.md (line 139); 21_Module_Index_Root_A.md (line 94) | `resolveTeamEnv` computes the value of each variable and declared secret of the member's scope env, with its source. | `resolveTeamEnv` (`src/env-resolution.ts:117-121`). | CORRECT |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (lines 664, 671) | The KB describes `restoreInterruptedBins` and does not name its callers. | All four calls are inside `src/update.ts` (`:1166`, `:1189`, `:1413`, `:1505`). | NOT_IN_KB |
| 6 | 2 (call relationships) | 76_Deep_Branches_Round32.md (line 100) | `workflowRespond` is called by the `workflow respond` command in `src/index.ts`. | Called at `src/index.ts:937-939`. | CORRECT |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 837) | No: the script path must stay inside the clone, symlinks included. | `runDeclaredPostPull` checks the path (`src/post-pull.ts:96-99`). | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 670) | `fetchLatestVersion` does not cache anything. Its caller `checkForUpdate` saves the answer in `state.json`. | `fetchLatestVersion` (`src/update.ts:319`) asks the registry; the saved fields are in `src/update.ts:1068-1073`. | CORRECT (premise corrected from the KB) |
| 9 | 4 (where data is stored) | 06_Codebase_Knowledge_Design.md (line 23); 08_Workflow_Engine_Design.md (lines 134–138) | The KB describes the flow of `runShortcut` through `runShortcutIn`. It does not say where the run is recorded. | `runShortcut` (`src/workflow-commands.ts:816-835`). The record location was not traced in this run. | NOT_IN_KB |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (lines 611–616); 17_CLI_Behaviour_Sync_and_Setup.md (line 594) | A failed push is logged and sets exit code 1. | `runManifestEdit` (`src/manifest-edit.ts:56-64`); `Push failed` and exit 1 (`:110-111`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai update` timing on a slow connection; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 08_Workflow_Engine_Design.md (lines 134–138) | Declined: the repository shows how a run starts, not whether it finishes. | Nothing to verify in the repository: a run's result depends on its steps at run time. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 2, 3, 4, 6, 7, 8, 10)
- PARTIAL: 1 (row 1)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 5, 9)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Migration branch of `resolveLegacyRole` (row 1).** The KB does not describe it (`src/config.ts:86-92`).
- **Callers of `restoreInterruptedBins` (row 5).** Not in the KB. All four calls are inside `src/update.ts` (`:1166`, `:1189`, `:1413`, `:1505`).
- **Where `runShortcut` records the run (row 9).** Not in the KB (`src/workflow-commands.ts:816-835`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. The rule was recorded as met at runs 220 and 221. Runs 222 to 229 are all below 80%, so the recorded pair has not held in the eight rounds since.

Open from earlier runs, not fixed: the backlog from runs 218 to 228 (see the quality report), which this run did not change.
