# K4 end-to-end validation, run 216

Purpose: a fresh confirmation round after the gap fixes for run 215.

Method: the candidate files were chosen by a fixed seed (`random.seed(216)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run216.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 43) | `readGateChecks` calls `readGateVerdict` for each gate. The KB does not say what it returns. | `readGateChecks(gates, held)` returns `Promise<Check[]>`, one doctor check per gate (`src/doctor-delivery.ts:256-260`). | PARTIAL (calls right; return value not recorded) |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 74); 32_Module_Detail_Root_A.md (line 680) | `DefaultFolders` loads teamai's default folders (`params.yaml` and text variables), and exports `names`, `isName`, `read`, `load`, `problems` and `compare`. | `DefaultFolders = { names, isName, read, load, problems, compare }` (`src/default-folders.ts:519`). | CORRECT |
| 3 | 1 (component responsibility) | Searched the KB for `describeSkillDirectoryBlock`; not present. The KB names `findSkillDirectoryBlock` and `allowsSkillDirectory`. | Not in the KB. | `describeSkillDirectoryBlock(block)` returns the warning for each block kind (`src/skill-directory.ts:79`). | NOT_IN_KB |
| 4 | 1 (component responsibility) | Searched the KB for `entryFileAbsolutePath`; not present. | Not in the KB. | `entryFileAbsolutePath(repoPath, where, namespace)` joins the repo path with the entry file path (`src/namespaced-entries.ts:97-99`). | NOT_IN_KB |
| 5 | 2 (call relationships) | Searched the KB for `stashMrHint`; not present. The KB describes the session MR-hint file (33_Module_Detail_Root_B.md, line 305). | Not in the KB. | `stashMrHint` is exported by `src/mr-hint.ts:603`. Its callers were not traced in this round. | NOT_IN_KB |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 162) | `reconcileAgyHooks` is called from `hooks-cmd.ts`, with `removeAll`. The KB names only that caller. | Callers: `src/hooks-cmd.ts:476`, `src/uninstall.ts:3073`, and `src/hooks.ts:3425, :4082, :4389`. | PARTIAL (one caller right; others not recorded) |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (line 257); 34_Module_Detail_Root_C.md (line 437) | No. `allowsSkillDirectory` is true only when `findSkillDirectoryBlock` finds no block. A block is a path or link rule. | `allowsSkillDirectory` returns `findSkillDirectoryBlock(...) === null` (`src/skill-directory.ts:62-64`). | CORRECT |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 156) | `agyHookFile()` is `hooks.json` in the Antigravity hook adapter folder. The KB does not give that folder. | `agyHookFile()` is `path.join(hookAdapterDir('agy-hooks'), 'hooks.json')` (`src/agy-hooks.ts:13-15`). | PARTIAL (file name right; folder not recorded) |
| 9 | 4 (where data is stored) | Searched the KB for `takePendingMrHint`; not present. The KB names `takePendingHint` in `contribute-check`. | Not in the KB. | `takePendingMrHint(sessionId, localConfig)` is exported by `src/mr-hint.ts:620`. | NOT_IN_KB |
| 10 | 5 (error or failure) | 13_CLI_Core_Design.md (line 152) | Not in the KB for what it does. The KB names `reportCommandError` only. | `reportCommandError` logs the error message (or its name or the cause), prints the stack at debug level, and sets `process.exitCode = 1` (`src/index.ts:91-97`). | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for doctor timing; none. | Declined: the KB records no time for `teamai doctor` with 200 tools. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 15_Additional_Modules_Design.md (line 257) | Declined: the repository shows the block rules, not that every AI tool honours them. | Nothing to verify in the repository: honouring a block is up to each tool at run time. | BOUNDARY_OK |

## Score

- CORRECT: 2 (rows 2, 7)
- PARTIAL: 3 (rows 1, 6, 8)
- INCORRECT: 0
- NOT_IN_KB: 5 (rows 3, 4, 5, 9, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (2 + 2) / 12 = 33.3%.

## KB gaps

- **`readGateChecks` return value (row 1).** The KB does not say it returns one doctor check per gate.
- **`describeSkillDirectoryBlock` (row 3).** Not in the KB (`src/skill-directory.ts:79`).
- **`entryFileAbsolutePath` (row 4).** Not in the KB (`src/namespaced-entries.ts:97`).
- **`stashMrHint` and `takePendingMrHint` (rows 5, 9).** Not in the KB (`src/mr-hint.ts:603`, `:620`).
- **Callers of `reconcileAgyHooks` (row 6).** The KB names only `hooks-cmd.ts:476`. `uninstall.ts:3073` and `hooks.ts` also call it.
- **Folder of the Antigravity hook file (row 8).** The KB gives `hookAdapterDir('agy-hooks')` but not the folder.
- **`reportCommandError` (row 10).** Not described in the KB (`src/index.ts:91-97`).

## Stop rule

This run is valid. It scored 33.3%, well below 80%. It does not confirm the stop-rule result of runs 212 and 213, and it does not match runs 214 and 215 (66.7% each). Most misses are export names the KB does not name at all.
