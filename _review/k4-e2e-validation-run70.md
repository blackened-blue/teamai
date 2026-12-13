# K4 E2E validation, run 70 (knowledge base only)

Method: started from README.md and followed its routing rules. Documents read: 10, 18, 17, 08, 05, 14, 15, 19, 20, 07, 02 (and the question file `_review/k4-questions-run70.md`). No file in the teamai-cli source repository was read, and no other file was modified. Answers are from the KB text only; code verification is left as "not checked" and results as "pending", as instructed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md, section 7 "teamai doctor" (Writes with --fix) | Partial: --fix removes lock files left by dead processes, cited at src/doctor.ts:1228 (and src/update.ts:1000); the KB does not name the function; the --fix block (src/doctor.ts:1226-1243) runs before the health checks. | not checked | pending |
| 2 | 1 (component responsibility) | 08_Workflow_Engine_Design.md (Interface Design, Configuration); 05_Runtimes_Design.md (Architecture Design); 14_Uncovered_Modules_Design.md section 7 | Declined: the KB has no fleet guardian process or its spawn function. It covers only the reserved driver name "fleet" (14 section 7) and a fleet heartbeat at src/workflow/fleet/member.ts:857 (08). The bundle hand-off is not covered. | not checked | pending |
| 3 | 1 (component responsibility) | 05_Runtimes_Design.md (Architecture Design; Configuration, sandbox profile provider; Core Flows, sandbox step) | Declined: the KB lists the providers (PROVIDERS at options.ts:45, provider folder) and locateSandboxProfile (sandbox-profiles.ts:154), but names no function that maps a provider name to an implementation, and gives no Windows result or error code. Provider internals were not read. | not checked | pending |
| 4 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md section 11.2 (tags subscribe) and section 4.6 (fast path); 07_Resource_Sync_Design.md Flow A | Partial: subscribe writes subscribedTags through saveTagsScopeConfig (src/tags.ts:33-38, called at :156) and clears state.lastPullRev (src/tags.ts:44). The pull-side function that reads the subscriptions to choose skills is not named in any read document. | not checked | pending |
| 5 | 2 (call relationships) | 15_Additional_Modules_Design.md section 1 (Recall: steps 3, learnings score, relevance cut-off); 20_CLI_Behaviour_Knowledge_and_Dashboard.md section 3.2 (recall output) | Partial: rankingScoreOf() (src/recall.ts:239) plus a 0.5 bonus for a module-named codebase page forms the ordering key. The KB says the 0.8 codebase penalty is for ordering only and the stored score keeps its undivided value. It does not trace which value formatResults prints as Score (src/recall.ts:764). | not checked | pending |
| 6 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md section 9.3 (roles set); 19_CLI_Behaviour_Workflows_and_Scoring.md section 2 (roles set, not a workflow command) | Not saved if refused. When the team assignment is in the local config (roleAssignment), the command refuses with exit 1 from rolesSet (src/roles-cmd.ts:267; check at 277-281). Otherwise the selection is saved (scope-selection.ts:15-20). The KB notes the check reads the local config, not manifest/members.yaml. | not checked | pending |
| 7 | 3 (allowed or refused) | 19_CLI_Behaviour_Workflows_and_Scoring.md section 2 (workflow resume: refusals, writes); 08_Workflow_Engine_Design.md Flow C; 14_Uncovered_Modules_Design.md section 1 | Not answered: the KB lists the --claim refusals (workflow-commands.ts:1202-1211; protocol.ts:332-348), but the claim rules themselves (resumeRun, handoff.ts:989) are marked not verified. The stale-run window, the teamai-reports offer and the error code for this case are not covered. | not checked | pending |
| 8 | 4 (where data is stored) | 15_Additional_Modules_Design.md section 4 (Skill exclusion); 17_CLI_Behaviour_Sync_and_Setup.md section 7.3 (skill exclude) | Answered with a correction: the command in the KB is "teamai skill exclude add", not "teamai exclude add". It writes excludedSkills. resolveExcludeScope takes the workspace config when one is found, otherwise the user config (exclude.ts:12-14, 18-23), via saveLocalConfigForScope or saveLocalConfig. | not checked | pending |
| 9 | 4 (where data is stored) | 10_Hooks_Design.md (Configuration; Core Flows); 02_Default_Resources_Design.md (hook folder parameters) | Declined: the KB gives the friction reminder's parameters (src/default-folders.ts:69-79) but does not say where its per-session state is kept, what decides that directory, or what the sweep does to it. The sweepStalePayloads in 10 concerns dispatcher payload files, not this state. | not checked | pending |
| 10 | 5 (error or failure case) | 10_Hooks_Design.md (Flow B step 9; Error codes; Common Issues); 02_Default_Resources_Design.md (default hook list) | Declined for the package hint: the KB names the package-hint folder and its session-start and prompt-submit handlers, but not the once-per-session claim file or its log line. General rule only: a failing handler is isolated and does not stop the others; its reason goes to debug.log. | not checked | pending |
| 11 | 5 (error or failure case) | 17_CLI_Behaviour_Sync_and_Setup.md section 5.1 (status output), section 5.2 (exit codes), section 1.2 (streams) | Answered: it prints the warning "Could not check git status: ..." at warn level (src/status.ts:106), which goes to stdout. The rest of the status output still prints, and the exit stays 0, because section 5.2 gives exit 1 only for an uninitialised or unreadable config. The module is src/status.ts. The "rest still prints" part is read from the ordered output list. | not checked | pending |
| 12 | 6 (knowledge boundary) | 10_Hooks_Design.md (handler table: session-start mr hint; configuration CF-11); README.md "Explicitly not covered" (performance, load and latency figures) | Declined: performance and latency figures are outside the KB, so no millisecond value is given. The KB names the MR-hint handlers and their parameters, but says nothing about which part of the hook takes the time. The GitLab host's behaviour is also outside the KB. | not checked | pending |

## KB gaps

1. **Lock-file cleanup function (Q1).** 18 cites src/doctor.ts:1228 and src/update.ts:1000 but does not name the function that deletes the lock files.
2. **Fleet guardian (Q2).** No read document mentions a guardian process, its spawn function, or the CLI bundle hand-off. The routing has no entry for it.
3. **Sandbox provider resolution (Q3).** 05 names the providers and the profile lookup, but not the provider-name-to-implementation function, its Windows branch, or its error code. Provider internals were not read.
4. **Tag subscriptions on the pull path (Q4).** No read document names the function that reads subscribedTags during pull.
5. **Printed recall score (Q5).** The KB does not confirm which value formatResults prints as "Score" (src/recall.ts:764).
6. **Workflow resume --claim (Q7).** The claim rules (resumeRun, handoff.ts:989), the stale-run window and the teamai-reports offer rules are marked not verified or not covered.
7. **Friction reminder state and sweep (Q9).** Covered only for its parameters. The state directory and sweep are not described in 02 or 10.
8. **Package hint claim file (Q10).** Not described in any read document.
9. **Hook and MR-hint timing (Q12).** Performance is excluded by design. The KB does not say which part of the MR hint costs the most time.
10. **Routing gap.** The README routing table has no route for deep-branch documents (44 to 81). Some answers (for example, the guardian, friction state or claim questions) may be in them. They were not read, because routing rule 1 points elsewhere.
11. **Internal inconsistency.** 10 (CF-11) says the MR-hint defaults are not in the schema. 02 gives defaults of 7 days and 10 MRs at src/default-folders.ts:80. One of the two needs checking against the code.


## Code verification (run 70, by the session that graded it, 2026-12-02)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The cleanup runs before the checks (`src/doctor.ts:1226-1228` precede `runChecks` at :1237-1240). The module (`src/update.ts`) was cited, but the function `removeZombieLocks` (`src/update.ts:1000`) was not named. |
| 2 | NOT_IN_KB | Declined; no fleet guardian process in the KB. |
| 3 | NOT_IN_KB | Declined; the provider-name-to-implementation function is not in the KB. |
| 4 | PARTIAL | Write side is right: `saveTagsScopeConfig` (`src/tags.ts:33-38`, called at :156) and `state.lastPullRev = null` (:44). The pull-side reader of the subscriptions was not named (`src/pull.ts` and `src/resources/desired.ts` read them). |
| 5 | PARTIAL | The ordering key is `orderScore` (`src/recall.ts:1398-1402`) = `rankingScore` plus the 0.5 named-module bonus, and the printed score is the stored `score` (`src/recall.ts:756`, `:764`), so the penalty does not change the printed value. The answer did not trace `formatResults` or name `orderScore`. |
| 6 | CORRECT | `rolesSet` (`src/roles-cmd.ts:267`) refuses when `localConfig.roleAssignment` is set (`:277-281`), with `process.exitCode = 1`. |
| 7 | NOT_IN_KB | Not answered. |
| 8 | CORRECT | The question named `teamai exclude add`, but the command is `teamai skill exclude add` (`src/index.ts:361-385`). The answer corrected this. `resolveExcludeScope` (`src/exclude.ts:12-16`) takes the project config when found, else the user config. |
| 9 | NOT_IN_KB | Declined. |
| 10 | NOT_IN_KB | Declined. |
| 11 | CORRECT | `src/status.ts:106` warns `Could not check git status: ...`, and the code continues at :109 (`loadStateForScope`), so the rest of the output prints. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q6, Q8, Q11), PARTIAL 3/12 (Q1, Q4, Q5), INCORRECT 0/12, NOT_IN_KB 5/12 (Q2, Q3, Q7, Q9, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3% (target at least 80%: NOT met).

Question-set defect: Q8 names `teamai exclude add`, which does not exist. The real command is under `skill`. The question writer should check command paths in `src/index.ts` before writing.
KB fix made after this run: doc 18 (lock-file cleanup now names `removeZombieLocks` at `src/update.ts:1000`, called before the checks).
