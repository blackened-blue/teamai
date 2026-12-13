# K4 end-to-end validation, run 256

Purpose: a fresh confirmation round after run 255.

Method: the candidate files were chosen by a fixed seed (`random.seed(256)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run256.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | Searched the KB for `resolveOpenclawWorkspace`; none. The index (22_Module_Index_Root_B.md, line 84) lists the other OpenClaw path functions, not this one. | The KB does not describe `resolveOpenclawWorkspace`. | `resolveOpenclawWorkspace` is in `src/openclaw-home.ts`. | NOT_IN_KB |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 269–270) | `runHookCommand` runs one team hook command through a shell in the session directory, writes stdin to it, and enforces a timeout. On non-Windows it runs in its own process group. | `runHookCommand` (`src/hook-command.ts:21`, `:50-51`, `:97`). | CORRECT |
| 3 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md (line 594) | `pushManifestChange` branches, commits only `manifest/`, pushes the branch and opens a pull request. | `pushManifestChange` (`src/manifest-edit.ts:68-113`). | CORRECT |
| 4 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 76); 33_Module_Detail_Root_B.md (lines 682–690) | `memberSettingRows` is in the module that reports which level (environment, scope, machine, team or default) set each member setting. The KB gives no detail of the rows the function returns. | `memberSettingRows` is in `src/member-settings-report.ts`. | PARTIAL (module and purpose named; function content missing) |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (lines 355–359) | `importFromRepoList` is called from `src/import.ts:191`. | Callers: `src/import.ts:191` and `src/import-org.ts:232`. The KB names only the first. | PARTIAL (the KB names one of two callers) |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (lines 701, 710) | `renderReport` is called from `src/viz.ts`, in `generateReportHtml`, at lines 644–648. | Call: `src/viz.ts:648`. | CORRECT |
| 7 | 3 (allowed or refused) | 21_Module_Index_Root_A.md (line 37) | Premise corrected from the KB: the function reports which built-in agents a team has replaced. The team can replace an agent only by using the same name, so the premise of an agent the team did not ship does not arise. The KB gives the replacement rule, not the function's return value. | `builtinAgentsReplacedByTeam` (`src/builtin-agents.ts:62-74`) builds the map of replaced agents from the team's resolved agents. | PARTIAL (replacement rule covered; the function's return is not in the KB) |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 765) | `resolveOpenclawConfigPath` uses `OPENCLAW_CONFIG_PATH` when it is set, else `<stateDir>/openclaw.json`. | `resolveOpenclawConfigPath` (`src/openclaw-home.ts:49-56`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 682); 38_Module_Detail_Providers_Dashboard_Maintenance.md (line 929) | `machineUnreadKeys` reads the machine config. The KB gives that file for `memberSettingsReport` (`<teamai home>/config.yaml`), and names `machineUnreadKeys` only as a call from the dashboard. | `machineUnreadKeys` (`src/member-settings-report.ts:456-460`) reads `<teamai home>/config.yaml` and returns the keys the member settings schema does not define, unless a user-scope install is present. | PARTIAL (the file is covered through `memberSettingsReport`; the unread-key rule is not) |
| 10 | 5 (error or failure) | 13_CLI_Core_Design.md (lines 152, 164) | `reportCommandError` is the catch for a command rejection. The KB does not say what it logs when the error has no message. | `reportCommandError` (`src/index.ts:91-97`) logs the message, else the error name, else the value as a string, then sets the exit code to 1. | PARTIAL (the catch role is covered; the message fallback and exit code are not) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai manifest` timing with 300 entries; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 763) | Declined: the repository shows how the hook plugin path is built, not whether the OpenClaw gateway loaded it. | Nothing to verify in the repository: a gateway's loading is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 4 (rows 2, 3, 6, 8)
- PARTIAL: 5 (rows 4, 5, 7, 9, 10)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 1)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (4 + 2) / 12 = 50.0%.

## KB gaps

- **`resolveOpenclawWorkspace` (row 1).** The KB does not describe it (`src/openclaw-home.ts`).
- **`memberSettingRows` (row 4).** The KB names the function and the module's purpose, not the rows it returns (`src/member-settings-report.ts`).
- **Callers of `importFromRepoList` (row 5).** The KB names `src/import.ts:191`. `src/import-org.ts:232` is missing.
- **`builtinAgentsReplacedByTeam` return value (row 7).** The KB gives the replacement rule but not this function (`src/builtin-agents.ts:62-74`).
- **`machineUnreadKeys` (row 9).** The KB names it only as a dashboard call, and does not describe its unread-key rule (`src/member-settings-report.ts:456-460`).
- **`reportCommandError` fallback (row 10).** The KB does not describe the message fallback or the exit code (`src/index.ts:91-97`).

## Stop rule

This run is valid. It scored 50.0%, below 80%. Run 255 (75.0%) came immediately before it, so runs 255 and 256 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 257 and 258 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 255 (see the quality report), which this run did not change.
