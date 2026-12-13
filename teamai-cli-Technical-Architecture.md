# teamai-cli Technical Architecture
<!-- search-anchor: teamai, architecture overview, call chains, component map, layers, pull, hooks, workflow engine, dashboard, runtimes, tool adapters, sessions, scoring, codebase knowledge, retrieval routing -->

> Project: teamai-cli 0.22.0 (`package.json:3`) | Repository: https://github.com/Tencent/teamai-cli | Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (branch `main`; no tag points at this commit) | Generated: 2026-11-28
> Type-1 overview. Component details live in the 13 component documents linked from chapter 4. Business view: [teamai-cli-Business-Architecture.md](./teamai-cli-Business-Architecture.md). Deployment view: [teamai-cli-Deployment-Architecture.md](./teamai-cli-Deployment-Architecture.md). Index: [README.md](./README.md).

Notation: `path:line` is a line in the repository at the code baseline. A claim this document did not trace to code is named as such. Components are named C1 to C13, as in the architecture map (`_review/k1-architecture-map.md`).

---

## Reader navigation guide

| Reader | Start here | Then |
|---|---|---|
| Team admin setting up a team repo | Chapter 1.1, then [Deployment](./teamai-cli-Deployment-Architecture.md) section 4 | [Business](./teamai-cli-Business-Architecture.md) section 4, flow B1 |
| Member who joins a team | [Business](./teamai-cli-Business-Architecture.md) section 4, flows B1 and B2 | [Deployment](./teamai-cli-Deployment-Architecture.md) section 2 |
| Maintainer changing a component | Chapter 4 (the component section), then its component document | Chapter 3 for the call chain it sits in |
| Maintainer changing a call path | Chapter 3 | Chapter 6 for the stores it touches |
| Anyone asking "why is it built this way" | Chapter 8 | Repository `AGENTS.md` and `docs/dev/workflow-engine.md` |
| AI agent answering a question | The retrieval routing guide below | The component document the routing names |

---

## Knowledge base retrieval routing guide (AI only)

### Routing rules (4)

1. **Rule 1, one component.** A question about one component's internals (a function, a data file, a config key, an error) goes to that component's document. The mapping is in chapter 4 and in the [README](./README.md) index. Read its AI Quick Reference table first.
2. **Rule 2, a call path or two components.** A question about how a request, command or hook moves through the system goes to chapter 3 of this document, then to the component documents for each hop.
3. **Rule 3, what teamai does, or where it runs.** A question about user-facing capability goes to the Business Architecture document. A question about install location, what gets written, or which process runs goes to the Deployment Architecture document.
4. **Rule 4, a value, a permission, or "can it be done".** A question about a default value, a limit or an allowed operation goes to the Configuration section of the relevant component document (chapter 5 here lists them). If the answer is marked as not traced, or the topic appears in the README's cognitive boundary, say so and send the user to the source code at the baseline commit.

### Priority levels (4)

| Level | Source | Use it for | Trust |
|---|---|---|---|
| P1 | This document (chapters 1 to 3) and the [README](./README.md) | Orientation, layer placement, which document to read next | Verified against the baseline |
| P2 | AI Quick Reference table of the component document | Responsibility, entry points, dependencies, data flow in one table | Verified against the baseline by a second pass (`_review/verify-group-*.md`) |
| P3 | Body of the component document, with its `path:line` citations | Mechanisms, flows, configuration, failure handling | Each claim traces to code, or says it does not |
| P4 | The repository at commit `56fabd9e` | Anything P1 to P3 does not settle, or any answer that must match the current code | Authoritative. Check it when the repository has moved past the baseline |

Use the lowest level that answers the question. Move to a higher number when a P1 to P3 claim is not traced, is ambiguous, or conflicts with the code you are looking at.

---

## 1. Architecture overview

### 1.1 30-second quick reference

| Dimension | Value | Source |
|---|---|---|
| What it is | A TypeScript CLI (`teamai`) that syncs a team's AI agent resources from a git repo into each member's AI coding tools, runs AI workflows, and shares session learnings | `package.json:3-8`, `README.md:24` |
| Entry point | `teamai` executable maps to `dist/index.js`; the built entry loads `src/bin.ts:33` and `src/cli.ts:9`, which imports `src/index.ts` | `package.json:7`, `src/bin.ts:33`, `src/cli.ts:9` |
| Command surface | 164 `.command(` registrations in `src/index.ts`, plus about 11 in other modules | [13_CLI_Core_Design.md](./13_CLI_Core_Design.md) |
| Core resource sync | `teamai pull` resolves each resource through the teamai default, the team root and the active namespace, then writes it into each tool | `src/pull.ts:3777`, [07_Resource_Sync_Design.md](./07_Resource_Sync_Design.md) |
| Inbound network surface | The user-facing HTTP server is the local dashboard, bound to `127.0.0.1` on port 3721. Internal listeners exist inside runtimes (a sandbox egress proxy, a T3 OAuth callback) | `src/dashboard.ts:1036`, `src/index.ts:1453`, `_review/k1-architecture-map.md` section 3 |
| Tools supported | 25 tool ids; 21 `tool-*` packages (17 families plus 4 infrastructure packages) | `src/tools.ts:17`, [04_Tool_Adapters_Design.md](./04_Tool_Adapters_Design.md) |
| Process model | Short-lived processes: a CLI command, a hook invocation, a background pull. External step runtimes are child processes over stdio; the built-in tools runtime runs in-process | [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md), [05_Runtimes_Design.md](./05_Runtimes_Design.md) |
| Persistence | Files only: the team repo (git), per-member data under `~/.teamai`, and tool-owned config and session files. No database | Chapter 6 |
| Message queue / RPC | None. Runtime protocol 1 is JSON lines over stdio, not an IDL-based RPC | `_review/k1-architecture-map.md` section 3 |
| Language and runtime | TypeScript, ESM, Node 20 or later | `AGENTS.md` (Node 20+), `tsup.config.ts:63` |

### 1.2 Overall architecture

```
                 +-----------------------------+      +------------------------+
                 | AI coding tool (host)       |      | Team repo (git remote) |
                 | Claude Code, Codex, Cursor, |      | resources, sessions/,  |
                 | ... (25 tool ids)           |      | teamwiki/, teamai.yaml |
                 +--------------+--------------+      +-----------+------------+
                       hook fires |  ^ delivered files            | clone / fetch / push / PR
                                  v  |                            |
 +--------------------------------------------------------------------------------+
 | L1 Entry                                                                       |
 |   CLI core (4.1)            Hooks (4.5)                 Dashboard (4.4)        |
 +--------------------------------------------------------------------------------+
 | L2 Orchestration                                                               |
 |   Resource sync (4.2)   Workflow engine (4.3)   Sessions and scoring (4.8)     |
 +--------------------------------------------------------------------------------+
 | L3 Adapters and execution                                                      |
 |   Tool adapters (4.9)   Runtimes (4.10)   Git providers (4.6)                  |
 |   Codebase knowledge (4.7)                                                     |
 +--------------------------------------------------------------------------------+
 | L4 Shipped data and state                                                      |
 |   Default resources (4.11): skills, workflows, drivers, runtimes, scorers ...  |
 |   Member state: ~/.teamai (user) or ~/.teamai/projects/<slug> (workspace)      |
 +--------------------------------------------------------------------------------+
 | Foundation: Shared utilities (4.12)       Dev: Dev and verification (4.13)     |
 +--------------------------------------------------------------------------------+
```

Source for the layer assignment and the component list: `_review/k1-architecture-map.md` sections 1 and 2, as confirmed in its decisions. Criticality: P0 is CLI core, Resource sync, Workflow engine and Tool adapters. P1 is Hooks, Git providers, Codebase knowledge, Sessions and scoring, Runtimes, Default resources and Shared utilities. P2 is Dashboard and Dev and verification.

### 1.3 Component relationship matrix

The full N x N matrix with confidence tags is in `_review/k1-architecture-map.md` section 5. The summary below lists the direct in-process dependencies that the chapter 3 call chains rely on.

| Caller | Calls into | Evidence |
|---|---|---|
| CLI core (C1) | Resource sync, Workflow engine, Dashboard, Hooks, Git providers, Codebase knowledge, Sessions, Tool adapters, Runtimes, Shared utilities | `src/index.ts:278`, `:882`, `:1455`, `:1554`; [13_CLI_Core_Design.md](./13_CLI_Core_Design.md) |
| Hooks (C5) | Resource sync (`pull`), Workflow engine (attempt marker), Dashboard collector, Sessions, Tool adapters | `src/hook-handlers.ts:148`, `:442`, `:547`, `:149`; [10_Hooks_Design.md](./10_Hooks_Design.md) |
| Resource sync (C2) | Tool adapters (`locate`), Default resources (`packageRoot`), Shared utilities | `src/locate.ts:358`, `src/resources/resolver.ts:6`; [07_Resource_Sync_Design.md](./07_Resource_Sync_Design.md) |
| Workflow engine (C3) | Tool adapters and the tools runtime for prompt steps; external runtimes over stdio | `src/workflow/drivers/local/local-driver.ts:22`, `src/workflow/runtimes/stdio.ts:377`; [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md) |
| Dashboard (C4) | CLI collectors, Resource sync views, Workflow run records, Sessions and scorer views | [12_Dashboard_Design.md](./12_Dashboard_Design.md) |
| Sessions and scoring (C8) | Workflow engine (`teamai-score` runs), Tool adapters (session readers, token formats) | `src/score-commands.ts:252`, `src/token-usage/index.ts:12`; [09_Sessions_and_Scoring_Design.md](./09_Sessions_and_Scoring_Design.md) |
| Runtimes (C10) | Tool adapters (launch profiles), Shared utilities | [05_Runtimes_Design.md](./05_Runtimes_Design.md) |
| Default resources (C11) | Read by C2, C3, C5, C8 and C1 built-in deployers; no outgoing calls | [02_Default_Resources_Design.md](./02_Default_Resources_Design.md) |

Known layering exceptions: Shared utilities (C12) and Git providers (C6) import root-level CLI modules. Chapter 8 records this as a deliberate choice.

---

## 2. Three-dimensional architecture views

### 2.1 Logical view

The logical view is the layer diagram in 1.2. Three rules keep the layers honest, all checked by lint or by tests:

- Packages never import `src/`. `grep` for `../src/` under `packages/` returns none (`_review/k1-architecture-map.md` section 1).
- Only `src/workflow/`, `packages/runtime-tools/` and `packages/runtime-sandbox/` may launch AI tools. The lint rule `teamai/launch-through-workflows` enforces it (`oxlint-plugin-teamai/rules/launch-through-workflows.js:7`).
- A feature that judges AI work asks a scorer through a workflow step, never an AI call of its own (`AGENTS.md`, rule "Judgment goes through scorers").

### 2.2 Data view

```
  Team repo (git)                       Member machine
  ---------------                       --------------------------------------
  resources/ rules/ skills/ ...  ---->  pull writes into each tool home  (4.2, 4.9)
  sessions/        <-----------------   session archive from finished sessions (4.8)
  teamwiki/evidence/code/<slug>  <----   codebase facts from import --dir (4.7)
  teamai.yaml (team config)      ---->  read on pull and in every command (5)
  teamai-reports branch: scores/<member>/<YYYY-MM>.jsonl  <-- labels from score --push (4.8)

  ~/.teamai/config.yaml          machine settings (5)
  ~/.teamai/projects/<slug>/     workspace data home: config, checkout state, locks (6)
  <teamai home>/dashboard/         events.jsonl and requests.jsonl (4.4)
  <tool home>/...                tool config, hook entries, skills, rules (4.9)
  <tool session store>           session files the tool writes; read by 4.9
```

Full store list, owners and readers: chapter 6.

### 2.3 Deployment view

The deployment view is in [teamai-cli-Deployment-Architecture.md](./teamai-cli-Deployment-Architecture.md). In short: one npm-installed CLI per member machine, the team repo on a git host (or an HTTP endpoint, or the workspace itself in self mode), the tool homes on the same machine, and a dashboard server bound to loopback.

---

## 3. Core call chains

Each chain lists `path:line` for every hop. A hop marked `[I]` is inferred from nearby code, and one marked as not traced was not traced in code. Chain 3 reflects the K2 correction: `--dir` pushes directly; the merge-request path belongs to the repo, list and org modes.

### 3.1 `teamai pull` (resource sync)

```
user or hook                       teamai pull
   |                                  |
   |  src/index.ts:269 .command('pull')
   |  src/index.ts:278-283 dynamic import, call pull()
   v                                  v
                          pull()  src/pull.ts:3777
                              |
                              |  per resource type: getHandler(type)   src/pull.ts:760
                              |      -> src/resources/index.ts:36
                              |  layers: teamai default  src/resources/resolver.ts:6
                              |          team root and active namespace  src/resources/layered-entries.ts:160
                              |  write into tool homes  src/locate.ts:358, :415 (4.2)
                              |  hooks: injectHooksToAllTools  src/pull.ts:3733 -> src/hooks.ts:4059
                              v
                     local state under ~/.teamai/projects/<slug>  src/utils/partition.ts:275
```

Details: [07_Resource_Sync_Design.md](./07_Resource_Sync_Design.md), flows A to C.

### 3.2 Session-start hook runs pull

```
tool hook fires           teamai hook-dispatch session-start --tool <tool>
   |                       built by src/builtin-hooks.ts:296
   v
src/bin.ts:13             runHookFastPath()  src/hook-fast-path.ts:231
   |                      (if not finished here, the full CLI loads: src/bin.ts:33, src/cli.ts:9)
   v
src/index.ts:1473         .command('hook-dispatch <event>')
src/hook-dispatch-cli.ts:461  hookDispatchCli()
   |   :627  filterHandlersForConfig(buildHandlerRegistry(), localConfig)
   v
src/hook-handlers.ts:1354 buildHandlerRegistry()
   |   :1360  { event: 'session-start', handler: pullHandler, background: true }
   v
src/hook-handlers.ts:121  pullHandler  -> :148 import('./pull.js') -> pull()  (3.1)
```

The session-start pull runs in the background, so the agent does not wait on it (`src/hook-handlers.ts:1360`). Its budget is `PULL_TIMEOUT_MS` (`src/hook-handlers.ts:109`). Details: [10_Hooks_Design.md](./10_Hooks_Design.md).

### 3.3 `teamai workflow start <name>` on the local driver

```
teamai workflow start <name>
   |  src/index.ts:882 .command('start <name>')
   v
workflowStart()           src/workflow-commands.ts:505
   |  startDriven          src/workflow-commands.ts:685   [I] link to the next hop
   |  withPassScoring      src/workflow-commands.ts:191   [I]
   v
runLocalDriver()          src/workflow/drivers/local/local-driver.ts:491
   |  imports tools runtime  :22
   v
runPromptStep()           src/workflow/steps/prompt.ts:282
   |  launchToolFor()      src/workflow/steps/prompt.ts:114
   v
stepLauncher()            packages/runtime-tools/src/step.ts:99   -> the member's AI tool process
```

`[I]` The link from `startDriven` to `withPassScoring` and then to `runLocalDriver` was read by grep, not traced end to end (`_review/k1-architecture-map.md` section 8). Details: [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md), flow A.

### 3.4 `teamai import --dir <path>` (codebase knowledge)

```
teamai import --dir <path>
   |  src/index.ts:1668 .command('import');  src/import.ts:96 importCmd(), :243 --dir branch
   v
runShortcut({ workflow: 'teamai-import-from-repo' })   src/import-from-repo.ts:144
   |  src/workflow-commands.ts:816 runShortcut()  -> workflows/teamai-import-from-repo/WORKFLOW.yaml
   |  the workflow calls back into the CLI:
   |     teamai import stage     src/index.ts:1878
   |     publish                 src/index.ts:1889
   |     finish-item             src/index.ts:1905
   v
extractToStaging()        src/import-codebase.ts:433 -> src/codebase-extract.ts:807 extractCodebase()
publishStaging()          src/import-codebase.ts:460  writes evidence/code/<slug>  (:460-464)
direct push of the team repo   src/import-from-repo.ts:501 autoPushTeamRepo()
```

For `--from-repo` the publish step opens a merge request instead: `src/import-from-repo.ts:480` `publishTeamwikiViaMR`. Details: [06_Codebase_Knowledge_Design.md](./06_Codebase_Knowledge_Design.md).

### 3.5 Dashboard request

```
teamai dashboard                  src/index.ts:1451 .command('dashboard'), port default 3721 at :1453
   |  startDashboard()            src/dashboard.ts:52
   |  createServer(...)           src/dashboard.ts:1013
   |  listen(port, '127.0.0.1')   src/dashboard.ts:1036
   v
handleRequest()                   src/dashboard.ts:495
   |  non-GET requests must pass isLocalWrite()   src/dashboard.ts:505
   |  /events  -> SSE push                        src/dashboard.ts:910
   |  /api/workflows -> handleWorkflows()         src/dashboard.ts:737 -> :306
   v
route branches for 24 API endpoints               src/dashboard.ts:512-983
```

Details: [12_Dashboard_Design.md](./12_Dashboard_Design.md), flows A to D.

### 3.6 External step runtime (spawn over stdio)

```
driver definition names  use: sandbox       runtimes/teamai-sandbox.yaml:3  entry: teamai-runtime-sandbox
   v
openDriver() / stdioStepRuntime()           src/workflow/runtimes/sources.ts:607, :14 (import)
   v
spawnCommand(command, args, { stdio: pipe })  src/workflow/runtimes/stdio.ts:377
   |  env sets TEAMAI_RUNTIME_PROTOCOL=1     packages/runtime-protocol/src/protocol.ts:92
   |  JSON lines: init, open, exec, prompt, wake, cancel, collect, reattach, close
   v
child: packages/runtime-sandbox/src/main.ts  -> runtime.ts:555 serveRuntime()
                                             -> packages/runtime-kit/src/serve.ts:112
   v
provider CLI (docker, podman, sbx ...)       packages/runtime-sandbox/src/providers/cli.ts  [I]
```

Details: [05_Runtimes_Design.md](./05_Runtimes_Design.md), [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md) flow D.

### 3.7 `teamai score` for one subject

```
teamai score ...                 src/index.ts (score group); scoreCommand() src/score-commands.ts:252
   v
workflow run "teamai-score"      (the default workflow; a team may replace it)
   |  prompt steps ask the AI tool, which judges with a scorer
   |  scorers/<name>.md           shipped default scorer; a team replaces it by name
   v
label or mark (pending)          --push publishes labels to scores/<member>/<YYYY-MM>.jsonl
```

Details: [09_Sessions_and_Scoring_Design.md](./09_Sessions_and_Scoring_Design.md), flows A to C. Judgment must go through a scorer (`AGENTS.md`).

### 3.8 `teamai init <url>`

```
teamai init <url>                 src/index.ts:209 .command('init'); action :229, import of init.js :231, call :232
   v
init()                            src/init.ts:2073
   |  repo kind selected:  http    src/init.ts:1063
   |                       self    src/init.ts:1786
   |  clone spinner ("Cloning team repo")  src/init.ts:2459
   |     `provider.cloneRepo(cloneTarget, localPath)` (`src/init.ts:2466`)
   |  hooks: "Step 5: inject hooks"  src/init.ts:1158
   v
pull (3.1)
```

Details: [13_CLI_Core_Design.md](./13_CLI_Core_Design.md), flow C. Hook installation from init is shown at `src/init.ts:1158` but its callee was not traced in full.

---

## 4. Core components in detail

Each subsection gives the component's responsibility, its code entry points, its main dependencies, and a link to its component document. The component documents hold the data model, interfaces, flows, configuration, monitoring and troubleshooting.

### 4.1 CLI core

- **Responsibility:** the `teamai` executable and its command table. It parses argv with commander, runs pre-action setup, dispatches each command to a module, and reports an error as one line with exit code 1.
- **Entry points:** `src/bin.ts:33` loads `src/cli.ts:9`, which imports `src/index.ts`. `program.parseAsync()` runs at `src/index.ts:2728` with `reportCommandError`.
- **Size:** 164 command registrations in `src/index.ts` and 12 in other modules (grep). The count is static; the user-visible command count was not measured.
- **Criticality:** P0.
- **Document:** [13_CLI_Core_Design.md](./13_CLI_Core_Design.md).

### 4.2 Resource sync

- **Responsibility:** pull and push each resource type. `teamai pull` delivers the team's resources into each member's tools on every run. `push` sends local changes back to the team repo as a branch and pull request.
- **Entry points:** `src/pull.ts:3777` `pull()`; `src/pull.ts:760` `getHandler(type)`; `src/resources/index.ts:36` `getHandler`. Resource layouts: `src/resources/resolver.ts:120` `RESOURCE_LAYOUTS`.
- **Layers:** teamai default, team root, active namespace. A later layer replaces an earlier one with the same name (`docs/dev/glossary.md` "Layers").
- **Criticality:** P0.
- **Document:** [07_Resource_Sync_Design.md](./07_Resource_Sync_Design.md).

### 4.3 Workflow engine

- **Responsibility:** run a workflow YAML as a run. A driver decides who takes the next attempt; step runtimes decide where each attempt's work runs. Feature commands are shortcuts that start a default workflow.
- **Entry points:** `src/workflow-commands.ts:505` `workflowStart()`; `src/workflow-commands.ts:816` `runShortcut()`; `src/workflow/drivers/local/local-driver.ts:491` `runLocalDriver()`; `src/workflow/cli-start.ts:11` `startAsCli()`.
- **Drivers:** `local` and `skill` are built in; the shipped driver definitions are in `drivers/` (C11).
- **Criticality:** P0.
- **Document:** [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md). The authoring model is in [docs/guide/workflow.md](../teamai-cli/docs/guide/workflow.md) in the repository.

### 4.4 Dashboard

- **Responsibility:** a local web UI and JSON API served by `teamai dashboard`. It reads this machine's session events and each workspace's teamai configuration. It serves 24 API endpoints and pushes session changes over SSE.
- **Entry points:** `src/dashboard.ts:52` `startDashboard()`; `:1013` `createServer`; `:1036` `listen(port, '127.0.0.1')`; `:495` `handleRequest`.
- **Exposure:** loopback only. Non-GET requests must pass `isLocalWrite` (`src/dashboard.ts:505`).
- **Routes:** 22 route branches in `src/dashboard.ts:512-1002`, enumerated in [12_Dashboard_Design.md](./12_Dashboard_Design.md) (API routes table). Routes were not exercised at runtime.
- **Criticality:** P2.
- **Document:** [12_Dashboard_Design.md](./12_Dashboard_Design.md).

### 4.5 Hooks

- **Responsibility:** run the callbacks an AI tool fires, through `teamai hook-dispatch <event> --tool <tool>`, and install those hook entries into each tool's own config.
- **Entry points:** `src/bin.ts:13` `runHookFastPath()` (`src/hook-fast-path.ts:231`); `src/hook-dispatch-cli.ts:461` `hookDispatchCli()`; `src/hook-handlers.ts:1354` `buildHandlerRegistry()`; `src/hooks.ts:4059` `injectHooksToAllTools()`.
- **Budgets:** per-handler timeouts such as `FOREGROUND_HOOK_TIMEOUT_MS` (`src/hook-handlers.ts:74`) and `PULL_TIMEOUT_MS` (`src/hook-handlers.ts:109`). These bound what an agent waits for.
- **Criticality:** P1.
- **Document:** [10_Hooks_Design.md](./10_Hooks_Design.md).

### 4.6 Git providers

- **Responsibility:** hide the git hosts behind one `Provider` contract: detect a host from a URL, create or clone a repo, create a PR or MR, look up open PRs, read CI checks, fetch an MR. Supported: GitHub, GitLab, TGit, CNB, GitCode and generic git.
- **Entry points:** `src/providers/registry.ts:84` `detectProvider()`; `packages/provider-core/src/registry.ts:18` ordered definition list.
- **Mechanisms:** platform CLIs run as child processes (`gh`, `gf`, `cnb`) and REST calls use `fetch` or `node:https` (32 `fetch(` sites; details in the document).
- **Criticality:** P1.
- **Document:** [03_Git_Providers_Design.md](./03_Git_Providers_Design.md).

### 4.7 Codebase knowledge

- **Responsibility:** extract code facts from a repository or local directory into the team repo's `teamwiki/evidence/code/<slug>/`. An AI workflow then writes narrative and module docs over them.
- **Entry points:** `src/import.ts:96` `importCmd()`; `src/import-from-repo.ts:144` `runShortcut` call; `src/import-codebase.ts:433` `extractToStaging()`; `src/import-codebase.ts:460` `publishStaging()`.
- **Modes:** `--dir` (direct push, `src/import-from-repo.ts:501`), `--from-repo`, `--from-repo-list`, `--from-org` (merge request, `src/import-from-repo.ts:480`).
- **Criticality:** P1.
- **Document:** [06_Codebase_Knowledge_Design.md](./06_Codebase_Knowledge_Design.md). User-facing description: [docs/guide/knowledge.md](../teamai-cli/docs/guide/knowledge.md), section "Codebase Knowledge Graph".

### 4.8 Sessions and scoring

- **Responsibility:** capture each coding session through hooks, archive and scrub finished sessions, and judge the work by running scorers through `teamai-score` workflow runs. Benchmarks and token usage live here too.
- **Entry points:** `src/score-commands.ts:252` `scoreCommand()`; `src/session-flow/captures.ts` (`SessionCaptures.atStart`); `src/session-flow/finished-sessions.ts` (`FinishedSessions.start`).
- **Judgment:** every judgment is a prompt step inside a workflow. Default scorers are `scorers/*.md` (C11).
- **Criticality:** P1.
- **Document:** [09_Sessions_and_Scoring_Design.md](./09_Sessions_and_Scoring_Design.md).

### 4.9 Tool adapters

- **Responsibility:** describe each of the 25 tool ids as data (home, skills, rules, MCP, hooks, sessions, launch, tokens) and supply per-family adapters that read, copy and launch their sessions.
- **Entry points:** `src/tools.ts:17` `TOOL_IDS`; `src/tools.ts:67` `TOOLS` (one descriptor per id); `src/tool-registry.ts:117` `descriptorOf()`; `packages/tool-core/src/registry.ts:45` `makeToolRegistry()`.
- **Rule:** a per-tool fact lives in that tool's `TOOLS` entry. Shared code stays tool-agnostic (`AGENTS.md`, "Taste").
- **Criticality:** P0.
- **Document:** [04_Tool_Adapters_Design.md](./04_Tool_Adapters_Design.md). Per-tool delivery is in [docs/guide/tool-support.md](../teamai-cli/docs/guide/tool-support.md).

### 4.10 Runtimes

- **Responsibility:** run the step runtimes a driver names: the in-process `tools` runtime (aliases `local`), the `fleet` runtime, and three external stdio runtimes built from `packages/runtime-{sandbox,t3,paseo}`.
- **Entry points:** `src/workflow/runtimes/sources.ts:607` `openDriver()`; `src/workflow/runtimes/locate.ts:95` `BUILT_IN_RUNTIMES`; `src/workflow/runtimes/stdio.ts:377` spawn; `packages/runtime-kit/src/serve.ts:112` `serveRuntime()`.
- **Protocol:** runtime protocol 1, JSON lines over stdio, gated by `TEAMAI_RUNTIME_PROTOCOL` (`packages/runtime-protocol/src/protocol.ts:92`).
- **Criticality:** P1.
- **Document:** [05_Runtimes_Design.md](./05_Runtimes_Design.md). Protocol reference: [docs/guide/runtime-protocol.md](../teamai-cli/docs/guide/runtime-protocol.md).

### 4.11 Default resources

- **Responsibility:** teamai's own resources, shipped as plain files in the npm package: one skill, 21 workflows, 7 drivers, 3 runtimes, 7 sandboxes, 3 scorers, 5 hook folders, 1 rule and 1 agent (counts from the component document).
- **Entry points:** `src/resources/resolver.ts:6` `packageRoot` import; `src/default-workflows.ts:41` `readDefault()`; `src/default-scorers.ts:57` `shipped()`; `src/default-folders.ts:456` `DefaultFolders.load()`.
- **Package list:** `package.json:16-28` (`files`).
- **Criticality:** P1.
- **Document:** [02_Default_Resources_Design.md](./02_Default_Resources_Design.md).

### 4.12 Shared utilities

- **Responsibility:** cross-cutting helpers: one logging surface, JSON and YAML parsing, child-process spawn and group stop, home-directory resolution, secret redaction, safe regular-file reads. `src/utils/` also holds domain helpers (git, learnings, search index).
- **Entry points:** `packages/shared/src/log.ts:65` `log`; `packages/shared/src/home.ts:42` `getUserHome()`; `packages/shared/src/exec.ts:287` `spawnCommand()`; `src/utils/git.ts:227` `createGit()`.
- **Dependency note:** `src/utils/` imports 39 root-level lines from 24 files. Chapter 8 records this as a known choice.
- **Criticality:** P1.
- **Document:** [01_Shared_Utilities_Design.md](./01_Shared_Utilities_Design.md).

### 4.13 Dev and verification

- **Responsibility:** the quality gates. oxlint with the `teamai` plugin, type checks, unit and E2E suites, documentation checks, and the verify world, which runs the real CLI in an isolated home.
- **Entry points:** `scripts/verify.mjs` (the `verify` script); `scripts/verify/world.ts:361` `createWorld()`; `scripts/check-docs.mjs`; `oxlint-plugin-teamai/index.js:63` rule registry.
- **Not shipped:** the dev layer is outside the npm bundle. tsup builds only `src/bin.ts`, `src/cli.ts` and three runtime `main.ts` files (`tsup.config.ts:52-61`).
- **Criticality:** P2.
- **Document:** [11_Dev_and_Verification_Design.md](./11_Dev_and_Verification_Design.md). Contributor rules: `AGENTS.md`.

---

## 5. Configuration management and service discovery

### 5.1 Where settings come from

| Source | Scope | Who edits it | Reference |
|---|---|---|---|
| Team `teamai.yaml` in the team repo root, or `.teamai/teamai.yaml` in self mode | Team and workspace | Team admin, through a pull request | `docs/guide/reference.md:15`; `docs/guide/distribution.md:79` |
| Workspace config written by `init` | One workspace or checkout | `teamai init` | [13_CLI_Core_Design.md](./13_CLI_Core_Design.md) flow C |
| `~/.teamai/config.yaml` | Machine, all installs | Member | `docs/guide/reference.md:69`, `:103-104` |
| Shipped defaults `params.yaml` in a default's folder | Team-wide, per default | Team, by overriding the file | `docs/dev/glossary.md` "Default parameters" |
| Environment variables | Process | Member or CI | Component documents' Configuration sections |

The precedence order for member settings is in `docs/guide/reference.md:103-105`: the command's scope config first, then `~/.teamai/config.yaml`, then the team's `teamai.yaml` for keys that have a team key.

### 5.2 Configuration items by component

| Component | Representative items | Document |
|---|---|---|
| CLI core | `--dry-run` (sets `TEAMAI_DRY_RUN=1` for children, `src/index.ts:2720`), `init --scope` default `workspace` (`src/index.ts:218`), `dashboard --port` default 3721 (`src/index.ts:1453`) | [13_CLI_Core_Design.md](./13_CLI_Core_Design.md) |
| Resource sync | `SESSION_START_FETCH_COOLDOWN_MS` 60 s (`src/pull.ts:141`), `INLINE_LOCK_WAIT_MS` 60 s (`src/pull.ts:138`), `TEAMAI_API_TOKEN` for http team repos (`src/pull.ts:183`) | [07_Resource_Sync_Design.md](./07_Resource_Sync_Design.md) |
| Hooks | `PULL_TIMEOUT_MS` 120 s (`src/hook-handlers.ts:109`), team `hooks.yaml` `builtin.disabled` and `builtin.overrides` (`src/resources/hooks.ts:51-56`) | [10_Hooks_Design.md](./10_Hooks_Design.md) |
| Dashboard | Bind `127.0.0.1` (`src/dashboard.ts:1036`), `KB_SUMMARY_TTL_MS` 30 s (`src/dashboard.ts:45`), events poll 1 s (`src/dashboard.ts:142-144`) | [12_Dashboard_Design.md](./12_Dashboard_Design.md) |
| Sessions and scoring | `workflows.driver` (`src/default-driver.ts:2-4`), `sessions.publish` (`src/session-flow/session-policy.ts:125`), `scoring.sessions` | [09_Sessions_and_Scoring_Design.md](./09_Sessions_and_Scoring_Design.md) |
| Default resources | Default parameters in each `params.yaml` (for example `teamai-finished-sessions`, `idle: 6h`) | [02_Default_Resources_Design.md](./02_Default_Resources_Design.md) |

Impact and activation: pull rewrites tool settings when a hook command or matcher changes, so the change takes effect on the next pull (Configuration section of [10_Hooks_Design.md](./10_Hooks_Design.md)). Dashboard port and TTLs take effect when the process starts ([12_Dashboard_Design.md](./12_Dashboard_Design.md), Configuration section).

### 5.3 Service discovery

There is no service discovery. The CLI is not a service. A process finds its team repo through the config files in 5.1, and a hook finds the CLI through the command the tool runs (`src/builtin-hooks.ts:296`). Outbound endpoints are the git hosts and any team-configured local-agent endpoint (`src/local-agent.ts:253-257`).

---

## 6. Data model and storage architecture

### 6.1 Stores

| Store | Location | Written by | Read by | Reference |
|---|---|---|---|---|
| Team repo | Remote git repo, a local clone on the member machine | `push`, `import --dir`, `import --from-repo` (through MR) | `pull`, dashboard, `recall` | 4.2, 4.7; `src/import-from-repo.ts:501` |
| Team config | `teamai.yaml` at the team repo root | Team admin | Every command | `docs/guide/reference.md:15` |
| Machine config | `~/.teamai/config.yaml` | Member | Every command | `docs/guide/reference.md:69` |
| Data home, user scope | `~/.teamai` | teamai | teamai | `docs/dev/glossary.md` "Data home" |
| Data home, workspace | `~/.teamai/projects/<slug>` (`projectDataHome`) | teamai | teamai | `src/utils/partition.ts:275` |
| Dashboard events | `<teamai home>/dashboard/events.jsonl`, `requests.jsonl` | Hooks (`dashboardReportHandler`) | Dashboard | [12_Dashboard_Design.md](./12_Dashboard_Design.md) CF-06; `src/hook-handlers.ts:542` |
| Tool homes | Per tool, for example `~/.claude`, `~/.codex` | Pull, hooks | Each AI tool | `docs/guide/tool-support.md` |
| Tool session stores | Tool-owned files, located by `sessionStoreDir` | The AI tool; teamai copies with `writeSession` | Sessions and dashboard | `src/locate.ts:1665`; `src/session-flow/agent-session.ts:367` |
| Session archive | `sessions/` in the team repo | Finished-session flow | Team, scoring | [09_Sessions_and_Scoring_Design.md](./09_Sessions_and_Scoring_Design.md) |
| Codebase evidence | `teamwiki/evidence/code/<slug>/` in the team repo | `publishStaging` | `recall`, AI workflows | `src/import-codebase.ts:460-464`; `docs/guide/knowledge.md` |
| Score labels | `scores/<member>/<YYYY-MM>.jsonl` on the `teamai-reports` orphan branch of the team repo (`src/index.ts:215`) | `score --push` | Team reports | [09_Sessions_and_Scoring_Design.md](./09_Sessions_and_Scoring_Design.md) |
| Tombstones | A file in the team checkout | Resource sync | Resource sync | `src/resources/base.ts:172` |
| Locks | Partition lock; copy lock file for sessions; teamwiki lock | Pull, session copy, import | Same | `src/pull.ts:138`; `src/session-flow/agent-session.ts:332`; `src/utils/teamwiki-root.ts:56` |

### 6.2 Ownership and rules

- Each store has one writer component in the table above. Where two components write the same store, the reader and writer lists are in the component documents.
- No database. Records are JSON, YAML or JSON lines; schemas are zod (`AGENTS.md`, "Taste").
- The team repo is the source of truth for shared resources. Machine state under `~/.teamai` is not shared. A pull leaves a skill, rule or agent the member changed (`docs/guide/member-guide.md:65`).

---

## 7. High availability and failure handling

teamai is a per-member CLI, not a service. Availability is therefore a question of how each process fails and how the next run recovers.

| Failure | Handling | Source |
|---|---|---|
| Hook handler runs too long | Per-handler budget; the agent does not wait on background handlers | `src/hook-handlers.ts:74`, `:109`, `:1360` |
| Two pulls at once | Inline pulls wait up to 60 s for the partition lock | `src/pull.ts:138` |
| Network fetch fails | The failed fetch is not recorded as a refresh, so the next start retries it | [docs/guide/member-guide.md:61-67](../teamai-cli/docs/guide/member-guide.md) |
| Stdio runtime does not respond | Per-attempt deadline; a 15 s grace before teamai cancels the op | [05_Runtimes_Design.md](./05_Runtimes_Design.md) (mechanism 3) |
| Runtime child process outlives the run | Process-group record and group stop | `packages/shared/src/process-group.ts:342`, `:564` |
| Uninstall while a run is live | Refused, with the run named | [docs/guide/faq.md](../teamai-cli/docs/guide/faq.md) (uninstall section) |
| Session copy collides | `copy_busy` with a lock file | `src/session-flow/agent-session.ts:332` |

Known limit: no replicated state exists, so a lost member machine loses its local data home. Inference from the design: the team repo is the recovery source for shared resources.

---

## 8. Architecture evolution and design decisions

| Decision | Reason (as stated in the repository) | Where it is enforced |
|---|---|---|
| Workflow first: a feature that orchestrates AI work is a default workflow that a team can replace by name | A team changes steps, prompts and thresholds in YAML, not in code | `AGENTS.md` (Rules); `docs/dev/workflow-engine.md` "Workflow first" |
| No AI call outside a workflow | Keeps every AI run inspectable and replaceable | `oxlint-plugin-teamai/rules/launch-through-workflows.js:7` |
| Judgment goes through scorers | A scorer is the team's rubric, replaceable by file | `AGENTS.md`; `src/default-scorers.ts` |
| Tool facts live in one `TOOLS` table | Complexity stays at the tool boundary | `src/tools.ts:67`; `AGENTS.md` ("Taste") |
| Packages never import `src/` | Packages stay reusable and independent | `_review/k1-architecture-map.md` section 1 |
| Dashboard listens on loopback only | Local view of the member's own sessions; writes are guarded | `src/dashboard.ts:1036`, `:505` |
| Runtime protocol is JSON lines on stdio, not an IDL RPC | External runtimes are small programs with zod-checked messages | `packages/runtime-protocol/src/protocol.ts:92`; `_review/k1-architecture-map.md` section 3 |
| Shared utilities and Git providers import root-level CLI modules (a known exception) | Accepted as a choice, not a defect. 39 root-level import lines from `src/utils/` and 20 from `src/providers/` | `_review/k1-architecture-map.md` "Corrections found during K2" |
| Team repo modes: git, http, self | One model covers a separate repo, a read-only API, and the repo teamai is set up in | `docs/dev/glossary.md` "Team repo mode" |

Open maintainer items recorded in the K2 corrections: CJK characters in some production files, against `AGENTS.md` (`_review/k1-architecture-map.md`, "Language rule"); a stale comment at `src/hook-handlers.ts:1411`; a duplicate `getCacheRoot` in `repo-cache.ts` and `cache-index.ts`.

---

## 9. AI development knowledge base spec (QA)

This chapter holds high-frequency questions with answers and references. Each answer names the document or code to check. Answers that say they were not traced should be confirmed in code before use.

| # | Question | Answer | Reference |
|---|---|---|---|
| Q1 | What does `teamai pull` do? | For each resource type it resolves the teamai default, team root and active namespace, then writes the result into each tool home. Hooks are reconciled in the same run. | 3.1; `src/pull.ts:3777`; [07_Resource_Sync_Design.md](./07_Resource_Sync_Design.md) |
| Q2 | How does a team override a teamai default? | Put a folder of the same name at the team root. Files it leaves out inherit from the default for `workflows`, `hooks` and `rules`. | `src/resources/resolver.ts:97-114`; [02_Default_Resources_Design.md](./02_Default_Resources_Design.md) |
| Q3 | Which code runs when a session starts? | The tool runs `teamai hook-dispatch session-start`; the `session-start` pull handler runs in the background and calls `pull()`. | 3.2; `src/hook-handlers.ts:1360`; [10_Hooks_Design.md](./10_Hooks_Design.md) |
| Q4 | How does a workflow start, and which driver runs it? | `teamai workflow start` calls `workflowStart()` and never reads `workflows.driver`; without `--driver` the run starts unassigned. `workflows.driver` sets the driver only for `teamai score`, `score --drain` and finished-session hook runs. | 3.3; `src/workflow-commands.ts:505`; `src/default-driver.ts:2-4`; [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md) |
| Q5 | Can a new feature call an AI tool directly? | No. Only drivers launch AI tools; a feature asks through a prompt or answer step. The lint rule fails any other import of the launcher. | `AGENTS.md` (Rules); `oxlint-plugin-teamai/rules/launch-through-workflows.js:7` |
| Q6 | Where does the dashboard listen, and on which port? | On `127.0.0.1`, default port 3721. | `src/dashboard.ts:1036`; `src/index.ts:1453`; [12_Dashboard_Design.md](./12_Dashboard_Design.md) |
| Q7 | How many dashboard API endpoints are there? | 24, counted statically. SSE and the browser page are not counted. | `src/dashboard.ts:512-983`; [12_Dashboard_Design.md](./12_Dashboard_Design.md) |
| Q8 | Where does a workspace keep its machine data? | In `~/.teamai/projects/<slug>`. User scope uses `~/.teamai`. | `src/utils/partition.ts:275`; `docs/dev/glossary.md` "Data home" |
| Q9 | Does `import --dir` write to the team repo? | Yes. It writes evidence under `teamwiki/evidence/code/<slug>/` and pushes the team repo directly. `--from-repo` opens a merge request instead. | 3.4; `src/import-codebase.ts:460-464`; `src/import-from-repo.ts:501`, `:480` |
| Q10 | How many CLI commands exist? | 176 `.command(` registrations: 164 in `src/index.ts` and 12 in other modules (grep). The user-visible count was not measured. | [13_CLI_Core_Design.md](./13_CLI_Core_Design.md) |
| Q11 | Which AI tools are supported? | 25 tool ids in `TOOL_IDS`; the per-tool delivery matrix is in `docs/guide/tool-support.md`. | `src/tools.ts:17`; [04_Tool_Adapters_Design.md](./04_Tool_Adapters_Design.md) |
| Q12 | How does an external step runtime talk to teamai? | The runtime is spawned with `TEAMAI_RUNTIME_PROTOCOL=1` and exchanges JSON lines over stdio. | `src/workflow/runtimes/stdio.ts:377`; `packages/runtime-protocol/src/protocol.ts:92`; [05_Runtimes_Design.md](./05_Runtimes_Design.md) |
| Q13 | Does teamai expose any inbound network API besides the dashboard? | No user-facing one. Runtimes have internal listeners. Outbound calls go to git hosts and to a team-configured local-agent endpoint; the host is team-configured, read from config or from `TEAMAI_HTTP_ENDPOINT`, `TEAMAI_ENDPOINT` or `TEAMAI_API_BASE_URL` (`src/local-agent.ts:1117-1119`); the value comes from the environment or config, and no host is in the repository (`src/local-agent.ts:1116-1121`). | `src/local-agent.ts:253-257`; [03_Git_Providers_Design.md](./03_Git_Providers_Design.md) |
| Q14 | How is a session judged? | A `teamai-score` workflow run asks the AI tool, with the scorer `scorers/<name>.md`, for a judgment on each prompt step. Labels can be pushed with `--push`. | 3.7; `src/score-commands.ts:252`; [09_Sessions_and_Scoring_Design.md](./09_Sessions_and_Scoring_Design.md) |
| Q15 | Which git hosts are supported? | GitHub, GitLab, TGit, CNB, GitCode and generic git. The host is detected from the URL. | `src/providers/registry.ts:84`; [03_Git_Providers_Design.md](./03_Git_Providers_Design.md) |
| Q16 | How do I undo what pull installed? | `teamai uninstall` removes the installed resources and hooks. A hook kept for other installs is listed in the preview. | `src/index.ts:775`; [docs/guide/faq.md](../teamai-cli/docs/guide/faq.md) |

---

## Appendix A. Glossary: external terms to internal terms

| External word (docs, README) | Internal term | Reference |
|---|---|---|
| Skills, rules, agents, MCP, env, models | Resource types with a layout | `src/resources/resolver.ts:120` `RESOURCE_LAYOUTS` |
| Team defaults shipped by teamai | Teamai default (`teamai-<name>`) | `docs/dev/glossary.md` "teamai default" |
| Team Context, learnings | Recall, codebase knowledge, teamwiki | [06_Codebase_Knowledge_Design.md](./06_Codebase_Knowledge_Design.md) |
| Team Improvement, sessions, scorers, benchmarks | Sessions and scoring component | [09_Sessions_and_Scoring_Design.md](./09_Sessions_and_Scoring_Design.md) |
| Workflow | Workflow YAML run by a driver | [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md) |
| Driver | Driver definition (`drivers/<name>.yaml`) | `docs/dev/glossary.md` "Driver" |
| Runtime | Step runtime | [05_Runtimes_Design.md](./05_Runtimes_Design.md) |
| Member, role, namespace | Active namespace chosen by role | `docs/dev/glossary.md` "Active namespace" |
| Scope (workspace or user) | Scope | `docs/dev/glossary.md` "Scope" |

## Appendix B. Code entry index

| Task | Entry | Document |
|---|---|---|
| Start the CLI | `src/bin.ts:33`, `src/cli.ts:9`, `src/index.ts:2728` | 4.1 |
| Pull | `src/pull.ts:3777` | 4.2 |
| Start a workflow | `src/workflow-commands.ts:505` | 4.3 |
| Run the dashboard | `src/dashboard.ts:52` | 4.4 |
| Handle a hook | `src/hook-dispatch-cli.ts:461`, `src/hook-handlers.ts:1354` | 4.5 |
| Detect a git host | `src/providers/registry.ts:84` | 4.6 |
| Import a codebase | `src/import.ts:96`, `src/import-codebase.ts:433` | 4.7 |
| Score a session | `src/score-commands.ts:252` | 4.8 |
| Describe a tool | `src/tools.ts:67`, `src/tool-registry.ts:117` | 4.9 |
| Spawn an external runtime | `src/workflow/runtimes/stdio.ts:377` | 4.10 |
| Read default resources | `src/default-workflows.ts:41`, `src/default-folders.ts:456` | 4.11 |
| Log and spawn | `packages/shared/src/log.ts:65`, `packages/shared/src/exec.ts:287` | 4.12 |
| Verify a change | `scripts/verify.mjs`, `scripts/verify/world.ts:361` | 4.13 |

## Appendix C. Errors

The CLI reports an error as one line and exits with code 1 (`src/index.ts:91` `reportCommandError`, `:2728`). Component-level error codes are listed in each component document's Interface Design section, for example [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md) and [10_Hooks_Design.md](./10_Hooks_Design.md).

## Appendix D. Related documents

- [README.md](./README.md): index, cognitive boundary, coverage.
- [teamai-cli-Business-Architecture.md](./teamai-cli-Business-Architecture.md): what teamai does for a team.
- [teamai-cli-Deployment-Architecture.md](./teamai-cli-Deployment-Architecture.md): where it runs and what it writes.
- Component documents: [01_Shared_Utilities_Design.md](./01_Shared_Utilities_Design.md), [02_Default_Resources_Design.md](./02_Default_Resources_Design.md), [03_Git_Providers_Design.md](./03_Git_Providers_Design.md), [04_Tool_Adapters_Design.md](./04_Tool_Adapters_Design.md), [05_Runtimes_Design.md](./05_Runtimes_Design.md), [06_Codebase_Knowledge_Design.md](./06_Codebase_Knowledge_Design.md), [07_Resource_Sync_Design.md](./07_Resource_Sync_Design.md), [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md), [09_Sessions_and_Scoring_Design.md](./09_Sessions_and_Scoring_Design.md), [10_Hooks_Design.md](./10_Hooks_Design.md), [11_Dev_and_Verification_Design.md](./11_Dev_and_Verification_Design.md), [12_Dashboard_Design.md](./12_Dashboard_Design.md), [13_CLI_Core_Design.md](./13_CLI_Core_Design.md).
- Repository documents (paths relative to the repository root, baseline commit above): `README.md`, `docs/product-overview.md`, `docs/guide/`, `docs/dev/glossary.md`, `docs/dev/workflow-engine.md`, `AGENTS.md`.
