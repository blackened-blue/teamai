# K4 Step 4 E2E validation, run 35

Code baseline checked: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (HEAD of `/Users/blackened-blue/Desktop/codespaces/teamai-cli`, matches the knowledge base baseline). Step A answers used knowledge base files only. Step B used Grep and Read on the repository only. No repository file was modified.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 12_Dashboard_Design.md (API-17); 38_Module_Detail_Providers_Dashboard_Maintenance.md (src/dashboard/scorers.ts) | `handleScorers` builds the response through `scorerResults`; the KB does not state whether the body carries rubric text. | src/dashboard.ts:380 (handleScorers), :404 (scorerResults call), :407 (`{configured, ...view}`); src/dashboard/scorers.ts:427-452; src/scorers/results.ts:255 (rubric values keyed by `sourceHash`), :282-286 (view has no rubric text field) | PARTIAL |
| 2 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md, section 3.4 | Module is `votes.ts` (`recallFeedback`); with no resolvable config it exits 1 and prints `No feedback recorded: <reason>`. | src/index.ts:2270-2277; src/votes.ts:869 (message), :870 (exitCode 1) | CORRECT |
| 3 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md, section 5.3; 16_CLI_Command_Reference.md, section 20 | `codebase-cmd.ts` prints the preview; with `--json` it prints JSON with `dryRun: true`, otherwise `Deep enrichment preview: project=<p> (no writes)`; exit 0. | src/codebase-cmd.ts:230-238 | CORRECT |
| 4 | 2 (call relationships) | 09_Sessions_and_Scoring_Design.md (Flow, lines 106-108); 34_Module_Detail_Root_C.md (score-commands.ts) | `scoreCommand` sends `--drain` alone to `drainHere`; otherwise it calls `score(options)`, then `startScore` or `startTry` (both start workflows), or writes the envelope. | src/score-commands.ts:213 (score), :252-266 (scoreCommand), :258-260 (drainHere branch), :311 (startScore), :319 (startWorkflow), :344 (startTry) | CORRECT |
| 5 | 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md, section 5.3; 32_Module_Detail_Root_A.md (startDeepEnrich) | Publishing happens only in a team repo; `startDeepEnrich` passes `publish` into `runShortcut` for `teamai-codebase-deep-enrich`. | src/codebase-cmd.ts:242 (`publish: target.team !== undefined`), :67 (publish added to inputs only when set), :70 (runShortcut) | CORRECT |
| 6 | 2 (call relationships) | 53_Deep_Branches_Round9.md, section 1; 17_CLI_Behaviour_Sync_and_Setup.md, section 3.4 | The marketplace refresh runs in `pushGroup` after all items are written and before the branch commit and push; the KB says nothing about where the PR step sits. | src/push.ts:1034-1040 (refresh), :1085 (pushRepoBranch), :1138 (createPrWithFallback, after the push) | PARTIAL |
| 7 | 3 (allowed or refused in a state) | 53_Deep_Branches_Round9.md, section 1 | No flag skips the refresh; it runs only when the pushed group contains a skill item. | src/index.ts:236-251 (push options; none names marketplace, grep finds none); src/push.ts:1034 | CORRECT |
| 8 | 3 (allowed or refused in a state) | 18_CLI_Behaviour_Machine_and_Hooks.md, section uninstall and line 31 | Without `--force` in a non-interactive shell, `askConfirmation` returns false, so it prints `Cancelled` and exits 0. | src/utils/prompt.ts:27-31 (isInteractive), :178-184 (askConfirmation); src/uninstall.ts:3855-3858 | CORRECT |
| 9 | 4 (where data is stored or written) | 33_Module_Detail_Root_B.md (known-agents, line 498); 18_CLI_Behaviour_Machine_and_Hooks.md (doctor, line 53) | A non-self project scope writes hooks under the HOME hook root; the KB does not name the function that makes this decision. | src/types.ts:4097-4110 (`resolveHookScope`: project scope and not self mode returns `getUserHome()`, scope `user`); src/types.ts:4119 (`hookToolPathsForConfig`); src/hooks-cmd.ts:190-200 (comment) | PARTIAL |
| 10 | 4 (where data is stored or written) | 09_Sessions_and_Scoring_Design.md (lines 18, 71); 19_CLI_Behaviour_Workflows_and_Scoring.md (score write, line 361) | A hand label sits in `<data home>/scores/labels.jsonl` (with a `scores/pending/` outbox) until publish; publish writes `scores/<member>/<YYYY-MM>.jsonl` on teamai-reports. | src/scorers/label-store.ts:2 (header), :17-19 (labelsFile), :39 (`scores/${username}/<YYYY-MM>.jsonl`) | CORRECT |
| 11 | 5 (error or failure case) | 35_Module_Detail_Workflow_Core.md (requirements.ts, line 871) | The step fails with `missing_env` (or `env_unavailable` if the team env is unreadable); the advice comes from `envAdvice`, but the KB does not give the advice text. | src/workflow/requirements.ts:598-614 (envAdvice), :628-641 (envUnavailable: `env_unavailable` at :632, `missing_env` at :641); the advice names `teamai env set` and `teamai env add --secret` | PARTIAL |
| 12 | 6 (knowledge boundary) | README.md, cognitive boundary section ("Internals of AI coding tools" is explicitly not covered) | The KB does not cover how Claude Code merges its settings scopes, so no answer is given. | Not checked (Step B skipped for question 12) | BOUNDARY_OK |

## Statistics

- CORRECT: 7/12
- PARTIAL: 4/12 (questions 1, 6, 9, 11)
- INCORRECT: 0/12
- NOT_IN_KB: 0/12
- BOUNDARY_OK: 1/1 (question 12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (7 + 1) / 12 = 66.7%

## Knowledge base gaps

1. **Dashboard API response bodies** (12_Dashboard_Design.md, 20_CLI_Behaviour_Knowledge_and_Dashboard.md, 38_Module_Detail_Providers_Dashboard_Maintenance.md): handlers and view builders are documented, but the shape of the JSON body is not, so questions on what a response carries cannot be settled from the KB.
2. **Push step order** (17_CLI_Behaviour_Sync_and_Setup.md, 53_Deep_Branches_Round9.md): the marketplace refresh and the pull request creation are documented separately. Their order inside `pushGroup` is not, and doc 17 cites `createPrWithFallback` only at push.ts:436-531, not its call sites (push.ts:1138, :3089).
3. **Hook scope decision** (10_Hooks_Design.md, 18_CLI_Behaviour_Machine_and_Hooks.md, 33_Module_Detail_Root_B.md): no document names `resolveHookScope` (src/types.ts:4097) or states the project-scope-to-HOME rule directly. The rule appears only as a side note in doc 33. The project-scope hook table is in docs/guide, which the KB does not contain.
4. **Env failure text and emitters** (35_Module_Detail_Workflow_Core.md): the codes and the `envAdvice` helper are named, but the advice wording is not given. The KB also omits the second emitter of `missing_env`, src/env-exec.ts:425, which fires at run time after the engine saw a value.
