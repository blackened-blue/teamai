# K4 end-to-end validation, run 246

Purpose: a fresh confirmation round after run 245.

Method: the candidate files were chosen by a fixed seed (`random.seed(246)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run246.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 289) | `cacheCmd` runs the import cache status, or garbage collection with `--cache-gc`. | `cacheCmd` (`src/cache-cmd.ts:72-80`). | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 813) | `resolvePiProjectExtensionsDir` resolves the legacy project directory `<baseDir>/.pi/extensions`, which is used only to clean up old copies. | `resolvePiProjectExtensionsDir` (`src/pi-hooks.ts:38-40`) returns `<baseDir>/.pi/extensions`. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 487–495) | `registerRunningInstallation` refreshes this machine's record of the running copy, from its version and entry path, and rewrites the inventory. | `registerRunningInstallation` (`src/installations.ts:135`). | CORRECT |
| 4 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 50); 33_Module_Detail_Root_B.md (line 417) | `parseLearningDraft` parses the learning draft the AI wrote, for the MR import. | Called at `src/import-from-mr.ts:154`. | CORRECT |
| 5 | 2 (call relationships) | 14_Uncovered_Modules_Design.md (line 107) | `withCheckoutRole` is called from `config.ts`, `workflow/place/clone.ts` and `workflow/place/role-copy.ts`. | Calls: `src/config.ts:145` (and the `applyRoleAssignment` call sites, all in `config.ts`), `src/workflow/place/clone.ts:276`, `src/workflow/place/role-copy.ts:127`. | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 506) | `showStats` is called from the `stats` command in `src/index.ts`, at lines 1380–1387. | Call: `src/index.ts:1386-1387`. | CORRECT |
| 7 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md (lines 573–578) | Partly. A same-named server that teamai does not manage is skipped, and only `--force` overwrites it. The KB does not say whether teamai may write into a file it did not create. | The collision rule is in `src/mcp-reconcile.ts:151`, `:3947-3952`, and the force path at `:3996`. The file-level rule is not in the KB. | PARTIAL (the server-level rule is in the KB; the file-level question is not) |
| 8 | 4 (where data is stored) | 22_Module_Index_Root_B.md (line 58); 33_Module_Detail_Root_B.md (line 489) | `installationsPath` is `installations.json` under the teamai home. | `installationsPath` (`src/installations.ts:44-46`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 813–814) | `PI_HOOK_FILE` is `teamai-hooks.ts`, written under the Pi extension hook directory (`hookAdapterDir('pi-extension')`). | `PI_HOOK_FILE = 'teamai-hooks.ts'` (`src/pi-hooks.ts:33`); written at `:269-270`. | CORRECT |
| 10 | 5 (error or failure) | 14_Uncovered_Modules_Design.md (line 116) | When the checkout-roles file is unreadable, `recordCheckoutRole` does not write it. | `recordCheckoutRole` (`src/checkout-roles.ts:64-70`) returns `unreadable` without writing. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai stats` timing with 2 million usage events; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 813); searched the KB for a Pi application load record; none. | Declined: the repository shows the extension file and its directory, not whether the Pi application loaded it. | Nothing to verify in the repository: loading by a running application is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 9 (rows 1, 2, 3, 4, 5, 6, 8, 9, 10)
- PARTIAL: 1 (row 7)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (9 + 2) / 12 = 91.7%.

## KB gaps

- **File-level write rule of `mcpInject` (row 7).** The KB describes the server-level collision rule and `--force` (`18_CLI_Behaviour_Machine_and_Hooks.md`, lines 573–578). It does not say whether teamai may write into a file it did not create.

## Stop rule

This run is valid. It scored 91.7%, at or above 80%. Run 245 (66.7%) came immediately before it, so run 246 does not complete a consecutive pair. A consecutive pair at or above 80% needs run 247 at or above 80% as well.

The stop rule remains recorded as met at runs 232 to 235. This run is the first valid set at or above 80% since run 239, and it is not yet a pair.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 245 (see the quality report), which this run did not change.
