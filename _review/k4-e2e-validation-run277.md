# K4 end-to-end validation, run 277

Purpose: a fresh confirmation round after run 276 (58.3%). Runs 276 and 277 are not a pair. Run 277 starts a new pair candidate only if run 278 is also at or above 80%.

Method: the candidate files were chosen by a fixed seed (`random.seed(277)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run277.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method. Questions were drawn from seven of the eight chosen files; `src/default-folders.ts` contributed none.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 373) | `spliceCodexAttribution` splices the attribution setting into the Codex config text before a write. | `spliceCodexAttribution` (`src/coauthor-reconcile.ts:414`) edits the top-level keys, the region before the first `[table]` header. | CORRECT |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 82) | `buildSandboxProfileChecks` builds the doctor checks for each sandbox entry of the drivers in use: its profile, its provider, and whether it can start on this machine. | `buildSandboxProfileChecks` (`src/doctor-sandboxes.ts:20-23`). | CORRECT |
| 3 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 37) | `builtinAgentsReplacedByTeam` tells which shipped agents a team replaces by name. The KB does not describe the returned value. | `builtinAgentsReplacedByTeam` (`src/builtin-agents.ts:62-65`) returns a map from each agent to the set of replacement names. | PARTIAL (the purpose is named; the returned shape is not) |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 726) | `parseRemoteToRepo` parses a git remote URL into a repository. It returns null for a remote it does not recognise. | `parseRemoteToRepo` (`src/mr-hint.ts:165-173`) matches the TGit HTTPS and SSH forms, then the other forms. | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 378) | `reconcileCoAuthorForConfig` is called from `pull.ts`. | Caller: `src/pull.ts:5186`. No other caller. | CORRECT |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 243) | `deployBuiltinAgents` is called from `recall-toggle.ts`. | Callers: `src/recall-toggle.ts:129`, `src/pull.ts:2404`, `src/pull.ts:3118`. The KB names `recall-toggle.ts` only. | PARTIAL (one of two caller modules is named) |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 724) | No. `takePendingMrHint` moves the pending file aside before it reads it, so a hint is shown at most once. | `takePendingMrHint` (`src/mr-hint.ts:620-632`) renames the file to a per-process name before it reads it, and removes it afterwards. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 723) | `stashMrHint` keeps the hint in `<session state dir>/<sessionId>.mr-hint.pending.json`. With no hint, it removes that file. | `pendingPath` (`src/mr-hint.ts:595-597`) joins the session state directory and the file name, with the session id sanitised. `stashMrHint` (`:603-613`) removes the file when there is no hint. | CORRECT (the KB omits the sanitising of the session id; see KB gaps) |
| 9 | 4 (where data is stored) | 12_Dashboard_Design.md (line 125) | `startDashboard` serves its HTML page from `getDashboardHtml`. The KB does not say where that page comes from. | `startDashboard` (`src/dashboard.ts:515`) calls `getDashboardHtml` (`src/dashboard-html.ts:7`), which returns the page as a string built in code. | PARTIAL (the function that supplies the page is named; the module and the fact that it is built in code are not) |
| 10 | 5 (error or failure) | Searched the KB for `shouldSkipTodoWriteHint` cache read errors; the KB describes the cache's normal read and write only. | The KB does not say what happens when the cache cannot be read. | `shouldSkipTodoWriteHint` (`src/todowrite-hint.ts:84-92`) calls `readCache`; the handling of an unreadable cache was not traced. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai dashboard` start time with 2,000 sessions; none. | Declined: the KB records no duration for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 22_Module_Index_Root_B.md (line 80) | Declined: the KB and the repository show the MR hint being stashed and taken, not that a member saw it in a terminal. | Nothing to verify in the repository: what a member saw is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 1, 2, 4, 5, 7, 8)
- PARTIAL: 3 (rows 3, 6, 9)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7%.

## KB gaps

- **Returned value of `builtinAgentsReplacedByTeam` (row 3).** Not stated in the KB (`src/builtin-agents.ts:62-65`).
- **Callers of `deployBuiltinAgents` (row 6).** The KB names `recall-toggle.ts` only. Missing: `src/pull.ts:2404` and `:3118`.
- **Origin of the dashboard page (row 9).** The KB names `getDashboardHtml` but not its module, and does not say the page is built in code (`src/dashboard-html.ts:7`).
- **Cache read errors of `shouldSkipTodoWriteHint` (row 10).** Not in the KB (`src/todowrite-hint.ts:84-92`).
- **Pending hint file name (row 8, inaccuracy).** The KB gives `<sessionId>.mr-hint.pending.json`. The code sanitises the session id first (`src/mr-hint.ts:596`), so an unusual session id gives a different file name. The KB is wrong for such ids; graded CORRECT because the directory and the file shape are right.

## Stop rule

This run is valid. It scored 66.7%, below 80%. Run 276 (58.3%) came immediately before it, so runs 276 and 277 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 278 and 279 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 276 (see the quality report), which this run did not change.
