# K4 E2E validation, run 113

Source: knowledge base only (README routing, then the documents it points to). No file in the teamai-cli source repository was read. Questions: `_review/k4-questions-run113.md`. Baseline commit in the KB: `56fabd9e`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md, "team-scripts.ts", Environment bullet (cites src/team-scripts.ts:88-89) | Removes `TEAMAI_GIT_HOOK` and `TEAMAI_PREPARE_CHECKOUT`; the reason the code gives is not recorded in the KB (partial answer) | not checked | pending |
| 2 | 1 (component responsibility) | 40_Module_Detail_Scorers_Resources_Utils.md, "src/utils/git-env.ts" (about lines 1028-1036); 13_CLI_Core_Design.md, BR-07 | Changes nothing when the run is interactive (early return); it also sets each variable only when unset, so it changes nothing if all three are already set. The transport door the module comment leaves open, and why, is not in the KB (declined for that part) | not checked | pending |
| 3 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md, "teamai update, teamai update --check", Writes bullet (src/update.ts:1068-1073); 34_Module_Detail_Root_C.md, "update.ts", Failure bullet | Only one no-write condition is recorded: dry run. The KB does not state whether the cache-fallback path writes; the full list is not in the KB (partial answer) | not checked | pending |
| 4 | 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks.md, "teamai script", Success output and Messages (src/script-commands.ts:66, :70-82) | The MCP sync after postInit (:66) is listed under the exit-0 success path, and the exit-code handling is at :81-82; the KB does not say whether the sync runs after exit 3, so this is not confirmed | not checked | pending |
| 5 | 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks.md, "teamai update, teamai update --check"; 34_Module_Detail_Root_C.md, "update.ts" bullets (Registry, Failure, Entry) | Recorded chain: action (src/index.ts:765-773) → `update(options)` (src/update.ts:1558) → forced check (:1559-1560) → checkForUpdate cache and registry fallback (:1027-1033); registry chosen by `resolveRegistryForPackage` (:61-65). The external command or process that asks the registry is not recorded (partial answer) | not checked | pending |
| 6 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md, section 9.3 "roles set"; 19_CLI_Behaviour_Workflows_and_Scoring.md, "roles set (not a workflow command)" | Refused with exit 1 and the message "Roles are assigned in manifest/members.yaml ..."; no config write, because the refusal comes before `saveScopeSelection`. Doc 19 says the check reads `localConfig.roleAssignment`, not the file | not checked | pending |
| 7 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md, "teamai script", Messages (src/script-commands.ts:42-44) and Prompts bullet (:31); 17_CLI_Behaviour_Sync_and_Setup.md line 89 | Probably refused, exit 1, with the message family `scripts.<event> reads from the terminal. ...` (text after the dots not recorded). The KB says `isInteractive()` is false under `CI`, but does not confirm that script-commands uses it (partial answer) | not checked | pending |
| 8 | 4 (where data is stored) | 17_CLI_Behaviour_Sync_and_Setup.md, Config files table (lines 106, 210; src/config.ts:781-785) and section 9.3 Writes; 34_Module_Detail_Root_C.md, "scope-selection.ts", Writes | `~/.teamai/config.yaml` (user scope, written through `saveLocalConfig`) | not checked | pending |
| 9 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md, "teamai update", Writes (src/update.ts:1068-1073; src/types.ts:1993-1995); 43_Module_Detail_Scripts_Plugin_Website.md line 214 (`pinUpdateCheck`); 34_Module_Detail_Root_C.md, "update.ts", Cache bullet | File `~/.teamai/state.json`; fields `lastUpdateCheck` and `availableUpdate`; cache valid for 12 hours. The KB does not say which field holds the version and which holds the time (partial answer) | not checked | pending |
| 10 | 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md, "teamai update", Exit codes (:417) and Running copy is current (:419) | With the registry unreachable and no older copy, the outcome is `unreachable` and the exit code is 0. The printed lines and their log levels for this case are not recorded. The cache fallback needs a cache inside the 12-hour TTL, so it does not apply here (partial answer) | not checked | pending |
| 11 | 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md, "teamai script", Messages (:150) and Writes (:153); same file, Known gaps "Team script kill" (:713) | Prints "... is still running. This command stopped waiting." (the subject is elided in the KB), exit 1. The script is not killed: it is detached and unref'd, its pipes are detached, and it is logged as still running (src/team-scripts.ts:302-308, :305). The prePull budget is 90 s | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, "Cognitive boundary declaration", Explicitly not covered table ("Performance, load and latency figures") | Declined. Latency figures are outside the KB, and the KB holds no production telemetry; no median is recorded | not checked | pending |

## KB gaps

1. **Q1:** the reason the code gives for removing `TEAMAI_GIT_HOOK` and `TEAMAI_PREPARE_CHECKOUT` from the team-script environment (the code comment near src/team-scripts.ts:85-89 is not captured).
2. **Q2:** the module comment of `src/utils/git-env.ts`: which git transport it deliberately leaves open, and why. Only the env variables and the early return are recorded.
3. **Q3:** the full list of conditions under which `checkForUpdate` does not write the result to `state.json`. Only dry run is recorded. It is also unclear whether `--check` counts as dry run for the write: 34 says `--check` runs a forced check, while 18 treats `--check` and dry run alike in output.
4. **Q4:** whether the MCP sync after postInit is gated on exit code 0. The KB lists it under the success path, but does not state the behaviour for a non-zero exit.
5. **Q5:** the external command or process `checkForUpdate` runs to ask the registry for the latest version. The KB names the registry resolver only.
6. **Q7:** whether the script-commands check at src/script-commands.ts:42-44 uses the CI-aware `isInteractive()`, and the full text of the "reads from the terminal" message.
7. **Q9:** which of `lastUpdateCheck` and `availableUpdate` holds the version and which holds the time, and the JSON shape of `state.json` for these fields.
8. **Q10:** the lines printed, and their log levels, when `teamai update --check` cannot reach the registry.
9. **Q11:** the exact subject of the "is still running" message (the KB elides it), so the exact printed text is unconfirmed.
10. **Minor inconsistency:** doc 17 (section 9.3) describes the roles case as "Roles assigned by the team (manifest/members.yaml)", while doc 19 says the check reads `localConfig.roleAssignment` and not the manifest file. Both are consistent with the refusal, but the source of the check is worded differently.
11. **Q12:** not a gap to fill. Telemetry is outside the KB's scope by design.

## Code verification (run 113, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `teamScriptEnv` (`src/team-scripts.ts:85-89`) deletes `TEAMAI_GIT_HOOK` and `TEAMAI_PREPARE_CHECKOUT`. The reason is in the comment at `:86` ("A git hook sets these for the pull. A team script must not look like one."), which the answer did not give. |
| 2 | PARTIAL | The interactive early return and the unset-only rule were named. The transport door from the module comment was declined. |
| 3 | PARTIAL | Dry run is one no-write condition. The full list was declined. |
| 4 | NOT_IN_KB | Not confirmed by the KB. |
| 5 | PARTIAL | The chain `update` → `update(options)` → `checkForUpdate` is named. The external command was not named. |
| 6 | CORRECT | `roles set` is refused when `manifest/members.yaml` assigns roles (`src/index.ts:474`), so no config write happens. |
| 7 | CORRECT | `teamScriptPrompts(eventName) && !isInteractive()` refuses with `scripts.<event> reads from the terminal` and exit 1 (`src/script-commands.ts:42-44`). |
| 8 | CORRECT | `saveLocalConfig` writes `getUserConfigPath()` (`src/config.ts:781-785`), which is `~/.teamai/config.yaml`. |
| 9 | PARTIAL | `lastUpdateCheck` and `availableUpdate` are the state fields (`src/types.ts:1506-1508`). The answer did not say which holds the version and which the time. |
| 10 | PARTIAL | The outcome `unreachable` is right (`src/update.ts:1104-1108`), and the warning is `log.warn` (`:1231-1233`). The printed text and exit code were not confirmed. |
| 11 | PARTIAL | The script is detached, not killed (`src/team-scripts.ts:302-308`, `detachChild`). The exact printed message and exit code were not verified. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q6, Q7, Q8), PARTIAL 7/12 (Q1, Q2, Q3, Q5, Q9, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q4), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
