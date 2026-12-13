# K4 end-to-end validation, run 276

Purpose: a fresh confirmation round after run 275 (75.0%). Runs 275 and 276 are not a pair. Run 276 starts a new pair candidate only if run 277 is also at or above 80%.

Method: the candidate files were chosen by a fixed seed (`random.seed(276)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run276.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method. Questions were drawn from five of the eight chosen files: `src/claude-hook-host.ts`, `src/tool-home-record.ts`, `src/hook-dispatch.ts`, `src/exclude.ts` and `src/update.ts`. `src/import.ts`, `src/digest-failures.ts` and `src/tools.ts` contributed no question.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 44) | `claudeHookOtherHostSkip` decides that a Claude settings hook is skipped because another host (Cursor, or Copilot CLI in self mode) runs it. | `claudeHookOtherHostSkip` (`src/claude-hook-host.ts:161-169`) returns the skip reason for a hook that another host runs, chosen by whether PowerShell is used and whether a Copilot event is present. | CORRECT |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (lines 587–588) | `nextToolHomes` decides what to record as a tool home. For `init`, a blank value can replace a recorded home. | `nextToolHomes` (`src/tool-home-record.ts:46-54`). | CORRECT |
| 3 | 1 (component responsibility) | 10_Hooks_Design.md (lines 14, 44, 57) | `createDispatcher` builds the dispatcher that routes a hook event to the handlers registered for that event and matcher, with a per-handler timeout and isolation. | `createDispatcher` (`src/hook-dispatch.ts:206-208`) filters the handlers by event and matcher. | CORRECT |
| 4 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 976); 21_Module_Index_Root_A.md (line 96) | `excludeList` lists the skills kept out of delivery, reading the config read-only. | `excludeList` (`src/exclude.ts:36-39`) reads `excludedSkills` with a dry-run load. | CORRECT |
| 5 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md (line 220); 23_Module_Index_Root_C.md (line 80) | `recordToolHomes` is called from `init`. The module index says the record covers what `init` and `pull` observed. The KB names the `init` call site only. | Callers: `src/init.ts:1120`, `:1841`, `:2940`, and `src/pull.ts:1987`. | PARTIAL (`init.ts` is named with its call site; `pull.ts` is implied by the module row only) |
| 6 | 2 (call relationships) | 62_Deep_Branches_Round18.md (line 76) | `mergeHookOutputs` is used by `hook-dispatch.ts` at line 291. The KB names no caller in another module. | Callers: `src/hook-dispatch.ts:291`, `:295` (same file), and `src/codex-team-hooks.ts:332` (another module). | NOT_IN_KB (the KB names only the in-file caller, so the other caller cannot be drawn from it) |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (line 200) | Yes, it refuses a second add: a name already present is skipped and the output is "Already excluded." | `excludeAdd` (`src/exclude.ts:52-66`) skips names already in the set and logs `Already excluded.` when nothing is added. | CORRECT |
| 8 | 4 (where data is stored) | Searched the KB for `COPILOT_RUNS_ENTRIES_SOURCE`; none. | The KB does not describe `COPILOT_RUNS_ENTRIES_SOURCE`. | `COPILOT_RUNS_ENTRIES_SOURCE` (`src/claude-hook-host.ts:76`) is a constant array of JavaScript source lines for `copilotRunsEntries`, not a path. The question's word "points" does not fit; graded on what the KB says. | NOT_IN_KB |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 664) | `restoreInterruptedBins` puts back the shims that an interrupted update left out. The KB does not say where. | `restoreInterruptedBins` (`src/update.ts:237-262`) renames the moved-aside files into `<prefix>/bin` and then `<prefix>`, for the plain, `.cmd` and `.ps1` forms, and skips any destination that exists. | PARTIAL (the purpose is named; the locations are not) |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (lines 656, 671) | The KB gives the 5-second version check timeout and what `fetchLatestVersion` is for. It does not say what the function returns when the registry does not answer. | `fetchLatestVersion` (`src/update.ts:319-348`) runs `npm view` with the timeout, logs `Version check failed` on error and returns `null`. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai exclude add` timing with 500 skills; none. | Declined: the KB records no duration for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 21_Module_Index_Root_A.md (line 44) | Declined: the KB and the repository show the skip decision, not that a Claude hook from another host was skipped on this member's machine. | Nothing to verify in the repository: what happened on a member's machine is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 1, 2, 3, 4, 7)
- PARTIAL: 2 (rows 5, 9)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 6, 8, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3%.

## KB gaps

- **Caller in another module of `mergeHookOutputs` (row 6).** Not in the KB (`src/codex-team-hooks.ts:332`).
- **Call site of `recordToolHomes` in `pull.ts` (row 5).** The KB names `init.ts:2940` only (`src/pull.ts:1987`).
- **`COPILOT_RUNS_ENTRIES_SOURCE` (row 8).** Not in the KB (`src/claude-hook-host.ts:76`).
- **Locations written by `restoreInterruptedBins` (row 9).** Not in the KB (`src/update.ts:237-262`).
- **Result of a failed version check (row 10).** The KB does not say that `fetchLatestVersion` returns `null` on failure (`src/update.ts:319-348`).

## Question quality note

Question 8 asked where `COPILOT_RUNS_ENTRIES_SOURCE` "points". The constant is source text, not a path. The question was written from the name alone and should have asked what the constant holds. It is graded on what the KB says, which is nothing. The same issue appeared in run 273 (`reviewBranchDir`, "locate"); there the answer was graded on what the function does, because the KB did describe it.

## Stop rule

This run is valid. It scored 58.3%, below 80%. Run 275 (75.0%) came immediately before it, so runs 275 and 276 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 277 and 278 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 275 (see the quality report), which this run did not change.
