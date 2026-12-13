# K4 E2E validation, run 107

Answers use the knowledge base only (start at `README.md`, then the routed documents). Code verification and result columns are left for the reviewer.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `48_Deep_Branches_Round4.md` §3 (local-agent bind path, hop 5); `18_CLI_Behaviour_Machine_and_Hooks.md` (bind-project); `33_Module_Detail_Root_B.md` (local-agent.ts, export-level only) | Partial: `inheritWorktreeBinding` (`src/local-agent.ts:2173-2193`) copies a bound or skipped main-checkout binding to a worktree; the map key it reads and its return when repo anchor equals workspace root are not covered (body traced only to early returns at `:2180-2183`) | not checked | pending |
| 2 | 1 (component responsibility) | `35_Module_Detail_Workflow_Core.md` (run-controls.ts section); `19_CLI_Behaviour_Workflows_and_Scoring.md` (workflow respond) | Declined for the function: the KB names `callerProvenance` (`:105`) and `respondProvenance` (`:178`) but does not say which one `respond` passes to the recorder; the two language features are not covered | not checked | pending |
| 3 | 1 (component responsibility) | `35_Module_Detail_Workflow_Core.md` (attempt-marker.ts section) | Declined: the KB names `agentEvidence` (`attempt-marker.ts:72`) and its callers (`workflow-commands.ts:424`, `run-controls.ts:106`) but gives no body, no precedence between attempt marker and session variable, and no session variable names | not checked | pending |
| 4 | 2 (call relationships) | `19_CLI_Behaviour_Workflows_and_Scoring.md` (workflow respond refusals and writes); `35_Module_Detail_Workflow_Core.md` (run-controls.ts, `withRun` at `:49`) | Partial: `--json` invalid payload is refused at `workflow-commands.ts:1314-1329`, then `respondToHitl` checks (`run-controls.ts:217-274`); the run file is written under the lock (`:49-64`). The ordered calls between parse and record, and the exact wrapper, are not covered | not checked | pending |
| 5 | 2 (call relationships) | `18_CLI_Behaviour_Machine_and_Hooks.md` (bind-project); `48_Deep_Branches_Round4.md` §3 | Partial: `index.ts:1575-1581` action → `bindCurrentProject` (`local-agent.ts:7685`) → workspace resolution (`resolveWorkspacePath` `:2485`) → `loadLocalAgentConfig` (`:1032`, loads) → `__skipped__` binding for workspace and worktrees (`:7699-7704`) → `saveLocalAgentConfig` (`:1131`, writes). The exact writer call inside the skip branch is not named | not checked | pending |
| 6 | 3 (allowed or refused) | `19_CLI_Behaviour_Workflows_and_Scoring.md` (workflow respond refusals); `35_Module_Detail_Workflow_Core.md` (attempt-marker.ts) | Answer: the KB gives `agent_in_path` for a required HITL answered by an agent (`run-controls.ts:256`, messages `:196-212`). The KB does not name `CLAUDE_CODE_SESSION_ID` as agent evidence, and does not state whether the step changes on refusal (inference from check order only) | not checked | pending |
| 7 | 3 (allowed or refused) | `19_CLI_Behaviour_Workflows_and_Scoring.md` (workflow respond refusals) | `--pass 0` gives `invalid_pass` (not a positive integer, `workflow-commands.ts:1306-1309`). Whether `--pass 01` is accepted is not covered | not checked | pending |
| 8 | 4 (where data is stored) | `18_CLI_Behaviour_Machine_and_Hooks.md` (bind-project, Writes); `48_Deep_Branches_Round4.md` §3 | File `.teamai/local-agent/config.json` under the home directory, keyed by workspace path, repository anchor and workspace root. Skip writes a binding named `__skipped__` with id 0 for the workspace and its worktrees (`src/local-agent.ts:7699-7704`). Binding fields are `projectId`, `projectName`, `boundAt`; whether `boundAt` is set for a skip is not stated | not checked | pending |
| 9 | 4 (where data is stored) | `19_CLI_Behaviour_Workflows_and_Scoring.md` (workflow respond options) | Declined: the KB records only the option registration (`--note`, `src/index.ts:935`) and no file or JSON path for the note | not checked | pending |
| 10 | 5 (error or failure) | `10_Hooks_Design.md` (Error codes; Common Issues #9) | Message: `Handler "<name>" exceeded timeout of <ms>ms` (`src/hook-dispatch.ts:188`); outcome word `timeout` in the timing entry (`:250`); budget is the row's `timeoutMs`, or 60 s when unset. Whether the dispatcher cancels the handler's own work is not stated; the KB says only that it rejects the handler and that other output still reaches the host | not checked | pending |
| 11 | 5 (error or failure) | `18_CLI_Behaviour_Machine_and_Hooks.md` (bind-project, Exit codes); `48_Deep_Branches_Round4.md` §2–3 | Prints `No project bound.` (`local-agent.ts:7725`), exit 0 (not an error). For a new unbound workspace the pending `__pending__` binding stays; for an already-bound workspace the KB does not state the result, though the bind step returns null before persisting | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` (Explicitly not covered; Runtime behaviour not verified) | Declined: build output sizes are not recorded in the KB (static analysis only; no build was run). Measure with `npm run build` in a checkout, not from the KB | not checked | pending |

## KB gaps

- `inheritWorktreeBinding` body: the key it reads from the bindings map, and its return when repo anchor equals workspace root (`src/local-agent.ts:2173-2193`). `33_Module_Detail_Root_B.md` reads `local-agent.ts` at export level only.
- Which function produces the provenance object for `workflow respond`, and the TypeScript mechanism that rejects a plain object of the same shape (`run-controls.ts:100-178`).
- The body of `agentEvidence` (`attempt-marker.ts:72`): precedence between the attempt marker and agent session variables, the variable names, and which one is reported when several are set.
- The ordered call chain of `workflow respond --json` between parse and record.
- Whether refused commands (`agent_in_path`, `invalid_pass`) write anything to the run file.
- The leading-zero rule for `--pass` (`workflow-commands.ts:1306-1309`).
- Where `workflow respond --note` is stored, and at which JSON path. No routed document covers it.
- Whether the dispatcher cancels a timed-out handler's work (`src/hook-dispatch.ts`); the Hooks document does not cover this.
- The exact writer call on the `--skip` branch (`src/local-agent.ts:7699-7704`), and whether `boundAt` is set for a skip.
- Build output sizes (tsup artifacts): outside the KB by design.

Method note: questions were routed to `18`, `19`, `10`, `08`, `24`, `35`, `48` and, for module-level local-agent detail, `22` and `33`. A keyword search also ran over `36` and `44` for provenance and evidence terms; it found no hits there.

## Code verification (run 107, by the session that graded it, 2026-12-04)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `inheritWorktreeBinding` (`src/local-agent.ts:2173`) is named, and it returns `false` when the repo anchor equals the workspace root. The map key it reads, `config.workspaceBindings[repoAnchor]`, was not given. |
| 2 | NOT_IN_KB | Declined. The function is `respondProvenance` (`src/workflow/run-controls.ts:178`, `Provenance.decide`), which is the only export for this type. The KB names it but does not say that `respond` passes it. |
| 3 | NOT_IN_KB | Declined. `agentEvidence` is not described. |
| 4 | PARTIAL | The `--json` refusal and `respondToHitl` checks are named. The ordered calls between parse and record were not given. |
| 5 | PARTIAL | `persistWorkspaceBinding(..., 0, '__skipped__')` is the skip writer (`src/local-agent.ts:7699-7704`). The answer's chain names `saveLocalAgentConfig` as the writer but does not name `persistWorkspaceBinding`. |
| 6 | PARTIAL | `agent_in_path` is the code for an agent-sent answer (`src/workflow/run-controls.ts:201-205`). The state-change question was not answered. |
| 7 | PARTIAL | `--pass 0` gives `invalid_pass` (`src/workflow-commands.ts:1306-1309`, `pass < 1`). The answer did not give the `--pass 01` rule; the regex `/^\d+$/` accepts a leading zero. |
| 8 | PARTIAL | The `__skipped__` binding with id 0 is correct (`src/local-agent.ts:7699-7704`). The file path and the binding fields were not verified. |
| 9 | NOT_IN_KB | Declined. The note is passed as `note` in `workflowRespond` (`src/workflow-commands.ts:1338`), and the KB does not record where it is written. |
| 10 | PARTIAL | The message `Handler "<name>" exceeded timeout of <ms>ms` is correct (`src/hook-dispatch.ts:188`). The outcome word `timeout` is recorded (`:250`, per run 66). Whether the work is cancelled was declined. |
| 11 | PARTIAL | The `No project bound.` message is correct (`src/local-agent.ts:7725`). The result for a project id missing from the list was not traced. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 0/12, PARTIAL 8/12 (Q1, Q4, Q5, Q6, Q7, Q8, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 3/12 (Q2, Q3, Q9), BOUNDARY_OK 1/1.
E2E accuracy = (0 + 1) / 12 = 8.3%.
