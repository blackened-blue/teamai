# K4 end-to-end validation, run 281

Purpose: a fresh confirmation round after run 280 (83.3%). Runs 280 and 281 are consecutive, so they form the pair the stop rule asks for.

Method: the candidate files were chosen by a fixed seed (`random.seed(281)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run281.md`, from export and file names only. The knowledge base was read after the questions were fixed. Seven of the eight chosen files produced questions: `api-key.ts` (rows 1, 5, 8), `env-exec.ts` (rows 2, 10), `codebase.ts` (row 3), `mcp-git-exclude.ts` (rows 4, 7), `outcomes.ts` (row 9), `viz-render.ts` (row 6), and `hermes-hooks.ts` (row 12, a boundary question). `src/mcp-reconcile.ts` contributed no question.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (lines 172–179) | `resolveApiKey` reads `TEAMAI_API_TOKEN`, then `TEAMAI_API_KEY`, then the key file `~/.teamai/apikey`; it returns null when none is set. | `resolveApiKey` (`src/api-key.ts:30-43`): env at `:31-33`, file at `:35-39`. | CORRECT |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (lines 916–918) | `commandSignalPolicy` decides which signals teamai forwards to the command and which it ignores, depending on whether the command shares the terminal's foreground group. | `commandSignalPolicy` (`src/env-exec.ts:60-65`): with the terminal reaching the command, `SIGINT`/`SIGQUIT` are ignored; otherwise they are forwarded. | CORRECT |
| 3 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 56) | `gatherRepoContext` gathers recent commits, the file tree, package dependencies, entry commands and doc summaries, under size caps. | `gatherRepoContext` (`src/codebase.ts:33`). | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 640) | `findMcpGitExcludes` groups the exclude files of the repositories the directories are in, with each pattern and the files it protects. | `findMcpGitExcludes` (`src/mcp-git-exclude.ts:182-189`) groups roots by `excludeFile`. | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 178) | `saveApiKey` is called from `init.ts`. | Caller: `src/init.ts:1031`; no other caller in `src`. | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (lines 699–701) | `renderReport` is called from `viz.ts`: `generateReportHtml` calls it at `viz.ts:644-648`. | Caller: `src/viz.ts:648`; no other caller in `src`. | CORRECT |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 638) | The KB says `ensureExcludedFromGit` calls `ensure` and reports an outside-repo result as excluded. It does not say what happens to a file already excluded. | `ensureExcludedFromGit` (`src/mcp-git-exclude.ts:143-156`) calls `ensure`. In `ensureOne` (`src/git-exclude.ts`), `addLine` returns null when the line is already in the exclude file, so the line is not added a second time. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 172) | `getApiKeyPath` points at `<user home>/.teamai/apikey`. | `getApiKeyPath` (`src/api-key.ts:22-24`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 795) | The question assumed a store. `addOutcomeStats` stores nothing: it returns a structured copy of `existing` with the deltas added, and writes nothing. | `addOutcomeStats` (`src/outcomes.ts:38-50`). | CORRECT (false premise disclosed) |
| 10 | 5 (error or failure) | Searched the KB for `terminalReachesCommand`; no hit. The KB describes the signal rule (`32_Module_Detail_Root_A.md`, line 918) but not this function. | Not in the KB: the KB does not say what happens when the process groups cannot be read. | `terminalReachesCommand` (`src/env-exec.ts:74-80`): when `ownGroups()` returns undefined, the expression is false, so the command is treated as not sharing the terminal. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `5,000 sessions` and `teamai viz` timing; no hit. | Declined: the KB records no render time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 249) | Declined: the KB gives the plugin name and its constants, not whether a running Hermes loaded it. | Nothing to verify in the repository: loading by a running tool is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 3, 4, 5, 6, 8, 9)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 7, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

Question-quality note: row 9 assumed that `addOutcomeStats` stores something. The function returns a copy and writes nothing, which the KB states. The question was graded on what the function does, as in run 273.

## KB gaps

- **Behaviour when a line is already excluded (row 7).** The KB does not say that `ensureExcludedFromGit` leaves an existing exclude line alone (`src/git-exclude.ts` `ensureOne`, `addLine`).
- **`terminalReachesCommand` (row 10).** The KB does not name the function. The unreadable-groups path (`src/env-exec.ts:74-80`) returns false and is not stated.

## Stop rule

This run is valid. It scored 83.3%, at or above 80%.

Run 280 (83.3%) came immediately before it. Runs 280 and 281 are consecutive, both at or above 80%, so they form a pair, and the stop rule is met again. The stop rule was previously recorded at runs 232 to 235 and at the pair 250 and 251.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 280 (see the quality report), which this run did not change.
