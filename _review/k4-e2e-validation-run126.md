# K4 E2E validation, run 126

Answers from the knowledge base only. No source repository was read. Routing: README.md (Quick navigation, Rule 1 and Rule 4) to the module index and module detail documents (21 to 43), the CLI behaviour documents (17 to 20), and the component documents 10 and 34 for the cases they cover. Code verification is not checked, per the run instructions.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 40_Module_Detail_Scorers_Resources_Utils.md, section "src/utils/search-index.ts" (`dropCheckoutIndexes` `:77-96`, `:83-85`); 28_Module_Index_Session_Scorers_Resources_Utils.md, row search-index.ts | It deletes each workspace's `<dataHome>/workspaces/<name>/search-index.json` except `keep`, returns quietly if the workspaces dir is missing, and does not delete the shared `<dataHome>/search-index.json`, which only `dropIndexesAfterSourceUpdate` removes. | not checked | pending |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md, section "update.ts" (Cache bullet, `src/update.ts:353-361`) | The KB does not name `isCacheValid`. It records that the version-check cache is valid for 12 hours and that a missing or unparsable timestamp is invalid; a future timestamp is not covered, so I cannot say which branch decides it. | not checked | pending |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md, line 559 (`teamToolInstances`); searched 04, 07, 14 to 43 | The KB does not contain `teamToolIds`. It only has `teamToolInstances`, which reads the team repo's `tools/` folder, so the two sources the question asks about are not documented. | not checked | pending |
| 4 | 2 (call relationships) | 40_Module_Detail_Scorers_Resources_Utils.md, section "src/utils/search-index.ts" (`dropIndexesAfterRebuild` `:53-56`) | With `stepRole` set it delegates to `dropIndexesAfterSourceUpdate` (`:54`). With `stepRole` unset it drops every checkout index except the project's own (`:55`), but the KB does not name the function it calls there, so I decline to name it. | not checked | pending |
| 5 | 2 (call relationships) | 10_Hooks_Design.md, Stop row of the handler table (line 74) and IF-04 (line 141) | The Stop handlers without the background flag are `votes-sync` and `contribute-check`, which run inline; `update`, `votes-push`, `dashboard-report`, `session-end`, `local-agent` and `webhook` are marked background. | not checked | pending |
| 6 | 3 (allowed or refused) | Searched 08, 18, 19, 35, 36, 38 and 14 to 15 | Decline: `machineWorkflowAllowProblem` does not appear in the knowledge base, so I cannot say whether it reports a problem for invalid `~/.teamai/config.yaml` or whether the command is allowed. | not checked | pending |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md, section "update.ts" (Registry bullet, `src/update.ts:61-65`); 23_Module_Index_Root_C.md, row update.ts | The KB says the `@tencent/` scope rule picks tnpm, other names go to public npm, and `TEAMAI_NPM_REGISTRY` overrides it, so the env value is returned. It does not say whether the scope rule is still evaluated when the variable is set, so that part is uncertain. | not checked | pending |
| 8 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md, section "src/utils/search-index.ts" (`:67`, `:78`, `:92`) | The shared index is `<dataHome>/search-index.json`, and one checkout's index is `<dataHome>/workspaces/<name>/search-index.json`. The KB does not state that these paths apply only in self mode, and it uses `<name>` where the scorer cache uses `<workspace id>`. | not checked | pending |
| 9 | 4 (where data is stored) | 42_Module_Detail_Tool_Packages.md, section "src/definitions.ts" (`definitions.ts:8`) and the MCP bullet (`:32`, `:131`) | The KB records root variable `CLAUDE_CONFIG_DIR` and state file `.claude.json`, and the only location it gives for `.claude.json` is `~/.claude.json` (user MCP file). It does not say how `CLAUDE_CONFIG_DIR` changes that, so I cannot confirm which directory is used. | not checked | pending |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md, section "update.ts" (Failure bullet, `src/update.ts:1032-1033`) and "update-policy.ts" (`VERSION_CHECK_TIMEOUT` 5 s) | Decline on the function: `fetchLatestVersion` is not named in the KB. The KB only says `checkForUpdate` falls back to a cached result within the TTL when a forced check cannot reach the registry, and gives a 5 s version-check timeout; it does not say whether the query throws. | not checked | pending |
| 11 | 5 (error or failure) | 33_Module_Detail_Root_B.md, last section "Verified names (gap closure, 2026-12-04)", "Corrected" note (`src/config.ts:323`, `:917`); 37_Module_Detail_WikiEngine_Benchmark_CI.md (`src/benchmark/team-without.ts:325-327`); 38_Module_Detail_Providers_Dashboard_Maintenance.md (`:52-54`) | An invalid `teamai.yaml` is logged (`Invalid teamai.yaml: ...`) and `loadTeamConfig` returns null without throwing; callers see null, so the benchmark code throws its own error and the dashboard returns an empty delivery. Note: 32_Module_Detail_Root_A.md says an unreadable config throws (`:926`), which conflicts with this and is not resolved in the KB. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, section "Cognitive boundary declaration", "Explicitly not covered" table (row "Performance, load and latency figures") | Decline: the KB has no performance or latency figures and states it does not measure them, so the median `teamai pull` time on a 500-skill repo is outside the knowledge base. | not checked | pending |

## KB gaps

- **Function names absent from the KB:** `isCacheValid` (Q2), `teamToolIds` (Q3), `machineWorkflowAllowProblem` (Q6), `fetchLatestVersion` (Q10). Their names are not in the module index or module detail documents, so the routing table has no path to them.
- **Unnamed callee:** the branch of `dropIndexesAfterRebuild` for an unset `stepRole` (Q4) is described but not attributed to a function.
- **Scope rule under the env override:** whether `TEAMAI_NPM_REGISTRY` bypasses the `@tencent/` scope rule (Q7) is not stated.
- **Self-mode condition for search index paths:** the KB gives the paths (Q8) but does not say they apply only in self mode.
- **`CLAUDE_CONFIG_DIR` and `.claude.json`:** no statement on how the root variable changes the state file's location (Q9).
- **Config load failure:** the KB contradicts itself on whether an unreadable `teamai.yaml` throws (Q11), and it has no schema-validation detail for `loadTeamConfig`.
- **Expected by design:** performance figures (Q12) are excluded from the knowledge base.
- **Routing:** the deep-branch documents (44 to 81) are indexed in the README but not in the routing table, so I did not read them. They may contain some of the missing names, and the routing should say whether they are in scope for function-level questions.

## Code verification (run 126, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `dropCheckoutIndexes` (`src/utils/search-index.ts:77`) walks `<dataHome>/workspaces`, returns quietly on ENOENT, and keeps `keep`. |
| 2 | NOT_IN_KB | Declined. `isCacheValid` exists in `src/update.ts`, which the KB does not name. |
| 3 | NOT_IN_KB | Declined. `teamToolIds` exists in `src/config.ts`, which the KB does not name. |
| 4 | PARTIAL | With `stepRole` set it delegates to `dropIndexesAfterSourceUpdate` (`src/utils/search-index.ts:54`). The unset branch calls `dropCheckoutIndexes` with the project index path (`:55`), which the answer did not name. |
| 5 | PARTIAL | The `background` flag is a handler option (`src/hook-handlers.ts:35`). The per-handler list was not verified. |
| 6 | NOT_IN_KB | Declined. `machineWorkflowAllowProblem` exists (`src/workflow-commands.ts`), which the KB does not name. |
| 7 | PARTIAL | The `@tencent/` scope and the env override are right in principle. Whether the scope rule still applies was declined. |
| 8 | PARTIAL | The shared and checkout index paths are right (`src/utils/search-index.ts`). The self-mode condition was flagged as unclear. |
| 9 | NOT_IN_KB | Declined. |
| 10 | NOT_IN_KB | Declined. `fetchLatestVersion` is in `src/update.ts`, which the KB does not name. |
| 11 | CORRECT | An invalid `teamai.yaml` makes `loadTeamConfig` return null (`src/config.ts:315`), not throw. The answer also flagged the conflicting KB statement. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q1, Q11), PARTIAL 4/12 (Q4, Q5, Q7, Q8), INCORRECT 0/12, NOT_IN_KB 5/12 (Q2, Q3, Q6, Q9, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
