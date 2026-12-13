# Deep branches, round 18
<!-- search-anchor: Deep branches, round 18, src/migrate.ts, src/hook-dispatch.ts, src/workflow/engine.ts, src/init.ts, src/hook-dispatch-cli.ts, src/config.ts, src/index.ts, src/types.ts, src/utils/partition.ts, src/bootstrap.ts, dataHome, admitStart, withInputDefaults, startRun, matchedFor, allSettled, mergeHookOutputs, spawnBackground, resolveProjectDataHome, planSelfBootstrap, planMigration, runMigration -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: workflow input defaults and mismatch refusal, concurrent hook handlers, project config location with partitioned data home, migration trigger |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f. Read and grep only. Paths are relative to the repository root. Every cited line was either opened with a read or matched by a grep that printed its line number in this round. Anything not traced names the search that was done.

Items: 1 workflow input defaults, 2 concurrency of matched hook handlers, 3 project config location when the data home is partitioned, 4 the migration trigger for an existing install.

## 1. Workflow input defaults (withInputDefaults and inputsMismatch)

**Rule.** A workflow may declare `defaults.inputs`. Each default fills a declared input the caller leaves out. The defaults are merged under the given values, so a given value wins, including `null`. The merged object is then checked against the declared inputs. After defaults, every declared input must be present.

**What each function does.**
- `withInputDefaults` returns `{ ...definition.defaults?.inputs, ...inputs }` when `inputs` is a record, and `undefined` otherwise (`src/workflow/engine.ts:1441-1443`, the return at 1442). Its doc comment is at `src/workflow/engine.ts:1437-1439`.
- `isRecord` is the guard it uses: a non-null object that is not an array (`src/workflow/expression.ts:738-740`).
- `inputsMismatch` (`src/workflow/engine.ts:1447-1456`) runs four checks in order:
  1. A value that is not a record is refused with `inputs must be a JSON object` (`src/workflow/engine.ts:1448`).
  2. The object is checked against the declared fields with `outputMismatch({ type: 'object', fields: declared ?? {} }, inputs, 'inputs')` (`src/workflow/engine.ts:1449`, returned at 1451).
  3. The field check (`src/workflow/output.ts:49-60`) refuses a declared field that is absent with `inputs.<field> is missing` (`src/workflow/output.ts:54`).
  4. Any key that is not declared is refused (`src/workflow/engine.ts:1453`), with the message `inputs.<key> is not an input workflow "<name>" declares` (`src/workflow/engine.ts:1455`). The comment at 1452 says the shorthand allows extra object keys, so this check is needed.

**When defaults are applied.** Both start paths apply the defaults first and then run the mismatch check.
- Start of a run. The protocol passes `inputs ?? {}` to `startRun` (`src/workflow/protocol.ts:990`), so an omitted `--inputs` is an empty object. `startRun` (`src/workflow/engine.ts:1534`) calls `admitStart` (signature at `src/workflow/engine.ts:1481`). `admitStart` computes `given` (`src/workflow/engine.ts:1498`), checks it (1499), and refuses with `error('invalid_inputs', mismatch)` (`src/workflow/engine.ts:1501`). When the workflow declares inputs, the run stores `given`, so the defaults are persisted in the run (`src/workflow/engine.ts:1518`).
- A child workflow started by a step. `childInputs` (`src/workflow/engine.ts:986`) renders the step's `with`, computes `given` (`src/workflow/engine.ts:992`), checks it (993), and refuses with `step "<id>" with does not fit workflow "<name>": <mismatch>` and code `invalid_inputs` (`src/workflow/engine.ts:995`). It also runs `itemLimitMismatch` on `given` (`src/workflow/engine.ts:996-998`). It returns `given` as the child's inputs only when the child declares inputs (`src/workflow/engine.ts:1001`).

**Defaults are checked when the workflow is parsed.** `parseDefaults` hands `inputs` to `parseDefaultInputs` (`src/workflow/parse.ts:1668`). That function refuses, at parse time, a default for a key the workflow does not declare, with `defaults.inputs.<name> is not an input this workflow declares in inputs`, and refuses a value that does not fit its declared type (`src/workflow/parse.ts:1621`, the checks at 1639 and 1641). So an undeclared default never reaches the runtime extra-key check. The tree check `withMismatch` (`src/workflow/cache.ts:793`) counts a declared input that has a default as satisfied when a child step's `with` leaves it out.

**Result.**
- A declared input with no default and no given value is refused as `inputs.<field> is missing`.
- A workflow with no declared inputs refuses any non-empty object. With `declared` undefined, every key is "not declared" (`src/workflow/engine.ts:1453`). This follows from the code; no test was read for it.
- The CLI help states the same rule: "Every declared input is required, except one the workflow's defaults.inputs gives a value" (`src/index.ts:892`). The engine comment at `src/workflow/engine.ts:1445` says the same.

**Not verified.**
- The stored inputs of a run that declares no inputs: `src/workflow/engine.ts:1518` stores `undefined` there. A resumed run does not re-derive its inputs: `resumeRun` reads the stored run (`src/workflow/handoff.ts:991`) and never calls `withInputDefaults`. Inputs are admitted once, at a start, through `admitStart` (`src/workflow/engine.ts:1481`), which `src/workflow-commands.ts:658` and the start path at `src/workflow/engine.ts:1541` call.

## 2. Matched hook handlers run concurrently

**Rule.** Within one dispatch pass, all matched handlers start in one `map` and are awaited together with `Promise.allSettled`. Each handler has its own timeout. Output and errors are collected after every handler has settled, in registration order. One handler's failure does not stop the others.

**Matching and mode.**
- `matchedFor` keeps the handlers whose event and matcher equal the dispatched ones (`src/hook-dispatch.ts:207-208`). The routing rules are in the doc comment at `src/hook-dispatch.ts:201-205`.
- `mode` narrows the set. `foreground` keeps handlers that are not background, `background` keeps the ones that are, and `all` keeps everything (`src/hook-dispatch.ts:219-225`).

**Concurrency.**
- The comment at `src/hook-dispatch.ts:227` says the handlers run concurrently. The one await is `Promise.allSettled(matched.map(...))` (`src/hook-dispatch.ts:231`). The map callback calls `reg.handler.execute` for each handler (`src/hook-dispatch.ts:240`), so all handlers start before any of them settles. This follows from the code.
- The timeout is `reg.timeoutMs ?? DEFAULT_TIMEOUT_MS` (`src/hook-dispatch.ts:233`). `DEFAULT_TIMEOUT_MS` is 60 seconds (`src/hook-dispatch.ts:125`).
- `withTimeout` (`src/hook-dispatch.ts:185-196`) rejects the wrapper with `Handler "<name>" exceeded timeout of <ms>ms` (`src/hook-dispatch.ts:187-189`). It clears the timer when the handler settles (191-194).
- `execute` receives only `(stdin, tool, localConfig)` (`src/hook-dispatch.ts:240`) and no abort signal. The code has no cancel path, so a timed-out handler's own promise keeps running in the process. This follows from the code.

**Per-handler outcome.**
- A value that parses as a skip marker becomes `null` and is recorded as `skipped` (`src/hook-dispatch.ts:242-245`).
- A rejection is recorded as `timeout` when the message matches `exceeded timeout`, otherwise `failed` (`src/hook-dispatch.ts:250`). It is then rethrown (`src/hook-dispatch.ts:251`), so `allSettled` reports it as rejected.
- Timings are logged at debug, slowest first (`src/hook-dispatch.ts:262-271`). The comment at 257-261 says concurrent handlers make `total` a floor, not a sum.

**Collection.**
- The loop at `src/hook-dispatch.ts:277-288` walks `settled` by index. Each index matches `matched[i]`, because `allSettled` keeps input order.
- Rejections go to `errors` with the handler name (`src/hook-dispatch.ts:281-285`).
- Fulfilled non-null values go to `outputs` (`src/hook-dispatch.ts:286-287`). Their order is the registration order of `matched`, which `matchedFor` keeps from `config.handlers`.
- The outputs are merged with `mergeHookOutputs` (`src/hook-dispatch.ts:291`). It returns `null` for no outputs (`src/hook-dispatch.ts:137`) and returns a single output unchanged (`src/hook-dispatch.ts:139`). The Codex team-hook path calls it too, on the stdout of each run that exited 0 with output (`src/codex-team-hooks.ts:331-332`).
- `DispatchResult` carries `output` and `errors` (`src/hook-dispatch.ts:97-102`).

**Who calls it.** `runDispatch` (`src/hook-dispatch-cli.ts:431-445`) calls `dispatcher.dispatch` (`src/hook-dispatch-cli.ts:439`). It logs each error at debug (`src/hook-dispatch-cli.ts:441-443`) and returns `result.output` (`src/hook-dispatch-cli.ts:445`). Errors are never written to STDOUT.

**Two passes.**
- The detached child handles the background pass. It runs when `bgOnly` is set (`src/hook-dispatch-cli.ts:630-632`). It calls `runDispatch(..., 'background')` (`src/hook-dispatch-cli.ts:646`) and returns (`src/hook-dispatch-cli.ts:648`).
- The parent starts the background pass first. It checks `dispatcher.hasBackground` (`src/hook-dispatch-cli.ts:673`) and calls `spawnBackground` (`src/hook-dispatch-cli.ts:684`). It then runs the foreground pass (`src/hook-dispatch-cli.ts:687`) and awaits the spawn promise (`src/hook-dispatch-cli.ts:705`).
- So the two passes run in separate processes, at the same time. Within each pass, the handlers run concurrently.

**Not verified.**
- `spawnBackground` (`src/hook-dispatch-cli.ts:48-65`) resolves after the launch, not when the child exits. The WMI launch returns once it has started the child. The plain spawn (`:66-...`) resolves when the payload is flushed to the child's stdin, then unrefs the child (`:88`).
- `mergeHookOutputs` (`src/hook-dispatch.ts:136-179`) returns null for no output and the output itself for one. It parses each output as a JSON object, and if any fails it returns the first output. It joins the `followup_message` values with newlines when all are strings; otherwise it joins the `additionalContext` values when the event names agree (at most one); otherwise it returns the first output (`:179`).

## 3. Project config location when the data home is partitioned

**Rule.** For project scope, the config and the other machine files sit under `getDataHome(config)`. That function returns `config.dataHome` when it is set. A new or migrated install sets it to the per-project partition. Otherwise it falls back to the legacy directory.

**Paths.**
- Partition: `~/.teamai/projects/<projectSlug(repoAnchor)>`. `projectDataHome` builds it from the user home (`src/utils/partition.ts:274-275`). The partition is keyed on the repo anchor, not the checkout.
- `resolvePartitionDir` returns the partition that holds the data (`src/utils/partition.ts:322`). It first adopts a partition still under an older name by renaming it, so the returned directory is the one that holds the data.
- Legacy project scope: `<projectRoot>/.teamai` (`src/types.ts:3971`). Legacy user scope: `~/.teamai` (`src/types.ts:3974`).
- Non-git project: `resolveProjectDataHome` returns `<projectRoot>/.teamai` (`src/config.ts:1084`).

**The rule in code.**
- `getDataHome` (`src/types.ts:3876-3884`) returns `localConfig.dataHome` when it is set (`src/types.ts:3881`). Otherwise it returns `getTeamaiHome(scope, projectRoot)` (`src/types.ts:3883`).
- The config file is `<dataHome>/config.yaml` (`src/config.ts:1001-1002`), written by `saveLocalConfigForScope` (`src/config.ts:996-1003`).
- For a partition, the anchor reverse-lookup file is written next to the config, under the condition at `src/config.ts:1010-1014`.

**Where a partition is chosen.** `resolveProjectDataHome` (`src/config.ts:1079-1084`) resolves the partition through the git anchors. Its callers are:
- `initHttp` (starts at `src/init.ts:936`). It reuses an existing `dataHome` or else resolves one (`src/init.ts:1004`). For project scope it sets `localConfig.dataHome = teamaiHome` (`src/init.ts:1070`).
- `initSelfMode` (starts at `src/init.ts:1565`). It resolves `partitionHome` (`src/init.ts:1619`) and writes it as `dataHome` (`src/init.ts:1791`).
- `init` (starts at `src/init.ts:2073`). It reuses or resolves the partition (`src/init.ts:2142`), sets `dataHome` on the next and previous config (`src/init.ts:2295`, `src/init.ts:2359`), and sets it on the project local config (`src/init.ts:2875`).
- The self-mode bootstrap resolves the partition in `findPendingBootstrap` (`src/bootstrap.ts:83-84`) and attaches it as `dataHome` in `planSelfBootstrap` (`src/bootstrap.ts:190`).
- The migration resolves the same partition (`src/migrate.ts:213`). Item 4 covers what it moves.

**Which config is read.** `findProjectConfig` (`src/config.ts:1193`) orders the reads when git anchors exist:
1. The partition config is read first and is authoritative (`src/config.ts:1222-1223`).
2. If the partition has no config, a self-heal step runs and reads back from the partition (`src/config.ts:1232`).
3. Otherwise the legacy `<workspaceRoot>/.teamai/config.yaml` is read (`src/config.ts:1237`).

The comment at `src/config.ts:1213-1217` says a working-tree `.teamai/teamai.yaml` must never override the partition config.

**Stale comment.** The doc comment at `src/types.ts:3877-3880` says that "no caller attaches dataHome yet", so the partition redirect is "switched on in P1-2B". That is out of date. `init` and the self-mode bootstrap (`planSelfBootstrap`) attach `dataHome` today (`src/init.ts:1070`, `src/init.ts:1791`, `src/init.ts:2875`, `src/bootstrap.ts:190`). The code is correct and the comment is wrong. The one-sentence statement at `src/types.ts:3870-3874` ("A later phase (P1) redirects ...") is also out of date for the same reason.

**Not verified.**
- `selfHealAndReadPartition` (`src/config.ts:1292-1311`), called at `src/config.ts:1226-1232`, returns null when self-heal is off or the bootstrap does not return `bootstrapped`, or throws. A dry run previews the heal. Otherwise it reads the partition config (`:1311`).
- `writeAnchorFile` (`src/utils/partition.ts:459-462`) creates the partition directory recursively and writes `anchor` with the anchor and a newline, as UTF-8. `readAnchorFile` reads it back trimmed, or null.

## 4. The migration trigger for an existing install

**Trigger.** Migration runs from a `preAction` hook in `src/index.ts`. It runs only for the commands listed below.
- `MIGRATION_TRIGGER_COMMANDS` is `init`, `pull` and `push` (`src/index.ts:25`).
- `queuesLearnings` adds `contribute` when its scope is not `user`, and `import` when it has `--from-mr` and no `--output` (`src/index.ts:35`). The doc comment at `src/index.ts:27-34` gives the reason (issue #808).
- `triggersMigration` is the union of the two (`src/index.ts:58-59`).
- Hook subcommands return before the check (`src/index.ts:168`). Otherwise the hook returns when the command does not trigger migration (`src/index.ts:170`).
- The hook calls `maybeMigrate({ dryRun })` at `src/index.ts:182`; line 178 imports it. A failure logs the message and exits with code 1 (`src/index.ts:188-190`). The comment at `src/index.ts:165` says read-only commands use the double-read fallback instead.

**Plan.** `maybeMigrate` (`src/migrate.ts:578-586`) calls `planMigration` (`src/migrate.ts:579`). If a plan exists it calls `runMigration` (`src/migrate.ts:581`). Otherwise, outside a dry run, it settles an orphan queue (`src/migrate.ts:583`, function at 594).

`planMigration` (`src/migrate.ts:201`) returns `null` (skip) for the following cases:
- No git anchors (`src/migrate.ts:202-204`).
- No legacy or partition config to gate on (`src/migrate.ts:224-226`).
- Scope is not `project` (`src/migrate.ts:249`). User data never lives under `.teamai/`.

Then it branches on the kind of install:
- **Self mode** (`src/migrate.ts:258`). A plan is made when any legacy self entry exists (`src/migrate.ts:259`, `src/migrate.ts:261`). It is skipped when the partition config cannot be read (`src/migrate.ts:264` and the branch after it). It returns mode `self` (`src/migrate.ts:276`).
- **Git or http.** The legacy `config.yaml` must exist (`src/migrate.ts:282`). If the partition is built, the plan is `superseded` when the partition is self mode and the legacy directory holds self knowledge (`src/migrate.ts:290`, `src/migrate.ts:295`). Otherwise it is `retire-only` (`src/migrate.ts:298`). A partition directory without a config skips the plan (`src/migrate.ts:306`). Otherwise the plan is `full` (`src/migrate.ts:312`).

**What is migrated.**
- **Full (git and http).** `runMigration` (`src/migrate.ts:391`) copies the legacy `<workspaceRoot>/.teamai` into a staging directory with `copyRegularTree`, skipping the entries that `isSkippedEntry` names (`src/migrate.ts:518`, `src/migrate.ts:70-72`). It verifies the staged copy (`src/migrate.ts:530`). It rebases the paths in the staged `config.yaml` that point into the legacy directory (`src/migrate.ts:537`). It renames the staging directory onto the partition (`src/migrate.ts:544`) and writes the anchor file (`src/migrate.ts:547`). It retires the legacy directory to a backup (`src/migrate.ts:554`), logs success (`src/migrate.ts:555`), and tells the member where the backup is (`src/migrate.ts:557`).
- **Retire-only and superseded.** Nothing is copied. The legacy directory is retired (`src/migrate.ts:482`, `src/migrate.ts:500`). For `superseded` the call goes to `retireSupersededInstall` (`src/migrate.ts:472`, defined at `src/migrate.ts:837`).
- **Self.** `migrateSelfA1` (`src/migrate.ts:926`, called at `src/migrate.ts:468`) does three things:
  - It deletes the stale `search-index.json` (`src/migrate.ts:931`, constant at 139).
  - It relocates the A1 entries (`src/migrate.ts:125-132`: `state.json`, `env.local`, `env.sh`, `managed-mcp.json`, `workspaces`, and `config.yaml` last), in the loop at `src/migrate.ts:934`.
  - It moves the queue `pending-learnings` file by file through `drainLegacyQueue` (`src/migrate.ts:1072`, called at 1021 and 1026; constant at 147). The team knowledge stays in the repo.
- `pending-learnings/` is not in the skip set. The comment at `src/migrate.ts:74-76` says it must travel with the partition.

- `retireLegacy` (`src/migrate.ts:790`) throws an `Error` when `holdsSelfKnowledge` finds self-mode team knowledge (`src/migrate.ts:791-798`), so the rename never runs. Otherwise it marks the env scope pending, writes a `.gitignore` that ignores everything into the directory, and renames it with `fse.rename` to the first free `<legacy>.bak` (`:809`).

**Not verified.**
- `SKIP_ENTRIES` (`src/migrate.ts:40-51`) holds the disposable worktree directory names and the three lock file names. `LOCK_ARTIFACT` (`:64-67`) matches a lock file's transient siblings: its `.<uuid>.tmp`, its `.sentinel` with its `.steal-<uuid>` claims, its `.reclaim-<uuid>`, and its `.new-<uuid>`. `isSkippedEntry` (`:70-72`) is true for either.
- The partition-unreadable branch of self mode (between `src/migrate.ts:264` and `src/migrate.ts:276`). Its message and return were seen in a read without line numbers, so the exact line is not cited.
