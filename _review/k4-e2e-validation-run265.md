# K4 end-to-end validation, run 265

Purpose: a fresh confirmation round after run 264.

Method: the candidate files were chosen by a fixed seed (`random.seed(265)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run265.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 707) | `resolveVizRoot` resolves the paths the visualisation reads. An explicit `--repo` path is used as given, with no shared index; otherwise the team's votes, learnings, stats and knowledge folders are used. | `resolveVizRoot` (`src/viz.ts:183-200`). | CORRECT |
| 2 | 1 (component responsibility) | Searched the KB for `deliversInstructionsByHook`; none. | The KB does not describe `deliversInstructionsByHook`. | `deliversInstructionsByHook` (`src/instruction-targets.ts:140-142`) returns true when the tool and scope have run-time blocks for hooks. | NOT_IN_KB |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 738) | `isActiveNamespace` is true when the namespace is in the active list, matched by exact spelling. | `isActiveNamespace` (`src/namespace-resolver.ts:33-34`). | CORRECT |
| 4 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 92) | `parseProcessTable` parses a process table. The KB names the function in the index row, and says the module finds the AI tool's PID, but not what the parse produces. | `parseProcessTable` (`src/pid-monitor.ts:40`) turns the table text into a map of process entries keyed by pid. | PARTIAL (the module and its purpose are named; the function's content is not) |
| 5 | 2 (call relationships) | Searched the KB for callers of `walkToNonShell`; none. | The KB does not name a caller of `walkToNonShell`. | Caller in source: `src/pid-monitor.ts:227` (same file). No caller in another module. | NOT_IN_KB |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 751) | `buildAgentModelChecks` is called from `doctor.ts`. | Caller: `src/doctor.ts:1000`. | CORRECT |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 499) | No. `hookLimitProblem` returns a message when the text is longer than the hook's limit, and null when it fits. | `hookLimitProblem` (`src/instruction-targets.ts:193-200`) returns null when `text.length <= hook.limit`, otherwise the message. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 746) | For a namespaced entry, `entryFilePath` gives `<dir>/<namespace>/<file>`. | `entryFilePath` (`src/namespaced-entries.ts:90-94`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 710); 12_Dashboard_Design.md (line 127) | Premise corrected from the KB and source: `generateReportHtml` writes no file. It builds the data, renders it and returns the HTML, which the dashboard serves at `/kb-report`. | `generateReportHtml` (`src/viz.ts:644`) returns `Promise<string>`; its caller `src/dashboard.ts:942` serves the result. | CORRECT (premise corrected from the KB and source) |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (lines 825–826) | Premise corrected from the KB and source: `isProcessAlive` does not read the process table. It uses `kill(pid, 0)`, which sends no signal, so a table read failure does not affect it. | `isProcessAlive` (`src/pid-monitor.ts:237-239`) returns `mayBeRunning(pid)`, from `@teamai/shared/process-group`. It returns true when the process exists, including when permission is denied. | CORRECT (premise corrected from the KB and source) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai viz` timing with 1,000 sessions; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (line 710) | Declined: the repository shows the report being generated, not whether a team member saw it. | Nothing to verify in the repository: a member's viewing of a report is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 3, 6, 7, 8, 9, 10)
- PARTIAL: 1 (row 4)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 2, 5)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **`deliversInstructionsByHook` (row 2).** The KB does not describe it (`src/instruction-targets.ts:140-142`).
- **Callers of `walkToNonShell` (row 5).** The KB does not name the same-file caller (`src/pid-monitor.ts:227`); it describes the walk through `resolveMonitorPid` only.
- **What `parseProcessTable` produces (row 4).** The KB names the function in the index row only (`src/pid-monitor.ts:40`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 264 (83.3%) came immediately before it, so runs 264 and 265 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 266 and 267 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 264 (see the quality report), which this run did not change.
