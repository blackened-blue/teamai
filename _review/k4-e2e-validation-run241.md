# K4 end-to-end validation, run 241

Purpose: a fresh confirmation round after run 240.

Method: the candidate files were chosen by a fixed seed (`random.seed(241)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run241.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 391) | The KB says `takeDailySession` gives one run its share of a snapshot, not a record; each counter is capped at what is left. | `takeDailySession` (`src/session-trends.ts:246-262`) caps each counter with `Math.max(0, Math.min(own, rest))`. | CORRECT (premise corrected from the KB) |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 847–848) | `seedProjectAgentRoot` creates the tool roots of one tool, such as `.claude`. | `seedProjectAgentRoot` (`src/project-agent-root.ts:168-171`) calls `createProjectToolRoots` with one tool. | CORRECT |
| 3 | 1 (component responsibility) | Searched the KB for `isTeamScriptEvent`; no passage. The KB lists the five events (18_CLI_Behaviour_Machine_and_Hooks.md, line 140) but does not name the check. | The KB does not describe `isTeamScriptEvent`. | `isTeamScriptEvent` (`src/team-scripts.ts:44-46`) returns whether a value is one of `TEAM_SCRIPT_EVENTS`. | NOT_IN_KB |
| 4 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (lines 392–393); 06_Codebase_Knowledge_Design.md (line 54) | `ImportLearnings` imports learnings and rules from tool sessions (`--from-tools`) and from iWiki sections (`--from-iwiki`). | `ImportLearnings` (`src/import-local.ts:352`) exposes `scanRules`, `readCandidate`, `classifyReply`, `writeLearnings`, `publishRules`, `start` and `startRules`. | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for callers of `seedInheritedCheckoutRoots`. 33_Module_Detail_Root_B.md (line 846) gives the function's return values and no caller. | The KB names no caller of `seedInheritedCheckoutRoots`. | Caller: `src/pull.ts:2310`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (lines 741–742) | The KB gives the internals of `testWebhook` and names no caller. | Caller: `src/index.ts:1272`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (line 257) | No: a link that resolves outside the base is a block, so `allowsSkillDirectory` returns false. | `findSkillDirectoryBlock` returns `outside-base` for a target outside the base (`src/skill-directory.ts:21-30`); `allowsSkillDirectory` is `=== null` (`:62-64`). | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (lines 741–742) | `loadWebhookConfig` reads the team config and throws `No usable team config` when it cannot load. | `loadWebhookConfig` (`src/webhook.ts:147-157`) loads `teamai.yaml` from the local repo when a local config is given, else from auto-detected init. | CORRECT (the no-local-config branch is not in the KB) |
| 9 | 4 (where data is stored) | 22_Module_Index_Root_B.md (line 95); 33_Module_Detail_Root_B.md (line 845) | The tool roots are created under the project checkout, for example `.claude`. | `createProjectToolRoots` (`src/project-agent-root.ts:73`) takes `baseDir` from `resolveBaseDir(projectConfig)`, and creates each root with `ensureDir` (`:95`). | CORRECT |
| 10 | 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md (lines 153, 713) | A script past its budget is not killed: it is detached and logged as still running. The `postDeploy` budget is 15 s. | `POST_DEPLOY_BUDGET_SEC = 15` (`src/team-scripts.ts:36`); the timeout path calls `detachChild` and logs `timed out ... (still running)` (`:304-305`). | CORRECT (the constant name is not in the KB) |
| 11 | 6 (knowledge boundary) | Searched the KB for webhook delivery rate and throughput; none. | Declined: the KB records no rate for that input. | Nothing to verify: no throughput figure in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 713) | Declined: the repository shows the detach and log, not what a member saw on screen. | Nothing to verify in the repository: what reached a member's screen is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 4, 7, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 3, 5, 6)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **`isTeamScriptEvent` (row 3).** The KB does not name the check (`src/team-scripts.ts:44-46`).
- **Callers of `seedInheritedCheckoutRoots` (row 5).** The KB names none. The caller is at `src/pull.ts:2310`.
- **Callers of `testWebhook` (row 6).** The KB names none. The caller is at `src/index.ts:1272`.
- **`loadWebhookConfig` without a local config (row 8).** The KB does not describe the `autoDetectInit` branch (`src/webhook.ts:150`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 240 (75.0%) came immediately before it, so runs 240 and 241 are not a pair at or above 80%. The stop rule remains recorded as met at runs 232 to 235. A new consecutive pair needs runs 241 and 242 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 240 (see the quality report), which this run did not change.
