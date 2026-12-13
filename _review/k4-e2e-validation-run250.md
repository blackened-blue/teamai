# K4 end-to-end validation, run 250

Purpose: a fresh confirmation round after run 249.

Method: the candidate files were chosen by a fixed seed (`random.seed(250)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run250.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

Note on this set: every function asked about has a name in the knowledge base. A full score here reflects the seeded sample, which happened to hit covered functions. It is not evidence that coverage is complete.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 58); 33_Module_Detail_Root_B.md (line 490) | `readInstallations` reads the machine's record of each teamai copy from `installations.json`. On any read or parse error it returns an empty list. | `readInstallations` (`src/installations.ts:53-67`) parses `installations.json` and returns `[]` on failure. | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 528) | `reconcileKiroTeamHooks` writes or removes Kiro's team-hook file so it matches the team's declared hooks. It throws when the file is not owned by teamai. | `reconcileKiroTeamHooks` (`src/kiro-hooks.ts:68-75`). | CORRECT |
| 3 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md (lines 218–221); 23_Module_Index_Root_C.md (line 28) | `readGateVerdict` returns the verdict for a read gate. For Codex project trust it returns met when trusted, `unanswered` when no entry decides, and `blocked` otherwise. | `readGateVerdict` (`src/read-gates.ts:75-86`) switches on the gate kind and reads the Codex project trust. | CORRECT |
| 4 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 37); 02_Default_Resources_Design.md (line 55) | `deployBuiltinAgents` deploys the shipped subagent `teamai-recall` into each tool's agents folder on pull, unless a team replaces it by name. | `deployBuiltinAgents` (`src/builtin-agents.ts:226-241`) reads the built-in agents directory and deploys from it. | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 495) | `registerRunningInstallation` is called only from the CLI entry, `src/index.ts:2722-2724`. | Call: `src/index.ts:2724`. No other caller outside `installations.ts`. | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 341) | `collectSession` is called by `src/save-session.ts:74`. | Call: `src/save-session.ts:74`. No other caller. | CORRECT |
| 7 | 3 (allowed or refused) | 21_Module_Index_Root_A.md (line 44); 32_Module_Detail_Root_A.md (lines 319–322) | No. `claudeHookOtherHostSkip` only adds the skip for a hook that another host (Cursor, or Copilot in self mode) runs. A hook that belongs to Claude Code is not skipped by it. | `claudeHookOtherHostSkip` (`src/claude-hook-host.ts:161-180`) returns a guard that exits when another host runs the hook; the Claude hook entry is still written. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 489) | `installationsPath` is `<teamai home>/installations.json`. | `installationsPath` (`src/installations.ts:44-46`) joins the teamai home with `installations.json`. | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (lines 239, 339) | `appendMonthlyLog` writes `<dir>/<month>.md`, where the directory is passed in by the caller. For the default caller it is the session logs directory. | `appendMonthlyLog` (`src/session-collector.ts:220-255`) writes `<dir>/<month>.md`. The caller `src/save-session.ts:92` passes `getSessionLogsDir()`. | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 490) | `readInstallations` returns `[]` when the file is not valid JSON. | `readInstallations` (`src/installations.ts:65-66`): the `catch` returns `[]`. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai pull` timing with 500 agents; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 528) | Declined: the repository shows what teamai writes, not whether Kiro loaded it. | Nothing to verify in the repository: an IDE's loading is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 10 (rows 1 to 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (10 + 2) / 12 = 100.0%.

## KB gaps

None found in this set.

## Stop rule

This run is valid. It scored 100.0%, at or above 80%. Run 249 (75.0%) came immediately before it, so run 249 does not pair with it. Run 250 is the first set at or above 80% since run 246.

The stop rule remains recorded as met at runs 232 to 235. A new consecutive pair would be runs 250 and 251, and it needs run 251 at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 249 (see the quality report), which this run did not change.
