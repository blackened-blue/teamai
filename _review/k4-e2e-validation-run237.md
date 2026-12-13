# K4 end-to-end validation, run 237

Purpose: a fresh confirmation round after run 236.

Method: the candidate files were chosen by a fixed seed (`random.seed(237)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run237.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 218); 23_Module_Index_Root_C.md (line 44) | `effectiveRoles` gives the effective roles of a scope and their source: the assignment, the local config, or none. | `effectiveRoles` (`src/roles-cmd.ts:180-190`) returns the roles, the primary role, and the source. | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 771) | `resolveOpenClawHooksDir` returns `<OpenClaw state dir>/hooks` for `openclaw`, and `~/.<tool>/hooks` for other tools. | `resolveOpenClawHooksDir` (`src/openclaw-hooks.ts:51-55`). | CORRECT |
| 3 | 1 (component responsibility) | Searched the KB for `isDshInstalled`; none. | Not in the KB. | `isDshInstalled` (`src/dsh-hooks.ts:29-31`) returns whether `toolHome('dsh')` exists. | NOT_IN_KB |
| 4 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 65); 33_Module_Detail_Root_B.md (lines 560–565) | `lintResourceGraph` counts relations, resources with no relation, and unresolved relations for `codebase --lint`. | `lintResourceGraph` (`src/lint-resource-graph.ts`), with `computeLintResourceGraph` and `memberScopeGraphs`. | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for `isCacheValid`; none. | Not in the KB. | `isCacheValid` (`src/update.ts:353`) has one caller, `src/update.ts:1046`, in its own file. No caller in another file was found. | NOT_IN_KB |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 562) | `memberScopeGraphs` is called by `viz.ts`, and by `lintResourceGraph` in its own file. | Call: `src/viz.ts:506`; `src/lint-resource-graph.ts:296`. | CORRECT |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (line 407) | No: with no team config, `skillShow` shows only the skills the installed CLI serves. Any other name is refused with `not found` and exit 1. | `skillShow` (`src/skill-cmd.ts:70-76`). | CORRECT |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 865) | `DSH_HOOK_CONFIG_FILE` is `hooks.json`. | `DSH_HOOK_CONFIG_FILE` (`src/dsh-hooks.ts:20-23`). | CORRECT |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 861) | `resolveDshHookConfigPath` is `hooks.json` in the `.teamai/dsh/` folder under the host home. | `resolveDshHookConfigPath` (`src/dsh-hooks.ts:33-35`). | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 672) | When the CLI entry exists in the package directory, `restoreInterruptedInstall` returns `null` and changes nothing. | `restoreInterruptedInstall` (`src/update.ts:172`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai cache` timing with a 10 GB cache; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 12_Dashboard_Design.md (lines 10, 15) | Declined: the repository shows the SSE push on `127.0.0.1`, not what a given page shows in real time. | Nothing to verify in the repository: what a page shows in a browser is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 4, 6, 7, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 3, 5)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **`isDshInstalled` (row 3).** Not in the KB (`src/dsh-hooks.ts:29-31`). It is called from `src/doctor-delivery.ts:1291` and `src/hooks.ts:4423`.
- **Callers of `isCacheValid` (row 5).** Not in the KB. The only caller is `src/update.ts:1046`.

## Stop rule

This run is valid. It scored 83.3%, at or above 80%. Run 236 (75.0%) came immediately before it, so runs 236 and 237 are not a consecutive pair at or above 80%. The earlier stop rule remains recorded as met at runs 232 to 235.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 236 (see the quality report), which this run did not change.
