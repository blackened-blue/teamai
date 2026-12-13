# K4 E2E validation, run 68

Answers from the knowledge base only (baseline `56fabd9e`). Questions from `_review/k4-questions-run68.md`. Routing from `README.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 08_Workflow_Engine_Design.md (Core mechanisms); 60_Deep_Branches_Round16.md §1 "Step deadline" | `ownDeadline` in src/workflow/limits.ts (:32-37) gives the step deadline; under on_limit: end_turn the step's own timeout is not used, so only the timeout of the workflow file it runs applies (run deadline is `runDeadline`, :156-161). | not checked | pending |
| 2 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md, "teamai env exec"; 32_Module_Detail_Root_A.md, env-exec.ts; 40_Module_Detail_Scorers_Resources_Utils.md, env-loader.ts | `commandEnvironment` (src/env-exec.ts:148-173) resolves the scope from the working directory; the KB calls src/resources/env-loader.ts the "registry of which scope governs each directory", but does not show env-exec calling it, so the source module is only partly verified. | not checked | pending |
| 3 | 1 (component responsibility) | 11_Dev_and_Verification_Design.md, Core mechanisms and §Lint; 43_Module_Detail_Scripts_Plugin_Website.md §4.5 | The map is `antiSlopRules` in oxlint-plugin-teamai/anti-slop/index.ts:21; oxlint-plugin-teamai/index.js:103 spreads it into the plugin, and the KB says that spread makes each rule `teamai/<name>` (the prefix is not stated in the map file itself). | not checked | pending |
| 4 | 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §7.1 (Verbs, Writes, Observations); 37_Module_Detail_WikiEngine_Benchmark_CI.md, src/ci/extract-mr.ts | Write path is the `write` verb (`CiExtractMr.write`, extract-mr.ts:325-368): the learning file goes to `<teamRepo>/learnings/` at :145-152, then commit and push at :163-170; the KB does not name the helper functions at those lines, so the two functions cannot be named from the KB. | not checked | pending |
| 5 | 2 (call relationships) | 12_Dashboard_Design.md, Data flow, Flow C, and "Other appendEvent callers" | `appendEvent` (src/dashboard-collector.ts, called by the dashboard-report hook at :2826) appends; src/dashboard.ts holds the SSE clients and writes to them (`pushSessions` :101, `schedulePush` :124, `/events` :910-935); the write is triggered by the change to events.jsonl seen by `fs.watch` (:133-136, 200 ms debounce) or the 1 s `eventsStamp` poll (:142-144). | not checked | pending |
| 6 | 3 (allowed or refused) | 04_Tool_Adapters_Design.md, §Configuration (`tools/<name>.yaml` keys) and §Common Issues | Per the KB, teamai refuses the file at load because only schemaVersion, name, extends, command, home and paths are allowed (packages/tool-core/src/instance.ts:22), so the instance is not used; the function that writes the reason is not named (the KB names only the home.env and home.dir messages, tool-instances.ts:216, :224); no exit code or status is recorded. | not checked | pending |
| 7 | 3 (allowed or refused) | 51_Deep_Branches_Round7.md §8 "pull on an edited deployed SKILL.md" | No overwrite: the verdict is `keep` (`classifyCopy`, delivered-copies.ts:56-62, via `judgeCopy` :598-612 and `keepsEditedCopy` :679-704); the notice is from `reportKept` (delivered-copies.ts:842), called by `reportKeptCopies` in pull (pull.ts:2528-2533); `--force` does not change the decision. The KB flags the comment-versus-code conflict about a plain pull after a keep as open. | not checked | pending |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md, §tool-instances.ts; 18_CLI_Behaviour_Machine_and_Hooks.md, Config (`~` and `~/.teamai`); 23_Module_Index_Root_C.md | The member's instances are read from `~/.teamai/tools/` (`personalToolsDir`, tool-instances.ts:340-344), which teamai never writes; the directory follows the member home (`getTeamaiHomeDir`, types.ts:1975-1977); team instances come from the team repo's `tools/` folder (:311-312). The KB does not say which one wins when both define the same name. | not checked | pending |
| 9 | 4 (where data is stored) | 19_CLI_Behaviour_Workflows_and_Scoring.md (Data, line 81); 40_Module_Detail_Scorers_Resources_Utils.md (marks.ts header); 39_Module_Detail_Session_Flow_Pkg.md :71-72; 08_Workflow_Engine_Design.md (dataHome row) | `marks.jsonl` is in `<dataHome>/scores/`; with no `dataHome` on the local config, a project-scope install uses `<projectRoot>/.teamai`, so the file is `<projectRoot>/.teamai/scores/marks.jsonl`; `getDataHome` (src/types.ts:3876-3884) decides this, falling back to `getTeamaiHome` (types.ts:3962-3971). | not checked | pending |
| 10 | 5 (error or failure case) | 68_Deep_Branches_Round24.md §1 "MARK_LAPSES: what counts as a lapse"; 40_Module_Detail_Scorers_Resources_Utils.md (marks.ts constants) | Yes, the lapse count goes up by one once the 14-day window from `firstOpenedAt` has passed with no judge attempt; `openOrLapsed` (src/scorers/marks.ts:256-268) decides it. Inside the window the count is unchanged (`uncounted: true`). At 4 lapses (MARK_LAPSES) automatic restart stops (`startsAgain`, marks.ts:307-309). | not checked | pending |
| 11 | 5 (error or failure case) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §7.1 Observations C1; 37_Module_Detail_WikiEngine_Benchmark_CI.md, Invalid input and failures | The step does not fail: the push failure is logged as a warning ("Push failed: <cause>; the files are written locally") and the command exits 0 (extract-mr.ts:166-169); the learning file stays on disk. The KB does not name the function that catches the error. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, "Explicitly not covered" (performance, load and latency figures) | Declined: the KB has no measured latency or benchmark figures and says performance is not covered. The only numbers it has are code constants such as the 1 s poll (dashboard.ts:142-144), which are not measured times. | not checked | pending |

## KB gaps

- Q2: the call from `commandEnvironment` to the scope lookup, and the module that holds it, are not traced (env-loader.ts is only described as the registry).
- Q4: the names of the helper functions that write the learning file (extract-mr.ts:145-152) and commit and push it (:163-170) are not recorded.
- Q6: the function that produces the refusal reason for an unknown instance key, and any exit code or status, are not recorded.
- Q8: the precedence rule when a team instance and a member instance share a name is not recorded.
- Q10: the KB's lapse rule is read from code by one deep-branch document; the 14-day boundary case is not checked by a run.
- Q11: the function that catches the push error (extract-mr.ts:166-169) is not named.
- Q12: no performance or latency measurements exist in the KB; the question cannot be answered from it.
- Q7: whether a plain `pull` after a keep skips the sync is marked open in the KB; the printed notice text was not verified.

## Code verification (run 68, by the session that graded it, 2026-12-02)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `src/workflow/limits.ts:32-38` `ownDeadline` leaves out the step's own timeout under `end_turn` and keeps the workflow file's timeout; `runDeadline` at `:156-161`. |
| 2 | PARTIAL | `commandEnvironment` (`src/env-exec.ts:148`) is the caller. The scope lookup is `resolveConfigForDir` (`src/config.ts:1126`), imported at `src/env-exec.ts:21`. The answer did not name it and pointed to the env-loader registry instead. |
| 3 | CORRECT | `oxlint-plugin-teamai/anti-slop/index.ts:21` defines `antiSlopRules`; `oxlint-plugin-teamai/index.js:103` spreads it into the plugin. |
| 4 | PARTIAL | The learning file is written by `writeKnowledgeToRepo` (`src/ci/extract-mr.ts:125`, writes at `:145-152`), not by `CiExtractMr.write` itself. The push is `pushRepoDirectly` (`:165-166`) after `configureGitUser`. The answer named neither helper. |
| 5 | CORRECT | `src/dashboard.ts:101` `pushSessions`; `:133` `fs.watch` on the events folder; `:142-144` 1-second poll; both call `schedulePush`. |
| 6 | PARTIAL | The instance key list is `INSTANCE_KEYS` (`packages/tool-core/src/instance.ts:22`). The refusal is produced by `refused()` (`src/tool-instances.ts:94`) with the key message at `:178`. The answer named the wrong messages (`home.env`, `home.dir`) and no function. |
| 7 | CORRECT | `src/resources/delivered-copies.ts:842` `reportKept` prints the notice; `src/pull.ts:2528-2533` `reportKeptCopies` calls it; the kept verdict comes from `classifyCopy` (`delivered-copies.ts:56-66`). |
| 8 | PARTIAL | The member directory is `personalToolsDir` (`src/tool-instances.ts:340-345`, `~/.teamai/tools/`) and the team folder is at `:311-313`. The precedence rule for a shared name was not answered. |
| 9 | CORRECT | `src/scorers/marks.ts:123` `scoresDir` joins `marks.jsonl` under `<dataHome>/scores`; without an attached data home, project scope uses `<projectRoot>/.teamai` (`src/types.ts:3962-3974`). |
| 10 | CORRECT | `src/scorers/marks.ts:256-268` `openOrLapsed`: outside the window the lapse count rises by one; inside it the count is kept with `uncounted: true`; `startsAgain` stops at `MARK_LAPSES`. |
| 11 | PARTIAL | The step does not fail and the file stays on disk (`src/ci/extract-mr.ts:168-170`), which is right. The catching function is `writeKnowledgeToRepo` (`:125`), which the answer did not name. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 6/12 (Q1, Q3, Q5, Q7, Q9, Q10), PARTIAL 5/12 (Q2, Q4, Q6, Q8, Q11), INCORRECT 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (6 + 1) / 12 = 58.3% (target at least 80%: NOT met).

KB fixes made after this run: doc 18 (env exec scope finder `resolveConfigForDir`); doc 37 (the CI learning write path, `writeKnowledgeToRepo`).
