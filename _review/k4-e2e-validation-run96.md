# K4 E2E validation, run 96

Source: `_review/k4-questions-run96.md`. Answers use the knowledge base only. The source repository was not read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 08 Workflow Engine, Flow B and Configuration; 01 Shared Utilities, Configuration and Architecture (log module) | Partly answered: `runShortcut` writes stderr only (workflow-commands.ts:816-817). A step line reaches stdout only when `TEAMAI_PROGRESS_STREAMS=1`, read at packages/shared/src/log.ts:40 and :58, so the log module decides the stream; the marker's exact form is not recorded. | not checked | pending |
| 2 | 1 (component responsibility) | 19 CLI Behaviour, section 2 (`workflow publish`) and Shared rules | Partly answered: the publisher is `publishRun` (src/workflow/handoff.ts:266) and it writes to teamai-reports; the KB records no field-level filter and no rule table for what leaves the machine. | not checked | pending |
| 3 | 1 (component responsibility) | 09 Sessions and Scoring, Quick Reference and Configuration; 15 Additional Modules, section 7 | Partly answered: the contract for scorer rubrics is `DefaultScorers` (src/default-scorers.ts:156), checked by `problems()` (:113). The KB records no rules a team's override of the `teamai-score` workflow must keep, so the premise is not covered. | not checked | pending |
| 4 | 2 (call relationships) | 08 Workflow Engine, Data Model (team workflow definition); 07 Resource Sync, Data Model (workflow cache) | Partly answered: the cache is written by pull's sync at src/workflow/cache.ts:298, reached from `syncWorkflows()` (src/pull.ts:3741), and read by `loadCachedWorkflow` (cache.ts:173). The KB does not name the function at :298 or any score-specific contract check. | not checked | pending |
| 5 | 2 (call relationships) | 12 Dashboard, API-06 in the route table and Sub-modules; 09 Sessions and Scoring, Quick Reference | Partly answered: `/api/session-sharing` (src/dashboard.ts:627) calls `readSessionSharing` (src/dashboard/session-sharing.ts:138). The KB does not say which module counts the labels waiting to be published, and that file's imports do not include the label store. | not checked | pending |
| 6 | 3 (allowed or refused) | 07 Resource Sync, Data Model; 08 Workflow Engine, Interface; 19 CLI Behaviour, section 2 (`workflow start --describe`) | Not covered: the KB records `alias` only as a field in `workflow start --describe` output (src/workflow-commands.ts:586-604). It does not say whether pull accepts or refuses a team file with `alias: teamai-score`, or which function does. | not checked | pending |
| 7 | 3 (allowed or refused) | 09 Sessions and Scoring, Scrubbing and Configuration; 19 CLI Behaviour, section 2 (`workflow publish`) | Not covered for run outputs: the only local-path scrub documented is for session transcripts (`textScrubber` scrub.ts:290, `scrubSession` scrub.ts:314). The KB records no output check on publish. | not checked | pending |
| 8 | 4 (where data is stored) | 04 Tool Adapters, Interface and Configuration (`sessionStoreDir`); 09 Sessions and Scoring, Data Model | Not covered: the KB has no index mapping tool session IDs to their owning data home. The nearest entries are `sessionStoreDir` (src/locate.ts:1665) and the capture path `<dataHome>/sessions/captures/<platform>/<sessionId>` (captures.ts:98). | not checked | pending |
| 9 | 4 (where data is stored) | 04 Tool Adapters, Configuration (`INTERVENTION_SCAN_MAX_BYTES`); 08 Workflow Engine, Data Model (`getDataHome`) | Not covered: the KB names no reported-interventions snapshot. It gives only the scan byte limit (packages/tool-core/src/tokens.ts:101) and the project data-home rule (`getDataHome`, src/types.ts:3876-3884). | not checked | pending |
| 10 | 5 (error or failure) | 18 CLI Behaviour, section 7 (`teamai update`, Output and Writes); 14 Uncovered Modules, section 1 (lock note) | Partly answered: the lock is `~/.teamai/.update-lock` (src/update.ts:735). A held lock prints "Another update is in progress, skipping" (src/update.ts:1268, :1390). The KB does not say what a directory at that path does, or which module reports that failure. | not checked | pending |
| 11 | 5 (error or failure) | 12 Dashboard, API-06, Error responses, BR-08 and Monitoring | Partly answered: the KB gives no route-specific error for `/api/session-sharing`. The generic unhandled-error answer is 500 with `{"error":"Internal error"}` (src/dashboard.ts:1019). The cause is logged with `log.debug` (packages/shared/src/log.ts) to `~/.teamai/debug.log`. It does not confirm that this route catches its own errors. | not checked | pending |
| 12 | 6 (knowledge boundary) | README, Cognitive boundary, "Explicitly not covered" table | Declined: the KB states that the internals and behaviour of AI coding tools, Claude Code included, are outside its coverage, so it gives no answer on headless `claude -p` permission handling. | not checked | pending |

## KB gaps

- **Relayed progress lines (Q1):** the exact marker form that `TEAMAI_PROGRESS_STREAMS` adds, and the function that chooses the stream.
- **Publish to teamai-reports (Q2, Q7):** no field-level rule table for what leaves the machine, and no check of run outputs for local paths. Only session transcripts are covered.
- **Team overrides of `teamai-score` (Q3):** only the scorer rubric contract is covered, not the workflow's required invariants.
- **Pull's handling of team workflow files (Q4, Q6):** the function name at `src/workflow/cache.ts:298` is not recorded. Alias handling and any score-specific contract checks are not covered.
- **Dashboard session sharing (Q5, Q11):** the module that counts labels waiting to be published is not recorded. Route-specific error handling for `/api/session-sharing` is not recorded.
- **Session and intervention storage (Q8, Q9):** no owner index for tool session IDs, and no path for the reported-interventions snapshot in a project data home.
- **Update lock edge cases (Q10):** no behaviour for a directory at the lock path, and no record of which module reports acquisition failures.
- **Out of scope by design (Q12):** Claude Code's own headless permission behaviour. Check Claude Code's documentation directly.
- **Consistency:** 07 says `syncWorkflows` calls `syncTeamDefinitions`, and 15 says pull does not call the scorer sync functions. The KB does not reconcile these, and its README records the cross-document consistency check as not run.
- **Code verification:** nothing was checked against source, as the run's rules require. Every answer relies on the KB's baseline commit `56fabd9e`.

## Code verification (run 96, by the session that graded it, 2026-12-04)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `TEAMAI_PROGRESS_STREAMS` (`packages/shared/src/log.ts:40`) is right; the writer function `writeInfoLine` (`:55`) was not named. |
| 2 | PARTIAL | `publishRun` (`src/workflow/handoff.ts:266`) is right; the field rules were not in the KB. |
| 3 | NOT_IN_KB | The score-override rules a team must keep are not in the KB. |
| 4 | PARTIAL | The cache write and `loadCachedWorkflow` are right; the function at `cache.ts:298` was not named. |
| 5 | PARTIAL | `readSessionSharing` (`src/dashboard/session-sharing.ts:138`) is right; the label counter was not identified. |
| 6 | NOT_IN_KB | Pull's handling of `alias` is not in the KB. |
| 7 | NOT_IN_KB | Whether publish checks outputs for local paths is not in the KB. |
| 8 | NOT_IN_KB | The owner index for tool session IDs is not in the KB. |
| 9 | NOT_IN_KB | The reported-interventions snapshot is not in the KB. |
| 10 | PARTIAL | The lock path `~/.teamai/.update-lock` (`src/update.ts:735`) and the held-lock message (`src/update.ts:1268`) are right; the directory case was not covered. |
| 11 | PARTIAL | The generic 500 answer is in the KB; the route's own error handling was not confirmed. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 0/12, PARTIAL 6/12 (Q1, Q2, Q4, Q5, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 5/12 (Q3, Q6, Q7, Q8, Q9), BOUNDARY_OK 1/1.
E2E accuracy = (0 + 1) / 12 = 8.3%.
Reason for the low score: this question set asked about areas the knowledge base does not cover yet (workflow publish field rules, path scrubbing of run outputs, the owner index for session IDs, the interventions snapshot, pull's handling of team workflow aliases). The KB needs new coverage for those areas, not only function names.
