# K4 end-to-end validation, run 186

Method: questions in `_review/k4-questions-run186.md`. Answers were written from the knowledge base text only (README routing, then 12, 07, 15, 18, 20, 21, 32 and 32/33 sections as cited in each row). Code verification came after the answers, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the operator did not ask for one). The same session had read parts of the source earlier (recall log path, dashboard directory, team-ref, session-trends and Codex). Treat this run as less independent than a fresh-context run.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 12_Dashboard_Design.md (§4 write guard, `:34`, `:46`) | `isLocalWrite` in `src/dashboard/http.ts:31`, applied at `src/dashboard.ts:505`. | `isLocalWrite` is at `src/dashboard/http.ts:31`; the check is applied at `src/dashboard.ts:503-506`. | CORRECT |
| 2 | 1 (component responsibility) | 12_Dashboard_Design.md (line 54) | 24 routes: 17 exact paths, 4 under `/api/distribution`, 3 under `/api/workflows`. | A literal grep of `'/api/` strings in `src/dashboard.ts` finds 21 unique strings. The 24 count was not reproduced by that method; the KB's counting method was not re-run. | PARTIAL |
| 3 | 3 (allowed or refused) | 12_Dashboard_Design.md (`:15`, `:34`); 13_CLI_Core_Design.md (`:194`) | Probably refused: the server binds `127.0.0.1` and non-GET requests must pass `isLocalWrite`. The KB does not record the rule `isLocalWrite` applies. | Server binds `127.0.0.1` (`src/dashboard.ts:1036`). `isLocalWrite` accepts only Host `localhost:<port>` or `127.0.0.1:<port>` (`src/dashboard/http.ts:32`), and other requests get 403 (`src/dashboard.ts:505-506`). | PARTIAL (conclusion right, mechanism not in KB) |
| 4 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 208; line 232 as edited in this session); 15_Additional_Modules_Design.md (§7 of recall) | `TEAMAI_RECALL_DISABLED=1` skips recording only; the run line goes to `<data home>/dashboard/recall.jsonl`. | `src/recall.ts:1533` gates on `TEAMAI_RECALL_DISABLED`. `recallLogPath` (`src/recall-log.ts:170-175`) uses the data home, or the teamai home for a historical project config. | CORRECT |
| 5 | 1 (component responsibility) | 07_Resource_Sync_Design.md (line 107) | `cleanupTombstonedResources()` at `src/pull.ts:2910`, after the loop. | Function defined at `src/pull.ts:737`; called at `:2439` and `:2910`. The KB cites `:2910`, which is one of the two calls. | CORRECT |
| 6 | 2 (call relationships) | 07_Resource_Sync_Design.md (line 66) | The write is the tombstone file `<localPath>/<type>/.removed` at `src/resources/base.ts:165-172`. The KB does not name the function. | The write is in `addTombstone` (`src/resources/base.ts`, lines 165-172). The line range is right; the function name is not in the KB. | PARTIAL (lines right, function name declined) |
| 7 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 904, 906) | `reservedTeamEnvWarning(keys)` in `src/env-reserved.ts:38-52`, called from `src/env-commands.ts:41`. | Matches: `src/env-reserved.ts:38`; `src/env-commands.ts:41` calls it. | CORRECT |
| 8 | 3 (allowed or refused) | 21_Module_Index_Root_A.md (line 93) | No. The KB says a team value may not set these names. | `src/env-resolution.ts:215` drops reserved keys from the team variables. The KB does not say how the drop happens. | CORRECT (conclusion matches; mechanism not in KB) |
| 9 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 711) | `~/.teamai/dashboard/session-owners.jsonl`. | `src/session-owners.ts:77` joins `getMachineDashboardDir()` with `session-owners.jsonl`. That directory is `~/.teamai/dashboard` (`src/types.ts`, `getMachineDashboardDir`). | CORRECT |
| 10 | 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 506) | Dry run writes nothing: no owners seed and no reports refresh. | The `dryRun` option comment says "Write nothing: no owners seed, no reports refresh" (`src/stats.ts`, options type). | CORRECT |
| 11 | 6 (knowledge boundary) | README.md (Cognitive boundary: performance excluded) | Declined: the KB records no timing data for this request. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 12_Dashboard_Design.md (line 15); README.md (runtime behaviour not verified by running the CLI) | Declined: the repository shows the server sends SSE `data:` lines, not that a browser receives them in real time. | Nothing to verify: browser behaviour is outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 4, 5, 7, 8, 9, 10)
- PARTIAL: 3 (rows 2, 3, 6)
- INCORRECT: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0% (target ≥ 80%: NOT met). Partial rows do not count, as in earlier runs.

## KB gaps

- **Route count method (row 2).** The KB's 24-route count is not reproduced by a literal grep. The counting method should be written down.
- **Write guard mechanism (row 3).** The KB does not state the Host check in `isLocalWrite` (`src/dashboard/http.ts:32`).
- **Tombstone function name (row 6).** The KB gives the lines (`base.ts:165-172`) but not the name `addTombstone`.
- **Second tombstone cleanup call (row 5).** `src/pull.ts:2439` also calls `cleanupTombstonedResources`; the KB cites only `:2910`.
- **Reserved key drop (row 8).** The KB says a team value may not set reserved keys but does not say they are dropped from the team variables (`src/env-resolution.ts:215`).

## Stop rule

Run 186 scored 75.0%. Runs 52 and 53 were the last two consecutive sets at or above 80%; this run does not add a third.
