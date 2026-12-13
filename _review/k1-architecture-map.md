# K1 Architecture Map: teamai-cli (verified redo)

Status: waiting for confirmation ①. Edit this file directly, then reply "continue".

Source: `/Users/blackened-blue/Desktop/codespaces/teamai-cli`, commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`, branch `main`. Read-only: nothing in the repo or the team repo was written.

Method: Glob, Grep and Read on entry files, plus two scripts in `k1-work/`: `import_matrix.py` (production import edges between components, output `k1-work/matrix.json`) and `effects.py` (spawn, HTTP, git and file-write sites by area). The import-time evidence (`teamwiki/evidence/...`) was used only as a starting index. Its facts were not trusted.

Verification: the citations were checked against the code at commit `56fabd9e` on 2026-12-02; the result and each change is in `_review/verify-k1-claims.md`.

Tags: `[E]` EXTRACTED, I read the line. `[I]` INFERRED from nearby code. `[A]` AMBIGUOUS. `[not verified]` not checked. Citations are `path:line` from the repo root.

## 0. Summary

- 13 components in 4 product layers, plus a foundation layer and a dev layer.
- Interface types: HTTP for the dashboard only (24 HTTP endpoints on 19 `/api/` route branches). MQ: 0 real (the 2 import hits are false positives). RPC: 0 (no IDL files). Everything else is NONE.
- The CLI's 164 `.command(` calls are not HTTP, MQ or RPC. They are classified NONE (section 3).
- The draft had about 12 wrong or stale claims. Section 9 lists them.

## 1. Architecture layers

| Layer | Components | Responsibility |
|---|---|---|
| L1 Entry | CLI core (C1), Hooks (C5), Dashboard (C4) | Commands, tool hook callbacks, local web UI |
| L2 Orchestration | Resource sync (C2), Workflow engine (C3), Sessions and scoring (C8) | Pull and push resources, run workflows, capture and score sessions |
| L3 Adapters and execution | Tool adapters (C9), Runtimes (C10), Git providers (C6), Codebase knowledge (C7) | Tool descriptors and session readers, step runtimes, Git hosts, code extraction |
| L4 Shipped data and state | Default resources (C11); local state under `~/.teamai/projects/<slug>` `[E]` `src/utils/partition.ts:275`; team repo (external) | Teamai defaults, per-install data, team resources |
| Foundation | Shared utilities (C12) | Log, JSON, exec, home paths |
| Dev | Dev and verification (C13) | Tests, lint rules, verify world, docs checks |

Layer rules observed:
- Packages never import `src/`: 0 edges from `packages/` to CLI core `[E]` (`import_matrix.py`, plus `grep` for `../src/` in `packages/` returned 0).
- Only `src/workflow/`, `packages/runtime-tools/` and `packages/runtime-sandbox/` may launch tools `[E]` `oxlint-plugin-teamai/rules/launch-through-workflows.js:7`.
- Dashboard data and sessions read and write through the CLI core and workflow modules, not through a separate data store `[E]` (section 5).

## 2. Component inventory

All components are in the `teamai-cli` repo. The team repo is external.

| # | Component | Layer | Repository | Language | Criticality | Entry file (file:line) | Interface check | Verified role |
|---|---|---|---|---|---|---|---|---|
| C1 | CLI core | L1 | teamai-cli | TypeScript | P0 | `src/bin.ts:33` loads `src/cli.ts:9`, which imports `src/index.ts`; commander `program.parseAsync` at `src/index.ts:2728` | NONE | 164 `.command(` calls (section 3). Hosts 216 root `src/*.ts` modules, the largest bucket `[E]`. Includes local-agent (`src/local-agent.ts`) `[E]`. |
| C2 | Resource sync | L2 | teamai-cli | TypeScript | P0 | `src/pull.ts:3777` (`pull`); `src/resources/index.ts:36` (`getHandler`) | NONE | Pull and push per resource type. Resolves layers (below). Writes into tool homes `[E]`. (Corrected in K2: `src/resources/base.ts:172` is the team-repo tombstone writer, not a tool-home write.) |
| C3 | Workflow engine | L2 | teamai-cli | TypeScript | P0 | `src/workflow-commands.ts:505` (`workflowStart`); `src/workflow/cli-start.ts:11` (`startAsCli`); `src/workflow/drivers/local/local-driver.ts:491` (`runLocalDriver`) | NONE | Runs workflows with drivers `local` and `skill`. Step runtimes run in-process or as external stdio programs. |
| C4 | Dashboard | L1 | teamai-cli | TypeScript (+ embedded browser JS) | P2 | `src/dashboard.ts:52` (`startDashboard`); `:1013` (`createServer`); `:1036` (`listen` on 127.0.0.1) | HTTP | Local UI served by `teamai dashboard` (default port 3721, `src/index.ts:1453`). 22 route branches, 19 under `/api/` (section 4). |
| C5 | Hooks | L1 | teamai-cli | TypeScript, shell, YAML | P1 | `src/hook-fast-path.ts:231` (`runHookFastPath`), called from `src/bin.ts:13`; `src/hook-dispatch-cli.ts:461` (`hookDispatchCli`); `src/hook-handlers.ts:1354` (`buildHandlerRegistry`) | NONE | Hook callbacks a tool runs through `teamai hook-dispatch` (`src/index.ts:1473`). Shipped hook folders: 5 under `hooks/` `[E]`. |
| C6 | Git providers | L3 | teamai-cli (+ `packages/provider-core`) | TypeScript | P1 | `src/providers/registry.ts:84` (`detectProvider`) | NONE | Git host contract and adapters: GitHub, GitLab, TGit, CNB, GitCode, generic git. Outbound HTTP only (section 3). |
| C7 | Codebase knowledge | L3 | teamai-cli | TypeScript | P1 | `src/import.ts:243` (`--dir` branch); `src/import-from-repo.ts:144` (`runShortcut`); `src/import-codebase.ts:433` (`extractToStaging`) | NONE | Extracts code facts into `teamwiki/evidence/code/<slug>` `[E]` `src/import-codebase.ts:310`. Publishes by MR `[E]` `src/import-from-repo.ts:480`. |
| C8 | Sessions and scoring | L2 | teamai-cli | TypeScript | P1 | `src/score-commands.ts:252` (`scoreCommand`); `src/session-flow/session-cmd.ts` | NONE | Session capture, scoring through scorers, benchmarks (`src/benchmark/`), token usage (`src/token-usage/`). |
| C9 | Tool adapters | L3 | teamai-cli (`packages/tool-*`) | TypeScript | P0 | `src/tools.ts:17` (`TOOL_IDS`, 25 ids); `packages/tool-core/src/registry.ts` | NONE | 21 `tool-*` packages: 17 tool families plus 4 infra packages (`tool-core`, `tool-definitions`, `tool-launch`, `tool-testing`) `[E]` (directory listing). Descriptors, launch profiles, session readers, token formats. No tool package writes tool configs in the `effects.py` scan `[E]`; `packages/tool-core/src/sessions/fs.ts` matches a write pattern and was not read `[not verified]`. |
| C10 | Runtimes | L3 | teamai-cli (`packages/runtime-*`, `runtimes/`, `sandboxes/`) | TypeScript, YAML | P1 | `packages/runtime-kit/src/serve.ts:112` (`serveRuntime`); `packages/runtime-tools/src/step.ts:99` (`stepLauncher`); `packages/runtime-protocol/src/step-runtime.ts:136` (`StepRuntime`) | NONE | In-process `tools` runtime, plus 3 external executables built from `packages/runtime-{sandbox,t3,paseo}/src/main.ts` `[E]` `tsup.config.ts:57-60`. External ones are spawned over stdio JSON lines `[E]` `src/workflow/runtimes/stdio.ts:377`. |
| C11 | Default resources | L4 | teamai-cli | YAML, Markdown | P1 | `src/resources/resolver.ts:6` (`packageRoot`) and `src/default-workflows.ts:5` read these folders | NONE | Teamai defaults: `skills/teamai`, 21 workflows under `workflows/`, drivers, runtimes, sandboxes, scorers, hooks, rules, agents `[E]` (directory listing). |
| C12 | Shared utilities | Foundation | teamai-cli (`packages/shared`, `src/utils/`) | TypeScript | P1 | `packages/shared/src` (log, json, exec, home) | NONE | Cross-cutting helpers. Imported by 11 of the 13 components `[E]` (matrix column C12). |
| C13 | Dev and verification | Dev | teamai-cli | TypeScript, JS | P2 | `scripts/verify.mjs` (`verify` script in `package.json`); `oxlint-plugin-teamai/index.js:63` | NONE | Verify world, lint rules, tests, docs checks, CI. `website/build.mjs` is a separate package `[E]`. |

Criticality rule used: P0 is on every pull or workflow run. P1 is used by a core command or a shipped feature. P2 is optional UI or dev tooling.

Notes:
1. The draft's `src/dashboard/http.ts` entry is wrong. That file only holds request helpers `[E]` `src/dashboard/http.ts:1-40`. The server is `src/dashboard.ts`.
2. The draft's "about 20 tool adapters" is 17 families (21 `tool-*` packages). `TOOL_IDS` has 25 ids `[E]` `src/tools.ts:17`.
3. Cell C6 "Git providers" counts `packages/provider-core` (`[E]` directory listing) as part of its code.

## 3. Interface check (HTTP / MQ / RPC / NONE)

| Check | Result | Count | Confidence | Evidence |
|---|---|---|---|---|
| HTTP | Dashboard (C4) | 24 HTTP endpoints (19 `/api/` route branches, two with sub-routes) | HIGH | Route branches in `src/dashboard.ts:512-1002` (section 4). `/`, `/index.html`, `/events` (SSE, `:910`) and `/kb-report` (`:938`) are non-API routes. |
| MQ (import scan reported 2) | No real MQ | 0 | HIGH | Both hits are in-process APIs, not message queues: `src/opencode-hooks.ts:458` (`ctx.event.subscribe`, the OpenCode plugin event stream) and `src/utils/git.ts:415` (`diagnostics.subscribe`, from `node:diagnostics_channel` at `src/utils/git.ts:2`). No MQ client appears in any `package.json` `[E]`. |
| RPC | None | 0 | HIGH | `find` for `*.proto`, `*.thrift`, `*.idl` returned no files `[E]`. Runtime protocol 1 is JSON lines over stdio, with zod schemas, not an IDL `[E]` `packages/runtime-protocol/src/protocol.ts:576`. Classified NONE. |
| NONE | CLI core (C1) | 164 command registrations | HIGH (count), MEDIUM (type) | See the paragraph below. |

CLI commands. `src/index.ts` has 164 `.command(` calls `[E]`: 68 directly on `program`, 96 nested under group commands such as `score`, `source`, `workflow`, `import`, `skill`, and 10 hidden. The session-flow and `pkg` modules add about 11 more `[E]` (`src/session-flow/session-cmd.ts` has 8 `.command(`, `src/pkg/register-command.ts` has 2, `src/session-flow/session-migrate-cmd.ts` has 1). The user-visible total was not measured, since this task forbids running the CLI in a way that writes `~/.teamai`. Commands are invoked by a process, not reached by a route, a queue or an IDL, so they are classified NONE.

Outbound HTTP, not counted as inbound interfaces:
- Local agent to a team-configured endpoint: 5 logical routes `[E]` `src/local-agent.ts:253-257` (`projects`, `report`, `sync`, `ack`, `getConfig`). Confidence MEDIUM: the target endpoint is not verified.
- Git host APIs: 12 `fetch(` sites in `src/providers/` `[E]` (effects scan).
- Sandbox egress proxy: `packages/runtime-sandbox/src/judge.ts:327` (`http.createServer`) `[E]`. It is internal and has no route registrations.
- T3 OAuth callback listener: `packages/runtime-t3/src/auth.ts:175` `[E]`. Internal.

## 4. Dashboard HTTP routes (C4, HTTP count = 24)

Verified from `src/dashboard.ts`. Dispatch is in `handleRequest` (`:495`). Write requests must pass `isLocalWrite` (`:505`).

| Route | Method | Line |
|---|---|---|
| `/api/workspaces` | GET | 531 |
| `/api/sessions` | GET | 538 |
| `/api/outcomes` | GET | 553 |
| `/api/trends` | GET | 568 |
| `/api/tokens` | GET | 602 |
| `/api/session-sharing` | GET | 627 |
| `/api/member-settings` | GET | 648 |
| `/api/resources/rules` | GET | 664 |
| `/api/resources/layered` | GET | 703 |
| `/api/distribution` | GET | 731 (dispatch), sub-routes at 220-252: GET `''`, POST `/preview`, POST `/roles`, POST `/projects` (4 total) |
| `/api/workflows` | GET | 737 (dispatch), sub-routes at 314-349: GET `''`, GET `/run`, POST `/respond` (3 total) |
| `/api/scorers` | GET | 743 |
| `/api/self-improvement` | GET | 749 |
| `/api/benchmarks` | GET | 755 |
| `/api/resources/skills` | GET | 761 |
| `/api/resources/skills/detail` | GET | 797 |
| `/api/resources/skills/exclusions` | POST | 836 |
| `/api/context` | GET | 953 |
| `/api/kb-summary` | GET | 983 |

Count: 17 exact paths + 4 distribution + 3 workflow sub-routes = 24. The draft's "about 25" came from a text search of `'/api/` strings, which includes client JS in `src/dashboard/*.ts`.

## 5. Communication matrix (N x N, 13 components)

Legend: `CALL` in-process import, production files only. `SPAWN` child process. `FS` reads or writes files. `GIT` git command or clone. `HTTP` network request. `—` no edge found. Confidence in brackets. Counts of import statements are in `k1-work/matrix.json`.

Column IDs: C1 CLI core, C2 Resource sync, C3 Workflow engine, C4 Dashboard, C5 Hooks, C6 Git providers, C7 Codebase knowledge, C8 Sessions and scoring, C9 Tool adapters, C10 Runtimes, C11 Default resources, C12 Shared utilities, C13 Dev and verification. Caller in rows, callee in columns.

| Caller \ Callee | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 | C10 | C11 | C12 | C13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **C1** | — | CALL [E] | CALL [E] | CALL [E] | CALL [E] | CALL [E] | CALL [E] | CALL [E] | CALL [E] | CALL [E] | FS [E] | CALL [E] | — |
| **C2** | CALL [E] | — | CALL [E] | — | CALL [E] | CALL [E] | — | CALL [E] | CALL [E] | — | FS [E] | CALL [E] | — |
| **C3** | CALL [E] | CALL [E] | SPAWN [E] (self) | — | CALL [E] | CALL [E] | — | CALL [E] | CALL [E] | CALL + SPAWN [E] | FS [I] | CALL [E] | — |
| **C4** | CALL [E] | CALL [E] | CALL [E] | — | — | CALL [E] | — | CALL [E] | CALL [E] | — | — | CALL [E] | — |
| **C5** | CALL [E] | CALL [E] | CALL [E] | CALL [E] | — | — | — | CALL [E] | CALL [E] | — | — | CALL [E] | — |
| **C6** | CALL [E] | — | — | — | — | — | — | — | — | — | — | CALL [E] | — |
| **C7** | CALL [E] | CALL [E] | CALL [E] | — | — | CALL [E] | — | — | CALL [E] | CALL [E] | FS [I] | CALL [E] | — |
| **C8** | CALL [E] | CALL [E] | CALL [E] | CALL [E] | CALL [E] | — | — | — | CALL [E] | CALL [E] | — | CALL [E] | — |
| **C9** | CALL [E] | CALL [E] | — | — | — | — | — | CALL [E] | CALL [E] | — | — | CALL [E] | — |
| **C10** | CALL [E] | — | — | — | — | — | — | — | CALL [E] | — | — | CALL [E] | — |
| **C11** | — | — | — | — | — | — | — | — | — | — | — | — | — |
| **C12** | CALL [E] | CALL [E] | CALL [E] | CALL [E] | — | — | — | — | CALL [E] | CALL [E] | — | — | — |
| **C13** | CALL [E] | CALL [E] | CALL [E] | — | — | — | — | CALL [E] | CALL [E] | CALL [E] | — | CALL [E] | — |

Notes on the matrix:
- External edges (not in the matrix): C10 SPAWN to `docker`, `podman` and similar sandbox CLIs `[E]` `packages/runtime-sandbox/src/providers/cli.ts`. C6 HTTP to Git hosts `[E]`. C4 HTTP from the browser on 127.0.0.1 `[E]` `src/dashboard.ts:1036`. C2 FS writes into each tool's home `[E]`. (Corrected in K2: `src/resources/base.ts:172` is the team-repo tombstone writer.)
- C13 SPAWN to the CLI in a world is `[I]`; the verify harness spawns processes `[E]` `scripts/verify/ledger.ts:419` (spawns `git`).
- Layering findings: C12 imports C1 (39 edges, e.g. `src/utils/learnings-roots.ts`) `[E]`. That is a layering inversion; see section 8. C6 imports C1 (39 root-level import lines in 27 files, e.g. `src/types.ts`, `src/mr-threads.ts`) `[E]`.
- Draft matrix corrections: the Hooks row was all `—`, but C5 calls C1, C2, C3, C8 and C12 `[E]`. The Runtimes row was all `—`, but C10 calls C9 and C12 `[E]`. CLI to Dashboard was SPAWN `[I]`; it is an in-process import `[E]` (`src/index.ts:1455`).

## 6. Core call chains (7; each hop cites file:line)

Each chain marks `[E]` for hops I read, and `[I]` for hops inferred from nearby code.

### Chain 1: `teamai pull` (resource sync)
1. `src/index.ts:269` `.command('pull')` `[E]`
2. `src/index.ts:278` dynamic import of `./pull.js`; `:283` calls `pull(...)` `[E]`
3. `src/pull.ts:3777` `pull()` `[E]`
4. `src/pull.ts:760` `getHandler(type)` per resource type `[E]` (the draft said `getAllHandlers`; that is used by `src/status.ts:152`, not pull)
5. `src/resources/index.ts:36` `getHandler` `[E]` returns the type's handler
6. Layers: teamai default from `packageRoot` `src/resources/resolver.ts:6` `[E]`; team root and active namespace via `src/resources/layered-entries.ts:160` `[E]`
7. Write into tool homes (Corrected in K2: `src/resources/base.ts:172` is the team-repo tombstone writer, not a tool-home write; see doc 07)
8. Local state: `~/.teamai/projects/<slug>` `src/utils/partition.ts:275` `[E]`

### Chain 2: session-start hook runs pull
1. A tool's hook file runs `teamai hook-dispatch <event> --tool <tool>` `src/builtin-hooks.ts:296` `[E]`
2. `src/bin.ts:13` `runHookFastPath(...)` `[E]`; if it does not finish there, `src/cli.ts` loads the CLI
3. `src/index.ts:1473` `.command('hook-dispatch <event>')` `[E]`; `src/index.ts:1554` imports `hookDispatchCli` `[E]`
4. `src/hook-dispatch-cli.ts:461` `hookDispatchCli` `[E]`; `:627` `filterHandlersForConfig(buildHandlerRegistry(), ...)` `[E]`
5. `src/hook-handlers.ts:1354` `buildHandlerRegistry` `[E]`; `:1360` registers `pullHandler` for `session-start`, `background: true` `[E]`
6. `src/hook-handlers.ts:121` `pullHandler` `[E]`; `:148` imports `./pull.js` `[E]`
7. `src/pull.ts:3777` `pull()` (as chain 1) `[E]`

### Chain 3: `teamai import --dir <path>` (codebase knowledge, via a workflow)
1. `src/index.ts:1668` `.command('import')` `[E]`; `:1717-1718` calls `importCmd` `[E]`
2. `src/import.ts:96` `importCmd` `[E]`; `:243` `opts.dir` branch `[E]`
3. `src/import-from-repo.ts:144` `runShortcut({ workflow: 'teamai-import-from-repo', ... })` `[E]`
4. `src/workflow-commands.ts:816` `runShortcut` `[E]`; runs `workflows/teamai-import-from-repo/WORKFLOW.yaml` `[E]` (the file's `teamai import stage`, `publish`, `finish-item` and `finish` steps: `:32`, `:59`, `:82`, `:97`)
5. Those steps call `teamai import stage` `src/index.ts:1878`, `publish` `:1889`, `finish-item` `:1905` `[E]`
6. `src/import-from-repo.ts:185` `extractToStaging` (dynamic import), `src/import-codebase.ts:433` `extractToStaging` `[E]`
7. Extraction: `src/codebase-extract.ts` (`extractCodebase`, imported at `src/import-codebase.ts:7`) `[E]`; schema `src/wiki-engine/code-knowledge/code-collector.ts:44` `[E]`
8. `src/import-codebase.ts:460` `publishStaging`; writes `wikiRoot/evidence/code/<slug>` `src/import-codebase.ts:310` `[E]`
9. `src/import-from-repo.ts:480` `publishTeamwikiViaMR` (an MR to the team repo) `[E]`; the function is `src/import-codebase.ts:699` `[E]`

### Chain 4: `teamai workflow start <name>` on the local driver
1. `src/index.ts:882` `.command('start <name>')` `[E]`; calls `workflowStart` `src/workflow-commands.ts:505` `[E]`
2. `src/workflow-commands.ts:676` calls `startDriven`; `:685` `startDriven` `[E]`
3. `src/workflow-commands.ts:191` `withPassScoring`; `:208` calls `runLocalDriver` `[E]`. The link from `startDriven` to `withPassScoring` is `[I]`.
4. `src/workflow/drivers/local/local-driver.ts:491` `runLocalDriver` `[E]`; imports the tools runtime `:22` `[E]`
5. `src/workflow/steps/prompt.ts:282` `runPromptStep` `[E]`; `:114` `launchToolFor` `[E]`
6. `packages/runtime-tools/src/step.ts:99` `stepLauncher` `[E]` starts the member's tool
7. Judgment: a `teamai-score` step runs scorers `scorers/*.md` `[I]` (AGENTS.md:25 rule, `AGENTS.md:25` `[E]`)

### Chain 5: external step runtime (spawn over stdio)
1. Driver definition names `use: sandbox`; `runtimes/teamai-sandbox.yaml:3` `entry: { bin: teamai-runtime-sandbox }` `[E]`
2. `src/workflow/runtimes/sources.ts:14` imports `stdioStepRuntime` `[E]`
3. `src/workflow/runtimes/stdio.ts:377` `spawnCommand(command, args, { stdio: ['pipe','pipe','pipe'] })` `[E]`
4. JSON lines over stdio per `packages/runtime-protocol/src/protocol.ts:576` `RuntimeRequestSchema` `[E]`
5. The child is `packages/runtime-sandbox/src/main.ts` (built as `runtime-sandbox`, `tsup.config.ts:57`) `[E]`
6. `packages/runtime-sandbox/src/runtime.ts:555` `serveRuntime({ name: 'sandbox', ... })` `[E]` → `packages/runtime-kit/src/serve.ts:112` `serveRuntime` `[E]`
7. Containers via providers `packages/runtime-sandbox/src/providers/cli.ts` `[I]`

### Chain 6: dashboard request
1. `src/index.ts:1451` `.command('dashboard')`; default port `:1453` `[E]`; `:1455` imports `startDashboard` `[E]`
2. `src/dashboard.ts:52` `startDashboard` `[E]`; `:1013` `createServer`; `:1036` `listen(serverPort, '127.0.0.1')` `[E]`
3. `src/dashboard.ts:495` `handleRequest` `[E]`; `:505` write guard `isLocalWrite` `[E]`
4. `src/dashboard.ts:737` `/api/workflows` dispatch `[E]` → `:306` `handleWorkflows` `[E]`
5. `:276` `loadReportedHistory`; `:278` imports `listReportedRuns` from `src/dashboard/workflow-runs.ts` `[E]`

### Chain 7: `teamai init <url>` (partly `[I]`)
1. `src/index.ts:209` `.command('init')` `[E]`; action `:229`; `src/index.ts:231` imports `./init.js` and `:232` calls `init(...)` `[E]`
2. `src/init.ts:2073` `init` `[E]`; imports the provider registry `src/init.ts:12` `[E]`
3. `src/init.ts:2459` "Cloning team repo" spinner `[E]`. The clone callee is `provider.cloneRepo` (`src/init.ts:2466`). `src/clone.ts:271` `shallowClone` is used by `src/import-repo.ts:327`, not by init.
4. Hook installation from init: `reconcileHooksForInit` (`src/init.ts:1162`, step 5).

## 7. Glossary (internal terms)

Source for definitions is `docs/dev/glossary.md` unless noted. Terms not in the glossary are marked `[not in glossary]`.

| Internal term | Meaning | Source |
|---|---|---|
| Team repo | Git repo that holds the team's resources | glossary.md:101 |
| Team repo mode | `git`, `http` or `self`; where the team repo lives | glossary.md:109 |
| Team root | Top of the team repo, outside any namespace | glossary.md:91 |
| Active namespace | Namespace the member's role selects | glossary.md:95 |
| Layer | Where a definition comes from: teamai default, team root, active namespace | glossary.md:79 |
| Teamai default | A shipped resource named `teamai-<name>`; a team replaces it at the team root | glossary.md:83 |
| Scope | Where teamai installs: workspace or user | glossary.md:117 |
| Workspace | Directory set up with `teamai init` in workspace scope | glossary.md:121 |
| Data home | `~/.teamai` (user) or `~/.teamai/projects/<slug>` (workspace) | glossary.md:133 |
| Tool | An AI coding tool teamai delivers to | glossary.md:25 |
| Tool instance | A tool a team or member adds, in `tools/<name>.yaml` | glossary.md:29 |
| Agent resource | A thing teamai delivers to an agent harness | glossary.md:39 |
| Resource folder | A resource written as a directory with a marker file | glossary.md:67 |
| Marker file | The file whose presence makes a directory a resource folder | glossary.md:63 |
| Delivered folder | Pull's copy of a resource folder, one per version | glossary.md:71 |
| Driver | What moves a run's steps forward: `local`, `skill`, or a team script | glossary.md:154 |
| Driver definition | `drivers/<name>.yaml`: step runtimes that run each step | glossary.md:158 |
| Step runtime | Where a step's work runs: host slot, `tools` runtime, or an external program | glossary.md:162 |
| Runtime protocol | JSON lines teamai and an external step runtime exchange on stdio, protocol 1 | glossary.md:166 |
| Host slot | The step runtime in teamai's process that runs command steps | glossary.md:174 |
| `tools` runtime | Launches this machine's tools for prompt steps; `use: tools` | glossary.md:182 |
| Session host | The coding session `--driver skill` adopts | glossary.md:186 |
| Attempt | One try of a step on a step runtime | glossary.md:190 |
| Lease | What `teamai workflow next` grants a driver: one attempt | glossary.md:194 |
| Place | Where an attempt works: a step workspace or what a runtime makes around it | glossary.md:202 |
| Held place | A place kept open after its step ends | glossary.md:206 |
| Fleet | Installs of one business repo that take attempts in a pool | glossary.md:226 |
| Handoff | A run passing to another driver or install | glossary.md:250 |
| Agent wait budget | Processes and files a hook or pull costs on its first and second run | glossary.md:260 |
| Shortcut | A feature command that starts its default workflow through `runShortcut` | AGENTS.md:23 |
| Scorer | The judge of AI work, `scorers/<name>.md` | AGENTS.md:25 |
| `runShortcut` | Code: starts a default workflow on the configured driver | `src/workflow-commands.ts:816` `[E]` `[not in glossary]` |
| teamwiki / evidence | Code: `teamwiki/evidence/code/<slug>` holds code facts from `import --dir` | `src/import-codebase.ts:310` `[E]` `[not in glossary]` |

## 8. Uncertain items

- `[A]` Workflow-to-driver link: `startDriven` (`src/workflow-commands.ts:685`) to `withPassScoring` (`:191`) to `runLocalDriver` (`:208`) was read by grep, not traced end to end.
- `[A]` Shared utilities importing CLI core: 39 edges from `src/utils/` to root `src/*.ts` `[E]`. Confirm whether this is an intentional layering exception.
- `[A]` Codebase knowledge layer: L3 (chosen) or L2, since it is started by a workflow.
- `[A]` CLI command count: 164 static registrations; the user-visible count was not measured (the CLI was not run, to avoid writing to `~/.teamai`).
- `[A]` Dashboard routes were counted statically, not exercised at runtime.
- `[I]` `FS` from the workflow engine to default resources (C3 to C11): the import of `packageRoot` is in `default-workflows.ts:5`, but the workflow engine's own read was not traced.
- `[I]` Tool adapters write nothing into tool configs: consistent with the import graph, but `packages/tool-core/src/sessions/fs.ts` has write-matching calls that were not read.
- `[I]` Chain 4's external tool process and chain 5's container provider are inferred from `spawn` sites, not traced to the tool binary.
- Team repo `http` mode: `assertHttpEndpoint` (`src/local-agent.ts:588-598`, called from `src/source.ts:765`) accepts only `http:` and `https:` URLs.
- `[not verified]` Evidence figures from the import (13,807 facts, 1,244 files, 40 call chains) were not re-derived.
- `[not verified]` Which of the 17 tool families need per-family checks: not checked one by one.
- `[not verified]` Chinese-language comments in production code. AGENTS.md forbids them. `src/import.ts:104,134` `[E]` have Chinese comments, and 59 non-test files in `src/` and `packages/` contain CJK characters `[E]` (grep). Whether all 59 are comments or strings was not checked. Not a K1 finding; recorded for the maintainers.

## 9. Corrections to the previous draft

| Draft claim | Verified | Status |
|---|---|---|
| Dashboard entry `src/dashboard/http.ts` | Server is `src/dashboard.ts:1013`; `http.ts` holds request helpers | Wrong |
| Dashboard HTTP count ~25 | 24 HTTP endpoints (section 4) | Changed |
| MQ: 2 hits, likely false positives | Confirmed: in-process event and diagnostics APIs; 0 real MQ | Confirmed (refined) |
| 13 components; 4 layers | 13 components; 4 layers + foundation + dev | Confirmed (layers added) |
| Tool adapters "about 20" | 21 `tool-*` packages (17 families + 4 infra); `TOOL_IDS` 25 | Changed |
| Resource sync entry `getHandler` (`src/resources/index.ts:36`) | Confirmed | Confirmed |
| Pull uses `getAllHandlers` | Pull uses `getHandler(type)` at `src/pull.ts:760`; `getAllHandlers` is used by `src/status.ts` | Wrong |
| Workflow engine entry `src/workflow/engine.ts` | `engine.ts` holds envelope and report helpers. Entry: `workflowStart` (`src/workflow-commands.ts:505`) | Changed |
| Runtimes entry `packages/runtime-kit/src/serve.ts:112` | Confirmed | Confirmed |
| Hooks entry `hooks/`, `src/hook-handlers.ts` | Confirmed; add `src/hook-dispatch-cli.ts:461`, `src/bin.ts:13` | Confirmed (refined) |
| Scripts entry `scripts/verify/observer.ts:236` | Line exists, but the entry is `scripts/verify.mjs` | Changed |
| Lint rules entry `oxlint-plugin-teamai/anti-slop/rules/no-reflect-apply.ts:6` | Line is a rule definition; the registry is `oxlint-plugin-teamai/index.js:63` | Changed |
| Import `--dir` goes straight to `src/wiki-engine/` | It starts the `teamai-import-from-repo` workflow via `runShortcut` (`src/import-from-repo.ts:144`) | Changed |
| Session-start hook runs pull | Confirmed with lines (chain 2) | Confirmed |
| Init clones the team repo and installs hooks | Clone spinner at `src/init.ts:2459` confirmed; the callee is `provider.cloneRepo` (`:2466`) and hooks are installed by `reconcileHooksForInit` (`:1162`) | Confirmed |
| CLI about 164 commands | 164 `.command(` calls in `src/index.ts`, plus about 11 elsewhere | Confirmed (refined) |
| Matrix: CLI to Dashboard SPAWN `[I]` | In-process import `src/index.ts:1455` | Wrong |
| Matrix: Hooks row all `—` | Hooks call CLI core, Resource sync, Workflow, Sessions | Wrong |
| Matrix: Runtimes row all `—` | Runtimes call Tool adapters and Shared utilities | Wrong |
| Matrix: Workflow to Runtimes SPAWN `[I]` | CALL `[E]` (`local-driver.ts:22`) and SPAWN `[E]` (`stdio.ts:377`) | Changed |
| Matrix: Tool adapters to Workflows FS (writes into each tool's config) | Tool packages do not write tool configs; Resource sync does (`src/resources/base.ts:172`) | Wrong |
| Team repo `blackened-blue/teamai` | Removed: not derivable from this repo and specific to one environment | Removed |
| Evidence facts (13,807, 40 call chains) | Not re-derived | `[not verified]` |

Added components the draft omitted: Default resources (`drivers/`, `runtimes/`, `sandboxes/`, `workflows/`, `scorers/`, `skills/`), Sessions and scoring (`src/session-flow/`, `src/benchmark/`, `src/token-usage/`), Local agent (`src/local-agent.ts`, in C1).

## 10. Questions for confirmation ①

1. Are the 4 layers and the 13 components right? In particular: is Codebase knowledge L3 or L2, and is Shared utilities P1?
2. Dashboard: keep HTTP with 24 endpoints (section 4), and P2 criticality?
3. CLI core: confirm NONE for the 164 commands, rather than a separate CLI type. Should the command count be reported separately?
4. MQ: confirm 0 (the 2 import hits are in-process event APIs).
5. RPC: confirm NONE. Should runtime protocol 1 (JSON lines with zod schemas) count as an RPC protocol instead?
6. Local agent: outbound HTTP client with 5 logical routes. Count it under HTTP, or leave it out of inbound interfaces?
7. The layering inversion (C12 imports C1, 39 edges; C6 imports C1, 39 import lines in 27 files): intentional, or a finding to fix?

## Appendix: reproducing the counts

- `k1-work/import_matrix.py` (run with `python3 -I import_matrix.py <repo>`) produces `k1-work/matrix.json`: per-component file counts and directed import-edge counts (production files, tests excluded).
- `k1-work/effects.py` counts spawn, HTTP, git and file-write sites per area.
- Both scripts read the repo only. Neither writes to it.

## Corrections found during K2

These were checked against the code by the K2 agents. The sections above are the original K1 text; where they conflict, these corrections apply.

- C2 writes: `src/resources/base.ts:172` writes a tombstone into the team-repo checkout. It is not a write into a tool home. (Doc 07.)
- C1 root module count is 216, not about 179. Registrations: 44 at root (23 leaf commands and 21 groups) and 120 nested, total 164. The 68/96 split does not reproduce. (Doc 13.)
- C1 dashboard port option is at `src/index.ts:1453`. (Doc 12.)
- C4 Dashboard server entry: `src/dashboard.ts`. Routes: 24 HTTP endpoints on 19 `/api/` route branches (17 exact paths, plus 4 distribution and 3 workflow sub-routes). Non-API routes: `/`, `/events`, `/kb-report`, and OPTIONS handling. (Doc 12.)
- C6 Git providers are not "outbound HTTP only". They spawn `gh`, `gf`, `cnb` and `git`, make 32 `fetch()` call sites (not 12) plus 2 `https.request` sites, and run `npm install -g` for the CNB CLI at `cnb-cli.ts:132`. (Doc 03.)
- C6 imports root-level modules 39 times in 27 files (35 from `src/types.ts`, 3 from `src/mr-threads.ts`, 1 from `src/package-info.ts`), not 10 edges. (Doc 03.)
- C12 Shared utilities holds domain modules too (for example `git.ts` at 2,456 lines, `branch-worktree.ts`, `search-index.ts`). The layering inversion is 39 root-level import lines from 24 files. (Doc 01.)
- C11 `agents/` is delivered by `builtin-agents.ts`, outside `RESOURCE_LAYOUTS`. (Doc 02.)
- C9 Tool adapters do write transcripts through `writeSession` (`src/session-flow/agent-session.ts:367`, `packages/tool-core/src/formats/claude-code.ts:926`, `codex.ts:1095`). The earlier statement that they write nothing is wrong. (Doc 04.)
- C7 `--dir` publishes by direct push (`src/import-from-repo.ts:501`), not by MR. The evidence write is `publishStaging` (`src/import-codebase.ts:460-464`). `:310` is a read. (Doc 06.)
- C10 Runtimes: the matrix row shows a call into C1, but `k1-work/matrix.json` has no Runtimes-to-CLI-core edge. Treat that cell as unconfirmed. (Doc 05.)
- Session platforms: 20, not 21. (Doc 09.)
- The map omits `src/scorers/` (the scoring core), the six non-local driver definitions under `drivers/`, and the reserved driver names. (Docs 08, 09.)
- Language rule: non-test source files contain CJK characters, against AGENTS.md. The K1 review found 19 files in C6 and C12 (8 in C12, 11 in C6). `gf-cli.ts:218` is a user-visible Chinese spinner label. The K2 documents themselves contain none. These are a repository issue, not a documentation issue; no change was made to the repository.
- Code notes for maintainers (not fixed): `hook-handlers.ts:1411` names `SUBAGENT_STOP_TOOLS` in `builtin-hooks.ts`, which does not exist (stale comment). The `bin.ts` comment suggests a wider fast path than `FAST_EVENTS` (post-tool-use and prompt-submit only). `repo-cache.ts` and `cache-index.ts` both define `getCacheRoot` (duplicate).
- Still unverified (see the documents' [not verified] markers): whether a team `agents/` folder replaces teamai-recall; whether GitHub's credential-helper write is undone on uninstall; hook uninstall ordering; the startDriven-to-withPassScoring link; the CLI group counts at runtime.
