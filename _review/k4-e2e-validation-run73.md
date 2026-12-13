# K4 E2E validation, run 73

Questions: `_review/k4-questions-run73.md` (12). Answers come from the knowledge base only. The source repository was not read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md §6 (list); 21_Module_Index_Root_A.md row agent-skills.ts; 34_Module_Detail_Root_C.md status.ts; 32_Module_Detail_Root_A.md agent-skills.ts | The agent folders are named as scanned by `scanInstalledAgents` in src/agent-skills.ts:161 (the body is not documented); the LOCAL AGENTS section is printed in src/status.ts:665-691, reached from the `list` action at src/index.ts:307 (registration src/index.ts:299-310). | not checked | pending |
| 2 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §3.6 (recall promote); 38_Module_Detail_Providers_Dashboard_Maintenance.md src/maintenance/promote.ts; 02_Default_Resources_Design.md (promote thresholds); 15_Additional_Modules_Design.md §6 | `findPromotionCandidates` in src/maintenance/promote.ts:50-117 builds the list; thresholds come from the workflow's `params.yaml` (`min_upvoted` 5, `min_age_days` 14 by default, read by the caller at src/maintenance/promotion-publish.ts:72); the no-id branch is at src/index.ts:2491-2499, but the KB does not show that branch calling `findPromotionCandidates`. | not checked | pending |
| 3 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md `hooks list`; 33_Module_Detail_Root_B.md hooks-cmd.ts and hooks.ts; 66_Deep_Branches_Round22.md | `getHookStatus` (defined in src/hooks.ts, cited at :3775 in 33 and HookStatus type at :233 in 18/66) returns `installed` or `missing` for a settings-file tool; `hooksList` in src/hooks-cmd.ts:287-289 calls it. Kiro, agy and pi use their own checks (hasKiroHooks, hasAgyHooks, hasPiHooks). | not checked | pending |
| 4 | 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §7.1 (ci extract-mr); 37_Module_Detail_WikiEngine_Benchmark_CI.md src/ci/mr-comment.ts; 38_Module_Detail_Providers_Dashboard_Maintenance.md mr-threads.ts | `postOrUpdateMrComment` (src/ci/mr-comment.ts:436), called from src/ci/extract-mr.ts:282 via the `comment` verb, posts the comment; a second run updates the existing one when it finds the marker (default `<!-- teamai:ci-extract -->`; GitLab by exact line match, GitHub and TGit by substring), otherwise it posts a new one. | not checked | pending |
| 5 | 2 (call relationships) | 15_Additional_Modules_Design.md §5 (recall quality and adoption); 34_Module_Detail_Root_C.md recall-adoption.ts; 10_Hooks_Design.md handler table | Two events lead in: post-tool-use (recall attribution handler) calls `recordToolCall` (src/recall-adoption.ts:141, caller src/hook-handlers.ts:637); stop and subagent-stop (votes sync path) lead to `creditAdoptedDocs` (caller src/hook-handlers.ts:812). The adoption join is in src/recall-adoption.ts:346. The handler-to-function mapping is inferred from line numbers, not stated by the KB. | not checked | pending |
| 6 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md `teamai remove <type> <names...>` (Refusals, Exit codes) | No. `docs` is not a supported type (skills, rules, agents, mcp only). The refusal "Unsupported resource type: docs. Supported types: skills, rules, agents, mcp" is at src/remove.ts:24-25, and the process exits 1. | not checked | pending |
| 7 | 3 (allowed or refused) | 19_CLI_Behaviour_Workflows_and_Scoring.md `score` (Refusals, Options, Verbs); 16_CLI_Command_Reference.md | Not allowed as written. The combination of `--run` with `--label` is refused at src/score-commands.ts:159 ("Pass --run to judge a workflow pass, or --session, --team-session or --label to score a session, not both"); the KB gives no error code for this refusal and no exit code tied to it. | not checked | pending |
| 8 | 4 (where data is stored) | 49_Deep_Branches_Round5.md §5 (recall per-scope state file); 34_Module_Detail_Root_C.md votes.ts; 15_Additional_Modules_Design.md §5 (auto-upvote) | Project and workspace scope: `<dataHome>/votes/<username>.yaml`. User scope (dataHome equal to ~/.teamai): `~/.teamai/user-votes/<username>.yaml`. `getVotesDir` (src/types.ts:2925-2931) chooses by whether dataHome is the teamai home; the file name is built at src/recall.ts:849. The team reports checkout `<reports>/votes` is read only. | not checked | pending |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md bootstrap.ts; 65_Deep_Branches_Round21.md §1; 21_Module_Index_Root_A.md | The marker path is `<dir>/.teamai/teamai.yaml`, read by `readSelfModeMarker` in src/bootstrap.ts:48-52 and called from src/init.ts:2070. It counts only when `mode` is `self`. The KB does not say which directory a workspace caller passes as `dir`. | not checked | pending |
| 10 | 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md `teamai update` (Output, Exit codes) | The update outcome is `unreachable` (decided in src/update.ts:1242-1243 when the registry cannot be reached and no older copy exists) and the process exits 0. The exact text printed to the member is not documented. | not checked | pending |
| 11 | 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md `teamai remove` (Refusals); 13_CLI_Core_Design.md BR-06 | Nothing is removed. The refusal "The team repo could not be refreshed (…) … Nothing was removed." is raised at src/remove.ts:85-90 when `pullRepo` fails (src/remove.ts:108-110). The KB does not state the exit code for this line; the CLI core rule for command errors is exit 1. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary: "Performance, load and latency figures" (Explicitly not covered) | Declined. The knowledge base has no timing or bandwidth figures for pull. The constant `PULL_TIMEOUT_MS = 120_000` (src/hook-handlers.ts:109) is a timeout budget, not an estimate, so it does not answer the question. | not checked | pending |

## KB gaps

- Q1: the body of `scanInstalledAgents` (src/agent-skills.ts) is not documented, so how the agent directories are chosen is unknown. The `list` action function name at src/index.ts:299-310 is not given.
- Q2: the no-id branch of `recall promote` (src/index.ts:2491-2499) is not linked to `findPromotionCandidates`. The caller lists in doc 38 point to lines 2595 and 2642, which are not that branch.
- Q3: line numbers conflict for the same concept: `getHookStatus` at src/hooks.ts:3775 (doc 33) and `HookStatus` at src/hooks.ts:233 (docs 18 and 66).
- Q5: the KB does not name the hook handlers that call `recordToolCall` and `creditAdoptedDocs`. The mapping to post-tool-use and stop/subagent-stop is inferred from line numbers.
- Q7: the error code and exit code for the `--run` plus `--label` refusal (src/score-commands.ts:159) are not stated.
- Q9: which directory a workspace caller passes to `readSelfModeMarker` is not stated.
- Q10: the message text for the `unreachable` update outcome is not stated, and the KB does not say whether an earlier saved check is used as a fallback.
- Q11: the exit code for the `remove` refusal at src/remove.ts:85-90 is not stated on that line.
- Q12: no pull timing or bandwidth figures exist in the KB (out of scope by design).
- Code baseline: every answer is as of commit 56fabd9e. Per Rule 7, the source was not checked here, so no claim has been verified against current code.

## Code verification (run 73, by the session that graded it, 2026-12-02)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | Local-agent section header `=== LOCAL AGENTS ===` (`src/status.ts:666`) and the action (`src/index.ts:305-308`) are right. `scanInstalledAgents` is at `src/agent-skills.ts:218`, not `:161` (that is `scanAgentSkills`). |
| 2 | PARTIAL | `findPromotionCandidates` (`src/maintenance/promote.ts:50`) is right. The answer said the KB does not link the no-id branch, but `src/index.ts:2642` calls it. The thresholds were not confirmed. |
| 3 | CORRECT | `getHookStatus` (`src/hooks.ts:3775`), `HookStatus = 'installed' \| 'missing'` (`:233`), called from `hooksList` (`src/hooks-cmd.ts:289`). |
| 4 | CORRECT | `postOrUpdateMrComment` (`src/ci/mr-comment.ts:436`), called from `src/ci/extract-mr.ts:282`; the marker default `<!-- teamai:ci-extract -->` (`src/ci/extract-mr.ts:382`, `src/ci/mr-comment.ts:22`) decides update versus new post. |
| 5 | CORRECT | `recordToolCall` (`src/recall-adoption.ts:141`, called from `src/hook-handlers.ts:637`) on PostToolUse, `creditAdoptedDocs` (`:346`, called from `src/hook-handlers.ts:812`) on Stop and SubagentStop, as the file header states (`src/recall-adoption.ts:5-7`). |
| 6 | CORRECT | `REMOVABLE_TYPES` check (`src/remove.ts:23-25`): the message and `process.exitCode = 1`. |
| 7 | PARTIAL | Refusal right: `namesPass` with `namesSession` is refused at `src/score-commands.ts:159`. The error code `invalid_arguments` (JSON envelope) and exit code 1 were not given. |
| 8 | CORRECT | `getVotesDir` (`src/types.ts:2925-2931`): `<dataHome>/votes` for a non-home data home, else `getUserVotesDir()` (`:2914-2916`, `<teamai home>/user-votes`). |
| 9 | CORRECT | `readSelfModeMarker` (`src/bootstrap.ts:48-49`) reads `<dir>/.teamai/teamai.yaml`. |
| 10 | PARTIAL | `unreachable` outcome (`src/update.ts:1242-1243`) is right. The message the member sees and the exit code were not confirmed or stated. |
| 11 | PARTIAL | Message and "Nothing was removed" right (`src/remove.ts:85-90`), and the refusal is raised on a failed `pullRepo` (`:106-111`). The function `refuseUnrefreshedRemoval` was not named. The exit code is 1 (`:90`); the answer did not give it. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 6/12 (Q3, Q4, Q5, Q6, Q8, Q9), PARTIAL 5/12 (Q1, Q2, Q7, Q10, Q11), INCORRECT 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (6 + 1) / 12 = 58.3% (target at least 80%: NOT met).

KB fixes made after this run: doc 32 (`scanInstalledAgents` at `src/agent-skills.ts:218`); doc 38 (`findPromotionCandidates` called at `:2642` for the no-id `recall promote` listing); doc 18 (`refuseUnrefreshedRemoval`, exit 1).
