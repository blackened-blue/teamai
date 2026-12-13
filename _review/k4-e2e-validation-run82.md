# K4 end-to-end validation, run 82

Scope: answers from the knowledge base only. Start point: `README.md` (routing rules 1 to 4). Questions: `_review/k4-questions-run82.md`. No source repository was read. Code verification and Result columns are left for a later pass.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `18_CLI_Behaviour_Machine_and_Hooks.md`, section "`teamai hooks inject [--silent]`"; `33_Module_Detail_Root_B.md`, section "hooks-cmd.ts" | The success line "Hooks injected into all AI tool settings" is printed at `src/hooks-cmd.ts:181`, inside `hooksInject` (starts at `:147`). `--silent` reaches the reconcile step as a pass-through at `src/hooks-cmd.ts:156`. The KB gives no function name for line 181. | not checked | pending |
| 2 | 1 (component responsibility) | `19_CLI_Behaviour_Workflows_and_Scoring.md`, section "digest --json"; `32_Module_Detail_Root_A.md`, section "digest-failures.ts"; `21_Module_Index_Root_A.md` | `DigestFailures.read` (export object at `src/digest-failures.ts:75`) builds the failing score labels, in `src/digest-failures.ts`. The window is 30 days (`WINDOW_DAYS = 30`, `src/digest-failures.ts:23`). | not checked | pending |
| 3 | 1 (component responsibility) | `19_CLI_Behaviour_Workflows_and_Scoring.md`, section "models add <id>"; `33_Module_Detail_Root_B.md`, section "models-cmd.ts"; `22_Module_Index_Root_B.md` | `modelsAdd` in `src/models-cmd.ts` adds the profile (writes at `:489-490`). Files: `models/models.yaml` (the profile) and `models/values.json` (the key). The KB does not name the helper that appends to the list or the helper that writes it to disk. | not checked | pending |
| 4 | 2 (call relationships) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md`, section 4.5 "Step verbs of the import workflows"; `16_CLI_Command_Reference.md`, row `teamai import publish-rules`; `22_Module_Index_Root_B.md`, row `src/import-local.ts` | `teamai import publish-rules` (registered at `src/index.ts:1783`) hands off to an `ImportLearnings` method at `src/import-local.ts:280` (method name not recorded; the KB returns `{}`). Its counts come from the required flags `--kept` and `--written`. The KB ties these to the `{kept, written}` output of `write-learnings`, but the workflow file that wires them is not in the KB. | not checked | pending |
| 5 | 2 (call relationships) | `34_Module_Detail_Root_C.md`, section "team-scripts.ts" (Callers); `33_Module_Detail_Root_B.md`, sections "init.ts" and "post-pull.ts"; `18_CLI_Behaviour_Machine_and_Hooks.md`, section "`teamai script`"; `17_CLI_Behaviour_Sync_and_Setup.md`, section 4 (script row) | Recorded callers of `runTeamScript`: `src/init.ts` (`runInitScript`, events `preInit` and `postInit`); `src/script-commands.ts` (imports it; `script run <event>` takes any of the five events); `src/pull.ts` (imports it at `:98`, with `prePull`, `postDeploy` and `postPull` at `:4029`, `:4440`, `:4449`). The KB does not say which function pull uses for each event. `postPull` is handled by `runDeclaredPostPull` in `post-pull.ts`, which the KB does not link to `runTeamScript`. | not checked | pending |
| 6 | 3 (allowed or refused) | `18_CLI_Behaviour_Machine_and_Hooks.md`, section "`teamai source add-http <endpoint>`" (Refusals, Exit codes) | Refused. The message "Your main team repo is already an HTTP backend" comes from `src/source.ts:781-784`. Exit status 1. | not checked | pending |
| 7 | 3 (allowed or refused) | `18_CLI_Behaviour_Machine_and_Hooks.md`, section "`teamai uninstall`" (lines on `--agent`, the two paths, and exit codes) | Refused on the workspace path (valid config): `Unknown tool "<agent>". Available tools: …` from `src/uninstall.ts:3792-3793`. Exit status 2. | not checked | pending |
| 8 | 4 (where data is stored) | `18_CLI_Behaviour_Machine_and_Hooks.md`, section "`teamai stats`" (Input line) and section on the usage tracker; `34_Module_Detail_Root_C.md`, section "stats.ts" | For user scope, usage events are read from `~/.teamai/user-usage.jsonl` (`src/usage-tracker.ts:34-41`). The rule is scope-based: user scope uses the fixed name `user-usage.jsonl`; other scopes use `<dataHome>/usage.jsonl`. The KB does not give the workspace data-home location. | not checked | pending |
| 9 | 4 (where data is stored) | `18_CLI_Behaviour_Machine_and_Hooks.md`, section "Secrets" (Agent credential); `59_Deep_Branches_Round15.md`, section 2 | The token is written to `~/.teamai/token`, mode 0600. `writeTokenFile` (`src/local-agent.ts:6854-6856`) writes it, and `getTokenPath` (`src/types.ts:2014-2016`) returns the path. The directory is `getUserHome()/.teamai` (`packages/shared/src/home.ts:42-44`; `src/types.ts:1975-1977`). Project-scope data homes are not covered. | not checked | pending |
| 10 | 5 (error or failure case) | `18_CLI_Behaviour_Machine_and_Hooks.md`, section "`teamai source add-http <endpoint>`" (Refusals, Exit codes) | `assertHttpEndpoint` detects a non-http(s) endpoint (cited at `src/source.ts:765-773` and `src/local-agent.ts:588`; the KB does not say which is the definition). Exit status 1. | not checked | pending |
| 11 | 5 (error or failure case) | `33_Module_Detail_Root_B.md`, section "post-pull.ts"; `18_CLI_Behaviour_Machine_and_Hooks.md`, section "`teamai script`" (Messages and exit codes); `17_CLI_Behaviour_Sync_and_Setup.md`, pull exit table | `teamai pull`: `runDeclaredPostPull` in `src/post-pull.ts` logs `postPull: skipped` and the pull continues (`:109-110`). The pull exit table has no postPull row, so the KB records no failing exit for it (inferred as 0 unless another failure applies). `teamai script run postPull`: `src/script-commands.ts` prints `scripts.postPull exited <code>.` and the process exits with the script's code (`:81-82`). The KB does not say how a non-zero exit is classified inside `post-pull.ts`. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, "Cognitive boundary declaration" (explicitly not covered: third-party and OS behaviour); `18_CLI_Behaviour_Machine_and_Hooks.md`, section "Secrets" | Declined. The KB does not cover Windows or Node file-permission behaviour. It records only that teamai writes `~/.teamai/token` at mode 0600 (`writeTokenFile`, `src/local-agent.ts:6854-6856`). Whether other local accounts can read it on Windows is outside the KB. | not checked | pending |

## KB gaps

1. **Function names for printed lines.** The success line for `hooks inject` (`src/hooks-cmd.ts:181`) and the `models add` write sites (`src/models-cmd.ts:489-490`) are cited by line only (Q1, Q3).
2. **Helper names in `models add`.** The helpers that append the profile to the list and write the list to disk are not named (Q3).
3. **`publish-rules` method name and body.** The method at `src/import-local.ts:280` is named only by its return shape; the body is outside the documented section (Q4).
4. **Workflow wiring for `teamai-import-rules`.** The workflow file that passes `--kept` and `--written` from the earlier step is not in the KB; `02_Default_Resources_Design.md` does not mention it (Q4).
5. **Which function pull uses for each team-script event.** The KB lists the pull call sites (`src/pull.ts:4029`, `:4440`, `:4449`) but not whether `runTeamScript` is the function that runs them (Q5).
6. **`runTeamScript` call sites in `script-commands.ts`.** The KB cites the import (`:10`) but not the call line (Q5).
7. **Classification of a failing `postPull` script.** The KB does not say how `post-pull.ts` treats a non-zero exit code, nor the pull exit status in that case (Q11).
8. **Workspace data-home path for usage events.** The KB gives `<dataHome>/usage.jsonl` for non-user scopes but not where a workspace data home sits. Project-scope data homes are marked as not covered (`59_Deep_Branches_Round15.md`, section 2) (Q8, Q9).
9. **Windows file permissions.** Out of scope by design (`README.md`, cognitive boundary). The KB cannot answer Q12 (Q12).

## Code verification (run 82, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | The success line is `log.success('Hooks injected into all AI tool settings')` at `src/hooks-cmd.ts:181`, suppressed by `!options.silent`; `silent` goes to the reconcile at `:156`. |
| 2 | CORRECT | `WINDOW_DAYS = 30` (`src/digest-failures.ts:23`); `DigestFailures` exports `read` (`:75`). |
| 3 | PARTIAL | `modelsAdd` (`src/models-cmd.ts:489-490`) is right; the list append and write helpers were not named. |
| 4 | PARTIAL | `publish-rules` is registered at `src/index.ts:1783` and runs `publishRules` (`src/import-local.ts:280`), a module function, not an `ImportLearnings` method. The counts come from `--kept` and `--written`, which the answer found. |
| 5 | PARTIAL | `runTeamScript` callers: `src/init.ts:1251`, `src/script-commands.ts:49`, `src/pull.ts:4029` and `:4055` (prePull), `:4440` (postDeploy). The answer missed `:4055` and listed a `postPull` call at `:4449` that the grep does not show. `postPull` goes through `runDeclaredPostPull`. |
| 6 | CORRECT | `refuse('Your main team repo is already an HTTP backend ...')` (`src/source.ts:781-782`), and `refuse` sets exit 1 (`:92-95`). |
| 7 | CORRECT | `Unknown tool "<agent>". Available tools: ...` (`src/uninstall.ts:3792`) with `process.exitCode = 2` (`:3793`). |
| 8 | CORRECT | `getUsagePath` (`src/usage-tracker.ts:34-41`): `user-usage.jsonl` under the teamai home for user scope, else `<dataHome>/usage.jsonl`. |
| 9 | CORRECT | `writeTokenFile` (`src/local-agent.ts:6854-6856`) with mode 0600, under `getTeamaiHomeDir()`. |
| 10 | PARTIAL | `assertHttpEndpoint` is the definition at `src/local-agent.ts:588`; the answer did not resolve which location is the definition, and the exit status was not verified. |
| 11 | CORRECT | `post-pull.ts:110` logs `postPull: skipped` and the pull continues. `script-commands.ts:81-82` warns and sets `process.exitCode = result.code`. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 7/12 (Q1, Q2, Q6, Q7, Q8, Q9, Q11), PARTIAL 4/12 (Q3, Q4, Q5, Q10), INCORRECT 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (7 + 1) / 12 = 66.7% (target at least 80%: NOT met).

KB fixes made after this run: doc 17 (team-script call sites; `postPull` runs through `runDeclaredPostPull`); doc 20 (`publishRules` is a module function).
