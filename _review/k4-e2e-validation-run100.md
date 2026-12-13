# K4 end-to-end validation, run 100

Answers come from the knowledge base only (README routing, then the documents below). No source repository was read. Code verification and result columns are left for the later check.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `01_Shared_Utilities_Design.md`: AI Quick Reference and the `fs.ts` row of the domain-free helpers table; `15_Additional_Modules_Design.md`: §2 "Env secret store" (Protection) and §3 "MCP config writer" (`writeJsonKeepingComments`) | Partial: the KB points to `writeFileAtomic` (`src/utils/fs.ts:272`), which config edits use, but records no permission-bit handling; `writeJsonAtomic` (`fs.ts:414-416`) is documented only with an explicit mode (0o600). | not checked | pending |
| 2 | 1 (component responsibility) | `19_CLI_Behaviour_Workflows_and_Scoring.md`: §2 "workflow start", `--describe` bullet; `35_Module_Detail_Workflow_Core.md`: `describe.ts` section | Partial: the `--describe` envelope `data` holds `name`, `description`, `alias`, `source`, `invoke`, `inputs` (`src/workflow-commands.ts:586-604`) and creates no run; the KB does not say which field is defaulted when `invoke` is absent. | not checked | pending |
| 3 | 1 (component responsibility) | `32_Module_Detail_Root_A.md`: `src/config.ts` `throwMissingOrInvalid`; `13_CLI_Core_Design.md`: Business rules BR-10; `17_CLI_Behaviour_Sync_and_Setup.md`: §5 status, exit codes; `50_Deep_Branches_Round6.md`: wrapper rule | `NotInitializedError` is thrown at `src/config.ts:895`; `reportNotInitialized` (`src/index.ts:66-75`) wraps `teamai status` (`src/index.ts:295`), logs the message with `log.error`, and sets exit code 1. | not checked | pending |
| 4 | 2 (call relationships) | `17_CLI_Behaviour_Sync_and_Setup.md`: §5.1 status output table; `40_Module_Detail_Scorers_Resources_Utils.md`: `src/utils/git.ts` section, `getRepoStatus` (`:2442-2456`); `39_Module_Detail_Session_Flow_Pkg.md`: `getSyncStatus` (different module) | Partial: `status.ts:87-104` prints the ahead and behind counts; `getRepoStatus` (`src/utils/git.ts:2442-2456`) runs a `git fetch` under the block timeout (`:2448`) before reading the counts; the KB does not record the call from `status.ts` into `getRepoStatus`. | not checked | pending |
| 5 | 2 (call relationships) | `01_Shared_Utilities_Design.md`: `fs.ts` row (`writeFileAtomic` at `:272`) only | Decline: the KB lists `writeFileAtomic` but records no symlink handling, no link-resolution function and no temp-file directory. | not checked | pending |
| 6 | 3 (allowed or refused) | `19_CLI_Behaviour_Workflows_and_Scoring.md`: §1 shared `--dry-run` paragraph and §2 "workflow start", Dry run bullet | Refused: `workflow start` is in `NO_DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:133`); the guard runs before the action (`src/index.ts:155-158`) and prints "teamai workflow start has no --dry-run preview, nothing was run" with exit 1 (`src/dry-run-guard.ts:192-193`). The KB states no exemption for `--describe`. | not checked | pending |
| 7 | 3 (allowed or refused) | `18_CLI_Behaviour_Machine_and_Hooks.md`: "teamai update, teamai update --check" (Options, Output, Exit codes, Writes); `34_Module_Detail_Root_C.md`: update module entry | Not settled: `--check` reports only and forces a check; the KB records that `state.json` (`lastUpdateCheck`, `availableUpdate`) is not written in dry run (`src/update.ts:1068-1073`), but does not say whether `--check` alone writes it. | not checked | pending |
| 8 | 4 (where data is stored) | `18_CLI_Behaviour_Machine_and_Hooks.md`: update Writes (`state.json`, path `src/types.ts:1993-1995`); `34_Module_Detail_Root_C.md`: update module (12-hour cache); `43_Module_Detail_Scripts_Plugin_Website.md`: `pinUpdateCheck` note | Partial: the check time and version are `lastUpdateCheck` and `availableUpdate` in `state.json`; the KB gives no directory for a workspace install, and the only directory it names is `<home>/.teamai/state.json` in the verify-harness note, so it does not show the file lies inside the project directory. | not checked | pending |
| 9 | 4 (where data is stored) | `08_Workflow_Engine_Design.md`: Configuration "Where `<dataHome>` comes from" (`getDataHome`, user scope `~/.teamai`) and Data Model "Run record" row; `19_CLI_Behaviour_Workflows_and_Scoring.md`: §2 "workflow start", Writes | Derived from two rows: the run record is `<dataHome>/workflows/runs/<runId>.json`, which for user scope is `~/.teamai/workflows/runs/<runId>.json`; the run id is `r` plus 8 or 16 hex digits (`src/workflow/store.ts:25`). | not checked | pending |
| 10 | 5 (error or failure) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md`: §2 dashboard, Exit codes table; `12_Dashboard_Design.md`: Flow D and Common Issues 1 | Prints `Port <n> is already in use.` followed by two hint lines (their wording is not recorded in the KB), then exits with status 1 (`src/dashboard.ts:1025-1031`). The two documents disagree on the hint content. | not checked | pending |
| 11 | 5 (error or failure) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md`: §2 dashboard, Exit codes and "Observations (verified)" O1; `12_Dashboard_Design.md`: Flow D step 5 | The uncaught-exception handler logs "Dashboard crashed: <message>" and calls `shutdown`, which calls `process.exit(0)` (`src/dashboard.ts:1061-1064`, `:1054`), so the exit status is 0. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`: Cognitive boundary, "Explicitly not covered" (performance, load and latency figures; runtime behaviour not verified by running the CLI) | Decline: the knowledge base holds no measured wall-clock time for `teamai status` and says performance figures are not covered. | not checked | pending |

## KB gaps

- **Q1:** The permission-bit behaviour of `writeFileAtomic` and of `writeJsonAtomic` when no mode is passed is not recorded. `writeFileAtomic` has no flow description, only its table row.
- **Q2:** The default applied to an absent `invoke` key in the `--describe` envelope is not recorded. `describe.ts` has only a role line.
- **Q3:** Line citations for the `reportNotInitialized` wrapper disagree across documents: `13_CLI_Core_Design.md` says `src/index.ts:66-79`, `20_CLI_Behaviour_Knowledge_and_Dashboard.md` says `66-76`, and `17` and `50` say `66-75`.
- **Q4:** The call from `src/status.ts` into `getRepoStatus` is not recorded. The fetch is documented only inside `getRepoStatus`.
- **Q5:** Symlink handling in `writeFileAtomic`, the link-resolution function and the temp-file directory are not recorded anywhere in the KB.
- **Q6:** Whether `--describe` is exempt from the dry-run guard is not recorded. The guard is documented at command level only.
- **Q7:** Whether `teamai update --check` on its own writes `state.json` is not recorded. Only the dry-run exclusion is documented, and `12`/`18` group `--check` with dry run in the output description.
- **Q8:** The directory of the update `state.json` for a workspace-scope install is not recorded. The KB names the file and its type location (`src/types.ts:1993-1995`), not the folder.
- **Q9:** No document states the user-scope run-record path directly; the answer is derived from the `getDataHome` row.
- **Q10:** The wording of the two hint lines after "Port <n> is already in use." is not recorded, and `12` and `20` describe their content differently.
- **Q11:** The method behind the label "observed" / "verified" for exit status 0 is not recorded, and `12` does not state the exit code.
- **Q12:** By design, the KB has no timing figures for any command. Code verification would not supply a measured value either.
- **General:** The KB records no real-CLI runs (its boundary says so), so every answer above is from reading code, not from running the CLI. All code checks are pending.

## Code verification (run 100, by the session that graded it, 2026-12-04)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `writeFileAtomic` is in `src/utils/fs.ts`; the permission-bit rule was not confirmed. |
| 2 | PARTIAL | The `--describe` data fields are right; the default for an absent `invoke` was not confirmed. |
| 3 | CORRECT | `NotInitializedError` (`src/config.ts:827`, thrown via `throwMissingOrInvalid` at `:893`) and the `reportNotInitialized` wrapper (`src/index.ts:66-75`). |
| 4 | PARTIAL | `getRepoStatus` and the fetch are right; the call from `status.ts` was not recorded. |
| 5 | NOT_IN_KB | Declined. |
| 6 | CORRECT | `workflow start` is in the no-preview map (`src/dry-run-guard.ts`), and `noDryRunPreview` produces the refusal. |
| 7 | NOT_IN_KB | Not settled in the KB. |
| 8 | PARTIAL | The update state file is named; its folder for a workspace-scope install was not given. |
| 9 | CORRECT | The run id pattern `^r[0-9a-f]{8}(?:[0-9a-f]{8})?$` (`src/workflow/store.ts:25`). |
| 10 | CORRECT | `Port <n> is already in use.` and `process.exit(1)` (`src/dashboard.ts:1025-1031`). |
| 11 | CORRECT | `Dashboard crashed: <message>` then `shutdown()` with `process.exit(0)` (`src/dashboard.ts:1054-1064`). |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 5/12 (Q3, Q6, Q9, Q10, Q11), PARTIAL 4/12 (Q1, Q2, Q4, Q8), INCORRECT 0/12, NOT_IN_KB 2/12 (Q5, Q7), BOUNDARY_OK 1/1.
E2E accuracy = (5 + 1) / 12 = 50.0%.
