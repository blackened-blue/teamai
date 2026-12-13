# Hooks Internal Design
<!-- search-anchor: hooks, hook-dispatch, hook-fast-path, hookDispatchCli, buildHandlerRegistry, createDispatcher, session-start, post-tool-use, hooks.yaml, HOOK.yaml, builtin hooks, team hooks, reconcileHooks, injectHooksToAllTools, detached background child -->
> Project: teamai-cli | Version: 0.22.0 (package.json) | Code size: hook-handlers.ts 1,485 lines, hooks.ts 5,727, hook-dispatch-cli.ts 712, hook-fast-path.ts 392, builtin-hooks.ts 798 | Repository: https://github.com/Tencent/teamai-cli | Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f
> Architecture layer: L1 Entry (C5) | Criticality: P1
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.5 Hooks](./teamai-cli-Technical-Architecture.md#45-hooks)

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | Runs the callbacks an AI tool fires (`teamai hook-dispatch <event> --tool <tool>`) as handler passes, and installs those hook entries into each tool's own config file. |
| **Architecture layer** | L1 Entry → invoked by tool hosts and git; installed and removed by C2 pull, `teamai hooks`, init and uninstall. |
| **Upstream components** | AI coding tool hosts (process, stdin JSON payload), git hooks via `--tool git` (process, arguments), C2 Resource sync (CALL: `src/pull.ts:3733` `injectHooksToAllTools`, `src/pull.ts:4813` `reconcileTeamHooksForConfig`); C1 CLI core (reverse link from 13) |
| **Downstream components** | C2 Resource sync (CALL: `src/hook-handlers.ts:148` dynamic import of `./pull.js`), C3 Workflow engine (CALL: `src/hook-handlers.ts:442` `./workflow/attempt-marker.js`), C4 Dashboard (CALL: `src/hook-handlers.ts:547` `./dashboard-collector.js`), C8 Sessions and scoring (CALL: `src/hook-handlers.ts:149`, `:167` `./session-flow/*.js`), C9 Tool adapters (CALL: `src/builtin-hooks.ts:10` imports `tool-registry.js`), C12 Shared utilities (CALL: `@teamai/shared/log`, `@teamai/shared/home`), C1 CLI core (CALL: `src/hook-handlers.ts:16-25`), C11 Default resources (CALL: `src/hook-handlers.ts:971`, `:1102`), FS (tool config files, `~/.teamai/` state) |
| **Code entry** | `src/bin.ts:13` → `runHookFastPath()` (`src/hook-fast-path.ts:231`); full path `src/index.ts:1486` `hook-dispatch` action (its command is declared at `:1473`) → `hookDispatchCli()` (`src/hook-dispatch-cli.ts:461`) → `runHookDispatch()` (`:477`) → `buildHandlerRegistry()` (`src/hook-handlers.ts:1354`) → `createDispatcher()` (`src/hook-dispatch.ts:206`) |
| **Core mechanisms** | (1) Fast path: `post-tool-use` and `prompt-submit` with only background handlers spawn a detached `--bg-only` child and exit before the CLI bundle loads (`src/hook-fast-path.ts:72`, `:231`); (2) a 44-row handler table of `{event, matcher, handler, timeoutMs, background, requiresConfig, gitOnly}` filtered by scope and repo kind (`src/hook-handlers.ts:1354-1485`, `:1472`); (3) reconcile of builtin (A) and team (B) hook entries into tool configs (`src/hooks.ts:3501`, `:4177`, `:5275`) |
| **Mutual exclusion** | The foreground pass and the detached pass each run a disjoint subset of the same handler table (`src/hook-dispatch.ts:218-222`, `mode === 'foreground'` / `'background'`). A Copilot event is claimed once across user and project hooks (`src/copilot-hook-claim.ts:60`, `src/hook-dispatch-cli.ts:616`). |
| **Data flow** | Tool stdin JSON → `parseStdin()` (`src/hook-dispatch-cli.ts`, inside `runHookDispatch`) → `HookStdin` with injected session and launch keys → each `HookHandler.execute()` (`src/hook-dispatch.ts:38-47`) → stdout JSON to the host (foreground) or side effects only (background) |
| **Tech stack** | TypeScript (tsup, `target: node20`, `tsup.config.ts`) + zod schemas + Node `child_process`; no middleware, no database |
| **Scheduled tasks** | none (grep for `setInterval` in `src/hook*.ts`, `src/hooks.ts`, `src/resources/hooks.ts` and `src/builtin-hooks.ts` finds nothing) |

## 📋 Project Overview
1. Receives every hook a tool fires and maps it to handler passes: `teamai hook-dispatch <event> --tool <tool> [--matcher <m>]` (`src/index.ts:1473-1480`).
2. Gives the host output only from foreground handlers. Background handlers (`background: true`) run in a detached child after the host has returned (`src/hook-dispatch-cli.ts:646`).
3. Ships a fixed set of operational hooks as data (builtin A hooks, `src/builtin-hooks.ts:527`) and team hooks from `hooks/hooks.yaml` plus `hooks/<name>/` folders (`src/resources/hooks.ts:149`, `:536`).
4. Ships five default hook folders under `hooks/`: `teamai-env-hint`, `teamai-friction-reminder`, `teamai-mr-hint`, `teamai-package-hint`, `teamai-todowrite-hint` (directory listing of `hooks/`).
5. Installs and removes hook entries in each AI tool's settings file during pull, init, `teamai hooks inject|remove` and uninstall (`src/index.ts:1181`, `:1193`; `src/uninstall.ts:9`).

Position in the architecture: the entry for every tool-driven callback. The AI tool calls it; it calls CLI core commands, pull, the workflow and sessions. Its own state sits in the tool config files and in `~/.teamai/` data homes.

```
 AI tool host / git                     teamai process
 ───────────────────                    ──────────────────────────────────────────────
 hook command in tool config ──stdin──▶ bin.ts:13 runHookFastPath()
  (getRawDispatchCommand,                 │ fast path (post-tool-use, prompt-submit only)
   builtin-hooks.ts:390)                  ├──────────▶ detached child `--bg-only` ──▶ handlers
                                          │ otherwise
                                          ▼
                                   cli.js → index.ts:1473 hook-dispatch
                                          │
                                          ▼
                                   hookDispatchCli (hook-dispatch-cli.ts:461)
                                          │ buildHandlerRegistry (hook-handlers.ts:1354)
                                          ▼
                                   createDispatcher (hook-dispatch.ts:206)
                                     ├── foreground handlers ──▶ stdout JSON (host)
                                     └── background handlers ──▶ detached child (side effects)
```

## 🏗️ Architecture Design

### Sub-modules
| Module | Responsibility | Anchor |
|---|---|---|
| `src/bin.ts` | Executable entry; runs the login-deferred hook path and the fast path before loading the CLI bundle | `src/bin.ts:6`, `:13`, `:20`, `:33` |
| `src/hook-fast-path.ts` | Reads the payload, starts the `--bg-only` child and exits (no CLI bundle) | `argvVerdict` `:91`, `childPayload` `:123`, `runHookFastPath` `:231`, `runLoginDeferredHook` `:261`, `spawnBackgroundChild` `:372` |
| `src/hook-dispatch-cli.ts` | Full dispatch: stdin, scope resolution, handler filter, foreground/background passes, stale payload sweep | `hookDispatchCli` `:461`, `runHookDispatch` `:477`, `runDispatch` `:431`, `sweepStalePayloads` `:342` |
| `src/hook-dispatch.ts` | Generic dispatcher: `HookHandler`, `HandlerRegistration`, per-handler timeout and isolation | `HookHandler` `:38`, `HandlerRegistration` `:52`, `createDispatcher` `:206` |
| `src/hook-handlers.ts` | The 44-row handler table and each handler (pull, session capture, dashboard report, hints, votes, webhook, local agent, git pull) | `buildHandlerRegistry` `:1354`, `filterHandlersForConfig` `:1472`, `pullHandler` `:121` |
| `src/builtin-hooks.ts` | Builtin (A) hook definitions and the per-tool command strings | `getDispatchCommand` `:291`, `getRawDispatchCommand` `:390`, `builtinHookDefs` `:527`, `applyBuiltinOverride` `:788` |
| `src/hooks.ts` | Reconcile engine: writes and removes hook entries in each tool's settings, Codex trust, team hook reconcile | `reconcileHooks` `:3501`, `removeHooks` `:3642` (exported, with no non-test caller; the uninstall path removes through `reconcileHooks` with an empty desired list, `src/uninstall.ts:2965`), `injectHooksToAllTools` `:4059`, `reconcileHooksToAllTools` `:4177`, `reconcileTeamHooksForConfig` `:5275` |
| `src/resources/hooks.ts` | Team hook schemas and folder delivery | `TeamHookSchema` `:29`, `BuiltinOverrideSchema` `:51`, `HooksYamlSchema` `:58`, `parseTeamHooks` `:155`, `deliverHookFolders` `:536`, `pruneHookFolders` `:549`, `HooksHandler` `:565` |
| `src/default-folders.ts` | Parameter and message schemas of the five default hook folders | `src/default-folders.ts:80-83`, `:119-122` |
| `src/copilot-hook-claim.ts` | Copilot event claim so a hook runs once | `claimCopilotHookEvent` `:60` |
| `hooks/` | Shipped default hook folders (data only) | `hooks/*/HOOK.yaml` |

### Handler table (44 registrations, `src/hook-handlers.ts:1354-1485`)
Counted by `{ event:` rows in that range.

| Event | Rows | Handlers in registration order (line) |
|---|---:|---|
| session-start | 11 | pull (`:1360`, background, `PULL_TIMEOUT_MS`), session capture (background), dashboard report, team rules, cursor user rules, mr hint, mr hint stash (background), package hint, team env hint, local agent, webhook (background) |
| instructions | 2 | instructions (team), local agent instructions |
| session-end | 4 | dashboard report (background), webhook (background), votes sync (`gitOnly`), votes push (background, `gitOnly`) |
| stop | 8 | update (background), votes sync, votes push (background), contribute check, dashboard report (background), session end (background), local agent (background), webhook (background) |
| subagent-start | 2 | team rules, local agent instructions |
| subagent-stop | 1 | votes sync |
| post-tool-use | 6 | dashboard report (background), recall attribution (background), todowrite hint, local agent (background), skill use (background), new checkout (background) |
| prompt-submit | 6 | pending hint (`gitOnly`), package pending hint, mr hint pending (`gitOnly`), skill mention (background off Windows), dashboard report (background off Windows), local agent |
| post-checkout | 2 | new worktree, git pull (`--tool git`) |
| post-merge | 1 | git pull |
| post-rewrite | 1 | git pull |

Note: the table's own comment at `src/hook-handlers.ts:1411` names `SUBAGENT_STOP_TOOLS (builtin-hooks.ts)`, but no such symbol exists in `src/` or `packages/` (grep returned only that comment). This is a stale comment, not a runtime fault. Tracked in Common Issues.

### Business rules
- **BR-01** The fast path applies only to `post-tool-use` and `prompt-submit`; other events always take the full dispatch (`src/hook-fast-path.ts:72`, `:91`).
- **BR-02** The fast path yields to the full dispatch on Windows (`src/hook-fast-path.ts:93`), for the tools in `FULL_DISPATCH_TOOLS` (`copilot`, `agy`, `git`; `:66`), when an attempt marker is set, and for a `TodoWrite` matcher (`:107`).
- **BR-03** A hook fired by a session teamai launched for itself does nothing; only `workflow` launches run hooks (`src/hook-dispatch-cli.ts:484-486`; fast path `src/hook-fast-path.ts:101-104`).
- **BR-04** A payload that is not a JSON object, or has no session id, is handed to the full dispatch (`src/hook-fast-path.ts:123`, `childPayload`).
- **BR-05** Handlers flagged `requiresConfig` are dropped when no team config is found for the hook's cwd (`src/hook-handlers.ts:1476-1478`).
- **BR-06** In an HTTP team repo (`repo.kind === 'http'`) handlers flagged `gitOnly` are dropped (`src/hook-handlers.ts:1480-1482`).
- **BR-07** A background pass for `post-tool-use` or `prompt-submit` with no scope and no HTTP enrolment returns without running anything (`src/hook-dispatch-cli.ts:621-624`). With HTTP enrolment, only handlers without `requiresConfig` run (the local agent).
- **BR-08** Every handler's result is `string | null | { outcome: 'skipped' }`; a skipped result contributes no host output (`src/hook-dispatch.ts:47`).
- **BR-09** A parent killed before its detached child starts leaves its payload file; the next background pass removes stale payloads (`src/hook-dispatch-cli.ts:342`, `:492`).
- **BR-10** The builtin override reads only `disabled` and per-hook `timeout`; zod's default object parsing drops other keys (`src/resources/hooks.ts:51-56`).

## 📊 Data Model
No database and no SQL DDL. Hook state lives in each tool's own config file and in per-session state files under the data home. The data shapes that matter are these schemas:

```ts
// src/resources/hooks.ts:29 TeamHookSchema (hooks/hooks.yaml, one entry per hook)
{
  id: string,            // lower-case letters, digits, hyphens (nameRule)
  description: string,   // written into the hook's description
  event: string,         // Claude PascalCase event name, mapped per tool
  matcher?: string,      // tool matcher, for example "Bash"
  command: string,       // shell command to run
  timeout?: number,      // seconds
  tools?: string[],      // restrict to these tools; default is all hook-capable tools
  roles?: string[],      // deprecated (0.25.0)
  projects?: string[],   // removed (0.26.0 betas), kept so it is detected
}

// src/resources/hooks.ts:51 BuiltinOverrideSchema
{ disabled: string[] /* default [] */, overrides: Record<string, { timeout?: number }> /* default {} */ }

// src/resources/hooks.ts:58 HooksYamlSchema
{ hooks: TeamHook[] /* default [] */, builtin: BuiltinOverride }

// src/hook-dispatch.ts:52 HandlerRegistration
{ event: string, matcher: string, handler: HookHandler, timeoutMs?: number,
  background?: boolean /* detached, no stdout */, requiresConfig?: boolean, gitOnly?: boolean }
```

Data flow:
```
tool stdin JSON ──▶ parseStdin ──▶ HookStdin (+ SESSION_RUN / LAUNCH / GIT_AT_START / GIT_AT_STOP payload keys)
   ──▶ handler.execute(stdin, tool, config) ──▶ stdout JSON (foreground)  |  side effects (background)
   ──▶ ~/.teamai state (dashboard events, votes, session records; owned by C8 and C4)
```
The payload keys are set in `src/hook-dispatch-cli.ts` at lines 636-683 (`SESSION_RUN_PAYLOAD_KEY`, `LAUNCH_PAYLOAD_KEY`, `GIT_AT_STOP_PAYLOAD_KEY`, `GIT_AT_START_PAYLOAD_KEY`).

## 🔌 Interface Design

### External interface: hook events (11 events, 44 handler rows)
| ID | Event | Rows | Fired by | Output to host | Code anchor |
|---|---|---:|---|---|---|
| IF-01 | session-start | 11 | tool session start | foreground JSON for the host | `src/hook-handlers.ts:1360-1373` |
| IF-02 | instructions | 2 | Pi, OMP extensions, Hermes plugin | instruction text added to the prompt | `src/hook-handlers.ts:1371-1372` |
| IF-03 | session-end | 4 | tool session end | none (background rows) | `src/hook-handlers.ts:1378-1384` |
| IF-04 | stop | 8 | end of a turn | hint text from `votes-sync` and `contribute-check` | `src/hook-handlers.ts:1393-1400` |
| IF-05 | subagent-start | 2 | Codex only (per the comment at `:1403`) | team rules, local agent instructions | `src/hook-handlers.ts:1404-1405` |
| IF-06 | subagent-stop | 1 | subagent end | none | `src/hook-handlers.ts:1412` |
| IF-07 | post-tool-use | 6 | after a tool call; every row uses matcher `*` | todowrite hint text | `src/hook-handlers.ts:1421-1428` |
| IF-08 | prompt-submit | 6 | user prompt submitted | pending hints | `src/hook-handlers.ts:1431-1438` |
| IF-09 | post-checkout | 2 | `git checkout` / `git worktree add` (`--tool git`) | none | `src/hook-handlers.ts:1444-1445` |
| IF-10 | post-merge | 1 | `git merge` | none | `src/hook-handlers.ts:1446` |
| IF-11 | post-rewrite | 1 | `git rebase` / `commit --amend` | none | `src/hook-handlers.ts:1447` |

### Internal interface: CLI commands
| ID | Command | Visibility | Options | Code anchor |
|---|---|---|---|---|
| IF-12 | `teamai hook-dispatch <event> [hookArgs...]` | hidden | `--tool`, `--matcher`, `--bg-only`, `--stdin-file`, `--copilot-global`, `--stdin` | `src/index.ts:1473-1480`, action `:1554-1557` |
| IF-13 | `teamai hooks list` | visible | none | `src/index.ts:1172` |
| IF-14 | `teamai hooks inject` | visible | none | `src/index.ts:1181` |
| IF-15 | `teamai hooks remove` | visible | none | `src/index.ts:1193` |

### Internal interfaces (TypeScript)
- `HookHandler.execute(stdin, tool, config)` returns `string | null | { outcome: 'skipped' }` (`src/hook-dispatch.ts:38-47`).
- `reconcileHooks(...)` (`src/hooks.ts:3501`) and `reconcileTeamHooksForConfig(teamConfig, localConfig, options)` (`src/hooks.ts:5275`) return the reconciled result; `pull` consumes it at `src/pull.ts:4813`.
- `injectHooksToAllTools(toolPaths, baseDir, filterAgents, toolRoots, codexTrust)` (`src/hooks.ts:4059`) is called by pull at `src/pull.ts:3733` and by local agent at `src/local-agent.ts:7023`.

### Error codes
None are defined. Handler failures are isolated and timed out by the dispatcher (`src/hook-dispatch.ts:206` and the per-handler `timeoutMs`; a timeout is recorded as such at `src/hook-dispatch.ts:250`). Each failed handler is logged by `log.debug` at `src/hook-dispatch-cli.ts:442`: the line always goes to `~/.teamai/debug.log` (`packages/shared/src/log.ts:90-95`) and reaches the console only under `--verbose`, so by default the host gets no error code and no message. An error that escapes the dispatch pass is different: `log.warn` prints `hook-dispatch: unexpected error` on stderr (`src/hook-dispatch-cli.ts:707-708`) and `log.persist` also writes it to `debug.log` (`:710`). A git hook runs silent (`src/hook-dispatch-cli.ts:505`), so there the log file is the only trace.

## ⚙️ Core Flows

### Flow A: tool fires `post-tool-use` (fast path)
```mermaid
sequenceDiagram
    participant Host as AI tool host
    participant Bin as bin.ts
    participant FP as hook-fast-path.ts
    participant Child as detached child (--bg-only)
    participant CLI as cli.js / index.ts
    Host->>Bin: node dist/index.js hook-dispatch post-tool-use --tool claude
    Bin->>FP: runLoginDeferredHook (no-op) then runHookFastPath(argv)
    FP->>FP: argvVerdict → payload (not full, not skip)
    FP->>FP: readStdin; childPayload(raw) has session id
    FP->>Child: spawnBackgroundChild(execPath, [entry, hook-dispatch, ..., --bg-only], payload)
    FP-->>Bin: 'done'
    Bin->>Host: process.exit(0) before cli.js is loaded
    Child->>CLI: runs the background handlers only (dashboard report, recall attribution, skill use, ...)
```

### Flow B: full dispatch (session-start)
1. Tool runs `teamai hook-dispatch session-start --tool <tool>`; `bin.ts:13` finds the fast path does not apply (`FAST_EVENTS`, `src/hook-fast-path.ts:72`), so it returns `full` and `cli.js` loads (`src/cli.ts:9`).
2. The `hook-dispatch` action (`src/index.ts:1486`) sets `hardExit` and imports `hookDispatchCli` (`src/index.ts:1554`), then calls it at `:1557`.
3. `hookDispatchCli` (`src/hook-dispatch-cli.ts:461`) runs `runHookDispatch` (`:477`).
4. `launchedBy(process.env)` (`src/hook-dispatch-cli.ts:484`) returns early for a session teamai launched for itself.
5. `claudeHookRunsInAnotherHost` skips Claude-format hooks owned by Cursor or Copilot (`src/hook-dispatch-cli.ts:494`).
6. The payload is read from the stdin file, the handed-off stdin, or stdin, then parsed (`parseStdin`).
7. `filterHandlersForConfig(buildHandlerRegistry(), localConfig)` (`src/hook-dispatch-cli.ts:627`) keeps the rows that match the scope and repo kind.
8. `createDispatcher(...)` (`src/hook-dispatch.ts:206`) runs the rows of the requested mode and returns their output. The foreground pass is `runDispatch(..., 'foreground')` (`src/hook-dispatch-cli.ts:687`). Background rows run in a detached child that re-runs the dispatch with `--bg-only` (`src/hook-fast-path.ts:248`, `spawnBackgroundChild` at `:372`; the detached spawn in `src/hook-dispatch-cli.ts:43-75`), through `runDispatch(..., 'background')` (`:646`).
9. Exception handling: each handler runs with a per-handler timeout and isolation (`src/hook-dispatch.ts`, `timeoutMs`); a failing handler does not fail the others, and `process.exit(0)` is forced after dispatch settles (`src/index.ts:1549-1566`, with a hard-exit timer at `:1550`).

### Flow C: team hook install (pull)
1. `pull` reconciles builtin hooks through `injectHooksToAllTools` (`src/pull.ts:3733`, `src/hooks.ts:4059`).
2. For team hooks, `pull` calls `reconcileTeamHooksForConfig` (`src/pull.ts:4813`, `src/hooks.ts:5275`), which reads `hooks/hooks.yaml` and the folders (`src/resources/hooks.ts:536` `deliverHookFolders`).
3. Folders no longer declared are removed by `pruneHookFolders` (`src/resources/hooks.ts:549`).
4. Each tool's settings are rewritten through the tool's hook format (`src/builtin-hooks.ts:527` `builtinHookDefs`).

### Flow D: uninstall
`teamai uninstall` (`src/index.ts:775`) calls `src/uninstall.ts`, which imports `reconcileHooks`, `reconcileTeamHooksForConfig`, `hasTeamaiHooks` and `selfLocalTeamHookFile` (`src/uninstall.ts:9`). `removeHooks` (`src/hooks.ts:3642`) removes teamai hook entries from a settings file. The complete uninstall ordering is outside this document, beyond the imports.

## 🔧 Configuration
| ID | Item | Default | Description | Impact scope | Code anchor |
|---|---|---|---|---|---|
| CF-01 | `FOREGROUND_HOOK_TIMEOUT_MS` | 4500 ms | Per-handler budget for foreground hook handlers | every foreground handler | `src/hook-handlers.ts:74` |
| CF-02 | `TODOWRITE_HINT_TIMEOUT_MS` | 2500 ms | Budget for the TodoWrite hint | `post-tool-use` todowrite hint | `src/hook-handlers.ts:81` |
| CF-03 | `LOCAL_AGENT_TIMEOUT_MS` | 15000 ms | Budget for local agent handlers | local agent rows | `src/hook-handlers.ts:88` |
| CF-04 | `VOTES_PUSH_TIMEOUT_MS` | 30000 ms | Budget for the votes push handler | votes push rows | `src/hook-handlers.ts:96` |
| CF-05 | `PULL_TIMEOUT_MS` | 120000 ms | Budget for pull-based handlers (session start pull, new checkout, git pull) | pull from hooks | `src/hook-handlers.ts:109` |
| CF-06 | `UPDATE_BUDGET_MS` | `VERSION_CHECK_TIMEOUT + INSTALL_TIMEOUT + HOOK_REFRESH_TIMEOUT + 10000` | Budget for the update handler on stop | update handler | `src/update-policy.ts:10` |
| CF-07 | `PIPED_PAYLOAD_MAX_BYTES` | 16 KiB | Payloads larger than this go to a temp file, not a pipe | fast path child spawn | `src/hook-fast-path.ts:59` |
| CF-08 | `TEAMAI_HOOK_LOGIN` (`LOGIN_DEFERRED_ENV`) | unset | When `deferred`, the hook command defers the login shell | fast path login behaviour | `src/hook-fast-path.ts:50`, `src/builtin-hooks.ts:307` |
| CF-09 | Team `hooks.yaml` `builtin.disabled` | `[]` | Names of builtin (A) hooks to turn off | builtin hooks for that scope | `src/resources/hooks.ts:51-56` |
| CF-10 | Team `hooks.yaml` `builtin.overrides.<name>.timeout` | none | Per-builtin timeout override, in seconds | that builtin hook | `src/resources/hooks.ts:51-56`, `src/builtin-hooks.ts:788` |
| CF-11 | `mr-hint` params `lookback_days` / `max_mrs` | schema range 1-90 / 1-100 (default not in schema) | MR hint lookback and count | `teamai-mr-hint` folder | `src/default-folders.ts:80` |
| CF-12 | Builtin and team hook entries in tool settings | written by reconcile | The entries each tool reads at run time | tool-side behaviour | `src/hooks.ts:3501`, `src/hooks.ts:4059` |

Changing a hook command or matcher takes effect on the next pull, which rewrites the settings file. Changing a timeout in a team override takes effect on the next pull as well.

## 📈 Monitoring and Alerting
- **Debug log**: `log.debug` always appends to `~/.teamai/debug.log` (`src/index.ts:88`). A detached git hook child discards its stderr, so the log is its only trace (`src/hook-dispatch-cli.ts:709-710`).
- **Agent wait budget**: CI reports the processes a hook or a pull makes the agent wait on, on the first and second run (`scripts/agent-wait-budget.ts`, file header). The budget is counts, not elapsed time.
- **Dashboard events**: `dashboard-report` and session handlers write the events the dashboard reads (`src/hook-handlers.ts:542`).
- No alerting. No metrics are exported.

## 🐛 Common Issues and Troubleshooting
1. **A hook's output never reaches the agent.** Only foreground handlers print. A handler registered `background: true` cannot return text (`src/hook-dispatch.ts:65`). Check the row's `background` flag in `src/hook-handlers.ts:1354-1485`.
2. **A hook runs in the wrong process or twice.** Copilot events are claimed once (`src/copilot-hook-claim.ts:60`). A Claude-format hook can belong to Cursor or Copilot (`src/hook-dispatch-cli.ts`, `claudeHookRunsInAnotherHost`).
3. **Nothing happens for a session.** A session teamai launched itself, with `TEAMAI_LAUNCHED_BY` set to anything but `workflow`, runs no hooks (`src/hook-dispatch-cli.ts:484-486`; `src/hook-fast-path.ts:101-104`).
4. **Codex hooks are not applied.** Codex gates hooks on trust (`src/hooks.ts:250` `isCodexTrustGatedTool`, `src/hooks.ts:283` `codexTrustPolicy`).
5. **Old `--matcher TodoWrite` entry still runs.** Such entries are removed on the next pull; until then the full dispatch handles them (`src/hook-fast-path.ts:107`, matcher check).
6. **Hook fails on HTTP team repo.** `gitOnly` rows are dropped in HTTP mode (`src/hook-handlers.ts:1480-1482`).
7. **Stale payload files in the temp directory.** `sweepStalePayloads` removes them on the next background pass (`src/hook-dispatch-cli.ts:342`).
8. **Stale comment.** `src/hook-handlers.ts:1411` names `SUBAGENT_STOP_TOOLS (builtin-hooks.ts)`, which does not exist. The subagent-stop registration is unconditional in the table (`src/hook-handlers.ts:1412`); the comment should be corrected, not the code.
9. **A hook output is missing, and the log says `exceeded timeout`.** The dispatcher rejects a handler that runs past its budget with `Handler "<name>" exceeded timeout of <ms>ms` (`src/hook-dispatch.ts:188`) and records it as `timeout` (`src/hook-dispatch.ts:250`). The budget is the row's `timeoutMs`, or 60 s when unset (`src/hook-dispatch.ts:125`, `:233`).
   In the foreground, a 7 s hard exit ends the process with status 0 before the 60 s budget can fire (`src/index.ts:1544-1550`), and the host aborts a hook at about 10 s with `Hook timed out after 10000ms` (error 3003, per the comment at `src/index.ts:1532-1534`). The 60 s budget and this rejection reach only the detached `--bg-only` child, which that exit exempts (`src/index.ts:1549`); the child exits with status 0 once dispatch settles (`src/index.ts:1566`). The reason goes to debug.log, and to the console only in verbose mode (`src/hook-dispatch-cli.ts:441-443`, `packages/shared/src/log.ts:90-94`).

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version, component C5 (Hooks), generated from code at the baseline below.

> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (main)
