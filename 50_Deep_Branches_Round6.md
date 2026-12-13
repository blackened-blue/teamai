# 50. Deep Branches, Round 6
<!-- search-anchor: Deep Branches, Round 6, src/workflow/pr-delivery.ts, src/config.ts, src/doctor.ts, src/workflow/place/team.ts, src/index.ts, src/workflow/engine.ts, src/stats.ts, src/workflow/worktree.ts, src/self-improvement.ts, src/workflow/place/place.ts, NotInitializedError, reportNotInitialized, showStats, finishTeamClone, DoctorReport, loadLocalConfig, holdsInstall, rejectedTeamFiles, deliverPr, ghPrCreate, memberSettings, pkgDoctorReport -->
## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: report builder, status and stats handler chains, release pre-build refusals, self-improvement file scope, deliver pr path |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Position in the overall architecture: [teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)

Code base: teamai-cli at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f` (checked with `git rev-parse HEAD`). All paths are relative to the repository root. Read-only: no command that writes to `~/.teamai`, the team repo, or the repository was run, and no CLI write command was run.

Each section states the rule or chain, the result, the `file:line` of each line read, and a "Not verified" note where the trace stops. A claim that could not be traced says what was searched.

---

## 1. Doctor report builder (`DoctorReport`)

**Rule.** `teamai doctor --json` prints one `DoctorReport`. Its doc comment says the object is built in one place (`src/doctor.ts:171-172`). The full report is built only in the JSON branch of `doctor()`; the not-initialized case builds a smaller one (`src/doctor.ts:1203`), and the human branch prints lines and never builds the object.

**Report type.** `DoctorReport` (`src/doctor.ts:172-188`). Required fields: `ok`, `scope` (`string | null`), `runMode`, `checks`. Optional fields: `packages`, `notes`, `memberSettings` (`src/doctor.ts:186-187`).

**Inputs.** The builder is `doctor(options: DoctorOptions)` (`src/doctor.ts:1187`). `DoctorOptions` (`src/doctor.ts:150-155`) adds `json` and `fix` to the global options. Values the builder derives before the report:

- `runMode = explainRunMode(process.env)` (`src/doctor.ts:1192`).
- `ctx = await resolveDoctorContext()` (`src/doctor.ts:1193`).
- `scope = localConfig.scope ?? 'user'` (`src/doctor.ts:1217`).
- `results = await runChecks([...await buildChecks(ctx), ...codexTrust.checks], ...)` (`src/doctor.ts:1250`). `runChecks` runs each check once in order and stores `{ name, ok, warning?, fix? }` (`src/doctor.ts:1120`, loop at `src/doctor.ts:1126-1128`).
- `allPassed = results.every((r) => r.ok)` (`src/doctor.ts:1251`), set to false when the package report fails (`src/doctor.ts:1254`, `src/doctor.ts:1256`).
- `notes` is an array built from many advisory calls (`src/doctor.ts:1266`).
- `memberSettings = await memberSettingsReport(ctx)` (`src/doctor.ts:1303`). The function is defined at `src/member-settings-report.ts:238`.

**Optional fields set.**

- `packages`: set only when `packageReport` exists (`src/doctor.ts:1309`). Its value is `{ ok, lines }` from `pkgDoctorReport`.
- `notes`: set only when `notes.length > 0` (`src/doctor.ts:1311`).
- `memberSettings`: always set in the literal (`src/doctor.ts:1306`).

**Result.**

- JSON branch: `const report: DoctorReport = { ok: allPassed, scope, runMode, checks: results, memberSettings };` (`src/doctor.ts:1306`), then the optional fields, then `emitReport(report)` (`src/doctor.ts:1312`). `emitReport` is `console.log(JSON.stringify(report, null, 2))` (`src/doctor.ts:1158-1160`). The function returns `allPassed` (`src/doctor.ts:1314`).
- Not initialized: `emitReport({ ok: false, scope: null, runMode, checks: [notInitialized] })` (`src/doctor.ts:1203`). This report has no `memberSettings`. The function returns `false` (`src/doctor.ts:1213`).
- Exit code: the command action calls `doctor({ ...globalOpts, ...cmdOpts })` and sets `process.exitCode = 1` when it returns false (`src/index.ts:437-440`).
- Stats: `teamai stats` builds no report object. `showStats` prints lines (`src/stats.ts:253`, empty-data output at `src/stats.ts:320-321`) and keeps its merged totals in `stats` (`src/stats.ts:262`).

**Lines read for this section:** `src/doctor.ts:150-155, 171-172, 172-188, 1120, 1126-1128, 1158-1160, 1187, 1192-1193, 1203, 1213, 1217, 1250-1251, 1254, 1256, 1266, 1303, 1306, 1309, 1311, 1312, 1314`; `src/member-settings-report.ts:237-239`; `src/index.ts:437-440`; `src/stats.ts:253, 262, 320-321`.

**Not verified.** The internals of `resolveDoctorContext`, `buildChecks`, `codexHookTrust`, `pkgDoctorReport` and the advisory calls inside the `notes` array were not read in this round. The `memberSettingsReport` body was not read beyond its opening lines (`src/member-settings-report.ts:238-239`). The human rendering after `src/doctor.ts:1314` was not read.

---

## 2. Call chain and swallowed errors for the CLI handlers

**Correction to the request.** `teamai learnings` is not a command. A search of `src/index.ts` finds no `command('learnings')` or `command('learn...')`. The nearest is `teamai recall` (`src/index.ts:1615-1622`), which has no `NotInitializedError` wrapper. `src/recall.ts` does not reference `NotInitializedError` (a search of `src/` lists the files that do, and `src/recall.ts` is not among them). The handler that does catch `NotInitializedError` in the command table is `teamai status` (and `list` and `push`), which wrap their actions in `reportNotInitialized`. The chain below covers `teamai stats` first, then `teamai status` as the handler that does catch it.

**Rule (wrapper).** `reportNotInitialized` (`src/index.ts:66-75`) imports `NotInitializedError`, awaits the run, and in the catch rethrows anything that is not a `NotInitializedError` (`src/index.ts:72`). A `NotInitializedError` is logged with `log.error(e.message)` (`src/index.ts:73`) and sets `process.exitCode = 1` (`src/index.ts:74`).

**Rule (top level).** Any error that escapes a command reaches `program.parseAsync().catch(reportCommandError)` (`src/index.ts:2728`). `reportCommandError` logs one line, logs the stack at debug level, and sets `process.exitCode = 1` (`src/index.ts:91-98`).

### 2a. `teamai stats` (the handler does not catch `NotInitializedError`)

Chain in order:

1. Action: `program.command('stats')` (`src/index.ts:1380`). It does not use `reportNotInitialized`. It awaits `showStats({ byRepo, byTime, dryRun })` (`src/index.ts:1386-1387`).
2. `showStats` (`src/stats.ts:253`) calls `resolveConfigForDir(undefined, undefined, { dryRun: true, ... })` (`src/stats.ts:258`). Its scope is the cwd.
3. `resolveConfigForDir` (`src/config.ts:1126`): if the cwd does not exist it returns `loadLocalConfig` (`src/config.ts:1133`). If git cannot read the repo, it calls the sink (`src/config.ts:1137`) and returns null. It calls `detectProjectConfig` with a sink that only sets a flag (`src/config.ts:1144-1147`). When the flag is set it returns null (`src/config.ts:1149`). Otherwise it returns `project ?? loadLocalConfig(options)` (`src/config.ts:1151`).
4. `loadLocalConfig` (`src/config.ts:708`): when the user config file has no content it returns null (`src/config.ts:716`). A parse or validation error is caught, logged as `Invalid local config: <reason>` (`src/config.ts:726`), and null is returned (`src/config.ts:725-728`).
5. `readConfigFrom` (`src/config.ts:1314`) catches a parse failure at `src/config.ts:1368-1371`. It calls `onUnreadable?.(...)` and returns null. `showStats` passes no sink, so the message is dropped.
6. Back in `showStats`: `events = config ? await readUsageEvents(config) : []` (`src/stats.ts:259`). Reported totals: `loadReportedStats(dryRun)` (`src/stats.ts:261`), which calls `resolveConfigForDir` again (`src/stats.ts:57`), returns null when there is no config (`src/stats.ts:59`), and has a catch-all that returns null for any error (`src/stats.ts:82-83`).
7. The owner state and scoped events depend on `config` (`src/stats.ts:271`, `src/stats.ts:273`). The recall section depends on it too (`src/stats.ts:317`).
8. With no usage, no dashboard data and no recall rows, the output is `No usage data yet.` and `Usage tracking starts automatically via hooks.` (`src/stats.ts:319-321`). The function returns normally and sets no exit code.

Result: for `stats`, `NotInitializedError` is never thrown on this path. An uninitialized directory gives the "No usage data yet." message. Three silent drops occur: the unreadable-project sink (`src/config.ts:1144-1149`), the parse failure in `readConfigFrom` (`src/config.ts:1368-1371`) and the catch-all in `loadReportedStats` (`src/stats.ts:82-83`). The parse failure in `loadLocalConfig` is logged, not silent (`src/config.ts:726`).

Not verified: `resolveAnchors`, `nearestGitEntry`, `readUsageEvents`, `readEvents` and `readableReportsWorktree` were not read. The rest of `showStats` after `src/stats.ts:322` was not read.

### 2b. `teamai status` (the handler that catches `NotInitializedError`)

Chain in order:

1. Action: `program.command('status')` calls `reportNotInitialized(() => status(...))` (`src/index.ts:295`).
2. `reportNotInitialized` (`src/index.ts:66-75`), try at `src/index.ts:70`, catch at `src/index.ts:71-74`. A `NotInitializedError` is logged and sets exit code 1. Other errors are rethrown (`src/index.ts:72`) and reach `reportCommandError` (`src/index.ts:2728`).
3. `status(options)` (`src/status.ts:56`) calls `autoDetectInit(undefined, { dryRun: true })` (`src/status.ts:70`).
4. `autoDetectInit` (`src/config.ts:1535`): `detectProjectConfig` with a sink that records the first unreadable file (`src/config.ts:1538-1540`). If one was recorded it throws `UnreadableProjectConfigError` (`src/config.ts:1542`). That is not a `NotInitializedError`, so it is rethrown at `src/index.ts:72`. When no project config exists it calls `requireInit(options)` (`src/config.ts:1556`).
5. `requireInit` (`src/config.ts:875`): `loadLocalConfig(options)` (`src/config.ts:876`). A null result goes to `throwMissingOrInvalid` (`src/config.ts:878`).
6. `throwMissingOrInvalid` (`src/config.ts:893`): `holdsInstall(configPath)` (`src/config.ts:894`). `holdsInstall` returns false when the file is absent (`src/config.ts:666`). In that case it throws `NotInitializedError('teamai is not initialized. Run \`teamai init\` first.')` (`src/config.ts:895`).
7. The class is `NotInitializedError extends Error` with `name = 'NotInitializedError'` (`src/config.ts:827-829`).

Result: an absent config reaches `reportNotInitialized`, which prints one line and sets exit code 1 (`src/index.ts:73-74`). If the file exists but `holdsInstall` says it is present but unreadable (`src/config.ts:669`), the error is a plain `Error` and is rethrown (`src/index.ts:72`).

Not verified: `status()` after line 70 was not read. `holdsInstall` was read only from `src/config.ts:665-671`.

### 2c. `teamai recall` (the nearest to "learnings")

`teamai recall` calls `recall(query, ...)` (`src/index.ts:1615-1622`), with no `reportNotInitialized` wrapper. A config that cannot be read makes `recall` refuse: it logs `Nothing was searched` and exits 1 (`src/recall.ts:1169-1181`). A missing config does not reach that branch. `recall` has no `NotInitializedError` wrapper.

---

## 3. `release.yml` refusal checks before the build

**Trigger.** The workflow runs on a tag push matching `v*.*.*` (`.github/workflows/release.yml:3-6`). The job is `publish-npm` on `ubuntu-latest` (`.github/workflows/release.yml:9-11`).

**Steps before the build, in order.**

- Checkout with `fetch-depth: 0` (`.github/workflows/release.yml:16-20`). No refusal.
- Setup Node 22 with `registry-url` (`.github/workflows/release.yml:22-27`). No refusal.
- `npm install --global npm@^11.5.1` (`.github/workflows/release.yml:29-30`). No refusal.
- `npm ci --ignore-scripts` (`.github/workflows/release.yml:32-33`). No explicit refusal. A failing install would fail the job, but no condition is written in the file.

**Check 1: version matches tag.** Condition: `PKG_VERSION != TAG_VERSION`, where `TAG_VERSION="${GITHUB_REF_NAME#v}"` (`.github/workflows/release.yml:37-39`). Refusal: prints `Version mismatch: package.json=$PKG_VERSION tag=$TAG_VERSION` (`.github/workflows/release.yml:40`) and exits 1 (`.github/workflows/release.yml:41`). The check runs on the step at `.github/workflows/release.yml:35-42`.

**Check 2: version already published.** Condition: `npm view "${PKG_NAME}@${PKG_VERSION}" version 2>/dev/null` exits 0 (`.github/workflows/release.yml:46-48`). Refusal: prints `ERROR: ${PKG_NAME}@${PKG_VERSION} is already published.` (`.github/workflows/release.yml:49`) and exits 1 (`.github/workflows/release.yml:50`).

Reading of the condition: because the `if` tests only the exit code, any non-zero exit from `npm view` (a 404 for an unpublished version, or a registry error) is treated as "not published", and the job continues. The file does not separate those cases.

**Build.** `npm run build` (`.github/workflows/release.yml:53-54`). No condition.

**Not a refusal before the build.** Dist-tag resolution (`.github/workflows/release.yml:56-82`) and publish (`.github/workflows/release.yml:84-85`) come after the build. Dist-tag resolution falls back to `beta` when the identifier is not a plain word (`.github/workflows/release.yml:70-72`).

**Result.** Two explicit refusals, both before the build: the version mismatch (`:35-42`) and the already-published check (`:44-51`).

Not verified: other workflows (`.github/workflows/ci.yml`) that may gate a tag push before this one was not read. Whether the tagged commit is required to be on `main` is not checked in this file.

---

## 4. Self-improvement proposal file-scope rules

**Prompt rules.** The default workflow `workflows/teamai-self-improvement.yaml` sets these scope rules in its `improve` step:

- Line 17: `deliver: pr`. Line 16: the step runs in `workspace: { team: { branch: "teamai/self-improvement/{{ inputs.scorer }}" } }`. Line 19: `requires: { isolation: sandbox, strict: true }`.
- Line 30: "Change the scorer only when the failures show its rubric is wrong. Never change application code."
- Line 31: "Change only files in the directories teamai pulls, and add no symlink: a file anywhere else fails the whole proposal."
- Line 32: the regression task file is written as `{{ inputs.suite }}/tasks/<id>.yaml`, with `<id>` made of letters, digits, `-` or `_`.
- Line 36: "When the failures share no cause a resource can fix, change nothing: nothing is proposed."

The workflow text is an instruction to the agent. The rules that decide the outcome are in code, as follows.

**Branch and suite constants.** `WORKFLOW = 'teamai-self-improvement'` (`src/self-improvement.ts:30`). `SUITE = 'benchmarks/regressions'` (`src/self-improvement.ts:33`). `BRANCH_PREFIX = 'teamai/self-improvement/'` (`src/self-improvement.ts:36`). `branchOf(scorer)` (`src/self-improvement.ts:39-40`).

**Code rules that refuse a change.** The team-workspace push path is `finishTeamClone` (`src/workflow/place/team.ts:252-300`), called from `src/workflow/place/place.ts:1023` for a `team` place (`src/workflow/place/place.ts:1018`). Before it pushes, it refuses when `unplacedTeamFiles` or `rejectedTeamFiles` reports anything (`src/workflow/place/team.ts:272-279`). The refusal is `push_failed` with the file list, and nothing is pushed (`src/workflow/place/team.ts:274-278`). The rules in `unplacedTeamFiles` are:

- R1, outside the team files directory: a changed file not under `dir` is refused (`src/workflow/place/team.ts:179-181`). The message is `outside ${under}, where the team files are`.
- R2, a placeable top-level directory with a sub-path: `isPlaceableType(top)` and `below.length > 0` are both required (`src/workflow/place/team.ts:184-185`, `src/workflow/place/team.ts:192`). A file at the root, or directly inside a directory teamai does not pull, is refused. `isPlaceableType` is at `src/push-namespaces.ts:59-61`, and the list `PLACEABLE_TYPES` is at `src/push-namespaces.ts:41-56`. The list covers `skills`, `rules`, `agents`, `docs`, `env`, `hooks`, `mcp`, `models`, `claudemd`, `learnings`, `wiki`, `workflows`, `prompts`, `scorers` and `benchmarks`.
- R3, symlink reached through a symlink: `symlinksOf` finds symlinks in the commit (`src/workflow/place/team.ts:141-147`, with `links` at `src/workflow/place/team.ts:175`). A changed file reached through a symlink is refused (`src/workflow/place/team.ts:190-191`).
- R4, symlink: a file with mode `120000` is refused (`src/workflow/place/team.ts:193`). This is the "add no symlink" rule in the prompt.
- R5, submodule: mode `160000` is refused (`src/workflow/place/team.ts:194`).
- R6, benchmark file in no suite: a file under `benchmarks/` must sit under a suite that `suiteDirectories` returns (`src/workflow/place/team.ts:173-174`, `src/workflow/place/team.ts:195-197`). The message says a suite needs a `SUITE.yaml`.
- R7, what pull would reject: `rejectedTeamFiles` compares the team files against the base with `teamFailures` (`src/workflow/place/team.ts:209-224`, the function starts at `src/workflow/place/team.ts:209`). A file that breaks a workflow or scorer is refused.

**Protected paths, a second check.** `deliverPr` refuses a delivered branch whose changes against the run base include a protected path (`src/workflow/pr-delivery.ts:113-127`), and reports `protected_path` (`src/workflow/pr-delivery.ts:338-342`). The list is `protectedPaths` (`src/workflow/worktree.ts:52-62`): `AGENT_PATHS`, `DELIVERY_ONLY_PATHS`, and `AGENTS.md` or `CLAUDE.md` at any depth. `DELIVERY_ONLY_PATHS` covers CI and hook paths (`src/workflow/worktree.ts:45-49`). `AGENT_PATHS` is defined at `src/workflow/worktree.ts:19`.

**Result.** A change outside the team directories, a symlink, a submodule, a root-level file, or a file in a directory teamai does not pull fails `finishTeamClone` before any push (`src/workflow/place/team.ts:272-279`). A change to CI or agent-configuration paths fails `deliverPr` (`src/workflow/pr-delivery.ts:127`). So a file outside the rules fails the whole proposal, because the step fails and nothing is pushed. The prompt rule "never change application code" is enforced only indirectly: R2 refuses a change outside every placeable directory, which is where application code usually sits.

**Gap observed.** The prompt writes `{{ inputs.suite }}/tasks/<id>.yaml` (`workflows/teamai-self-improvement.yaml:32`), and the default suite is `benchmarks/regressions` (`src/self-improvement.ts:33`). R6 refuses a benchmark file not under a suite with a `SUITE.yaml` (`src/workflow/place/team.ts:195-197`). The workflow text does not say to create `SUITE.yaml` (`workflows/teamai-self-improvement.yaml:32-35`). A search of `src/` for code that writes `SUITE.yaml` found only readers and markers (`src/folder-markers.ts:24`, `src/benchmark/suite.ts` and others). Whether a team's `benchmarks/regressions` already has the marker is team repo state, outside this checkout.

Not verified: the self-improvement `plan` step (`teamai digest --json`, `workflows/teamai-self-improvement.yaml:9`) and `SelfImprovement.plan` (`src/self-improvement.ts:217`) were not traced for file scope. The rule that a `teamai/self-improvement/<scorer>` branch is updated by later runs is a branch-name rule (`src/self-improvement.ts:39-40`), not a file-scope rule. The `rejectedTeamFiles` body after line 224 was not read.

---

## 5. `deliver: pr` path, from the step to the pull request

**Chain, in order.**

**A. Validation (parse time).**

- `deliver` must be `pr` or `publish`; any other value fails (`src/workflow/parse.ts:1034`). `deliver: pr` on a read-only step fails (`src/workflow/parse.ts:1035-1036`). The value is kept only when `pr` or `publish` (`src/workflow/parse.ts:1144`).
- `workspace.ts` checks the delivery graph. A `deliver: pr` step that is not a team step records itself as the delivering path (`src/workflow/workspace.ts:254-256`). A workflow step that delivers needs `workspace: new` (`src/workflow/workspace.ts:258-260`). A step with no writing child fails (`src/workflow/workspace.ts:262-264`). A read-only leaf fails (`src/workflow/workspace.ts:266-268`).

**B. The step finishes successfully.**

- Path 1, the engine's own finish: `finishStep` (`src/workflow/engine.ts:1041`). It computes `delivers` for `deliver === 'pr'` (`src/workflow/engine.ts:1061`), calls `deliverableOf(run, state, definition)` (`src/workflow/engine.ts:1062`), and calls `startDelivery(state, settlement, delivery)` when there is a delivery (`src/workflow/engine.ts:1066`).
- Path 2, the agent's report: `reportAttempt` (`src/workflow/engine.ts:3563`). It calls `deliverableOf(run, step, defined, report.changes)` when the outcome is success and the step is `deliver: pr` (`src/workflow/engine.ts:3703`), and calls `startDelivery` (`src/workflow/engine.ts:3714`).
- `deliverableOf` (`src/workflow/workspace.ts:472-484`) picks the branch and head. It returns undefined when the head equals the base (`src/workflow/workspace.ts:484`).
- `startDelivery` (`src/workflow/step-state.ts:452-454`) moves the step to `status: 'delivering'`.

**C. The commit and push of the team branch (before the delivery).** The report reaches `finishPlace` (`src/workflow/protocol.ts:1077`). For a `team` place, `finishPlace` calls `finishTeamClone` (`src/workflow/place/place.ts:1018-1030`). `finishTeamClone` (`src/workflow/place/team.ts:252-300`):

1. Commits with `commitWork(root, 'teamai: <step>', start, run)` (`src/workflow/place/team.ts:257`). `commitWork` stages, runs `git commit` with the identity `TeamAI <teamai@localhost>` (`src/workflow/worktree.ts:1642`), and returns the commit list (`src/workflow/worktree.ts:1622-1652`).
2. Returns with no push when the tree equals the base's tree (`src/workflow/place/team.ts:264-268`) or the commit already equals origin's (`src/workflow/place/team.ts:271`).
3. Runs the file-scope refusal (`src/workflow/place/team.ts:272-279`, see Section 4).
4. Pushes with `--force-with-lease=refs/heads/<branch>:<found>` (`src/workflow/place/team.ts:286`). On failure it reads origin's tip with `ls-remote` (`src/workflow/place/team.ts:289`) and returns `push_failed` (`src/workflow/place/team.ts:292-299`).

For a `writer` place, `finishWriter` calls `commitWork` (`src/workflow/place/place.ts:1054`, `src/workflow/place/writer.ts:211`) and `pushIfOrigin` (`src/workflow/place/writer.ts:215`, defined at `src/workflow/worktree.ts:1662-1690`, push at `src/workflow/worktree.ts:1680`). A writer lease gets the `writer` place (`src/workflow/place/place.ts:527`). Which lease role a `workspace: new` step gets is set in the planner, which this note does not read.

**D. The delivery drain (a later call).**

1. `leaseNext` (`src/workflow/engine.ts:2367`) calls `drainDeliveries` (`src/workflow/engine.ts:2410`).
2. `drainDeliveries` (`src/workflow/engine.ts:2287`) takes the delivery file lock (`src/workflow/engine.ts:2301`). It picks the next job under the run lock with `nextDelivery` (`src/workflow/engine.ts:2307-2311`).
3. `nextDelivery` (`src/workflow/delivery-ledger.ts:46-59`) skips a step that is not `delivering`, a step whose branch is in `waiting`, and a branch a writer holds (`src/workflow/delivery-ledger.ts:59`).
4. For a team checkout, the job takes the sync lock file (`src/workflow/engine.ts:2324`), and when it cannot be taken the drain returns without delivering (`src/workflow/engine.ts:2326`). The lock is released in a `finally` around the call.
5. `deliverPr(job, () => markCreating(...))` (`src/workflow/engine.ts:2330`).
6. `markCreating` (`src/workflow/engine.ts:2254-2276`) refuses when the run is not running or the step is not delivering (`src/workflow/engine.ts:2256-2261`). It returns `busy` when the branch head is not the recorded one or a writer holds it (`src/workflow/engine.ts:2263`). Otherwise it records a `creating` entry (`src/workflow/engine.ts:2264-2270`) and returns `open` (`src/workflow/engine.ts:2272`).
7. The outcome is applied with `completeDelivery` (`src/workflow/delivery-ledger.ts:124-133`).

**E. `deliverPr` (`src/workflow/pr-delivery.ts:89-187`).**

1. Checks both ids are commits (`src/workflow/pr-delivery.ts:90`).
2. Reads origin's tip for the branch with `git ls-remote` (`src/workflow/pr-delivery.ts:91`, `src/workflow/pr-delivery.ts:273-281`, command at `src/workflow/pr-delivery.ts:275`). Unreadable gives `branch_unreadable` (`src/workflow/pr-delivery.ts:93`). Missing gives `branch_missing` (`src/workflow/pr-delivery.ts:95`).
3. Compares origin's tip with the head and the recorded head (`src/workflow/pr-delivery.ts:97-111`): `branch_ahead`, `branch_moved` or `branch_rewritten`.
4. Lists changed files against the base with `git diff --name-only -z base head` (`src/workflow/pr-delivery.ts:284-294`, command at `src/workflow/pr-delivery.ts:289`). Runs `protectedPaths` (`src/workflow/pr-delivery.ts:116`) and refuses `protected_path` (`src/workflow/pr-delivery.ts:127`) or `later_protected_path` (`src/workflow/pr-delivery.ts:124`).
5. Checks each child work branch is contained in origin's tip (`src/workflow/pr-delivery.ts:129-135`, `contains` at `src/workflow/pr-delivery.ts:297-311`, `merge-base --is-ancestor` at `src/workflow/pr-delivery.ts:305`).
6. A reported URL short-circuits the create (`src/workflow/pr-delivery.ts:137`).
7. Finds the origin's provider (`src/workflow/pr-delivery.ts:138-141`, `originOf` at `src/workflow/pr-delivery.ts:245-249`). A checkout with no origin gives `no_provider` (`src/workflow/pr-delivery.ts:140`).
8. Looks up an open request with `findOpen` (`src/workflow/pr-delivery.ts:143-147`, `src/workflow/pr-delivery.ts:255-270`).
9. Re-reads the tip (`src/workflow/pr-delivery.ts:150-154`). A change returns `busy` (`src/workflow/pr-delivery.ts:154`).
10. Calls the gate (`src/workflow/pr-delivery.ts:157-161`). `refused` gives `withdrawn` (`src/workflow/pr-delivery.ts:161`).
11. Calls `provider.createPullRequest` with the title, description and `cwd: os.tmpdir()` (`src/workflow/pr-delivery.ts:164-172`). The GitHub provider calls `ghPrCreate` (`src/providers/github/index.ts:61-71`). The generic git provider throws (`src/providers/git/index.ts:123-126`).
12. Looks up again and keeps only the lookup's URL (`src/workflow/pr-delivery.ts:180-182`). On failure returns `create_unconfirmed` or `create_failed` (`src/workflow/pr-delivery.ts:186`).

**F. Result.** The outcome `{ ok: true, pr }` reaches `completeDelivery`, which records the receipt (`src/workflow/delivery-ledger.ts:133`). The step is then settled with `delivered(state, pr)` (`src/workflow/step-state.ts:457-460`), which records `pr: { url }`.

**Steps directory.** `src/workflow/steps/` holds no delivery logic. The one match for the word "delivery" in `src/workflow/steps/prompt.ts` is about installing tools, not `deliver: pr`: `const delivery = prepared?.install ? ...` (`src/workflow/steps/prompt.ts:472-474`).

**Lines read for this section:** `src/workflow/parse.ts:1030-1037, 1142-1145`; `src/workflow/workspace.ts:250-270, 472-485`; `src/workflow/engine.ts:1041-1070` (partial), `2254-2286`, `2287-2312`, `2324-2330`, `2366-2368`, `2409-2411`, `3562-3564`, `3695-3715`; `src/workflow/delivery-ledger.ts:46-60, 124-140`; `src/workflow/step-state.ts:452-460`; `src/workflow/protocol.ts:1060-1085`; `src/workflow/place/place.ts:1015-1030, 1053-1062`; `src/workflow/place/team.ts:141-149, 150-224, 252-300`; `src/workflow/place/writer.ts:180-222`; `src/workflow/worktree.ts:19, 30-62, 1607-1652, 1654-1695`; `src/workflow/pr-delivery.ts:1-418` (the full file); `src/providers/github/index.ts:61-72`; `src/providers/git/index.ts:123-126`; `src/workflow/steps/prompt.ts:470-474`; `src/index.ts:2726-2728`.

**Not verified.** How `workspace: new` maps to the `writer` or `clone` place (`src/workflow/place/place.ts:1018-1062`) was not traced. The sync lock taken for a team checkout (`src/workflow/engine.ts:2330` region) was read only as a call, not in full. `providerForRemote` (`src/providers/registry.ts`) and `ghPrCreate` were not read, A host with no pull-request provider gets `transport` (`src/providers/registry.ts:243-259`). The `delivered()` settle in `src/workflow/step-state.ts` was read only at 457-460.

---

## Summary of unverified items

- Open: Caller and internals of `resolveDoctorContext`, `buildChecks`, `codexHookTrust`, and the full `notes` builder (Section 1). Searched: the doctor file's function list and the call sites in the command table.
- Answered in Section 2c: a config that cannot be read makes `recall` refuse; a missing config does not reach that branch.
- Open: Whether `ci.yml` gates a tag before `release.yml` runs (Section 3). Searched: none; `ci.yml` was not read.
- Outside this checkout: whether a team's `benchmarks/regressions` has a `SUITE.yaml` marker is team repo state.
- Open: which lease role a `workspace: new` step gets (Section 5). The planner that sets it was not read.
- Open: the GitHub and GitLab providers (`ghPrCreate`) were not read. The transport case is answered in Section 5.
