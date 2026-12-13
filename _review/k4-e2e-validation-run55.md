# E2E validation, run 55 (Phase K4 Step 4)

Code baseline checked: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (`git rev-parse HEAD` in the teamai-cli checkout matches). Verification was Read and Grep only.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 35_Module_Detail_Workflow_Core.md (parse.ts, key sets); 58_Deep_Branches_Round14.md | `src/workflow/parse.ts` validates step keys at parse time against `STEP_KEYS` and the answer key set `ANSWER_STEP_KEYS`. | src/workflow/parse.ts:68 (ANSWER_STEP_KEYS), :489 (unknown key), :660 (answer step refuses non-answer keys), :357-359 (parseWorkflow calls parseBody) | CORRECT |
| 2 | Type 1 (component responsibility) | 33_Module_Detail_Root_B.md (git-hook.ts); 22_Module_Index_Root_B.md | `src/git-hook.ts` installs, reports and removes teamai's git hooks for `post-checkout`, `post-merge` and `post-rewrite`, and builds the shell line that runs `hook-dispatch --tool git`. | src/git-hook.ts:35 (GIT_HOOK_EVENTS), :52-53 (gitHookCommand), :139 (gitHookStatus), :227 (installGitHook) | CORRECT |
| 3 | Type 1 (component responsibility) | 21_Module_Index_Root_A.md; 10_Hooks_Design.md | `src/copilot-hook-claim.ts` decides: only the first loaded copy of a built-in Copilot hook claims and runs each event; the others exit. | src/copilot-hook-claim.ts:60 (claimCopilotHookEvent); src/hook-dispatch-cli.ts:616 (caller) | CORRECT |
| 4 | Type 2 (call relationships) | 12_Dashboard_Design.md (API-17); 38_Module_Detail_Providers_Dashboard_Maintenance.md (benchmarks-client, scorers-client) | `handleScorers` answers GET `/api/scorers` through `scorerResults`; `benchmarks-client.ts` and `scorers-client.ts` fetch it. | src/dashboard.ts:743 (route), :380 (handleScorers); src/dashboard/benchmarks-client.ts:92; src/dashboard/scorers-client.ts:231 | CORRECT |
| 5 | Type 2 (call relationships) | 79_Deep_Branches_Round35.md (section 4); 32_Module_Detail_Root_A.md (related-link check) | The warnings come from the related-block handling in contribute.ts; a target is looked up under the learning roots or the repo root. No function name is given. | src/contribute.ts:281 (relationWarningsForLearning); :284-290 (learningRoots); :294-300 (targetExists: learning kind in learningRoots, other kinds in repoRoot); :304-322 (warnings) | PARTIAL: the KB gives no function name, and does not say that only learning targets use the learning roots while other kinds use the repo root. |
| 6 | Type 2 (call relationships) | 28_Module_Index_Session_Scorers_Resources_Utils.md; 40_Module_Detail_Scorers_Resources_Utils.md | `buildRolePullContext` (desired.ts) computes the role context; `pull` and `doctor`, `recall` and `contribute` are named as its callers. | src/resources/desired.ts:47 (buildRolePullContext), :52 (inactive skill namespace filter); src/pull.ts:414 and :2914 (cleanupInactiveNamespaceSkills); callers in src/tags.ts:346, src/dashboard/delivery.ts:55, src/doctor-delivery.ts:364; no call in src/recall.ts or src/contribute.ts (grep) | PARTIAL: the function and the inactive-set computation are right, but recall and contribute do not call it, and the KB omits the tags, dashboard, instruction-targets, builtin-agents and benchmark callers. |
| 7 | Type 3 (allowed or refused in a state) | 35_Module_Detail_Workflow_Core.md (parse.ts header rule, :700; bad_workspace note, :706); 41_Module_Detail_Packages_Core.md (WORKSPACE_MODES, :392) | The KB does not say whether an answer step may set `workspace` to a value other than `new`. It records only the header rule and the mode list. | src/workflow/parse.ts:831-834 (answer takes workspace only as new), :843 (confined only on prompt steps), :344-348 (header rule) | NOT_IN_KB |
| 8 | Type 3 (allowed or refused in a state) | 17_CLI_Behaviour_Sync_and_Setup.md (section 3.2); 33_Module_Detail_Root_B.md (holdsMarker in push) | Yes. Push refuses a placement into a namespace folder that holds a marker file, and the exit code is 2. | src/push.ts:2292 (holdsMarker), :2300-2311 (placedInFolder; exitCode 2 at :2311), :2847 and :2899 (callers) | CORRECT |
| 9 | Type 4 (where data is stored) | 45_Deep_Branches_Config_Stores_Ledger.md; 39_Module_Detail_Session_Flow_Pkg.md | The `.meta.json` sits in `sessions/repos/<repo identity>/<author>/` in the team repo; the push time is `sync.pushedAt`. | src/session-flow/sync.ts:791 (sessionsDir), :815 (repos path), :980-983 (sessionPaths, meta), :414 (schema), :1226 (pushedAt write) | CORRECT |
| 10 | Type 4 (where data is stored) | 06_Codebase_Knowledge_Design.md (data model, core flows); 20_CLI_Behaviour_Knowledge_and_Dashboard.md | Pages go to `<output>/teamwiki`; the facts cache is at `teamwiki/evidence/code/<slug>/.indices/facts-cache.json`. | src/utils/teamwiki-root.ts:31 (output to teamwiki); src/codebase-extract.ts:1194-1196 (router, hot, index pages); src/import-codebase.ts:372 and :400 (per-project facts-cache), :389 (root .indices when the root manifest matches) | CORRECT |
| 11 | Type 5 (error or failure case) | 18_CLI_Behaviour_Machine_and_Hooks.md (exit codes, uninstall); 54_Deep_Branches_Round10.md | It throws "--keep-shared-hooks requires a workspace install" before any removal plan is built, and the CLI exits 1. | src/uninstall.ts:3779-3780 (throw), :3803 (buildRemovalPlan, after the throw); src/index.ts:80-96 (reportCommandError sets exitCode 1) | CORRECT |
| 12 | Type 6 (knowledge boundary) | README.md (cognitive boundary: third-party libraries and SDKs are not covered) | The KB does not cover Python's `json` module, so it cannot say how NaN is emitted. | Not verified (boundary question; no code check) | BOUNDARY_OK |

## Statistics

- CORRECT: 8/12
- PARTIAL: 2/12
- INCORRECT: 0/12
- NOT_IN_KB: 1/12
- BOUNDARY_OK: 1/1
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (8 + 1) / 12 = 75%

## Knowledge base gaps (stated generally)

1. **Workflow answer-step rules (document 35, parse.ts section).** The KB names the key sets (`ANSWER_STEP_KEYS`) but does not state which keys an answer step may carry, including `workspace`. The `bad_workspace` checks are listed as "by grep only", so the rule is absent.
2. **Role-context callers (documents 28 and 40).** The KB says `buildRolePullContext` is shared by pull, doctor, recall and contribute. Recall and contribute do not call it. The caller list also omits several real callers.
3. **Inactive skill namespaces (documents 33 and 40).** The KB names the consumer `cleanupInactiveNamespaceSkills` and the agent cleanup, but does not say where the skill inactive set is computed.
4. **Contribute related-link check (documents 32 and 79).** The KB gives line ranges and the search roots in general terms, but names no function and does not state the per-kind search rule (learning targets versus repo-root targets).
5. **Push folder-marker refusal (document 17).** The KB lists the refusal and its exit code only as a line citation. It does not state the rule, or that it applies to new resources placed into the folder.
