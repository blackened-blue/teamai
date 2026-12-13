# K4 E2E validation, run 5

Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Questions: `_review/k4-questions-run5.md`. Answers were drafted from the knowledge base only (README routing, then the named documents). Code checks were read-only (grep and read).

## Results

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 13_CLI_Core_Design.md (command table row only) | `status` is a root command at `src/index.ts:289`; the KB does not say what it compares or what its two output sides are. | `src/index.ts:289-291` help text: "Show local vs team repo diff"; the output sides are in `src/status.ts:56` (not traced). | NOT_IN_KB |
| 2 | Type 1 (component responsibility) | teamai-cli-Business-Architecture.md; 14_Uncovered_Modules_Design.md (`doctor --fix`) | `doctor` names a missing hook, an undetected tool or an unset token; `--fix` sweeps leftovers; the KB does not list the checks or say how run mode is reported. | Hook checks `src/doctor.ts:507-521`; token checks `src/doctor.ts:902-912`; run mode printed by `formatRunMode` at `src/doctor.ts:1175-1180`, `:1222`, with source from `explainRunMode` at `src/launch-context.ts:43-55` (TEAMAI_MODE, then CI, then default). `--fix` sweep gated at `src/doctor.ts:1226`. "Undetected tool" check not confirmed. | PARTIAL |
| 3 | Type 1 (component responsibility) | 12_Dashboard_Design.md (CF-01, CF-02, Flow); 13_CLI_Core_Design.md (Flow F) | Default port 3721 on 127.0.0.1; `--port` is parsed by `parseIntOption` with range 0-65535 before `startDashboard` runs. | `src/index.ts:1453` default `String(3721)`; `src/index.ts:1456` `parseIntOption('--port', ..., 0, 65535)` before `startDashboard`; `src/dashboard.ts:1036` `listen(serverPort, '127.0.0.1')`; `src/cli-int.ts:7-13` range check. | CORRECT |
| 4 | Type 2 (call relationships) | 13_CLI_Core_Design.md (IF-11, `env` group); 15_Additional_Modules_Design.md §2 | The KB names the `env` group but not the functions for `env exec`; for values it says team entry, then machine entry, then process environment. Scope selection is not described. | Command `src/index.ts:867-874` calls `envExec` (`src/env-exec.ts:87`); `commandEnvironment` (`src/env-exec.ts:148`) picks the scope with `resolveConfigForDir` (`:150`); value order at `src/env-resolution.ts:332-338` (KB cites 333-339, close); `run()` launches the child (`src/env-exec.ts:114`). | PARTIAL |
| 5 | Type 2 (call relationships) | 13_CLI_Core_Design.md (IF-21 `recall` group); 02_Default_Resources_Design.md (recall agent deploy) | The KB does not name the helper that removes the recall rule and agent files, nor the second path to it. | `src/recall-toggle.ts:146-160` `recallDisable` calls `removeRecallArtifacts` (`:77`) which calls `removeRecallAgentAndRule` (`:30`); the comment at `:26-27` says a pull that finds recall off reaches the same helper. | NOT_IN_KB |
| 6 | Type 2 (call relationships) | None (searched 01-15, graph/, and the three architecture documents) | The KB has no description of `--inherit-user-scope`; no answer on resources, env or exclusions. | Option `src/index.ts:219-220` ("sync safe user-scope resources, load its env variables (not its secrets)..."); workspace-only guard `src/init.ts:783`. | NOT_IN_KB |
| 7 | Type 3 (allowed or refused in a state) | 13_CLI_Core_Design.md (BR-01: `contribute` queues learnings) | The KB does not describe `--namespace` or the no-active-namespace case. | Option `src/index.ts:1603`: default is the only active namespace, or the shared root when none or several are active (help text; no refusal stated). | NOT_IN_KB |
| 8 | Type 3 (allowed or refused in a state) | 13_CLI_Core_Design.md (`add-http` row); 07_Resource_Sync_Design.md (`init --token` message) | The KB does not describe `add-http --token` with an existing token or what `--replace-token` changes. | Options `src/index.ts:700-707`; `src/local-agent.ts:7136` (`chooseAgentToken` unless `replaceToken`), `:7147` (shared token kept unless `replaceToken`). | NOT_IN_KB |
| 9 | Type 4 (where data is stored) | 07_Resource_Sync_Design.md (`TEAMAI_API_TOKEN`, `pull.ts:183`); 15_Additional_Modules_Design.md §2 | The API key comes from env `TEAMAI_API_TOKEN`; the KB mentions a "stored token" but gives neither its location nor its file mode. | `src/pull.ts:183` throws when no key; `src/api-key.ts:30-44` order: `TEAMAI_API_TOKEN`, `TEAMAI_API_KEY`, then the file; file `~/.teamai/apikey` at `src/api-key.ts:22-24`; written with mode `0o600` at `src/api-key.ts:55-57`. | PARTIAL |
| 10 | Type 4 (where data is stored) | 15_Additional_Modules_Design.md §1 (`TEAMAI_RECALL_DISABLED`); teamai-cli-Business-Architecture.md (recall off until team turns it on) | The KB does not say where the recall on/off setting is written; it only mentions the env variable that forces recall off. | `src/recall-toggle.ts:155-156` (disable) and `:194-195` (enable) call `markMemberSettingsWritten` and `saveLocalConfigForScope`; `src/types.ts:320-325` `isRecallEnabled` reads it and `TEAMAI_RECALL_DISABLED`. | NOT_IN_KB |
| 11 | Type 5 (error or failure reporting) | 13_CLI_Core_Design.md (BR-04, BR-06) | A failing command exits 1 and writes one stderr line; `--json` sends logs to stderr so stdout is JSON only. | `src/index.ts:440` `if (!allPassed) process.exitCode = 1` (not the error path at `src/index.ts:91-98`); `src/doctor.ts:1306` report `ok` from the same `allPassed`, exit unchanged by `--json`; `src/doctor.ts:1158-1160` JSON on stdout; `src/index.ts:138` logs to stderr under `--json`. | PARTIAL |
| 12 | Type 6 (knowledge boundary) | 11_Dev_and_Verification_Design.md; teamai-cli-Technical-Architecture.md §412 (entry points only) | The KB records only tsup's entry files and the node20 target, not how dependencies are inlined, so it declines. | Not verified (boundary question, per instructions). | BOUNDARY_OK |

## Statistics

- CORRECT: 1/12 (Q3)
- PARTIAL: 4/12 (Q2, Q4, Q9, Q11)
- INCORRECT: 0/12
- NOT_IN_KB: 6/12 (Q1, Q5, Q6, Q7, Q8, Q10)
- BOUNDARY_OK: 1/1 (Q12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (1 + 1) / 12 = **16.7%**

## Knowledge base gaps

1. **13_CLI_Core_Design.md**: `status`, `doctor`, `env exec`, `recall enable|disable`, `contribute --namespace`, `add-http --token|--replace-token`, and `init --inherit-user-scope` appear only as command-table rows or not at all. Their behaviour is not described (Q1, Q2, Q4, Q5, Q7, Q8, Q10).
2. **13_CLI_Core_Design.md, BR-06**: "every command error exits 1" is imprecise for `doctor`, which sets `process.exitCode` from its check results (`src/index.ts:440`), not through the error path (`src/index.ts:91-98`). The doctor JSON report shape is not documented (Q11).
3. **07_Resource_Sync_Design.md and 15_Additional_Modules_Design.md §2**: the HTTP API key file `~/.teamai/apikey` (mode 0600, `src/api-key.ts:22-24`, `:55-57`) and the `TEAMAI_API_KEY` alias (`src/api-key.ts:7`) are not documented. 07 mentions a "stored token" with no location (Q9).
4. **15_Additional_Modules_Design.md §2**: the value-order citation `src/env-resolution.ts:333-339` should read 332-338 (minor).
5. **No document covers `--inherit-user-scope`** (`src/index.ts:219-220`, `src/init.ts:783`) across 01-15, the graph set or the architecture documents (Q6).
6. **Recall setup and removal**: no document covers `removeRecallAgentAndRule` (`src/recall-toggle.ts:30`) or where `recallEnabled` is saved (`src/recall-toggle.ts:155-156`). 15 covers recall ranking only (Q5, Q10).
7. **11_Dev_and_Verification_Design.md and the Technical Architecture**: tsup's dependency inlining is not covered, and the README's "explicitly not covered" table does not list it. Q12 declined correctly, but a maintainer question on the bundle would find no answer.
