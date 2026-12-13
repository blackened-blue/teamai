# K4 end-to-end validation, run 123

Answers come from the knowledge base only. Routing started at README.md and followed its routing table, Rule 1 (component document), Rule 2 (Technical Architecture chapter 3), and Rule 4 (boundary section). Source code was not read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 10_Hooks_Design (AI Quick Reference; Sub-modules); 01_Shared_Utilities_Design (Flow 3; Common Issues 1) | Declined: the KB does not name `runHookCommand` or a Git Bash lookup or fallback; 01 covers only Git Bash HOME path normalisation (`home.ts:16-24`). | not checked | pending |
| 2 | 1 (component responsibility) | 10_Hooks_Design (BR-08; Interface Design); 14_Uncovered_Modules_Design and 15_Additional_Modules_Design (checked, no match) | Declined: no document describes how Codex team hook stdout is combined or which runs feed it; 10 covers only foreground handler output. | not checked | pending |
| 3 | 1 (component responsibility) | 10_Hooks_Design (Flow B step 6; Error codes; CF table) | Declined: no document describes the CodeBuddy stdin end-of-file wait or the stdin passed to a team hook; 10 covers `parseStdin` for the built-in dispatch only. | not checked | pending |
| 4 | 2 (call relationships) | teamai-cli-Technical-Architecture §3.2; 10_Hooks_Design (Flow B; Sub-modules) | Partial: `hook-dispatch-cli.ts:461` → `hook-handlers.ts:1354` → `hook-dispatch.ts:206` → foreground `runDispatch` (`hook-dispatch-cli.ts:687`); the team-hook command spawn is not covered, so that part is declined. | not checked | pending |
| 5 | 2 (call relationships) | 13_CLI_Core_Design (Startup files; IF-01; CF-01) | Partial: `GLOBAL_OPTIONS` is defined at `src/global-options.ts:6` (`--dry-run`, `-v, --verbose`) and registered at `src/index.ts:130-131`; the KB lists no modules that read it, so that part is declined. | not checked | pending |
| 6 | 3 (allowed or refused) | 08_Workflow_Engine_Design (Error codes; Flow A; Data Model) | Declined: no rule says whether `tool` is kept on a recorded step entry; the KB names only the `tool_unsupported` and `tool_unavailable` error codes. | not checked | pending |
| 7 | 3 (allowed or refused) | 10_Hooks_Design (BR-05; Flow B step 9) | Declined for the gate: the KB has no project-gate child-scope rule; the only exit-status statement (process exits 0 after the full dispatch settles, `index.ts:1549-1566`) is not specific to a gated team hook. | not checked | pending |
| 8 | 4 (where data is stored) | 12_Dashboard_Design (Project Overview; Sub-modules; CF table) | Declined: the KB records no storage key or fallback for the reader's language; 12 mentions `locales` only as bundled into the page (`dashboard-html.ts`). | not checked | pending |
| 9 | 4 (where data is stored) | 12_Dashboard_Design (BR-03; Flow B step 3; Common Issues 4) | Partial: the server answers 400 `Unknown workspace` for a `?workspace=` id it does not know (`dashboard.ts:520-526`); where the page keeps the last workspace and how it recovers on load are not in the KB. | not checked | pending |
| 10 | 5 (error or failure) | 10_Hooks_Design (IF-12 option list; Error codes; Common Issues 9) | Declined: `--team-hook-timeout` is not among the documented `hook-dispatch` options, and team hook timeouts and their exit codes are not described. | not checked | pending |
| 11 | 5 (error or failure) | 10_Hooks_Design (Common Issues 9; Error codes) | Partial, general dispatcher rule only: an over-budget handler is recorded in `debug.log`, reaches the console only under `--verbose`, and the process exits 0 (`index.ts:1566`); the Codex team hook output and exit code 2 are not covered. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md (Cognitive boundary: Explicitly not covered; Coverage) | Declined: the KB records no measured latency; the README says it has no performance or latency figures and that runtime behaviour was not verified by running the CLI. | not checked | pending |

## KB gaps

- **Team hook execution is missing (Q1, Q2, Q3, Q4 second half, Q7, Q10, Q11).** Nothing covers `runHookCommand`, the Windows Git Bash lookup, the CodeBuddy and Codex team hook stdin and stdout handling, the project gate, the team hook timeout option, or team hook exit codes. 10_Hooks_Design covers the built-in handler table and team hook installation only. `HooksHandler` (`src/resources/hooks.ts:565`) is named in 10 without its behaviour.
- **Routing gap for team hooks.** The routing table has no row for how a team hook runs. The deep-branch documents listed in the README index (44 to 81) may cover parts of this, but the routing table does not send questions there, so they were not opened in this run.
- **`GLOBAL_OPTIONS` readers (Q5).** 13_CLI_Core_Design gives the definition and registration lines but no list of readers.
- **Recorded step entry fields (Q6).** 08_Workflow_Engine_Design has no field-level rule for the recorded step entry and does not mention Hermes.
- **Dashboard client-side state (Q8, Q9).** 12_Dashboard_Design describes only the server. The storage of the language and of the last workspace in the page is not documented.
- **Runtime measurements (Q12).** None exist in the KB by design; the README excludes them.
- **Inconsistencies noticed while reading (not affecting these answers).** teamai-cli-Technical-Architecture §4.4 says "22 route branches" while 12_Dashboard_Design says 24 API routes. Technical Architecture §4.1 says 12 registrations sit in other modules, while 13_CLI_Core_Design §Command groups says 11 (2 in `pkg`, 9 in `session-flow`). A maintainer should reconcile both.

## Code verification (run 123, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. `runHookCommand` is in `src/hook-command.ts` (imported by `src/bridged-team-hooks.ts:17`), which the KB does not name. |
| 2 | NOT_IN_KB | Declined. |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | `runDispatch` is called from `src/hook-dispatch-cli.ts:687` (foreground) and `:646` (background). The team-hook spawn was declined. |
| 5 | PARTIAL | `GLOBAL_OPTIONS` is at `src/global-options.ts:6` and registered at `src/index.ts:130`. A second reader is `src/recall-adoption.ts:59`, which the answer did not name. |
| 6 | NOT_IN_KB | Declined. |
| 7 | NOT_IN_KB | Declined. |
| 8 | NOT_IN_KB | Declined. |
| 9 | PARTIAL | The 400 `Unknown workspace` response for an unknown `?workspace=` id is right (`src/dashboard.ts:520-526`). The page-side recovery was declined. |
| 10 | NOT_IN_KB | Declined. `--team-hook-timeout` is an internal option (`src/index.ts:1485`), which the KB does not record. |
| 11 | PARTIAL | The general over-budget rule was given. The Codex team hook exit code was declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 0/12, PARTIAL 4/12 (Q4, Q5, Q9, Q11), INCORRECT 0/12, NOT_IN_KB 7/12 (Q1, Q2, Q3, Q6, Q7, Q8, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (0 + 1) / 12 = 8.3%.
