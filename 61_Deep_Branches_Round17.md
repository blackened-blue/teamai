# Deep branches, round 17
<!-- search-anchor: Deep branches, round 17, src/push.ts, src/workflow/requirements.ts, src/types.ts, src/scorers/results.ts, src/dashboard.ts, src/dashboard/scorers.ts, src/env-exec.ts, src/utils/git.ts, src/scorers/label.ts, src/resources/marketplace.ts, missing_env, env_unavailable, scorerResults, pushGroup, projectRoot, handleScorers, resolveHookScope, CohortSummary, pushedFiles, refreshMarketplace, getUserHome, ScorerSummary -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Four branches: what the dashboard `/api/scorers` response carries, the push order around the pull request step, which home hooks use for project scope, and the `missing_env` and `env_unavailable` advice text |
| **Architecture layer** | Dashboard (`src/dashboard.ts`, `src/dashboard/scorers.ts`), scorer view (`src/scorers/`), push (`src/push.ts`, `src/utils/git.ts`), hook scope (`src/types.ts`), workflow env (`src/workflow/requirements.ts`, `src/env-exec.ts`) |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | `handleScorers` (`src/dashboard.ts:380`), `scorerResults` (`src/dashboard/scorers.ts:427`), `pushGroup` (`src/push.ts:996`), `resolveHookScope` (`src/types.ts:4097`), `negotiate` and `envUnavailable` (`src/workflow/requirements.ts:509`, `:628`) |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable to these four branches |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |

Code: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f. Read and grep only. Paths are relative to the repository root unless shown as absolute. Every `file:line` below was opened with a read in this round. Where a line was only matched by grep and not opened, the claim names the search.

Items: 1 dashboard `/api/scorers` response fields, 2 push order around the pull request step, 3 project-scope hook decision and directory, 4 `missing_env` and `env_unavailable` advice.

## 1. The dashboard `/api/scorers` response

**Rule.** The route answers only GET. Without a workspace config it answers `{ configured: false }`. With one, it answers `{ configured: true, ...view }`, where `view` is the `ScorerResultsView` that `scorerResults` builds. The view holds counts, rates, trends, group statistics and labelled failure rows. It holds no rubric text, no prompt, no transcript and no native session id.

**Route and handler.**
- The route matches `url.pathname === '/api/scorers'` and calls `handleScorers` (`src/dashboard.ts:743-747`).
- `handleScorers` is defined at `src/dashboard.ts:380`. Non-GET answers 405 `{ error: 'Not supported.' }` (`src/dashboard.ts:386-390`). A workspace without `config` answers `{ configured: false }` with status 200 (`src/dashboard.ts:392-396`).
- It parses the query (`src/dashboard.ts:400`), reads events (`src/dashboard.ts:402-403`), calls `scorerResults({ config, query, events, refresh })` (`src/dashboard.ts:404`), and answers `json(200, { configured: true, ...view })` (`src/dashboard.ts:407`).
- A thrown `HttpError` answers its own status with `{ error: message }` (`src/dashboard.ts:408-413`). Any other error is logged at debug and answers an error through the catch branch (`src/dashboard.ts:415`).
- The `refresh` flag refreshes the reports checkout at most once per TTL per workspace (`src/dashboard.ts:378`, `:401`, `:406`).

**What `scorerResults` reads.** The module header says it reads labels, the agent of a workflow pass, the name of an archived session, the team clone ancestry for a commit split, and the friction reminder state. It states it never reads "a judge's reasoning, a prompt, a transcript or a diff", and that its answer carries no native session id (`src/dashboard/scorers.ts:1-7`). `scorerResults` loads labels, the split, reminder input, rubric values and failure links in parallel, then calls `ScorerResults.of` (`src/dashboard/scorers.ts:427-452`, the parallel reads at `:434-446`, the return at `:452`).

**Top-level fields of the response.**
- `configured`: boolean, set by the handler (`src/dashboard.ts:393`, `:407`).
- `window`: `{ days, from, to }` (`src/scorers/results.ts:282-284`).
- `scorers`: an array of `ScorerSummary` (`src/scorers/results.ts:44`, `:830-851`).
- `selected`: optional `SelectedCohort`, present when a cohort was chosen (`src/scorers/results.ts:285`, `:853-858`, `:896`).

**Fields of each `ScorerSummary`.** `scorer` (name), `defaultCohort` (cohort id), `cohorts` (array of `CohortSummary`), and optional `agreement` with `paired` and `agree` counts (`src/scorers/results.ts:44`, `:847-849`).

**Fields of each cohort (`CohortSummary`).**
- Identity from `Cohort`: `id` (opaque string), `scorer`, `rubric` with `sourceHash` and optional `teamRevision`, `source`, `runMode`, `judge` (`src/scorers/results.ts:28-35`).
- `judge` is a `JudgeCohort`: `{ kind: 'human' }`, `{ kind: 'stage' }`, or `{ kind: 'model', tool, model?: { id, isReported, alias? } }` (`src/scorers/label.ts:169-172`). `alias` is the team alias the newest label named the judge by (`src/scorers/results.ts:294-300`). `id` is the recorded model when there is one, else the requested model (`src/scorers/label.ts:181`), and `isReported` is true only for a recorded model (`:183`).
- `stats` (`n`, `passed`, `failed`, `rate`, where `rate` is null when there are no labels) and `trend` (weekly `Stats` with `week`) and `lastScoredAt` (`src/scorers/results.ts:37-41`, `:818-825`, `:191`).
- `rubric.sourceHash` is the hash of the scorer source the labels were judged under. The field is a hash, not the rubric text. The label schema stores it as a string (`src/scorers/label.ts:62`). A cached or team-read rubric is compared against it with `scorerSourceHash` (`src/dashboard/scorers.ts:252`); the hash is SHA-256 over the content, then over each folder file's path and content, with the files sorted by path (`src/scorers/cache.ts:38-44`).

**Fields of `selected`.**
- `cohort`: the chosen `CohortSummary` plus `values`, an array of `{ label, score, n }` counted as the labels stored them (`src/scorers/results.ts:188`, `:606-612`, `:883`). The file comment says the scorer file is never read to rename or reorder them (`src/scorers/results.ts:605`).
- `agreement`: the model judges of the rubric against hand labels (`src/scorers/results.ts:884`, `:626-635`). The rubric values are read from the team clone or the cache by `rubricLabelsOf` (`src/dashboard/scorers.ts:266-269`) and used only to decide which hand labels pair. They are not returned.
- `groupBy`, `groups`, `split` (when a commit was asked for), and `failing` (`src/scorers/results.ts:886-889`). `groups` items carry `key`, `stats`, `interval` and kind-specific fields (`src/scorers/results.ts:120-123`).
- `failing`: `labels` (up to the page limit), `total`, `covered`, `startable`, and optional `byHarness` and `revisionChange` (`src/scorers/results.ts:871-880`, `:878-880`, `:275`).
- `decided`: only for a workflow cohort (`src/scorers/results.ts:868`, `:892`, `:277`). `reminders`: only for a session cohort when the events were given (`src/scorers/results.ts:894`, `:279`).

**Fields of each failing row (`FailingLabel`).** `author` (the member whose label file holds it), `scoredAt`, `label` (the stored value), optional `skills`, optional `decidedBy` for workflow labels, optional `harness`, `start`, optional `task` (a regression task name), optional `learnings` (session only), and the subject reference (`src/scorers/results.ts:153-163`, `:454-471`).
- The subject reference is `{ source: 'session', platform, sessionName? }` or `{ source: 'workflow', run: { id, step, pass, source? } }` (`src/scorers/results.ts:144-146`, `:423-431`). The session id is not carried; the view comment says so at `src/scorers/results.ts:143`.

**Result.** The response carries counts, rates, trends, judge identity (tool and model id), the hash of each rubric, stored label values, grouped statistics, and failing rows with author, agent harness, skills and linked task names. It does not carry rubric text, scorer prompts, transcripts, reasoning or native session ids.

**Not verified.**
- The JSON serialisation was checked against the typed view and the handler's spread only. No other field is added in `dashboard.ts:380-416`.
- The client fetches the route at `src/dashboard/scorers-client.ts:231` with a 30-second timeout, keeps the body as `scorerData`, and re-renders the page through `scorersPage()` when its HTML changes.
- The `Group` element fields beyond `key`, `stats`, `interval` (`src/scorers/results.ts:120-123`) were not all opened.

## 2. The push order around the pull request step

**Rule.** The marketplace refresh runs inside `pushGroup`, before the commit. It runs only when the group contains a skills item. Its result is added to the files that the same commit stages. The pull request step runs after the branch is pushed. A group that has no changes and no pending pull request returns before the pull request step.

**Order of steps in `pushGroup` (`src/push.ts:996`).**
1. The group's items are copied into the team repo working tree, one `pushItem` per item (`src/push.ts:1015-1031`). A superseded path is added to `pushedFiles` (`src/push.ts:1026-1030`).
2. Marketplace refresh (`src/push.ts:1033-1046`). It runs only when `items.some((i) => i.type === 'skills')` (`src/push.ts:1034`). It calls `refreshMarketplace(localPath)` (`src/push.ts:1036-1037`). When it returns true, `.codebuddy-plugin/marketplace.json` is added to `pushedFiles` (`src/push.ts:1039-1041`). A throw is caught and logged at debug (`src/push.ts:1043-1045`), so the push goes on.
3. The sweeper directories `rules/` and `.codebuddy-plugin/` are added when they exist (`src/push.ts:1054-1059`). `gitFiles` is built from `pushedFiles`, the sweepers and `teamai.yaml` when `includeTeamConfig` (`src/push.ts:1063-1064`). The commit message is set at `src/push.ts:1065`.
4. The branch name and the head commit are read (`src/push.ts:1070-1075`).
5. `pushRepoBranch(localPath, commitMsg, gitFiles, branchName, pushOptions)` runs (`src/push.ts:1085-1091`). Inside it: stage (`src/utils/git.ts:1238`), commit (`src/utils/git.ts:1274`), then push with `--force-with-lease` on the reuse path (`src/utils/git.ts:1287`) or a plain push otherwise (`src/utils/git.ts:1292`). It returns `hasChanges`.
6. The no-change gate: when `!hasChanges && !needsPrRetry`, the function returns `'nochange'` before any pull request step (`src/push.ts:1103`, `:1105-1115`).
7. The pull request step: when `reuse?.prUrl` is set, the existing URL is kept (`src/push.ts:1126-1130`). Otherwise `createPrWithFallback(...)` is called (`src/push.ts:1138-1145`). A null result sets `process.exitCode = 1` and `prFailed` (`src/push.ts:1147-1150`).
8. `recordPendingPush` stores the branch and the PR URL, recorded even when PR creation failed (`src/push.ts:1153-1165`).
9. `checkoutMaster`, then empty directories left by pushed files are pruned (`src/push.ts:1167-1176`).

**Consequence.** The marketplace file change is committed on the branch before the PR is created, so the PR includes it. A failed marketplace refresh does not fail the push. The comment at `src/push.ts:1007-1010` lists refreshMarketplace among the steps whose failure must wipe the copied files.

**Other push entry point.** `pushTeamConfigOnly` (`src/push.ts:3046`) pushes `teamai.yaml` only. Its pull request call is at `src/push.ts:3081-3091`. `refreshMarketplace` has one call site in `src/push.ts` (`src/push.ts:1036`); a grep of `src/push.ts` found no other call. So the team-config-only path does not refresh marketplace.

**`createPrWithFallback`.** Defined at `src/push.ts:436-443`. It picks the provider (`src/push.ts:445`), parses the repo (`src/push.ts:447-457`), reads the default branch (`src/push.ts:459`), and, when `reuseExisting` and the provider has `pullRequests`, looks for an open PR on the branch first (`src/push.ts:462-472`). Otherwise it calls `provider.createPullRequest` (`src/push.ts:474-479`). It returns the URL or null.

**`refreshMarketplace`.** Returns false when the marketplace file is missing (`src/resources/marketplace.ts:80-85`) and when it reads empty (`src/resources/marketplace.ts:87-89`). It returns true or false after parsing at `:91` and later. Those later lines were not opened.

**Not verified.**
- `pushGroup` (`src/push.ts:996`) has one caller, `src/push.ts:2922`. Its other mentions are comments (`:968`, `:2980`).
- `refreshMarketplace` (`src/resources/marketplace.ts:80`) returns false when there is no `marketplace.json`, the file does not parse or fails the schema, or nothing changed (`:173`). Otherwise it writes the file with the `strict: true` plugins first and then the auto-managed plugins sorted by name, and returns true (`:181-184`).
- `commitSkippingHooks` internals and `leaveAndDeletePushBranch` were not opened.

## 3. Project-scope hooks: the decision and the home directory

**Rule.** `resolveHookScope` decides where hooks go for a config. A project scope config goes to the user home, unless it is in self mode with a `projectRoot`. In the home case the scope is returned as `user`, so tool paths resolve at user scope.

**The function (`src/types.ts:4097-4116`).**
- `selfWithRoot = isSelfMode(localConfig) && !!localConfig.projectRoot` (`src/types.ts:4100`). `isSelfMode` is `repo.kind === 'self'` (`src/types.ts:3762-3763`).
- Non-self project scope, or project scope without a `projectRoot`, takes the home branch (`src/types.ts:4102`). It returns `baseDir: getUserHome()`, `manifestPath: getUserManagedHooksPath()`, `scope: 'user'` (`src/types.ts:4108`). The comment at `src/types.ts:4103-4107` explains that tool paths must also resolve at user scope, because some tools have a different user prefix (OpenCode and Qoder CN are named).
- Otherwise it returns `baseDir: resolveBaseDir(localConfig)`, `manifestPath: getManagedHooksPath(localConfig)`, `scope: localConfig.scope` (`src/types.ts:4111-4115`).

**The directory for project scope (home).**
- `getUserHome()` returns `installHome ?? memberHome()` (`packages/shared/src/home.ts:42-44`). `installHome` is set by `useInstallHome` (`packages/shared/src/home.ts:46`, `:52-54`).
- `memberHome()` reads `HOME`, then `USERPROFILE`, then `os.homedir()` (`packages/shared/src/home.ts:62-65`).
- The manifest is `getUserManagedHooksPath()`, which is `getTeamaiHome('user')/managed-hooks.json` (`src/types.ts:4049-4051`).

**The directory for self mode with a project root.** `resolveBaseDir` returns `projectRoot` only when `scope === 'project'` (`src/types.ts:2974-2982`); otherwise it returns `getUserHome()` (`src/types.ts:2985`). The manifest for that branch is `getManagedHooksPath`, which for project scope returns `getDataHome(localConfig)/workspaces/<id>/managed-hooks.json` (`src/types.ts:4037-4046`). A project scope with a missing `projectRoot` throws there (`src/types.ts:4040-4042`), but that path is not reached for non-self configs because the home branch is taken first.

**Callers.** `resolveHookScope` is imported by `src/init.ts:219` and used at `src/init.ts:374` and `:428`; by `src/doctor.ts:810`; by `src/hooks-cmd.ts:192` and `:380`; by `src/uninstall.ts:1238`; and by `src/hooks.ts:4858` and `:5307`. Each call site above was confirmed by the grep line text. Also found: `src/instruction-targets.ts:323`, `src/pull.ts:3722`, `src/known-agents.ts:201`, `src/hooks.ts:1848` and `src/types.ts:4120`.

**Not verified.**
- `getDataHome(localConfig)` (`src/types.ts:3876`) returns `localConfig.dataHome` when it is set, and otherwise `getTeamaiHome(scope, projectRoot)` (`:3883`). The self-mode manifest path uses it (`src/types.ts:4044`).
- `getTeamaiHome('user')` returns `getUserHome()` joined with `.teamai` (`src/types.ts:3974`).
- The doc comment at `src/types.ts:4068-4079` says "Non-self project scope → HOME + user manifest"; it agrees with the code at `:4100-4108`, which the code is taken to govern.

## 4. The `missing_env` and `env_unavailable` advice

**Rule.** Two codes exist. `missing_env` means a required env key has no value on this machine. `env_unavailable` means the team env cannot be read, so the missing keys cannot be judged. Both are in the list of limit failures (`src/workflow/requirements.ts:221-224`).

**Advice builder, `envAdvice(keys, declared)` (`src/workflow/requirements.ts:598-615`).** `declared` is the set of keys that `env.yaml` or `env/secrets.yaml` declare on this machine (`src/workflow/requirements.ts:361-363`). Keys are split in two.
- Known keys (declared in the team repo) produce: `run teamai env set KEY[, KEY…], or set it (or them) in the environment` (`src/workflow/requirements.ts:603-605`). The name `sameEnvName` matches case-insensitively on Windows (`src/resources/env-key.ts:30-41`).
- Unknown keys produce: `set KEY in the environment, or declare it in the team repo with teamai env add KEY --secret and give it a value with teamai env set KEY` (`src/workflow/requirements.ts:607-612`).
- The two clauses are joined with `; ` (`src/workflow/requirements.ts:614`).

**`missing_env`, the negotiation-time code (`src/workflow/requirements.ts:628-642`).**
- Condition: `env.unreadable` is not set, and at least one required key has no match in `env.present` (`src/workflow/requirements.ts:635-637`). `present` is the set of keys with a value here, from team values or the environment (`src/workflow/requirements.ts:366-367`).
- Message: `<who> requires env <absent keys>, which has/have no value on this machine. <advice, first letter capitalised>, then retry the step.` (`src/workflow/requirements.ts:638-641`). `<who>` is `Step "<id>"` or `The setup of step "<id>"` (`src/workflow/requirements.ts:561`).
- Where it is checked: `negotiate` (`src/workflow/requirements.ts:509`). The check runs only when the step or its setup is covered (`src/workflow/requirements.ts:560`). A step whose values the running machine gives (`can.env === 'member'`) skips the step's own keys (`src/workflow/requirements.ts:558`, `:561`). The returned failure stops the step (`src/workflow/requirements.ts:563`).

**`env_unavailable`, the same function (`src/workflow/requirements.ts:631-633`).**
- Condition: `env.unreadable` is set. That field is set when the team env entries fail to read, or a team value store is unreadable (`src/env-resolution.ts:496-502`).
- Message: `<who> requires env <all required keys>, and the team env cannot be read here: <reason>. Run teamai env list, fix what it reports, then retry the step.` (`src/workflow/requirements.ts:632`). Unlike `missing_env`, every required key is named, not only the absent ones (`src/workflow/requirements.ts:632`, with the key list passed in at `:628`).
- The only emitter of `env_unavailable` outside tests is `src/workflow/requirements.ts:632`. The other non-test match, `requirements.ts:223`, is the list of codes.

**Second `missing_env` text, at run time (`src/env-exec.ts:414-432`).**
- Condition: a provided key has no value in the built environment (`src/env-exec.ts:421-425`).
- Message: `Env <KEY> has no value on this machine any more: <envAdvice([key], declared)>. Then retry the step.` (`src/env-exec.ts:425`). The doc comment says it fails the step once the engine has seen a value (`src/env-exec.ts:410-412`).

**Other places that build text from the same advice.**
- Published-run listing: `reason` names the steps and keys; `fix` is `envAdvice` or, for `unreadable`, `teamai env list, and fix what it reports` (`src/workflow-published-runs.ts:322-338`, the unreadable branch at `:329-331`, the missing branch at `:335-338`).
- Fleet member description: the same two cases in one message (`src/workflow/fleet/member.ts:184-191`).
- Skill preflight: `<keys> has/have no value on this machine: <envAdvice>` before the steps that require them (`src/workflow/drivers/skill/preflight.ts:310`).

**Failure recording.** `missing_env` stops a step before it runs in the placement writer (`src/workflow/place/writer.ts:277-282`). `env_unavailable` is not in that list (`src/workflow/place/writer.ts:277-282`).

**Not verified.**
- `stoppedBeforeTheStep` (`src/workflow/place/writer.ts:277`) lists `missing_env`, the setup codes, `model_unavailable` and `unreported_changes`, but not `env_unavailable`. The list came in with `11f631a6` (#1737), whose message does not mention `env_unavailable`, so the reason is not recorded. Whether the omission is intended is open for maintainers.
- `values` starts from the live process environment, then drops each declared key and sets the team's applied variables and resolved secrets (`src/env-resolution.ts:491-493`). `stepEnvironment` (`src/env-exec.ts:414`) reads each provided key from it and returns `missing_env` at `:425` when a key has no value.
- Tests assert the `missing_env` text (for example `src/__tests__/workflow-commands.test.ts:548`), but the tests were matched by grep and not opened, so they are not cited as evidence.

## Summary of verification
- Items: 4.
- Every claim that cites `file:line` was opened with a read in this round. Matches from grep alone are named as such.
- Items not verified are listed under each section's "Not verified" note.
