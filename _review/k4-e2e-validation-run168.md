# K4 end-to-end validation, run 168

Answers use the knowledge base only (routing from README.md). No source repository was read. Baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md, tool-launch `src/call-launch.ts` (`runHeadless`); 30_Module_Index_Packages_B.md (`src/headless.ts`) | Timers are armed in `runHeadless` (tool-launch `call-launch.ts`: idle timer :44-47, timeout timer :62), which `runTool` in `packages/runtime-tools/src/headless.ts:39` calls; the process-group decision in headless.ts is not recorded, so that part is declined. | not checked | pending |
| 2 | 1 (component responsibility) | 15_Additional_Modules_Design.md, section 4 (`saveExcludeScopeConfig`); 17_CLI_Behaviour_Sync_and_Setup.md, `skill exclude` writes; 59_Deep_Branches_Round15.md (config.yaml row) | The KB records no `lastPullRev` write inside `saveLocalConfigForScope` (it writes `<data home>/config.yaml`); the setter is `saveExcludeScopeConfig` in `src/exclude.ts` (line 29, `state.lastPullRev = null`). | not checked | pending |
| 3 | 1 (component responsibility) | Searched all KB documents for `hookLimitProblem` and `hookDeliveryProblem`; 33_Module_Detail_Root_B.md covers `instruction-targets.ts` and `local-agent.ts` without naming either function | Declined: the KB does not record either function, so it cannot say which one adds team prompts to the measured length. | not checked | pending |
| 4 | 2 (call relationships) | 40_Module_Detail_Scorers_Resources_Utils.md, `src/resources/env-loader.ts` (callers listed) | Declined: the KB records no call from `saveLocalConfigForScope` into `env-loader.ts`; the only recorded callers of env-loader are `src/uninstall.ts:1892` and `:1898`. | not checked | pending |
| 5 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md (`skill exclude`; pull fast path, lines 379-380); 15_Additional_Modules_Design.md, section 4; 58_Deep_Branches_Round14.md (`lastPullRev` setters) | The field is `state.lastPullRev` (the recorded revision the fast path matches); exclude sets it to `null`, so the next pull is a full sync. The comparison line in `pullForScope` is not quoted in the KB, so this is inferred from the cited docs. | not checked | pending |
| 6 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md, `skill exclude` table; 15_Additional_Modules_Design.md, section 4 | The saved list does not change (dry run returns before the write, `src/exclude.ts:70`); the command prints `[dry-run] Would exclude: ...`; the exit code for that line is not stated in the KB. | not checked | pending |
| 7 | 3 (allowed or refused) | 73_Deep_Branches_Round29.md, section 2 (hooks remove and dry-run); 19_CLI_Behaviour_Workflows_and_Scoring.md (`--dry-run` rule); 18_CLI_Behaviour_Machine_and_Hooks.md (`hooks remove`, no dry-run line) | Nothing is removed: the global guard refuses `hooks remove --dry-run` with exit 1 and the message `teamai hooks remove has no --dry-run preview, nothing was run`. | not checked | pending |
| 8 | 4 (where data is stored) | 17_CLI_Behaviour_Sync_and_Setup.md, `skill exclude` writes; 49_Deep_Branches_Round5.md (`<home>` is `~/.teamai`); 76_Deep_Branches_Round32.md (`getTeamaiHome('user')`) | The user-scope list is in `~/.teamai/config.yaml` under the key `excludedSkills`; with no teamai variables set, the home is `~/.teamai`. | not checked | pending |
| 9 | 4 (where data is stored) | 42_Module_Detail_Tool_Packages.md, tool-zcode (`definitions.ts:24`, `:28`); 66_Deep_Branches_Round22.md (zcode `hooks.events`, `src/hooks.ts:583-590`) | Hook entries are in `~/.zcode/cli/config.json` under `hooks.events` (the read path is recorded; the writer path is not); the same file holds MCP servers under `mcp.servers`, which teamai must not replace. Whether the writer preserves other keys is not recorded. | not checked | pending |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md, exclude state write (lines 937, `src/exclude.ts:31-33`); 15_Additional_Modules_Design.md, section 4 | The command does not exit non-zero: a failed state save is swallowed; the list stays saved because the config write happens first, but the `lastPullRev` reset is lost. | not checked | pending |
| 11 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md (`batchLaunchOf`, `spawnCommand`, `spawnCommandSync`, `packages/shared/src/exec.ts:244-246, :290`); 42_Module_Detail_Tool_Packages.md (`runHeadless` timers) | Partly answered: `spawnCommand` throws on a newline argument in a `.cmd` launch (`spawnCommandSync` returns an error object instead); the KB does not say which spawn `runTool` uses, nor when the timeout timer starts. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, "Explicitly not covered" (performance, load and latency figures) | Declined: the KB has no timing or performance figures for `teamai skill exclude list` and makes no claim about it. | not checked | pending |

## KB gaps

- **Headless runner (Q1, Q11):** the module that sets the process group for a headless child (`packages/runtime-tools/src/headless.ts`, `spawnHeadless`) is listed in the index only; its spawn path and timer start order are not recorded.
- **Exclude save path (Q2, Q4):** the body of `saveLocalConfigForScope` (`src/config.ts:996-1003`) is not described beyond the config file it writes, and no env-loader call from it is recorded.
- **Pull comparison (Q5):** the line in `pullForScope` that compares the recorded revision (`src/pull.ts:2367`, `:2394-2395`) is cited but not quoted, so the field is inferred.
- **Hook text limits (Q3):** `hookLimitProblem` (`src/instruction-targets.ts`) and `hookDeliveryProblem` (`src/local-agent.ts`) are not recorded in any document.
- **ZCode writer (Q9):** the writer's JSON path and whether it keeps other keys in `~/.zcode/cli/config.json` are not recorded; only the read path `hooks.events` is.
- **Hooks remove dry run (Q7):** the refusal is recorded only in the deep-branch document 73 and the general rule in 19; the routed CLI behaviour document 18 has no dry-run line for `hooks remove`.
- **Dry-run exit code (Q6):** the exit code of the `skill exclude add --dry-run` line is not stated.
- **Performance (Q12):** out of scope by design (README boundary); no timing data exists in the KB.
- **Freshness (all rows):** every answer is at baseline `56fabd9e`; none was checked against source (Code verification: not checked).

## Code verification (run 168, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The timers are in the tool-launch headless call (`packages/tool-launch/src/call-launch.ts`). The process-group decision in `packages/runtime-tools/src/headless.ts` was declined. |
| 2 | CORRECT | `saveExcludeScopeConfig` sets `state.lastPullRev = null` (`src/exclude.ts:18`, `:29`). The config write does not set it. |
| 3 | NOT_IN_KB | Declined. |
| 4 | NOT_IN_KB | Declined. |
| 5 | CORRECT | The field is `lastPullRev`, and exclude leaves it `null` (`src/exclude.ts:29`). |
| 6 | CORRECT | The dry-run branch returns before the save and prints `[dry-run] Would exclude: ...` (`src/exclude.ts:68-71`). |
| 7 | CORRECT | `hooks remove` is listed in `NO_DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:120`), so the command refuses and removes nothing. |
| 8 | CORRECT | The user-scope list is `excludedSkills` in `~/.teamai/config.yaml` (`src/types.ts:1085`, `src/config.ts:678`, `:705`). |
| 9 | PARTIAL | The read path `~/.zcode/cli/config.json` is right (`packages/tool-zcode/src/definitions.ts:28`). The writer's JSON path was not confirmed. The file notes that the `hooks.events` writer is still refused (`:46`). |
| 10 | CORRECT | A failed `state.json` save is caught and ignored (`src/exclude.ts:31-40`). The config write happens first, so the list stays saved and the exit code stays 0. |
| 11 | PARTIAL | The `.cmd` newline refusal is in `batchLaunchOf` (`packages/shared/src/exec.ts:238-245`), which returns an error object. The answer's throw/return split for `spawnCommand` was not verified. `runTool` was declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 6/12 (Q2, Q5, Q6, Q7, Q8, Q10), PARTIAL 3/12 (Q1, Q9, Q11), INCORRECT 0/12, NOT_IN_KB 2/12 (Q3, Q4), BOUNDARY_OK 1/1.
E2E accuracy = (6 + 1) / 12 = 58.3%.
