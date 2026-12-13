# K4 end-to-end validation, run 230

Purpose: a fresh confirmation round after run 229.

Method: the candidate files were chosen by a fixed seed (`random.seed(230)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run230.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 40_Module_Detail_Scorers_Resources_Utils.md (line 1460) | `shareGate` gates `share`: it blocks a read-only http repo and a team with recall off. | `shareGate` (`src/skill-content.ts:153`) returns the block from `shareBlock` (`:171-180`), which blocks on `http` repos and recall off. | CORRECT |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 68) | `getDashboardHtml` returns the dashboard's embedded single-page HTML. | `getDashboardHtml` (`src/dashboard-html.ts:7`); the port argument is unused. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 238) | `upsertSoulRules` writes the rules block into SOUL.md, and removes the file when the merged text is empty. | `upsertSoulRules` (`src/hermes-config.ts:137-155`). | CORRECT |
| 4 | 1 (component responsibility) | 39_Module_Detail_Session_Flow_Pkg.md (line 522) | The KB says only that `usedSkills` is imported and called in `read`. It does not say what `usedSkills` reports. | `usedSkills` (`src/skill-use.ts:469-491`) returns the sorted team skills a session used, from non-error tool calls, including subagent sessions. | NOT_IN_KB |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 154) | `reconcileAgyHooks` is called from `hooks-cmd.ts`, `uninstall.ts` and `hooks.ts`. | Callers: `src/hooks-cmd.ts:476`, `src/uninstall.ts:3073`, `src/hooks.ts:3425`, `:4082`, `:4389`. | CORRECT |
| 6 | 2 (call relationships) | 08_Workflow_Engine_Design.md (line 142) | The KB says `workflowNext` calls `leaseNext`. It does not name a caller of `workflowNext`. | `workflowNext` (`src/workflow-commands.ts:1151`) is called at `src/index.ts:915`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 852) | Yes: `projectsRemove` does not check whether members use the project. | `projectsRemove` (`src/projects-cmd.ts:442-462`): it checks only that the project exists, then removes it and warns. | CORRECT |
| 8 | 4 (where data is stored) | 39_Module_Detail_Session_Flow_Pkg.md (line 1169) | `sharedSnapshotPath` points to `~/.teamai/dashboard/reported-<name>.json`. | `sharedSnapshotPath` (`src/session-owners.ts:41-43`) joins `getMachineDashboardDir()` (`src/types.ts:2001-2003`, `<teamai home>/dashboard`) with `reported-<name>.json`. | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 232–236) | `getHermesAllowlistPath` points to `shell-hooks-allowlist.json` in the Hermes home. | `getHermesAllowlistPath` (`src/hermes-config.ts:186-188`). | CORRECT |
| 10 | 5 (error or failure) | 35_Module_Detail_Workflow_Core.md (line 386) | When the workflow has no runnable version, `admitStart` returns `workflow_not_found`. The KB does not say how `startWorkflow` writes that refusal. | `startWorkflow` writes the refusal and returns (`src/workflow-commands.ts:659-665`); the code is set at `src/workflow/engine.ts:1495`. | PARTIAL (the code is right; the KB does not cover the `startWorkflow` path) |
| 11 | 6 (knowledge boundary) | Searched the KB for dashboard load time with 500 members; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (line 477) | Declined: the repository shows the detection rule for a skill use, not what the AI tool did. | Nothing to verify in the repository: the tool's own run is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 5, 7, 8, 9)
- PARTIAL: 1 (row 10)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 4, 6)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **What `usedSkills` reports (row 4).** Not in the KB (`src/skill-use.ts:469-491`).
- **Callers of `workflowNext` (row 6).** Not in the KB. The caller is `src/index.ts:915`.
- **`startWorkflow` refusal path (row 10).** The KB names the `admitStart` return only. `startWorkflow` writes the refusal and returns (`src/workflow-commands.ts:659-665`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. The rule was recorded as met at runs 220 and 221. Runs 222 to 230 have not reproduced it, so the recorded pair has not held in the nine rounds since.

Open from earlier runs, not fixed: the backlog from runs 218 to 229 (see the quality report), which this run did not change.
