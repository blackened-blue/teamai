# K4 end-to-end validation, run 109

Scope: 12 questions from `_review/k4-questions-run109.md`, answered from the knowledge base only. No source repository was read. Routing started at `README.md`. Where the routing table had no row for a topic, names were located with a keyword search over the knowledge base, and only the documents that search returned were read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (leave as 'not checked') | Result (leave as 'pending') |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 39_Module_Detail_Session_Flow_Pkg, session-cmd "List" section and `archivedSessions` (cited :72-98); 09_Sessions_and_Scoring_Design, CLI interface table; 19_CLI_Behaviour_Workflows_and_Scoring §6 | Team list is read from the per-identity `_index.json` entries via `archivedSessions`; the KB does not say the print path sorts by update time, and does not name the file holding `archivedSessions`. Partial. | not checked | pending |
| 2 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup §4.4 (writes) and §5.1 (status output); 33_Module_Detail_Root_B, pull.ts section | `autoReportPendingSince` is written by pull into `state.json` at src/pull.ts:4400-4416; `teamai status` only reads it (src/status.ts:116) to print the pending line. The write function's name is not recorded. Partial. | not checked | pending |
| 3 | 1 (component responsibility) | 37_Module_Detail_WikiEngine_Benchmark_CI (ci extract-mr config); 20_CLI_Behaviour_Knowledge_and_Dashboard §7.1 | src/ci/extract-mr.ts sets `language`: it reads the team's `teamai.yaml` through `loadTeamConfig` when `--team-repo` is given; with no team repo it falls back to `zh` (lines 401-402), so the `ask-zh` step runs. | not checked | pending |
| 4 | 2 (call relationships) | 40_Module_Detail_Scorers_Resources_Utils, `src/utils/git.ts` (prepareExplicitBranch, cited :1347-1461) and `src/utils/yaml.ts` (mergeTeamConfig, :6-58) | The call to mergeTeamConfig (:1442) is inside `prepareExplicitBranch` in src/utils/git.ts. The KB does not mark that function as exported. The callee in its `finally` is not named; the KB says only that working-tree changes are restored there (:1458-1459). Partial. | not checked | pending |
| 5 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup §4 (pull: registration, success output) | No. The pull webhook is sent only for a non-silent run that completed; `--silent` turns on silent mode (src/index.ts:277), and the webhook check is at src/index.ts:279-283. The exact expression is not quoted. | not checked | pending |
| 6 | 3 (allowed or refused) | 36_Module_Detail_Workflow_Runtime, "Team workflow overrides and aliases" (cache.ts:173-190, :181, :184, :700-715); 35_Module_Detail_Workflow_Core (:184); 19_CLI_Behaviour §2 (lookup codes) | Error, code `workflow_not_found`: two team files with the same alias resolve to nothing, and the shipped default is used only when no alias matches (cache.ts:181, :184). The duplicate alias is only an `alias_conflict` warning. The KB does not trace whether `--describe` reaches this lookup. Partial. | not checked | pending |
| 7 | 3 (allowed or refused) | 39_Module_Detail_Session_Flow_Pkg, session-cmd "List" (listFinished, cited :157-185, refusal at :162); 19_CLI_Behaviour §6 (session refusal rule) | Refused. `--within` without `--all` returns `invalid_arguments`. Exit code 1 and the JSON error shape come from the general session refusal rule in doc 19, not from a traced line for this case. | not checked | pending |
| 8 | 4 (where data is stored) | 19_CLI_Behaviour §6 (`session save`, Writes) | The summary is kept in `<teamai home>/session-logs/<YYYY-MM>.md` (src/save-session.ts:92), and old files are pruned (:100). The number of days is not recorded in the KB. Partial. | not checked | pending |
| 9 | 4 (where data is stored) | 17_CLI_Behaviour §4.4 (writes) and §1.6 (scope, data home); 14_Uncovered_Modules §8 (state.json location); 08_Workflow_Engine_Design, Data Model | The timestamp is a field in `state.json`. The directory comes from `getDataHome` (src/types.ts:3876-3882): a config's `dataHome` wins, otherwise the teamai home. The function at the state path (src/types.ts:4014-4016) is not named. Partial. | not checked | pending |
| 10 | 5 (error or failure) | 20_CLI_Behaviour §7.1 (options, exit codes, `write mode requires --team-repo`) and G1 (top-level error mapping) in the same document | stderr shows `write mode requires --team-repo` (thrown at src/ci/extract-mr.ts:391-393), exit code 1. The KB treats this as a refusal, not a started run, so the workflow does not start. Its position relative to the start call (lines 390-423) is not restated. | not checked | pending |
| 11 | 5 (error or failure) | 40_Module_Detail, src/utils/git.ts (prepareExplicitBranch, :1376-1382, :1403-1413, :1451-1455, :1458-1459) and src/utils/yaml.ts (mergeTeamConfig, :35-37, :50); 17_CLI_Behaviour §3 (push, `--branch`) | `mergeTeamConfig` throws `Conflicting keys` (src/utils/yaml.ts:50) when a key changed differently on both sides. `prepareExplicitBranch` aborts the checkout and throws `Cannot apply ... Your edit is still in the team repo`. The ref checked out again after failure is not recorded. The KB does not explicitly link `push --branch` to this function. Partial. | not checked | pending |
| 12 | 6 (knowledge boundary) | 40_Module_Detail, src/utils/yaml.ts (mergeTeamConfig, throws at :7, :35-37, :50, :56-57); 01_Shared_Utilities_Design (`parseYaml`); README "Explicitly not covered" (third-party libraries) | Not answered. The KB does not describe how mergeTeamConfig parses the text or what it does with a parse error. The `yaml` package's default duplicate-key behaviour is third-party and outside the KB. | not checked | pending |

## KB gaps

1. **Q1, team list order.** The KB does not say whether `session list` sorts the team print by update time, or which file holds `archivedSessions` (its entry cites lines 72-98 with no file header).
2. **Q2 and Q9, auto-report state.** The function that writes `autoReportPendingSince` is not named in doc 17 or in the pull.ts module section of doc 33, even though the lines are cited. The function at the state-path lines (src/types.ts:4014-4016) is also unnamed.
3. **Q4 and Q11, `prepareExplicitBranch`.** Missing: whether it is exported; the function called in its `finally`; the ref checked out again after a conflict; and the call chain from `teamai push --branch` to it.
4. **Q6, `--describe` path.** The KB does not show whether `workflow start --describe` calls `loadCachedWorkflow`, so the error code is inferred from the lookup rules.
5. **Q8, session log retention.** The pruning period in days is not recorded (doc 19 says only "pruned after (:100)").
6. **Q12, YAML merge.** No description of how `mergeTeamConfig` parses `teamai.yaml`, or how it handles a parse error. The `yaml` library's default behaviour is outside the KB boundary.
7. **Routing gaps.** The README routing table has no row for team `teamai.yaml` merge (`mergeTeamConfig`), the `state.json` auto-report field, or `ci extract-mr` refusal ordering. Each answer above needed a keyword search, not routing. Doc 28 indexes `mergeTeamConfig`, but the README does not route to it.
8. **Citation format.** Several module-detail entries give line numbers without the file name (for example `archivedSessions :72-98`, `listFinished :157-185`), which forces a guess about the file.

## Code verification (run 109, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | The sort order of the team print was declined; the source was not checked for it. |
| 2 | PARTIAL | The write is in `src/pull.ts:4408-4412`, inside pull, which matches the answer's file. The writing function was not named. |
| 3 | CORRECT | `src/ci/extract-mr.ts:401-402`: with no team repo, `language` is `'zh'`, and the team config is loaded only when `--team-repo` is given. |
| 4 | PARTIAL | `prepareExplicitBranch` is exported (`src/utils/git.ts:1347`), and the answer did not say so. The function called in its `finally` was not named. |
| 5 | CORRECT | A `--silent` pull does not fire the `pull` command event (`src/index.ts:277-284`). The answer's conclusion and condition are right. |
| 6 | PARTIAL | `workflow_not_found` exists (`src/workflow/cache.ts:782`, `:904`), but for a step that names a missing workflow, not for an alias conflict. The answer inferred the error and said `--describe` was not traced. |
| 7 | CORRECT | `invalid_arguments` for `--within` without `--all` is at `src/session-flow/session-cmd.ts:162`. |
| 8 | PARTIAL | `<teamai home>/session-logs/<YYYY-MM>.md` is correct (`src/save-session.ts:92`). The pruning period in days was not given. |
| 9 | CORRECT | The timestamp is in `state.json`, and the directory comes from `getDataHome` (`src/types.ts:3876-3882`), which is the function asked for. |
| 10 | CORRECT | `write mode requires --team-repo` is thrown at `src/ci/extract-mr.ts:392` before the run starts. |
| 11 | PARTIAL | `Conflicting keys` is thrown at `src/utils/yaml.ts:50`. The ref checked out after failure was not recorded. |
| 12 | BOUNDARY_OK | The third-party `yaml` duplicate-key behaviour was declined correctly. |

Score: CORRECT 5/12 (Q3, Q5, Q7, Q9, Q10), PARTIAL 5/12 (Q2, Q4, Q6, Q8, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q1), BOUNDARY_OK 1/1 (Q12).
E2E accuracy = (5 + 1) / 12 = 50.0%.
