# K4 Step 4 E2E validation, run 26

Code baseline checked: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (repository read-only; `git status` clean).
Step A answered from knowledge base files only. Step B verified with Grep and Read at the baseline.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 39_Module_Detail_Session_Flow_Pkg.md ("Finished sessions") | `SessionWork.finished` decides; an attended session is finished when its idle window has passed, an unattended one when it is drained | src/session-flow/session-work.ts:487-504 (attended `activeAt + idleMs <= now` at :500-501; unattended `drained` at :503-504) | CORRECT |
| 2 | Type 1 (component responsibility) | 34_Module_Detail_Root_C.md (recall-adoption.ts) | `drainRecallLog` in recall-adoption.ts; triggered by `teamai pull` | src/recall-adoption.ts:679; src/pull.ts:4213-4216 | CORRECT |
| 3 | Type 1 (component responsibility) | 12_Dashboard_Design.md (Flows, SSE push, data flow) | `/events` sends `readEvents` data of events.jsonl; an fs.watch event or a 1 s stat poll triggers schedulePush, then rebuildSessions | src/dashboard.ts:133-135 (fs.watch), :142-144 (1 s poll), :101-112 (pushSessions, rebuildSessions at :107), :910 (/events); src/dashboard-collector.ts:1856 (readEvents) | CORRECT |
| 4 | Type 2 (call relationships) | 40_Module_Detail_Scorers_Resources_Utils.md (marketplace.ts); 18_CLI_Behaviour_Machine_and_Hooks.md (remove) | `push` and `remove` refresh marketplace.json; remove after a skill removal; the KB gives push's call site but not its condition | src/push.ts:1034-1037 (only when `items.some(type === 'skills')`); src/remove.ts:307-310 (only when `type === 'skills'`) | PARTIAL |
| 5 | Type 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (5.3 codebase --deep-enrich) | Starts `teamai-codebase-deep-enrich` and holds the import lock; publishes only in a team repo | src/codebase-cmd.ts:64, 77 (lockTeamwiki), :242 (run start), publish = team present; src/utils/teamwiki-root.ts:56-62 (with a team repo, the lock is taken on the team repo's localPath, not wikiRoot) | PARTIAL |
| 6 | Type 2 (call relationships) | 15_Additional_Modules_Design.md (teamai-promote-learning); 38_Module_Detail_Providers_Dashboard_Maintenance.md (fetchPromotionRefs) | draft-learning-updates runs stale, draft-context, write-draft, draft-report; promote-learning runs promote-candidate and others; promote-candidate refreshes the default branch and teamai/push/* review branches before reading | workflows/teamai-draft-learning-updates/WORKFLOW.yaml:12, 23, 51, 58; workflows/teamai-promote-learning/WORKFLOW.yaml:12, 36, 86, 98; src/index.ts:2590-2625 (promotionListing calls fetchPromotionRefs); src/maintenance/promote.ts:124-136 | CORRECT |
| 7 | Type 3 (allowed or refused) | 12_Dashboard_Design.md (route table, "only writes"); 34_Module_Detail_Root_C.md (viz.ts) | `/kb-report` is a GET that never writes votes; report body built by viz.ts `generateReportHtml` | src/dashboard.ts:938-951; src/viz.ts:644-649; src/votes.ts:203-205 (readUserVotes never writes); viz.ts:340 (read-only aggregation) | CORRECT |
| 8 | Type 3 (allowed or refused) | 19_CLI_Behaviour_Workflows_and_Scoring.md (score, refusals) | `--drain` must go alone; other flags are refused with a message; the KB gives no error code | src/score-commands.ts:153-154 (`--drain goes alone`), :214-216 (conflict returned); error code is `invalid_arguments` via failure() at :42-44 | PARTIAL |
| 9 | Type 4 (data stored or written) | 15_Additional_Modules_Design.md (section 4, skill exclusion) | Stored in `LocalConfig.excludedSkills` in user or project config; the team repo is not changed | src/exclude.ts:18-23 (saveLocalConfigForScope / saveLocalConfig); src/types.ts:1084-1085 (per-user, does not affect team repo); src/exclude.ts has no git write | CORRECT |
| 10 | Type 4 (data stored or written) | 33_Module_Detail_Root_B.md (kiro-hooks.ts); 42_Module_Detail_Tool_Packages.md (tool-kiro) | teamai writes teamai.json and teamai-team.json in the Kiro hooks directory; the ownership check throws; the KB does not say how ownership is recognised | src/kiro-hooks.ts:26 (teamai.json), :34 (teamai-team.json), :39 (TEAM_HOOK_NAME `teamai-team-`), :53-59 (team file owned when every hook name has that prefix), :85-96 (teamai.json owned when its command contains `hook-dispatch session-start --tool kiro`); src/locate.ts:1532-1533 (`<kiro home>/hooks`) | PARTIAL |
| 11 | Type 5 (error or failure) | 09_Sessions_and_Scoring_Design.md (Monitoring, demand); 40_Module_Detail_Scorers_Resources_Utils.md (marks) | `score --drain` exits 1 when a judgment failed; a named demand reopens a failed mark; the KB does not say whether the next drain retries or what text drain prints | src/score-drain.ts:39 ("final: no drain judges it again"), :444-451 (failure text: "A failed judgment is final and is not retried"), :473-474 (hasFailed), :498 (log.error); src/score-commands.ts:248 (exit 1); src/scorers/marks.ts:26, :343 (named demand reopens closed marks) | PARTIAL |
| 12 | Type 6 (knowledge boundary) | README.md (cognitive boundary: Kiro internals not covered) | Declines: the KB does not cover the order in which Kiro CLI runs hooks | Not applicable (boundary answer, not verified against code) | BOUNDARY_OK |

## Statistics

- CORRECT: 6/12 (questions 1, 2, 3, 6, 7, 9)
- PARTIAL: 5/12 (questions 4, 5, 8, 10, 11)
- INCORRECT: 0/12
- NOT_IN_KB: 0/12
- BOUNDARY_OK: 1/1 (question 12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT 6 + BOUNDARY_OK 1) / 12 = 7/12 = 58.3%

## Knowledge base gaps (stated generally)

1. Drain failure path (09 and 19): the KB says drain exits 1 on a failed judgment but does not say whether the next drain retries it, what text it prints, or how a person asks for a new judgment.
2. Teamwiki lock scope (20, section 5.3): the KB says "the import lock is held" but not which checkout's lock is taken when a team repo holds the teamwiki.
3. Marketplace refresh condition (40 and 18): the KB gives the push call site only; the condition (skills among the pushed items) is not written.
4. Refusal codes (19): the `score --drain` refusal names no error code, and the conflicting flags are not enumerated.
5. Kiro hook ownership (33 and 42): the KB names the two files and the throw, but not the rule by which each file is recognised as teamai's own.
6. Promotion refresh (38 and 15): the fetch is documented in promote.ts, but the KB does not tie it to the promote-candidate verb, its dry-run skip, or its sync-lock hold.
