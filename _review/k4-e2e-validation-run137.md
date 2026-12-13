# K4 E2E validation, run 137

Answers from the knowledge base only. Source questions: `_review/k4-questions-run137.md`. Routing followed from README.md (Rules 1 and 4, priority P1 to P3). No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 60_Deep_Branches_Round16.md §1 "Step deadline"; 35_Module_Detail_Workflow_Core.md (limits.ts, exports) | ownDeadline ignores the step's own timeout for a for_each item; only the timeout of the workflow file the step runs (runs.timeout, when it is a workflow file) can bound it | not checked | pending |
| 2 | 1 (component responsibility) | 60_Deep_Branches_Round16.md §1 "Run deadline while finally steps run"; 35_Module_Detail_Workflow_Core.md (runDeadline, :156) | With finalizing set, runDeadline returns run.finalizing.until instead of the minimum of the workflow timeout and workflow start --timeout; the KB implies both are ignored but does not state it outright | not checked | pending |
| 3 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md, `teamai hooks list` "Skip rules"; 33_Module_Detail_Root_B.md (hooksList) | A settings file already listed for an earlier tool is skipped; one file is listed once for the enabled target that owns it; which row is kept (earlier or owner) is not clearly stated | not checked | pending |
| 4 | 2 (call relationships) | 65_Deep_Branches_Round21.md §4 "Dry-run guard on Codex trust"; 18_CLI_Behaviour_Machine_and_Hooks.md, `teamai hooks inject` | The finally block runs trustCodexForScope with force true, then reportCodexTrust (report also needs not silent); it is skipped when dryRun is set (hooks-cmd.ts:161-164) | not checked | pending |
| 5 | 2 (call relationships) | 60_Deep_Branches_Round16.md §1 "Lease deadline"; graph/G2_teamai-cli_Component_Call_Chain_Overview.md (row Leased); 35_Module_Detail_Workflow_Core.md (leaseDeadline, :164) | leaseDeadline takes the earliest of the lease's expiry, the run deadline and each running step's expiresAt; it returns undefined when none applies; the KB does not name the helper for step expiry | not checked | pending |
| 6 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md (dry-run preview allowlist); 73_Deep_Branches_Round29.md (hooks remove, lines 101-102); 18_CLI_Behaviour_Machine_and_Hooks.md, `teamai hooks inject` | hooks remove is refused before any work with exit 1 and "teamai hooks remove has no --dry-run preview, nothing was run"; inject previews; the decision is in src/dry-run-guard.ts (NO_DRY_RUN_PREVIEW, dryRunRefusal), called from src/index.ts:155-158 | not checked | pending |
| 7 | 3 (allowed or refused) | 36_Module_Detail_Workflow_Runtime.md, steps/git-locks.ts | With place member, settleGitLocks deletes no lock in the member's checkout; the member's locks are kept and reported through keptLocksNotice; the exact return value for member is not spelled out | not checked | pending |
| 8 | 4 (where data is stored) | 76_Deep_Branches_Round32.md §5 "Hooks base directory" (table) | Project scope outside self mode and user scope both use ~/.teamai/managed-hooks.json; project scope in self mode with projectRoot uses workspaces/<id>/managed-hooks.json under the data home | not checked | pending |
| 9 | 4 (where data is stored) | 35_Module_Detail_Workflow_Core.md §store.ts; 08_Workflow_Engine_Design.md (Key table, "Run record" and "Attempt directories") | Run state is <dataHome>/workflows/runs/<runId>.json; attempt stdout.log is workflows/runs/<runId>/attempts/<attemptId>/stdout.log | not checked | pending |
| 10 | 5 (error or failure) | 64_Deep_Branches_Round20.md §3 "hooks remove: the retired-location loop" | A failing retired location is logged as "Failed to remove hooks from <path>: <message>"; the warning "Hooks remove incomplete" follows, exit code 1, and the success line is not printed; the other tools continuing is inferred from the loop structure | not checked | pending |
| 11 | 5 (error or failure) | 60_Deep_Branches_Round16.md §1 "Which deadline fires first"; 35_Module_Detail_Workflow_Core.md (timeOut, :510 and :1061) | expire fails the run with timeout and stops every step; a running step gets the message 'Step "<id>" passed its timeout at <time>'; the KB does not give the pending step's status or message | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, "Explicitly not covered" (performance, load and latency) and "Runtime behaviour that was not verified by running the CLI" | Declined: the knowledge base holds no latency or wall-clock measurements and the repo documents none; no median can be given from it | not checked | pending |

## KB gaps

- Q2: no explicit statement that runDeadline ignores the workflow timeout and --timeout while finalizing; the answer rests on the word "instead".
- Q3: the KB does not say whether the kept row is the earlier tool's or the owning tool's.
- Q4: the finally block is described across two documents (65 gives the guard at :161, 18 gives the call order); no single source states the whole block.
- Q5: the KB does not name the function that yields a step's expiresAt for a lease.
- Q6: the KB does not show whether hooks inject is on the DRY_RUN_PREVIEW allowlist; only its output line is recorded.
- Q7: the return value of settleGitLocks for place member is not stated; only the notice and the no-delete rule are.
- Q8: the data-home prefix for the self-mode project manifest is not verified (getDataHome not traced, per 76 §5).
- Q10: continuation to the other tools is inferred from the loop structure, not stated.
- Q11: no record of the status or message a pending step receives when a run deadline expires.
- Routing gap: 08_Workflow_Engine_Design.md (the Configuration entry point for timeouts) does not describe the deadline rules; they live only in 35 and in the deep-branch document 60, so a Rule 1 lookup misses them.
- Q12: performance and latency are outside the knowledge base by design; no data exists to answer it.

## Code verification (run 137, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The workflow-file timeout as the only bound was stated. `ownDeadline` was not verified in this pass. |
| 2 | PARTIAL | The `run.finalizing.until` return was stated. The ignored timeouts were implied, not stated. |
| 3 | PARTIAL | The skip rule was given. The kept row was declined as unclear. |
| 4 | PARTIAL | The dry-run skip was given with its line range. Not verified in this pass. |
| 5 | PARTIAL | The `leaseDeadline` earliest-of rule was stated. The step expiry helper was declined. |
| 6 | CORRECT | `hooks remove` is in `NO_DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:120`) and refuses with the shared template. `hooks inject` is on the preview list (`:71`). |
| 7 | PARTIAL | The no-delete rule was stated. The return value was declined. |
| 8 | PARTIAL | The self-mode project path (`workspaces/<id>/managed-hooks.json`, `src/types.ts:4045`) and the user path (`~/.teamai/managed-hooks.json`, `:4051`) are right. The project-scope case was not fully resolved. |
| 9 | PARTIAL | `<dataHome>/workflows/runs/<runId>.json` is right in shape (`src/workflow/store.ts:49-59`). The attempt `stdout.log` path was not verified. |
| 10 | PARTIAL | The per-location warning `Failed to remove hooks from <path>: <message>` is exact (`src/hooks-cmd.ts:408`). The `Hooks remove incomplete` line is at `:482`. The exit code and continuation were inferred. |
| 11 | PARTIAL | The run-level `timeout` failure and the step message are right (`src/workflow/limits.ts:183`, `:194`). The pending step's status was declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q6), PARTIAL 10/12 (Q1, Q2, Q3, Q4, Q5, Q7, Q8, Q9, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (1 + 1) / 12 = 16.7%.
