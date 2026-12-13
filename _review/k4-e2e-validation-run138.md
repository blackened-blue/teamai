# K4 end-to-end validation, run 138

Method: answers come from the knowledge base alone, starting at README.md and following its routing rules. No source repository was read. Code verification is left as "not checked" and Result as "pending", as the question set requires.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 36_Module_Detail_Workflow_Runtime.md, section steps/runtime-steps.ts, "Env" bullet (runtime-steps.ts:74-87) | runtimeStepEnv copies only the keys the lease provides and never reads this process's environment; TZ and the attempt's env are set over the copied keys, and the lease's withhold list is unset. The KB does not name envScope.provide or the lease's own env, so the precedence is only partly answered (the attempt's env is set over the provided keys). | not checked | pending |
| 2 | 1 (component responsibility) | 08_Workflow_Engine_Design.md, Key table, "Cleanup lock" row; 35_Module_Detail_Workflow_Core.md, section store.ts; 14_Uncovered_Modules_Design.md, section 1 (Main steps, Not verified) | The file is runs/<run>.cleanup.lock under the data home (store.ts:75), held by withCleanupLock; it guards a run's leftover cleanup (branches, worktrees, kept refs, and the leftovers record). When another holder has it, one attempt is made and busy is returned at once, so nothing is deleted. The KB does not state what the lock explicitly does not hold. | not checked | pending |
| 3 | 1 (component responsibility) | 35_Module_Detail_Workflow_Core.md, section store.ts (Exports, Data read/written, Callers) | Declined in part. The KB gives the export readAttemptOutcomes (store.ts:213), the file it reads (<run>/outcomes/<attempt>.jsonl) and its caller (engine.ts:3568), but not how invalid lines are handled or which of two identical outcomes is kept. | not checked | pending |
| 4 | 2 (call relationships) | 35_Module_Detail_Workflow_Core.md, section store.ts, Callers | The two call sites are src/workflow/drivers/local/local-driver.ts:430 and src/workflow/fleet/member.ts:954. The KB records no precondition at either call site. Its only documented condition is inside the function: it returns undefined when there is no output or a write fails. | not checked | pending |
| 5 | 2 (call relationships) | 35_Module_Detail_Workflow_Core.md, section store.ts, Callers and section leftovers.ts (Callers); 14_Uncovered_Modules_Design.md, section 1 (Main steps 2 and 6, Entry points) | leftovers.ts takes the lock in cleanUpSucceededRun (leftovers.ts:260), where it deletes a succeeded run's branches and records leftovers by success, and in the retention sweep (cited at :716 and :758), where it re-reads the run and removes its refs and worktrees, recording by retention. run-controls.ts takes it at :72, but the KB does not say which operation runs under the lock there. | not checked | pending |
| 6 | 3 (allowed or refused) | 63_Deep_Branches_Round19.md, section 2 (parseTimeout, parse.ts:1956-1960; duration.ts:1-10); 60_Deep_Branches_Round16.md (parseTimeout) | Accepted: 2h and " 30s " (durationMs trims the text). Refused: 1.5h (no decimals), 0s (must be positive), and "30 s" (no space allowed between amount and unit, by the regex; inferred from the regex, not stated in the KB). A refused value gets: timeout must be a positive duration, such as 500ms, 30s, 10m, 2h, or 14d | not checked | pending |
| 7 | 3 (allowed or refused) | 35_Module_Detail_Workflow_Core.md, section retention.ts (Config, Failure conditions); 40_Module_Detail_Scorers_Resources_Utils.md, section src/utils/duration.ts | Accepted: never. Refused, parseRetention returns undefined: Never (not the literal value), 14D (the duration regex is lowercase only), and 0d (durationMs requires a positive value). " 14d " is accepted because durationMs trims whitespace; the KB does not separately confirm that parseRetention passes the untrimmed text. | not checked | pending |
| 8 | 4 (where data is stored) | 35_Module_Detail_Workflow_Core.md, section store.ts (Data read/written, Config and constants, Callers) | The stdout is <data home>/workflows/runs/<run>/attempts/<attempt>/stdout.log, capped at 200 lines (STDOUT_LINES), with mode 0600. Its outputs are kept separately under out/ in the same attempt folder. The KB does not confirm that this file holds only command-step stdout, though its callers are local-driver.ts:430 and fleet/member.ts:954. | not checked | pending |
| 9 | 4 (where data is stored) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md, section 3.1 contribute (Writes table: pending queue row and Step outcome row); 35_Module_Detail_Workflow_Core.md, section store.ts (Data read/written) | The learning is queued as a markdown file at <pending>/<namespace>/<name>.md, where <pending> is <data home>/pending-learnings in self mode and beside the repo clone otherwise. The attempt outcome is appended as a JSON Lines line to <data home>/workflows/runs/<run>/outcomes/<attempt>.jsonl. The run record is <data home>/workflows/runs/<run>.json (JSON). | not checked | pending |
| 10 | 5 (error or failure) | 35_Module_Detail_Workflow_Core.md, section retention.ts (Config and constants, Failure conditions); 14_Uncovered_Modules_Design.md, section 1 (Retention); 40_Module_Detail_Scorers_Resources_Utils.md, section src/utils/duration.ts | 0d is refused because durationMs requires a positive value, so the team's teamai.yaml value of 30d applies. The resolver prints a warning in the form "Ignoring workflows.retention in <file>: ...", naming the workspace config file; the KB does not record the text after the colon. | not checked | pending |
| 11 | 5 (error or failure) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md, section 3.1 contribute (Writes table, Step outcome row, contribute.ts:220-255); 35_Module_Detail_Workflow_Core.md, section store.ts (appendAttemptOutcome, Failure conditions, Callers) | appendAttemptOutcome returns 'unknown_run' when the run file is missing, and contribute.ts:236 is its caller. The KB records no outcome line for this case. Whether contribute fails or reports anything is not recorded: the contribute failure table in 20 has no such row. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, section Cognitive boundary declaration, "Explicitly not covered" (performance, load and latency figures; runtime behaviour not verified by running the CLI) | Declined. The KB has no timing measurement for npm run verify:world and says so explicitly, so the duration cannot be answered from it. | not checked | pending |

## KB gaps

- readAttemptOutcomes (store.ts:213): handling of invalid outcome lines and the rule for identical outcomes are not described (Q3).
- keepAttemptStdout call sites (local-driver.ts:430, fleet/member.ts:954): no precondition at either call site is recorded (Q4).
- run-controls.ts:72: the operation that runs under withCleanupLock is not named (Q5).
- Cleanup lock: the KB does not say what the lock explicitly does not hold (Q2).
- runtimeStepEnv: envScope.provide and the lease's own env are not named, so source precedence is only partly answered (Q1).
- parseRetention: whether "never" is matched exactly and whether the untrimmed value reaches durationMs is inferred, not stated (Q7).
- Retention warning: the exact text after "Ignoring workflows.retention in <file>:" is not recorded (Q10).
- Contribute: whether it fails or reports when appendAttemptOutcome returns 'unknown_run' is not recorded (Q11).
- stdout.log: whether it holds only command-step output, and whether the 200-line cap keeps the head or the tail, is not recorded (Q8).
- Q12 is out of scope by design (timing figures are explicitly not covered).

## Code verification (run 138, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The attempt env overrides provided keys was named. The `envScope.provide` precedence was declined. |
| 2 | PARTIAL | The lock file `<runs>/<runId>.cleanup.lock` and the busy result are right (`src/workflow/store.ts:75-77`). What the lock does not hold was declined. |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | The two call sites were named. The preconditions were declined. |
| 5 | PARTIAL | The `leftovers.ts` uses were named. The `run-controls.ts` operation was declined. |
| 6 | PARTIAL | `durationMs` trims the text and requires a positive value (`src/utils/duration.ts:5-10`), so `2h`, `" 30s "` are accepted and `0s` is refused. The `1.5h` and `"30 s"` refusals and the message text were inferred. |
| 7 | CORRECT | `parseRetention` trims, matches `never` exactly, and rejects `14D` and `0d` (`src/workflow/retention.ts:19-25`), so `Never` is refused and `" 14d "` is accepted. |
| 8 | PARTIAL | The `<data home>/workflows/runs/<run>/attempts/<attempt>/stdout.log` path and mode `0600` are right (`src/workflow/store.ts:153-168`). The 200-line cap keeps the tail, which the answer did not state. |
| 9 | PARTIAL | The pending-learnings and outcome paths were named. The run-record path was given. |
| 10 | PARTIAL | The warning prefix `Ignoring workflows.retention in <file>` is right (`src/workflow/retention.ts:62`). The text after the colon was not recorded. |
| 11 | PARTIAL | The `unknown_run` return and its caller were named. The effect on `contribute` was declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q7), PARTIAL 9/12 (Q1, Q2, Q4, Q5, Q6, Q8, Q9, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q3), BOUNDARY_OK 1/1.
E2E accuracy = (1 + 1) / 12 = 16.7%.
