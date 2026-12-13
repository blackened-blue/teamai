# CLI Core Internal Design
<!-- search-anchor: cli core, teamai command, commander, program, bin.ts, cli.ts, index.ts, preAction, command table, global options, dry-run, reportCommandError -->
> Project: teamai-cli | Version: 0.22.0 (package.json) | Code size: src/index.ts 2,729 lines, 216 root src modules, 164 command registrations | Repository: https://github.com/Tencent/teamai-cli | Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f
> Architecture layer: L1 Entry (C1) | Criticality: P0
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.1 CLI core](./teamai-cli-Technical-Architecture.md#41-cli-core)

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | The `teamai` executable and its command table: parses argv with commander, runs pre-action setup (migration, dry-run, verbose, stderr-only output), dispatches each command to its module, and reports any error as one line with exit 1. |
| **Architecture layer** | L1 Entry → every command is a dynamic import into L2/L3 modules (C2 pull, C3 workflow, C4 dashboard, C5 hooks, C6 providers, C7 codebase knowledge, C8 sessions, C9 tool adapters, C10 runtimes, C12 shared). |
| **Upstream components** | Shell and AI tools that run `teamai …` (process); the hook path re-enters here through `teamai hook-dispatch` (`src/index.ts:1473`); fleet guardian processes run `dist/cli.js` (`src/cli.ts:6-15`).; C4 Dashboard (reverse link from 12); C5 Hooks (reverse link from 10); C6 Git providers (reverse link from 03); C7 Codebase knowledge (reverse link from 06); C9 Tool adapters (reverse link from 04); C12 Shared utilities (reverse link from 01); C13 Dev and verification (reverse link from 11) |
| **Downstream components** | C2 Resource sync (CALL: `src/index.ts:278` `./pull.js`; `src/index.ts:231` `./init.js`), C3 Workflow engine (CALL: `src/index.ts:882` `workflowStart` at `src/workflow-commands.ts:505`), C4 Dashboard (CALL: `src/index.ts:1455` `./dashboard.js`), C5 Hooks (CALL: `src/index.ts:1554` `./hook-dispatch-cli.js`), C7 Codebase knowledge (CALL: `src/import.ts:96` `importCmd` → `src/import-from-repo.ts:144` `runShortcut`), C8 Sessions (CALL: `src/index.ts:1416` `registerSessionFlowCommands`), C12 Shared utilities (CALL: `@teamai/shared/log`, `@teamai/shared/home`); C6 Git providers (reverse link from 03); C9 Tool adapters (reverse link from 04); C10 Runtimes (reverse link from 05); C11 Default resources (reverse link from 02) |
| **Code entry** | `src/bin.ts:33` `import('./cli.js')` → `src/cli.ts:9` `import('./index.js')` → `program` (`src/index.ts:123`) → `program.hook('preAction')` (`:133`) → `program.parseAsync()` (`:2728`) with `reportCommandError` (`:91`) |
| **Core mechanisms** | (1) Two-stage startup: a hook-only fast path runs in `bin.ts` before the CLI bundle loads (`src/bin.ts:13`), and the CLI bundle is a separate file (`src/cli.ts`); (2) one `preAction` hook for every command: stderr-only output for `--json`, attempt-clone home, verbose, dry-run refusal, legacy migration for `init`/`pull`/`push` and queueing commands (`src/index.ts:133-206`); (3) command table built from 164 `.command(` registrations, with conditional registration of session-flow commands (`src/index.ts:1413-1416`) and `pkg` commands (`:428`) |
| **Mutual exclusion** | Migration runs once in `preAction` before the action (`src/index.ts:182`); a failed migration exits 1 and leaves the source intact (`src/index.ts:186-190`, message at `:188`). Concurrent migrations contend on `acquireLock` (`src/migrate.ts:440`), then the queue lock (`:450`). |
| **Data flow** | argv → commander → `preAction` (global options, migration) → action → module (`src/pull.ts`, `src/workflow-commands.ts`, `src/dashboard.ts`, …) → stdout (JSON for `--json` commands) or stderr (logs and errors) |
| **Tech stack** | TypeScript (ESM, tsup bundle, `target: node20`, `tsup.config.ts`), commander `^12.1.0` (`package.json` dependencies), zod `^4.6.7` for config and input parsing, 18 runtime dependencies in total (`package.json`) |
| **Scheduled tasks** | none in the CLI core. The CLI schedules nothing itself; `dashboard` and hooks start their own timers (see those components). |

## 📋 Project Overview
1. Is the `teamai` binary (`package.json` `bin.teamai` → `dist/index.js`, from `src/bin.ts`).
2. Holds the command table: 164 `.command(` registrations in `src/index.ts`, 10 hidden (`grep -c`), plus 11 more from `src/pkg/register-command.ts` (2) and `src/session-flow/` (9). Counted by source grep, not by running commander (see Interface Design).
3. Hosts the local agent (`src/local-agent.ts`), grouped with the CLI as the map records it [I].
4. Routes each command to its owning component; no command logic lives in `index.ts` beyond option wiring and dynamic imports.
5. Owns the cross-command rules that must hold for every command: non-interactive git, type-of-service refusals, dry-run, verbose and stderr-only output.

Position in the architecture: the root of every product call. It loads modules on demand so a short command does not pay for the others.

```
 teamai <argv>
   │
   ▼
 bin.ts ── runLoginDeferredHook / runHookFastPath (hooks only) ── exit
   │ otherwise
   ▼
 cli.ts ── FLEET_GUARDIAN_ENV? ── runFleetGuardian (no command table)
   │ otherwise
   ▼
 index.ts ── program (commander)
   ├── global options (--dry-run, -v)
   ├── preAction: stderr-only, attempt home, verbose, dry-run, migration
   ├── command table: 23 root commands + 21 groups (+ nested)
   └── action → dynamic import → component (C2…C12)
```

## 🏗️ Architecture Design

### Startup files
| File | Role | Anchor |
|---|---|---|
| `src/bin.ts` | Executable: login-deferred hook path, fast path, compile cache, then `cli.js` | `:6` `runLoginDeferredHook`, `:13` `runHookFastPath`, `:20` exit for done, `:30` `enableCompileCache`, `:33` import `cli.js` |
| `src/cli.ts` | Loads `index.js`, or the fleet guardian when `FLEET_GUARDIAN_ENV` is set | `:6` guardian env read, `:9` `import('./index.js')`, `:12` env deleted, `:14` `runFleetGuardian` |
| `src/index.ts` | Command table and root `preAction`; exports `program` for the command table | `:25` `MIGRATION_TRIGGER_COMMANDS`, `:62-63` `require('../package.json')`, `:91` `reportCommandError`, `:104` `notifyWebhook`, `:118` `applyNonInteractiveGitEnv`, `:121` `ignoreTypeOfServiceRefusal`, `:123` `new Command()`, `:130` global options, `:133` `preAction`, `:2709` `export { program }`, `:2711` command-table-only guard, `:2714` `ensureBundledRuntimeOnPath`, `:2728` `parseAsync` |
| `src/global-options.ts` | The two root options and their help | `:6` `GLOBAL_OPTIONS` (`--dry-run`, `-v, --verbose`) |
| `scripts/command-table.ts` | Build-time reader of the command table (documentation generation) | `:3-4` sets `TEAMAI_COMMAND_TABLE_ONLY`, `:7` imports `src/index.js` |

### Command groups (164 registrations)
Counted by script over `src/index.ts`, grouping each `.command(` by its statement head (`program`, or a group variable). Re-checked by walking each statement chain in `src/index.ts`: every `.command(` belongs to exactly one head.

| Group (variable) | Command | Line | Subcommands registered on it |
|---|---|---|---:|
| (root) direct | 23 root-level commands, for example `init` (`:209`), `push` (`:236`), `pull` (`:269`), `status` (`:289`), `list [type]` (`:299`), `doctor` (`:431`), `uninstall` (`:775`), `dashboard` (`:1451`), `contribute` (`:1599`), `review [id]` (`:2159`) | various | 0 (leaf) |
| `skillCmd` | `skill` | `:311` | 4 (`list`, `get`, `path`, `show`) + `excludeCmd` (3, `:361`) |
| `membersCmd` | `members` | `:397` | 1 |
| `rolesCmd` | `roles` | `:445` | 6 |
| `projectsCmd` | `projects` | `:516` | 6 |
| `tagsCmd` | `tags` | `:589` | 5 |
| `sourceCmd` | `source` | `:672` | 8 (includes `add-http` `:700`, hidden `reconcile-plugins` `:722`, hidden `a2a-control` `:730`) |
| `scriptCmd` | `script` | `:786` | 1 |
| `envCmd` | `env` | `:798` | 6 |
| `workflowCmd` | `workflow` | `:877` | 8 (`start` `:882`, `next`, `report`, `respond`, `retry`, `resume`, `publish`, `cancel`) |
| `selfImprovementCmd` | `self-improvement` | `:988` | 1 |
| `benchmarkCmd` | `benchmark` | `:1004` | 4 |
| `scoreCmd` | `score` | `:1049` | 9 |
| `hooksCmd` | `hooks` | `:1167` | 3 (`list`, `inject`, `remove`) |
| `mcpCmd` | `mcp` | `:1203` | 3 |
| `webhookCmd` | `webhook` | `:1238` | 2 |
| `modelsCmd` | `models` | `:1289` | 6 |
| `sessionCmd` | `session` | `:1391` | 1 (`save`), plus 9 session-flow commands when gated (`:1416`) |
| `recallCmd` | `recall` | `:1614` | 5, plus `maintenanceCmd` (`:2280`, 8 subcommands) |
| `importCommand` | `import` | `:1667` | 16 (`stage`, `publish`, `finish-item`, `finish`, `scan-rules`, …) |
| `codebaseCommand` | `codebase` | `:1947` | 8 |
| `ciCmd` | `ci` | `:2186` | 4 |

Hidden commands: 10 (`grep -c "hidden: true"` on `src/index.ts`): `reconcile-plugins`, `a2a-control`, `track`, `track-slash`, `dashboard-report`, `hook-dispatch`, `contribute-check`, `todowrite-hint`, `mr-hint`, `deep-enrich`.

Other modules add commands: `pkg` registers `packages [target]` and `install [target]` (`src/pkg/register-command.ts:41`, `:50`, called at `src/index.ts:428`); `session-flow` registers 9 commands under `session` via `registerSessionFlowCommands(sessionCmd)` (`src/session-flow/session-cmd.ts:322`, `session-migrate-cmd.ts:696`) only when argv includes `session` or in command-table mode (`src/session-flow/register-gate.ts:6-8`, call at `src/index.ts:1416`).

### Business rules
- **BR-01** Only `init`, `pull`, `push`, and queueing commands migrate a legacy `<repo>/.teamai/` on first run (`src/index.ts:25`, `:58-60`). `contribute` queues learnings unless `--scope user`, and `import --from-mr` queues unless `--output` is set (`:35-47`).
- **BR-02** `hook-dispatch` never migrates (`src/index.ts:168`).
- **BR-03** A `--dry-run` on a command without a preview is refused with exit 1 (`src/index.ts:157-158`, `dryRunRefusal` in `src/dry-run-guard.ts`).
- **BR-04** `--json` sends all logs to stderr (`src/index.ts:138`), so stdout holds only the JSON.
- **BR-05** `--verbose` enables verbose logging (`src/index.ts:151`).
- **BR-06** Every command error leaves as one stderr line with exit code 1; the stack goes to `debug.log` (`src/index.ts:91-98`, `:2728`).
- **BR-07** No git child may stop for a credential: `applyNonInteractiveGitEnv()` runs before any command (`src/index.ts:118`; rules in `src/utils/git-env.ts`).
- **BR-08** A fetch that the server resets fails that request only (`src/index.ts:121`, `ignoreTypeOfServiceRefusal`).
- **BR-09** A fleet guardian process loads no command table; it runs `runFleetGuardian` and exits (`src/cli.ts:6-15`).
- **BR-10** A command that needs a team prints `NotInitializedError`'s message as one line and sets exit 1 (`src/index.ts:66-79`, `reportNotInitialized`).
- **BR-11** A learning queued in a linked worktree blocks an `init` project or a queueing command until the queue moves; the command exits 1 (`src/index.ts:199-203`, `queueKeptInCheckout`).

## 📊 Data Model
No database. The CLI's data is the files of its component modules; the CLI core itself defines option schemas only. Option types: `GlobalOptions`, `LocalConfig` (`src/index.ts:8` imports them from `./types.js`).

```
argv (commander)
  global: --dry-run (→ TEAMAI_DRY_RUN=1, src/index.ts:2720), -v/--verbose
  per command: options declared with .option/.addOption (for example init: --repo, --http, --provider, --scope (default workspace, :218), --agent, --force)
```

## 🔌 Interface Design

### Command-line interface (type NONE; summarized by group)
The CLI is invoked by a process, not reached by HTTP, MQ or RPC, so it is classified NONE. Every group is listed above with its line; the full option list is the `--help` output of each command (`src/index.ts`), not copied here.

| ID | Surface | Count | Anchor |
|---|---|---:|---|
| IF-01 | Root global options `--dry-run`, `-v, --verbose` | 2 | `src/global-options.ts:6-9`, `src/index.ts:130-131` |
| IF-02 | Root direct commands | 23 | `src/index.ts` (statements headed by `program`) |
| IF-03 | `skill` group | 4 | `src/index.ts:311-395` |
| IF-04 | `skill exclude` subgroup | 3 | `src/index.ts:361-395` |
| IF-05 | `members` group | 1 | `src/index.ts:397-412` |
| IF-06 | `roles` group | 6 | `src/index.ts:445-515` |
| IF-07 | `projects` group | 6 | `src/index.ts:516-588` |
| IF-08 | `tags` group | 5 | `src/index.ts:589-671` |
| IF-09 | `source` group | 8 | `src/index.ts:672-785` |
| IF-10 | `script` group | 1 | `src/index.ts:786-797` |
| IF-11 | `env` group | 6 | `src/index.ts:798-876` |
| IF-12 | `workflow` group | 8 | `src/index.ts:877-988` |
| IF-13 | `self-improvement` group | 1 | `src/index.ts:988-1003` |
| IF-14 | `benchmark` group | 4 | `src/index.ts:1004-1048` |
| IF-15 | `score` group | 9 | `src/index.ts:1049-1166` |
| IF-16 | `hooks` group | 3 | `src/index.ts:1167-1202` |
| IF-17 | `mcp` group | 3 | `src/index.ts:1203-1237` |
| IF-18 | `webhook` group | 2 | `src/index.ts:1238-1288` |
| IF-19 | `models` group | 6 | `src/index.ts:1289-1390` |
| IF-20 | `session` group (its own command plus session-flow when gated) | 1 + 9 | `src/index.ts:1391-1416` |
| IF-21 | `recall` group | 5 | `src/index.ts:1614-1666` |
| IF-22 | `recall maintenance` subgroup | 8 | `src/index.ts:2280-2400` |
| IF-23 | `import` group | 16 | `src/index.ts:1667-1946` |
| IF-24 | `codebase` group | 8 | `src/index.ts:1947-2185` |
| IF-25 | `ci` group | 4 | `src/index.ts:2186-2244` |
| IF-26 | `pkg` commands (`packages`, `install`) | 2 | `src/pkg/register-command.ts:41`, `:50` |

Totals: 164 registrations in `src/index.ts` (`grep -c '\.command('`), 44 on the root program (23 leaves and 21 group heads), 120 nested (118 subcommands and the `exclude` and `maintenance` heads), 10 hidden. The architecture map gave 68 and 96 for the root and nested split; that split does not reproduce from the source, and the counts above are the ones the grep gave. The count was not checked against commander at runtime.

### Error codes
None are defined. Errors are one stderr line and exit 1 (`src/index.ts:91-98`). `NotInitializedError` (`src/config.ts`) is printed through `reportNotInitialized` (`src/index.ts:66-79`).

### Internal interfaces
- `reportCommandError(cause: unknown): Promise<void>` (`src/index.ts:91`)
- `notifyWebhook(event: 'push' | 'pull')` (`src/index.ts:104`), best-effort, never fails the command
- `runLoginDeferredHook(argv, options)` and `runHookFastPath(argv, options)` (`src/hook-fast-path.ts:261`, `:231`) return `'done'`, `'full'` or an exit status

## ⚙️ Core Flows

### Flow A: process start for a normal command
1. `bin.ts:6` runs the login-deferred hook path; it returns `null` for any non-hook command.
2. `bin.ts:13` runs the hook fast path; for non-hook argv it returns `full` and `bin.ts` continues.
3. `bin.ts:30` enables the V8 compile cache where Node 22.1+ provides it; `bin.ts:33` imports `cli.js`.
4. `cli.ts:9` imports `index.js` when `FLEET_GUARDIAN_ENV` is unset (`cli.ts:6-8`).
5. `index.ts` runs `applyNonInteractiveGitEnv()` (`:118`), `ignoreTypeOfServiceRefusal()` (`:121`), builds `program` (`:123`) and its options (`:125-131`), and registers commands.
6. `program.parseAsync()` (`:2728`) runs `preAction` (`:133`), then the action, and `reportCommandError` catches any rejection (`:2728`).

### Flow B: `teamai pull`
1. `src/index.ts:269` `.command('pull')`.
2. `src/index.ts:278` dynamic import of `./pull.js`.
3. `src/index.ts:283` `pull({...globalOpts, ...cmdOpts, interactive: !cmdOpts.silent}, outcome)`.
4. `src/pull.ts:3777` `pull()` runs the resource types through `getHandler(type)` (`src/pull.ts:760`, `src/resources/index.ts:36`).
5. Pull also injects builtin hooks (`src/pull.ts:3733`), which belongs to C5.

### Flow C: `teamai init <repo>`
1. `src/index.ts:209` `.command('init')`, option wiring `:210-230`.
2. `src/index.ts:231` imports `./init.js` and `:232` calls `init(...)`.
3. `src/init.ts:2073` `init()` runs; the "Cloning team repo" spinner is at `src/init.ts:2459`, and the clone is `provider.cloneRepo` (`src/init.ts:2466`). init installs hooks at Step 5 through `reconcileHooksForInit` (`src/init.ts:1162`); its `reconcileHooks` calls (`:391`, `:436`) remove them.

### Flow D: `teamai workflow start <name>`
1. `src/index.ts:882` `.command('start <name>')`; the action calls `workflowStart` (`src/workflow-commands.ts:505`, called at `src/index.ts:897`).
2. `startDriven` is called at `src/workflow-commands.ts:676` and defined at `:685`.
3. `withPassScoring` (`src/workflow-commands.ts:191`) calls `runLocalDriver` at `:208`.
4. `startDriven` reaches it through `driveHere` (`src/workflow-commands.ts:748`).
5. `runLocalDriver` is `src/workflow/drivers/local/local-driver.ts:491`.

### Flow E: `teamai import --dir <path>`
1. `src/index.ts:1668` `.command('import')`; `:1717-1718` imports and calls `importCmd`.
2. `src/import.ts:96` `importCmd`; the `--dir` branch is at `src/import.ts:243`.
3. `src/import-from-repo.ts:144` `runShortcut({ workflow: 'teamai-import-from-repo', ... })`.
4. `src/workflow-commands.ts:816` `runShortcut` starts the default workflow on the configured driver.

### Flow F: `teamai dashboard`
1. `src/index.ts:1451` `.command('dashboard')`; default port `3721` at `:1453`.
2. `src/index.ts:1455` imports `startDashboard` and `:1456` parses the port.
3. `src/dashboard.ts:52` `startDashboard`, which binds `127.0.0.1` (`:1036`). See the Dashboard component.

## 🔧 Configuration
| ID | Item | Default | Description | Impact scope | Anchor |
|---|---|---|---|---|---|
| CF-01 | `--dry-run` | off | Preview mode; a command with no preview exits 1; sets `TEAMAI_DRY_RUN=1` for children | every command | `src/global-options.ts:6-9`, `src/index.ts:2720` |
| CF-02 | `-v, --verbose` | off | Verbose logging via `setVerbose` | every command | `src/index.ts:151` |
| CF-03 | `TEAMAI_COMMAND_TABLE_ONLY` | unset | Loads `program` without running the CLI, for the command reference | docs generation | `src/index.ts:2711`, `scripts/command-table.ts:3-4` |
| CF-04 | `MIGRATION_TRIGGER_COMMANDS` | `init`, `pull`, `push` | Commands that migrate a legacy checkout (plus queueing commands) | migration | `src/index.ts:25` |
| CF-05 | `init --scope` | `workspace` | `workspace` (`<cwd>/.teamai`) or `user` (`~/.teamai`); `project` is the older name | where init installs | `src/index.ts:218` |
| CF-06 | `FLEET_GUARDIAN_ENV` | unset | When set, `cli.js` runs the fleet guardian, not the command table | fleet step guardians | `src/cli.ts:6`, `src/workflow/fleet/guardian-mode.ts` |
| CF-07 | `dashboard --port` | 3721 | Port for the dashboard | dashboard command | `src/index.ts:1453`, `src/types.ts:2467` |
| CF-08 | Package `bin` | `teamai` → `dist/index.js` | The executable name and entry | install and link | `package.json` (`bin`), `tsup.config.ts:52-61` |

Environment values are read at process start. `TEAMAI_DRY_RUN` is set by the CLI itself for its children (`src/index.ts:2720`).

## 📈 Monitoring and Alerting
- **Debug log**: `log.debug` always appends to `~/.teamai/debug.log` (`src/index.ts:88`); a command error's stack goes there (`src/index.ts:96`).
- **Verbose**: `-v` / `--verbose` sets `setVerbose(true)` (`src/index.ts:151`).
- **Startup failure**: "Current working directory is unavailable" (`src/index.ts:175`).
- No metrics and no alerting in the CLI core.

## 🐛 Common Issues and Troubleshooting
1. **`Auto-migration failed` at startup.** The source `.teamai` data is unchanged; run the command again (`src/index.ts:188-189`).
2. **`--dry-run` refused.** The command has no preview; run it without the flag or use one that has a preview (`src/index.ts:157-158`).
3. **`teamai session <x>` is "unknown command".** The session-flow commands register only when argv includes `session` (`src/session-flow/register-gate.ts:6-8`, `src/index.ts:1413-1416`).
4. **A `--json` command prints a log line on stdout.** Logs go to stderr under `--json` (`src/index.ts:138`); a stdout line means a log written with `console.log`, not `log`.
5. **Command prints "not initialized" and exits 1.** The command needs a team; run `teamai init` (`src/index.ts:66-79`).
6. **Init or queueing command refuses in a linked worktree.** The queue of learnings is in this checkout; move it first (`src/index.ts:199-203`).
7. **`command not found` for a hidden command.** Hidden commands (10 listed above) are not in `--help`; they are internal (hooks, dashboard reporter, tracking).

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version, component C1 (CLI core), 164 command registrations counted from source.

> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (main)
