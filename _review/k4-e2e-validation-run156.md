# K4 E2E validation, run 156

Answers come from the knowledge base only. Routing started at README.md. No file in the teamai-cli repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 30_Module_Index_Packages_B.md (runtime-tools rows, "Not verified"); 42_Module_Detail_Tool_Packages.md (tool-core `src/launch.ts`) | Declined: the KB names the levels `best-effort` and `verified` but not the conditions that pick between them, and `confined.ts` was read only in its first 60 lines. | not checked | pending |
| 2 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §3.2 (Writes row for provenance trace); 15_Additional_Modules_Design.md §1 | Declined: the KB has no `mergeRecallObservations`, no merge rule for `queried`, and no index-entry keying; it only mentions the provenance-trace write at `src/recall-provenance.ts:33-41`. | not checked | pending |
| 3 | 1 (component responsibility) | 30_Module_Index_Packages_B.md (`src/headless.ts` row); 42_Module_Detail_Tool_Packages.md (tool-launch `src/call-launch.ts`) | Declined: the KB says `spawnHeadless` runs a headless tool process under timeouts, with nothing on `detached`, process-group recording or the Windows `PWD` value; the process-group behaviour it has is for `step.ts`, a different file. | not checked | pending |
| 4 | 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §3.2 (Exit codes, Writes); 15_Additional_Modules_Design.md §1 (steps 7 and failure cases) | Partly: `recordRecallIndexes` is not named anywhere; the closest write is `recordRun` (`src/recall.ts:1533-1540`), skipped under `TEAMAI_RECALL_DISABLED=1` or `--dry-run`, and a failed write warns and exits 0, which the KB does not confirm for `recordRecallIndexes`. | not checked | pending |
| 5 | 2 (call relationships) | 36_Module_Detail_Workflow_Runtime.md (§steps/prompt.ts) | Declined: the KB covers tool choice, login, session seed and stop cleanup in `prompt.ts`, but not `TEAMAI_BENCHMARK_RECALL_TRACE` placement or the recall read-back. | not checked | pending |
| 6 | 3 (allowed or refused) | 42_Module_Detail_Tool_Packages.md (tool-codex `src/launch.ts:59`); 35_Module_Detail_Workflow_Core.md (§confined-launch.ts failure conditions) | Declined: the KB lists Codex's confined env names (`CODEX_HOME`, `OPENAI_API_KEY`, `OPENAI_BASE_URL`, `CODEX_API_KEY`) and no credential-reader rule, failure code or message; `GH_TOKEN` is not in that list. | not checked | pending |
| 7 | 3 (allowed or refused) | 42_Module_Detail_Tool_Packages.md (tool-launch `src/confined-launch.ts:14-15`; tool-claude `src/launch.ts:43`) | Partly: `confinedVariables` returns the common names plus the profile's own `env`; the KB does not say whether a `settings.json` env key is carried into the run's settings file, or what a numeric value returns. | not checked | pending |
| 8 | 4 (where data is stored) | 35_Module_Detail_Workflow_Core.md (§confined-step.ts, §confined-launch.ts "State paths"); 42_Module_Detail_Tool_Packages.md (tool-codex `src/launch.ts:7`) | Partly: a Claude run writes its prompt and schema into a `teamai-confined-*` temp dir under `os.tmpdir()`, removed in `finally` (`confined.ts:495`, `:524`); a Codex home `tool-home/codex/config.toml` is written under `group` (`confined.ts:320-323`), and the KB does not say what removes it. | not checked | pending |
| 9 | 4 (where data is stored) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §3.2 (Writes); 35_Module_Detail_Workflow_Core.md (§attempt-marker.ts); 41_Module_Detail_Packages_Core.md (run variables) | Declined: the KB gives the `<run>/<attempt>` marker format and `RUN_DIR_ENV = TEAMAI_RUN_DIR`, but does not name the file `recordRecallIndexes` appends to or the trace line format; the `recall.jsonl` line that never holds the query belongs to the run record, not confirmed for this append. | not checked | pending |
| 10 | 5 (error or failure) | 35_Module_Detail_Workflow_Core.md (§confined-launch.ts returns, `:209`, `:221`); 42_Module_Detail_Tool_Packages.md (tool-opencode `src/session-adapter.ts:644-649`) | Declined for `runConfined`: the KB gives `{ ok: true, reply, run }` on success and `confined_failed` on a throw, and says OpenCode `deleteSession` throws on failure, but not whether a failed delete reaches the result or how usage is kept. | not checked | pending |
| 11 | 5 (error or failure) | 35_Module_Detail_Workflow_Core.md (§confined-launch.ts failure conditions, `:177`); 36_Module_Detail_Workflow_Runtime.md (§runtimes/login.ts, Hold) | Partly: `login_held` from the Codex hold is returned unchanged by `runConfined`, but the KB gives no message, does not say whether the Codex tool starts, and does not say whether the Codex home is removed before return. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md (Cognitive boundary: "Explicitly not covered"; "Low-confidence areas") | Declined by design: the KB does not cover Node runtime behaviour. The repository can show only how teamai calls `readdir`; evidence that would settle it is a run on Node 26 against a symlink-cycle fixture, or Node's own release notes or issue tracker for that version. | not checked | pending |

## KB gaps

1. **`packages/runtime-tools/src/confined.ts` and `headless.ts` have no file-level detail.** Module index 30 says `confined.ts` (525 lines) was read only in its first 60 lines. Module detail 41 and 42 have no section for either file. Documents 04 and 05 name `confined.ts` only as a dependency. This blocks Q1, Q3, Q6, Q7 and Q10, and the launcher side of Q8 and Q11.
2. **No routed document names `recordRecallIndexes` or `mergeRecallObservations`.** `src/recall-provenance.ts` appears only as one row in the recall writes table. Its merge rules, index keying and trace file path are missing. This blocks Q2, Q4 and Q9.
3. **`TEAMAI_BENCHMARK_RECALL_TRACE` and the recall read-back in `steps/prompt.ts` are not documented.** This blocks Q5.
4. **Credential rules for confined runs are missing.** The KB has no `env_key`, `experimental_bearer_token` or refused-variable rule for Codex, and no failure message for `login_held`. This blocks Q6 and part of Q11.
5. **Settings file handling is missing.** The KB does not say whether a Claude `settings.json` `env` entry is carried into the confined settings file, or what a non-string value returns. This blocks Q7.
6. **Cleanup and failure paths are missing.** The KB does not say who removes a Codex home under `group`, or whether a failed OpenCode `session delete` reaches the `runConfined` result. This blocks Q8 and Q10.
7. **Routing gap.** No README row points to runtime-tools internals. Deep-branch documents 44, 46, 54 and 80 mention confined runs, but the README routes no question to them, so I did not read them under rule 2. A future run may want to check them against Q1 to Q11.
8. **Intentional boundary, not a gap.** Node runtime behaviour (Q12) is outside the KB by design.

## Code verification (run 156, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. |
| 2 | NOT_IN_KB | Declined. |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | The `recordRun` write and its skip conditions were stated. `recordRecallIndexes` was not named. |
| 5 | NOT_IN_KB | Declined. |
| 6 | NOT_IN_KB | Declined. |
| 7 | PARTIAL | The `confinedVariables` list was stated. The settings-file carry-over was declined. |
| 8 | PARTIAL | The `teamai-confined-*` temp folder created under `os.tmpdir()` and removed in `finally` is right (`packages/runtime-tools/src/confined.ts:495`, `:524`). The Codex home removal was declined. |
| 9 | NOT_IN_KB | Declined. |
| 10 | NOT_IN_KB | Declined. |
| 11 | PARTIAL | `login_held` is a failure code (`packages/runtime-tools/src/confined.ts:45`, `:82`). The message and the Codex home removal were declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 0/12, PARTIAL 4/12 (Q4, Q7, Q8, Q11), INCORRECT 0/12, NOT_IN_KB 7/12 (Q1, Q2, Q3, Q5, Q6, Q9, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (0 + 1) / 12 = 8.3%.
