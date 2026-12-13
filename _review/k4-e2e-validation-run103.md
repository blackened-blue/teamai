# K4 E2E validation, run 103

Method: answered from the knowledge base only, starting at README.md and following its routing rules. Questions are from `_review/k4-questions-run103.md`. Where the knowledge base does not settle a question, the row says so and declines. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 12_Dashboard_Design.md (Data flow, CF-06); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (dashboard-report row; Dashboard internals); graph/G7 Bottleneck II | Partial: `compactEvents` (src/dashboard-collector.ts per G7) rewrites events.jsonl at 5,000 lines and keeps active-session events plus 30 days of outcomes; the KB does not say how a launched event aged 10 or 40 days is kept | not checked | pending |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (section team-ref.ts, Blocker); 17_CLI_Behaviour_Sync_and_Setup.md (section 4.3, `--team-ref` refusals) | `teamRefBlocker` (src/team-ref.ts:19) decides; checks run in order: no workspace, then user scope or inherited user scope, then self mode, then HTTP; a dry-run refusal sits earlier in `pull()` (src/pull.ts:3790) | not checked | pending |
| 3 | 1 (component responsibility) | 36_Module_Detail_Workflow_Runtime.md (section runtimes/cancelled.ts: header contract, Logins, Release); 19_CLI_Behaviour_Workflows_and_Scoring.md (section workflow cancel) | Partial: `runtimes/cancelled.ts` (`stopCancelledAttempts`) stops attempts and releases logins; order per its header is run lock, stop each attempt, return the place's work, close the place, then `endLogin` writes back and releases the login; the call that stops an exec on a step runtime is not traced | not checked | pending |
| 4 | 2 (call relationships) | 59_Deep_Branches_Round15.md (item 8, `transitionTeamRepo`); 17_CLI_Behaviour_Sync_and_Setup.md (`--team-ref` option row) | Declined for the default-branch case: the KB records that `transitionTeamRepo` (src/team-ref.ts:94-97) runs `pullRepo` with no ref and a `fetch` with a ref, but not whether an equal-to-default ref calls the resolver or what it returns | not checked | pending |
| 5 | 2 (call relationships) | 19_CLI_Behaviour_Workflows_and_Scoring.md (section workflow cancel: refusals and writes); 35_Module_Detail_Workflow_Core.md (run-controls.ts, `cancelRun` failure list) | Partial: the handler holds the run lock (workflow-commands.ts:1371) and calls `stopCancelledAttempts` at :1374; `run_settled` (run-controls.ts:298) is bypassed only when attempts can still be stopped (:1373-1379); the KB does not state which `cancelRun` results lead to the stop | not checked | pending |
| 6 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md (`--team-ref` option row, section 4.6); 07_Resource_Sync_Design.md (Configuration, `--team-ref`) | Declined: the KB says `--team-ref` takes a branch, tag or commit, but gives no rule for accepting a 6-character hex prefix | not checked | pending |
| 7 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md (`--team-ref` option row); 14_Uncovered_Modules_Design.md (section 3, team revision pin) | Declined: no rule in the KB for a full SHA reachable only through a tag; the reachability checks it records belong to team pins and cached workflows, not `--team-ref` | not checked | pending |
| 8 | 4 (where data is stored) | 12_Dashboard_Design.md (Data flow, CF-06); 32_Module_Detail_Root_A.md (section dashboard-collector.ts, Events lock); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (`dashboard` command row) | Partial: the log is `~/.teamai/dashboard/events.jsonl`; appends take `events.jsonl.lock` (`<events file>.lock`); the KB does not show compaction taking that lock | not checked | pending |
| 9 | 4 (where data is stored) | 58_Deep_Branches_Round14.md (section awaitingFullSync, copied field list); 17_CLI_Behaviour_Sync_and_Setup.md (`--team-ref` option row) | Partial: the KB names a `teamRef` field that a reset copies (src/pull.ts:1821-1837); it does not give the field's type or its value after unpinning | not checked | pending |
| 10 | 5 (error or failure) | 59_Deep_Branches_Round15.md (item 8); 40_Module_Detail_Scorers_Resources_Utils.md (section utils, `pullRepo` and `DetachedTeamRepoError`) | Declined: the KB records the `--team-ref` path as a fetch, not a checkout switch, and records no dirty-tree error or message for a tag pin | not checked | pending |
| 11 | 5 (error or failure) | 56_Deep_Branches_Round12.md (section 4, pull skip when teamai.yaml is missing); 17_CLI_Behaviour_Sync_and_Setup.md (section 4.2 exit codes, pinned pull not delivered) | Partial: no error is thrown; pull logs `[workspace] Team config (teamai.yaml) not found. Skipping.` and returns, and a pinned pull not delivered exits 1 (src/pull.ts:4382); whether the checkout changes is not traced | not checked | pending |
| 12 | 6 (knowledge boundary) | 01_Shared_Utilities_Design.md (section yaml.ts, `parseYaml` at packages/shared/src/yaml.ts:16); 60_Deep_Branches_Round16.md (section 4, `parseYaml` on whitespace) | Declined: the `yaml` npm package is a third-party library outside the KB; the KB records only teamai's `parseYaml` wrapper and says nothing about duplicate keys or `parseDocument` errors | not checked | pending |

## KB gaps

1. **Dashboard compaction.** No retention rule by event age, no definition of "active" or "launched" for a session, and no record of which lock compaction takes. The module-detail section for `dashboard-collector.ts` (32_Module_Detail_Root_A.md) does not cover `compactEvents`. Source references conflict: 20_CLI_Behaviour_Knowledge_and_Dashboard.md (Dashboard internals) cites `compactEvents` at `src/dashboard.ts:101-117`, which 12_Dashboard_Design.md describes as SSE push; graph/G7 cites `src/dashboard-collector.ts:2373`, `:2401`, `:2448`.
2. **Team ref transition.** No branch for a ref equal to the default branch; no statement whether `transitionTeamRepo` calls `resolveTeamRef` (team-ref.ts:37); no return value recorded.
3. **Team ref acceptance.** No rule for short hex prefixes, full SHAs reachable only through a tag, or a ref that names a commit with no remote branch.
4. **Team ref checkout behaviour.** No record of a checkout switch, dirty-tree handling, or error text for a tag pin, and no record of what a pinned workspace does when its branch tip lacks `teamai.yaml` beyond the skip warning.
5. **Local config field.** `teamRef` is named only in a reset-copy list; its type, its unpinned value, and the local config object that holds it are not documented.
6. **Workflow cancel.** Which `cancelRun` results lead to `stopCancelledAttempts`; the call that stops an exec on a step runtime (`runtimes/cancelled.ts` records `on_runtime` at line 243 but does not name the stop call).
7. **Third-party behaviour (by design).** `yaml` package semantics, including duplicate-key handling and `parseDocument` error recording, are outside the KB (README, cognitive boundary: third-party libraries). Only teamai's `parseYaml` wrapper is covered.

## Code verification (run 103, by the session that graded it, 2026-12-04)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `compactEvents` is named; the age rule for kept launched events was not in the KB. |
| 2 | CORRECT | `teamRefBlocker` (`src/team-ref.ts:19-31`) checks in order: no workspace, user scope or inherited user scope, self mode, then HTTP. |
| 3 | PARTIAL | `stopCancelledAttempts` and its header order are named; the exec stop call was not traced. |
| 4 | NOT_IN_KB | Declined. |
| 5 | PARTIAL | The handler's lock and the `stopCancelledAttempts` call are named; which `cancelRun` results lead there was not settled. |
| 6 | NOT_IN_KB | Declined; the short-hex acceptance rule is not in the KB. |
| 7 | NOT_IN_KB | Declined. |
| 8 | PARTIAL | `events.jsonl` under the dashboard directory and its `.lock` are right; the compaction lock was not shown. |
| 9 | PARTIAL | The `teamRef` field is named; its type and unpinned value were not given. |
| 10 | NOT_IN_KB | Declined. |
| 11 | PARTIAL | The missing-config skip and the exit code were named; whether the checkout changes was not traced. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q2), PARTIAL 6/12 (Q1, Q3, Q5, Q8, Q9, Q11), INCORRECT 0/12, NOT_IN_KB 4/12 (Q4, Q6, Q7, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (1 + 1) / 12 = 16.7%.
