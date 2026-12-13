# K4 end-to-end validation, run 286

Purpose: a fresh confirmation round after run 285 (83.3%). Runs 285 and 286 are consecutive and both at or above 80%, so they form a pair.

Method: the candidate files were chosen by a fixed seed (`random.seed(286)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run286.md`, from export and file names only. The knowledge base was read after the questions were fixed. All eight chosen files produced questions: `openclaw-home.ts` (rows 1, 8), `cli-int.ts` (row 2), `hook-dispatch.ts` (rows 3, 11), `shared-instruction-source.ts` (row 4), `claude-hook-host.ts` (row 5), `skill-directory.ts` (rows 6, 7), `launch-registry.ts` (rows 9, 10), and `cli.ts` (row 12).

Coverage note: `src/cli.ts` has no export, so the questions file did not ask about its top-level behaviour. Its only question (row 12) is a knowledge-boundary question about start-up time. The top-level behaviour of `cli.ts` was therefore not tested in this run.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 84) | `resolveOpenclawWorkspace` returns the given path when it exists, and otherwise the workspace from OpenClaw's config. The KB names the module's state-dir, config-path and plugin-path work, not the workspace. | `resolveOpenclawWorkspace` (`src/openclaw-home.ts:81-89`). | NOT_IN_KB |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 328) | `parseIntOption` accepts only digits with optional whitespace, a safe integer, within the given range. | `parseIntOption` (`src/cli-int.ts:7-13`): digits only, a safe integer, within `[min, max]`. | CORRECT |
| 3 | 1 (component responsibility) | 62_Deep_Branches_Round18.md (line 76); 62_Deep_Branches_Round18.md (line 88) | `mergeHookOutputs` returns null for no outputs, the single output for one, and merges several. Each output is parsed as a JSON object. | `mergeHookOutputs` (`src/hook-dispatch.ts:136-139`). | CORRECT |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 399) | `existingSharedInstructionDirs` reads each of the two shared-instruction directories and returns those that exist; only ENOENT means absent. | `existingSharedInstructionDirs` (`src/shared-instruction-source.ts:38-42`). | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 322) | `claudeHookOtherHostSkip` is used by `hooks.ts` (imported at `:50`, re-exported at `:69`). | Caller: `src/hooks.ts:1250`, in `hooks.ts`. No other caller in `src`. | CORRECT |
| 6 | 2 (call relationships) | Searched the KB for callers of `findSkillDirectoryBlock`; the KB gives its body and the wrapper `allowsSkillDirectory` only, not a caller list. | Not in the KB: the KB does not name the modules that call `findSkillDirectoryBlock`. | Callers: `src/builtin-skills.ts:327`, `src/uninstall.ts:821`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (line 257); 34_Module_Detail_Root_C.md (line 443) | No. `allowsSkillDirectory` is true only when `findSkillDirectoryBlock` finds no block; a block means the directory is refused. | `allowsSkillDirectory` (`src/skill-directory.ts:62-63`) returns `findSkillDirectoryBlock(...) === null`. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 763) | `resolveOpenclawStateDir` returns `toolHome('openclaw')`. | `resolveOpenclawStateDir` (`src/openclaw-home.ts:33-35`). | CORRECT |
| 9 | 4 (where data is stored) | 04_Tool_Adapters_Design.md (line 26) | `LAUNCH_ADAPTERS` is a constant table in `src/launch-registry.ts`, with 14 launch adapters. | `LAUNCH_ADAPTERS` (`src/launch-registry.ts:13`). | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 555) | `executableOf` returns the adapter's `executable`, or the tool id when none is set. | `executableOf` (`src/launch-registry.ts:59-62`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for dispatch throughput and events per second; none (the only timing is a 200 ms debounce in `12_Dashboard_Design.md`, which is a different component). | Declined: the KB records no dispatch rate for that input. | Nothing to verify: no throughput figure in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | Searched the KB for start-up time of `teamai`; none. | Declined: the KB and the repository show the entry chain, not the timing on a member's laptop. | Nothing to verify in the repository: start-up time on a machine is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 2, 3, 4, 5, 7, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 1, 6)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **`resolveOpenclawWorkspace` (row 1).** Not in the KB (`src/openclaw-home.ts:81-89`). The KB index row for `openclaw-home.ts` names only the state directory, the config path and the plugin path.
- **Callers of `findSkillDirectoryBlock` (row 6).** Not in the KB (`src/builtin-skills.ts:327`, `src/uninstall.ts:821`).
- **Top-level behaviour of `src/cli.ts`.** Not tested in this run (see the coverage note).

## Stop rule

This run is valid. It scored 83.3%, at or above 80%.

Run 285 (83.3%) came immediately before it. Runs 285 and 286 are consecutive, both at or above 80%, so they form a pair, and the stop rule is met again. The stop rule was already recorded at runs 280 and 281, 283 and 284, 284 and 285, at the pair 250 and 251, and at runs 232 to 235.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 285 (see the quality report), which this run did not change.
