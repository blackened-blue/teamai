# teamai-cli Knowledge Graph Triples
<!-- search-anchor: knowledge graph, triples, multi-hop reasoning, reverse reachability, graph ontology, subject predicate object -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Answers multi-hop questions such as "which tables does A ultimately write to?" (no tables exist: the store is files), "who does A depend on indirectly?", and "which config reaches which behaviour?". |
| Core value | Explicit triples with a Confidence label and a numeric Score on every row, a multi-hop path index, and a reverse reachability index. |
| Use cases | Walking from a symptom to its owner, finding the blast radius of a config or store, checking whether a relation is documented before relying on it. |
| Triple count | See the Summary section at the end (counted from the table). |

Every triple carries Confidence (`EXTRACTED`, `INFERRED`, or `AMBIGUOUS`) and Score. The mapping is EXTRACTED = 1.0, INFERRED = 0.6 to 0.9, AMBIGUOUS = 0.1 to 0.3. No row uses 0.5 as a default. Scoring rule used:
- EXTRACTED 1.0: stated in a component document and, for most rows, re-read in code.
- INFERRED 0.8: found by the K1 import scan but not stated in a component document (structural evidence).
- INFERRED 0.7: inferred from naming or folder layout alone.
- AMBIGUOUS 0.2 or 0.3: documents or scan conflict, or the edge was not found where it was claimed.

## Ontology
Entity types. There are no tables or queues in teamai, so the types for those are replaced by `Store`.

| Type | Meaning | Examples |
|---|---|---|
| Service | A component, C1 to C13 | `C2 Resource sync` |
| Handler | A hook handler or a resource handler | `pullHandler`, `teamai-mr-hint` |
| Config | A configuration key, env var, file, or param | `GITLAB_URL`, `workflows.driver` |
| API | A CLI command or an HTTP route | `teamai pull`, `POST /api/resources/skills/exclusions` |
| ErrorCode | A code, class, or message the product emits | `driver_running`, `RepoNotFoundError` |
| Store | A file or directory teamai reads or writes (replaces Table and Queue) | `~/.teamai/dashboard/events.jsonl`, run record |
| External | A platform, host CLI, binary, or provider outside teamai | `gh`, `api.gitcode.com`, `docker` |

Predicates. The first seven come from the design spec. `REGISTERS`, `SPAWNS`, `DELIVERS_TO` are added because the documents use these relations.

| Predicate | Subject type to object type | Meaning |
|---|---|---|
| CALLS | Service, Handler, API to Service, Handler, External | Invokes or imports |
| PUBLISHES | Service to Store or External | Emits a message or file for others |
| CONSUMES | Service to Store | Reads a message or file emitted by another |
| READS | Service, Handler to Store, Service | Reads data |
| WRITES | Service, Handler to Store | Writes data |
| CONFIGURES | Config to Service, Handler | Changes a behaviour |
| MAPS_TO | ErrorCode to Service or ErrorCode | Owner or internal class |
| REGISTERS | Handler to event | Attached to a hook event |
| SPAWNS | Service to External | Starts a child process |
| DELIVERS_TO | Service, Handler to Store, External | Places content in a tool home or repo |

## Explicit triples
Columns: ID, Subject, Predicate, Object, Protocol or scenario, Confidence, Score, Basis. Basis codes follow G1: `13 §Flow B` is `13_CLI_Core_Design.md`, section Flow B. `path:line` is repository code at commit 56fabd9e.

### Service-level calls
| ID | Subject | Predicate | Object | Protocol or scenario | Confidence | Score | Basis |
|---|---|---|---|---|---|---|---|
| T001 | C1 CLI core | CALLS | C2 Resource sync | in-process import, pull and init | EXTRACTED | 1.0 | 13 §Flow B; `src/index.ts:278-283` |
| T002 | C1 CLI core | CALLS | C3 Workflow engine | `workflowStart` | EXTRACTED | 1.0 | 13 §Flow D; `src/index.ts:882` |
| T003 | C1 CLI core | CALLS | C4 Dashboard | `startDashboard` | EXTRACTED | 1.0 | 13 §Flow F; `src/index.ts:1455` |
| T004 | C1 CLI core | CALLS | C5 Hooks | `hookDispatchCli` | EXTRACTED | 1.0 | 13 §Interface; `src/index.ts:1554` |
| T005 | C1 CLI core | CALLS | C6 Git providers | init, bootstrap, import-repo | EXTRACTED | 1.0 | 03 §Upstream; `src/init.ts:1681` |
| T006 | C1 CLI core | CALLS | C7 Codebase knowledge | `importCmd` to `runShortcut` | EXTRACTED | 1.0 | 13 §Flow E; `src/import-from-repo.ts:144` |
| T007 | C1 CLI core | CALLS | C8 Sessions and scoring | `registerSessionFlowCommands` | EXTRACTED | 1.0 | 13 §IF-20; `src/index.ts:1416` |
| T008 | C1 CLI core | CALLS | C9 Tool adapters | launch registry | EXTRACTED | 1.0 | 04 §Upstream; `src/launch-registry.ts:54` |
| T009 | C1 CLI core | CALLS | C10 Runtimes | 2 import edges | EXTRACTED | 1.0 | 05 §Upstream |
| T010 | C1 CLI core | CALLS | C12 Shared utilities | `@teamai/shared/log`, `home` | EXTRACTED | 1.0 | 13 §Downstream |
| T011 | C1 CLI core | READS | C11 Default resources | built-in deployers read `packageRoot` | EXTRACTED | 1.0 | 02 §Upstream; `src/builtin-rules.ts:205` |
| T012 | C2 Resource sync | CALLS | C3 Workflow engine | `syncWorkflows` | EXTRACTED | 1.0 | 08 §Upstream; `src/pull.ts:3741` |
| T013 | C2 Resource sync | CALLS | C5 Hooks | `injectHooksToAllTools` | EXTRACTED | 1.0 | 10 §Flow C; `src/pull.ts:3733` |
| T014 | C2 Resource sync | CALLS | C5 Hooks | `reconcileTeamHooksForConfig` | EXTRACTED | 1.0 | 10 §Flow C; `src/pull.ts:4813` |
| T015 | C2 Resource sync | CALLS | C6 Git providers | `getProvider` in push | EXTRACTED | 1.0 | 03 §Upstream; `src/push.ts:445` |
| T016 | C2 Resource sync | CALLS | C9 Tool adapters | `locate`, `writable` | EXTRACTED | 1.0 | 07 §Downstream; `src/locate.ts:358,415` |
| T017 | C2 Resource sync | READS | C11 Default resources | `packageRoot` resolver | EXTRACTED | 1.0 | 07 §Downstream; `src/resources/resolver.ts:6` |
| T018 | C2 Resource sync | CALLS | C12 Shared utilities | shared helpers | EXTRACTED | 1.0 | 07 §Downstream; `src/resources/base.ts:8` |
| T019 | C3 Workflow engine | CALLS | C6 Git providers | PR delivery | EXTRACTED | 1.0 | 03 §Upstream; `src/workflow/pr-delivery.ts:248` |
| T020 | C3 Workflow engine | CALLS | C9 Tool adapters | `launchToolFor` | EXTRACTED | 1.0 | 08 §Downstream; `src/workflow/steps/prompt.ts:114` |
| T021 | C3 Workflow engine | CALLS | C10 Runtimes | `toolsStepRuntime` import | EXTRACTED | 1.0 | `src/workflow/drivers/local/local-driver.ts:22` |
| T022 | C3 Workflow engine | SPAWNS | External runtime binary | stdio child, protocol 1 | EXTRACTED | 1.0 | `src/workflow/runtimes/stdio.ts:377` |
| T023 | C3 Workflow engine | CALLS | C8 Sessions and scoring | score runs | INFERRED | 0.8 | K1 §5 import scan |
| T024 | C3 Workflow engine | CALLS | C12 Shared utilities | shared helpers | INFERRED | 0.8 | K1 §5 import scan |
| T025 | C3 Workflow engine | READS | C11 Default resources | default workflows, drivers, runtimes | INFERRED | 0.7 | 08 §Downstream; `src/folder-markers.ts:16` (naming) |
| T026 | C3 Workflow engine | CALLS | C5 Hooks | hook module import | AMBIGUOUS | 0.2 | K1 §5 only; `src/workflow/engine.ts` has no hook import (G1 D3) |
| T027 | C3 Workflow engine | CALLS | C1 CLI core | `workflow-commands.ts` root module | AMBIGUOUS | 0.3 | K1 §5; 08 assigns that file to C3 (G1 D7) |
| T028 | C4 Dashboard | CALLS | C1 CLI core | `dashboard-collector` | EXTRACTED | 1.0 | 12 §Downstream |
| T029 | C4 Dashboard | CALLS | C2 Resource sync | resources, layered, distribution views | EXTRACTED | 1.0 | 12 §Downstream; `src/dashboard/resources.js` |
| T030 | C4 Dashboard | CALLS | C3 Workflow engine | `workflow-runs` view | EXTRACTED | 1.0 | 12 §Downstream; `src/dashboard.ts:278,329` |
| T031 | C4 Dashboard | CALLS | C6 Git providers | self-improvement view | EXTRACTED | 1.0 | 03 §Upstream; `src/dashboard/self-improvement.ts:206` |
| T032 | C4 Dashboard | CALLS | C8 Sessions and scoring | scorers, benchmarks, session sharing | EXTRACTED | 1.0 | 12 §Downstream; `src/dashboard/scorers.js:399` |
| T033 | C4 Dashboard | CALLS | C9 Tool adapters | `/api/sessions`, `/api/tokens` | EXTRACTED | 1.0 | 04 §Upstream; `src/dashboard.ts:538,602` |
| T034 | C5 Hooks | CALLS | C2 Resource sync | pull handler, dynamic import | EXTRACTED | 1.0 | `src/hook-handlers.ts:148` |
| T035 | C5 Hooks | CALLS | C3 Workflow engine | attempt marker | EXTRACTED | 1.0 | 10 §Downstream; `src/hook-handlers.ts:442` |
| T036 | C5 Hooks | CALLS | C4 Dashboard | dashboard collector | EXTRACTED | 1.0 | 10 §Downstream; `src/hook-handlers.ts:547` |
| T037 | C5 Hooks | CALLS | C8 Sessions and scoring | session capture, finished sessions | EXTRACTED | 1.0 | 10 §Downstream; `src/hook-handlers.ts:149,167` |
| T038 | C5 Hooks | CALLS | C9 Tool adapters | tool registry in builtin hooks | EXTRACTED | 1.0 | `src/builtin-hooks.ts:10` |
| T039 | C5 Hooks | CALLS | C12 Shared utilities | log, home | EXTRACTED | 1.0 | 10 §Downstream |
| T040 | C5 Hooks | CALLS | C1 CLI core | root-module imports | EXTRACTED | 1.0 | `src/hook-handlers.ts:16-25` |
| T041 | C6 Git providers | CALLS | C1 CLI core | root-level import lines | EXTRACTED | 1.0 | 03 §Known inconsistency 8; `src/providers/registry.ts:8` |
| T042 | C6 Git providers | CALLS | C12 Shared utilities | `spawnCommand` | EXTRACTED | 1.0 | `src/providers/github/gh-cli.ts:2` |
| T043 | C7 Codebase knowledge | CALLS | C1 CLI core | 38 edges | EXTRACTED | 1.0 | 06 §Downstream |
| T044 | C7 Codebase knowledge | CALLS | C3 Workflow engine | `runShortcut` | EXTRACTED | 1.0 | 06 §Core Flows; `src/import-from-repo.ts:144` |
| T045 | C7 Codebase knowledge | CALLS | C6 Git providers | MR import, 7 edges | EXTRACTED | 1.0 | 06 §Downstream |
| T046 | C7 Codebase knowledge | CALLS | C10 Runtimes | import-from-repo, 3 edges | EXTRACTED | 1.0 | 06 §Downstream |
| T047 | C7 Codebase knowledge | CALLS | C9 Tool adapters | import-local, 1 edge | EXTRACTED | 1.0 | 06 §Downstream |
| T048 | C7 Codebase knowledge | CALLS | C2 Resource sync | import-local, 1 edge | EXTRACTED | 1.0 | 06 §Downstream |
| T049 | C7 Codebase knowledge | CALLS | C12 Shared utilities | git helpers, 84 edges | EXTRACTED | 1.0 | 06 §Downstream |
| T050 | C7 Codebase knowledge | READS | C11 Default resources | FS edge | INFERRED | 0.7 | K1 §5 `FS [I]` |
| T051 | C8 Sessions and scoring | CALLS | C3 Workflow engine | `teamai-score` runs | EXTRACTED | 1.0 | 09 §Downstream; 08 §Upstream |
| T052 | C8 Sessions and scoring | CALLS | C9 Tool adapters | session readers, token formats | EXTRACTED | 1.0 | 09 §Downstream; `src/token-usage/index.ts:12-22` |
| T053 | C8 Sessions and scoring | CALLS | C10 Runtimes | 1 edge | EXTRACTED | 1.0 | 05 §Upstream |
| T054 | C8 Sessions and scoring | CALLS | C2 Resource sync | K1 matrix cell | INFERRED | 0.8 | K1 §5 (not stated in 09 or 07) |
| T055 | C8 Sessions and scoring | CALLS | C5 Hooks | K1 matrix cell | INFERRED | 0.8 | K1 §5 (10 states the reverse) |
| T056 | C8 Sessions and scoring | CALLS | C4 Dashboard | dashboard-collector, dashboard/workspaces and dashboard/benchmarks imports | INFERRED | 0.8 | grep: `src/session-flow/captures.ts:125`, `session-work.ts:446`, `scoring.ts:77`, `session-cmd.ts:50`; `src/benchmark/report.ts:112`, `start.ts:113`; no component document states it (G1 row 99) |
| T057 | C8 Sessions and scoring | CALLS | C12 Shared utilities | K1 matrix cell | INFERRED | 0.8 | K1 §5 |
| T058 | C9 Tool adapters | CALLS | C1 CLI core | launch registry, 8 edges | EXTRACTED | 1.0 | 04 §Downstream |
| T059 | C9 Tool adapters | CALLS | C2 Resource sync | launch context, 3 edges | EXTRACTED | 1.0 | 04 §Downstream |
| T060 | C9 Tool adapters | CALLS | C8 Sessions and scoring | tool registry, 4 edges | EXTRACTED | 1.0 | 04 §Downstream |
| T061 | C9 Tool adapters | CALLS | C10 Runtimes | re-export of runtime-protocol in `src/launch-context.ts`; owner unclear | AMBIGUOUS | 0.3 | `src/launch-context.ts:100`; 04 no longer lists it (G1 D4) |
| T062 | C9 Tool adapters | CALLS | C12 Shared utilities | 101 edges | EXTRACTED | 1.0 | 04 §Downstream |
| T063 | C10 Runtimes | CALLS | C9 Tool adapters | confined launch, 34 edges | EXTRACTED | 1.0 | 05 §Downstream |
| T064 | C10 Runtimes | CALLS | C12 Shared utilities | 80 edges | EXTRACTED | 1.0 | 05 §Downstream |
| T065 | C10 Runtimes | CALLS | C1 CLI core | 38 root imports under `src/workflow/runtimes` | AMBIGUOUS | 0.3 | K2 correction; `cancelled.ts:3` (G1 D5) |
| T066 | C12 Shared utilities | CALLS | C1 CLI core | 39 root import lines from 24 files | EXTRACTED | 1.0 | 01 §Known inconsistency 6 |
| T067 | C12 Shared utilities | CALLS | C2 Resource sync | K1 matrix cell | INFERRED | 0.8 | K1 §5 |
| T068 | C12 Shared utilities | CALLS | C3 Workflow engine | K1 matrix cell | INFERRED | 0.8 | K1 §5 |
| T069 | C12 Shared utilities | CALLS | C4 Dashboard | K1 matrix cell | INFERRED | 0.8 | K1 §5 |
| T070 | C12 Shared utilities | CALLS | C9 Tool adapters | K1 matrix cell | INFERRED | 0.8 | K1 §5 |
| T071 | C12 Shared utilities | CALLS | C10 Runtimes | K1 matrix cell | INFERRED | 0.8 | K1 §5 |
| T072 | C13 Dev and verification | CALLS | C1 CLI core | `scripts/command-table.ts` imports `src/index.js` | EXTRACTED | 1.0 | 11 §Downstream; `scripts/command-table.ts:7` |
| T073 | C13 Dev and verification | CALLS | C2 Resource sync | scripts import `src/pull.js` | EXTRACTED | 1.0 | 11 §Downstream |
| T074 | C13 Dev and verification | CALLS | C8 Sessions and scoring | `doctor.ts` imports pricing | EXTRACTED | 1.0 | `scripts/verify/doctor.ts:12` |
| T075 | C13 Dev and verification | CALLS | C9 Tool adapters | `TOOL_IDS` in verify instances | EXTRACTED | 1.0 | 11 §Downstream; `scripts/verify/instances.ts:13` |
| T076 | C13 Dev and verification | CALLS | C10 Runtimes | runtime-sandbox modules | EXTRACTED | 1.0 | 11 §Downstream |
| T077 | C13 Dev and verification | READS | C11 Default resources | budget script imports defaults | EXTRACTED | 1.0 | `scripts/agent-context-budget.ts:12-13` (G1 D1) |
| T078 | C13 Dev and verification | CALLS | C3 Workflow engine | K1 matrix cell | INFERRED | 0.8 | K1 §5 |
| T079 | C13 Dev and verification | CALLS | C12 Shared utilities | K1 matrix cell | INFERRED | 0.8 | K1 §5 |

### External calls and spawns
| ID | Subject | Predicate | Object | Protocol or scenario | Confidence | Score | Basis |
|---|---|---|---|---|---|---|---|
| T080 | C6 Git providers | SPAWNS | `gh` CLI | PR create, list, check runs | EXTRACTED | 1.0 | 03 §Interface; `src/providers/github/gh-cli.ts:14` |
| T081 | C6 Git providers | SPAWNS | `gf` CLI | TGit commands through `bash -c` | EXTRACTED | 1.0 | 03 §Interface; `src/providers/tgit/gf-cli.ts:73` |
| T082 | C6 Git providers | SPAWNS | `cnb` CLI | PR create, clone | EXTRACTED | 1.0 | 03 §Interface; `src/providers/cnb/cnb-cli.ts:404` |
| T083 | C6 Git providers | SPAWNS | `git` binary | clone, config, version | EXTRACTED | 1.0 | 03 §Interface; `src/providers/git/index.ts:31` |
| T084 | C6 Git providers | SPAWNS | `npm` (global install of CNB CLI) | 120 s timeout | EXTRACTED | 1.0 | 03 §Flow 7; `src/providers/cnb/cnb-cli.ts:132` |
| T085 | C6 Git providers | CALLS | api.github.com | HTTPS REST | EXTRACTED | 1.0 | 03 §Interface |
| T086 | C6 Git providers | CALLS | GitLab REST (`api/v4`) | HTTPS REST | EXTRACTED | 1.0 | 03 §Interface; `src/providers/gitlab/gitlab-api.ts:32` |
| T087 | C6 Git providers | CALLS | git.woa.com (`/api/v3`) | HTTPS REST | EXTRACTED | 1.0 | 03 §Interface; `src/providers/tgit/rest-auth.ts:20` |
| T088 | C6 Git providers | CALLS | api.gitcode.com (`/api/v5`) | HTTPS REST | EXTRACTED | 1.0 | 03 §Interface; `src/providers/gitcode/gitcode-api.ts:34` |
| T089 | C2 Resource sync | CALLS | team repo remote | git fetch, `team-ref` | EXTRACTED | 1.0 | 07 §Flow A; `src/team-ref.ts:109` |
| T090 | C10 Runtimes | SPAWNS | provider CLIs (docker, podman, sbx) | sandbox providers | EXTRACTED | 1.0 | 05 §Downstream; `packages/runtime-sandbox/src/providers/cli.ts` |
| T091 | C3 Workflow engine | SPAWNS | AI tool process | `stepLauncher` starts the tool | EXTRACTED | 1.0 | 05 §Architecture; `packages/runtime-tools/src/step.ts:46,99` |
| T092 | C5 Hooks | SPAWNS | detached `--bg-only` child | background handlers | EXTRACTED | 1.0 | 10 §Flow A; `src/hook-fast-path.ts:372` |
| T093 | C1 CLI core | CALLS | team endpoint for local agent | 5 HTTP routes | INFERRED | 0.7 | K1 §3; `src/local-agent.ts:253-257` (target unverified) |

### Store reads and writes
| ID | Subject | Predicate | Object | Protocol or scenario | Confidence | Score | Basis |
|---|---|---|---|---|---|---|---|
| T094 | C5 Hooks | WRITES | Store `~/.teamai/dashboard/events.jsonl` | dashboard-report handler | EXTRACTED | 1.0 | 12 §Data Model; `src/hook-handlers.ts:542` |
| T095 | C4 Dashboard | CONSUMES | Store `events.jsonl` | `fs.watch` plus 1 s stat poll | EXTRACTED | 1.0 | `src/dashboard.ts:133-144` |
| T096 | C4 Dashboard | PUBLISHES | browser page | SSE session list at `/events` | EXTRACTED | 1.0 | `src/dashboard.ts:910-935` |
| T097 | C4 Dashboard | READS | Store `requests.jsonl` | `/api/tokens` | EXTRACTED | 1.0 | 12 §Data Model; `src/dashboard.ts:615` |
| T098 | C3 Workflow engine | WRITES | Store run record `<dataHome>/workflows/runs/<id>.json` | `createRun`, `reconcileRun` | EXTRACTED | 1.0 | `src/workflow/store.ts:55,58` |
| T099 | C3 Workflow engine | WRITES | Store driver lock `runs/<id>.lock` | `withDriverLock` | EXTRACTED | 1.0 | `src/workflow/store.ts:62-63` |
| T100 | C4 Dashboard | READS | Store run records | `listLocalRuns` | EXTRACTED | 1.0 | `src/dashboard/workflow-runs.ts:364` |
| T101 | C2 Resource sync | WRITES | Store tombstones `<type>/.removed` | `addTombstone` | EXTRACTED | 1.0 | `src/resources/base.ts:165-172` |
| T102 | C2 Resource sync | WRITES | Store delivery ledger | `DeliveredHashes` | EXTRACTED | 1.0 | `src/resources/delivered-copies.ts:27` |
| T103 | C2 Resource sync | WRITES | Store `last-fetch.json` | TTL stamp | EXTRACTED | 1.0 | `src/pull.ts:133-135` |
| T104 | C2 Resource sync | WRITES | Store checkout record `places` | per workspace | EXTRACTED | 1.0 | `src/resources/places.ts:11` |
| T105 | C2 Resource sync | DELIVERS_TO | tool home (External) | placement by `locate` | EXTRACTED | 1.0 | 07 §Flow A; `src/locate.ts:358,415` |
| T106 | C5 Hooks | DELIVERS_TO | tool settings file (External) | hook entries from `reconcileHooks` | EXTRACTED | 1.0 | 10 §Flow C; `src/hooks.ts:3501` |
| T107 | C1 CLI core | DELIVERS_TO | tool homes | built-in `teamai-recall` rule and agent | EXTRACTED | 1.0 | 02 §Downstream; `src/builtin-rules.ts:66` |
| T108 | C1 CLI core | WRITES | Store `~/.teamai/debug.log` | `log.debug` | EXTRACTED | 1.0 | `src/index.ts:88` |
| T109 | C12 Shared utilities | WRITES | Store `~/.teamai/debug.log` | `writeToFile`, rotation at 5 MB | EXTRACTED | 1.0 | `packages/shared/src/debug-log.ts:18,89` |
| T110 | C8 Sessions and scoring | WRITES | Store session captures | `SessionCaptures.atStart` | EXTRACTED | 1.0 | `src/session-flow/captures.ts:98` |
| T111 | C8 Sessions and scoring | WRITES | Store label store | lock `scores/labels.lock` | EXTRACTED | 1.0 | `src/scorers/label-store.ts:117-121` |
| T112 | C8 Sessions and scoring | WRITES | team repo `sessions/` | scrubbed publish | EXTRACTED | 1.0 | 09 §Data Model; `src/session-flow/sync.ts:791` |
| T113 | C8 Sessions and scoring | WRITES | team repo `scores/` on teamai-reports | `score --push` | EXTRACTED | 1.0 | 09 §Data Model; `src/index.ts:1063` |
| T114 | C7 Codebase knowledge | WRITES | Store teamwiki evidence `evidence/code/<slug>` | `publishStaging` | EXTRACTED | 1.0 | `src/import-codebase.ts:310,460-464` |
| T115 | C7 Codebase knowledge | WRITES | Store run staging root | stage step | EXTRACTED | 1.0 | `src/import-from-repo.ts:183-200` |
| T116 | C7 Codebase knowledge | READS | Store incremental caches | `facts-cache.json` | EXTRACTED | 1.0 | `src/import-codebase.ts:18` |
| T117 | C6 Git providers | WRITES | member repo git config | `credential.helper` | EXTRACTED | 1.0 | `src/providers/cnb/cnb-cli.ts:308-309` |
| T118 | C6 Git providers | WRITES | process env `GITCODE_TOKEN` | set during auth, then deleted | EXTRACTED | 1.0 | `src/providers/gitcode/index.ts:81-85` |
| T119 | C9 Tool adapters | WRITES | tool session store (copy target) | `writeSession`, temp then rename | EXTRACTED | 1.0 | `src/session-flow/agent-session.ts:367`; `packages/tool-core/src/sessions/fs.ts:238` |
| T120 | C9 Tool adapters | READS | tool session store | `readSession` | EXTRACTED | 1.0 | `packages/tool-core/src/sessions/base.ts:101` |
| T121 | C13 Dev and verification | WRITES | Store verify world `world.json` | `rewriteLocked` | EXTRACTED | 1.0 | 11 §Data Model; `scripts/verify/world.ts:502` |
| T122 | C2 Resource sync | READS | Store team clone | resolver survey | EXTRACTED | 1.0 | 07 §Data Model |
| T123 | C5 Hooks | READS | Store hook payload temp files | `sweepStalePayloads` | EXTRACTED | 1.0 | `src/hook-dispatch-cli.ts:342` |
| T124 | C10 Runtimes | WRITES | stderr tail (in memory) | kept as 4000-character tail | EXTRACTED | 1.0 | `src/workflow/runtimes/stdio.ts:393` |

### Handler registrations
| ID | Subject | Predicate | Object | Protocol or scenario | Confidence | Score | Basis |
|---|---|---|---|---|---|---|---|
| T125 | `pullHandler` | REGISTERS | `session-start` (background) | timeout `PULL_TIMEOUT_MS` | EXTRACTED | 1.0 | `src/hook-handlers.ts:1360` |
| T126 | session capture handler | REGISTERS | `session-start` | `name: 'session-capture'` | EXTRACTED | 1.0 | 09 §Hook entry points; `src/hook-handlers.ts:187` |
| T127 | dashboard-report handler | REGISTERS | `session-end` (background) | write dashboard event | EXTRACTED | 1.0 | 10 §Handler table |
| T128 | votes-sync handler | REGISTERS | `stop` | gitOnly row | EXTRACTED | 1.0 | 10 §Handler table |
| T129 | new-checkout handler | REGISTERS | `post-checkout` | background | EXTRACTED | 1.0 | 10 §Handler table |
| T130 | git pull handler | REGISTERS | `post-merge` | `--tool git` | EXTRACTED | 1.0 | 10 §Handler table |

### API to component calls
| ID | Subject | Predicate | Object | Protocol or scenario | Confidence | Score | Basis |
|---|---|---|---|---|---|---|---|
| T131 | `teamai pull` (API) | CALLS | C2 Resource sync | `pull()` | EXTRACTED | 1.0 | 07 §Flow A; `src/pull.ts:3777` |
| T132 | `teamai workflow start` (API) | CALLS | C3 Workflow engine | `workflowStart` | EXTRACTED | 1.0 | `src/workflow-commands.ts:505` |
| T133 | `teamai import --dir` (API) | CALLS | C7 Codebase knowledge | `runShortcut` | EXTRACTED | 1.0 | 06 §Core Flows |
| T134 | `teamai score` (API) | CALLS | C8 Sessions and scoring | `scoreCommand` | EXTRACTED | 1.0 | `src/score-commands.ts:252` |
| T135 | `POST /api/resources/skills/exclusions` (API) | CALLS | C2 Resource sync | `setSkillExclusion` | EXTRACTED | 1.0 | 12 §API-22; `src/dashboard.ts:836` |
| T136 | `GET /api/tokens` (API) | CALLS | C9 Tool adapters | `readTokenUsage` | EXTRACTED | 1.0 | 04 §Core Flows; `src/dashboard.ts:602` |
| T137 | `POST /api/workflows/respond` (API) | CALLS | C3 Workflow engine | `answerFromDashboard` | EXTRACTED | 1.0 | 12 §API-16; `src/dashboard/workflow-runs.ts:608` |
| T138 | `teamai hook-dispatch` (API) | CALLS | C5 Hooks | `hookDispatchCli` | EXTRACTED | 1.0 | 10 §Interface IF-12 |

### Configuration relations
| ID | Subject | Predicate | Object | Protocol or scenario | Confidence | Score | Basis |
|---|---|---|---|---|---|---|---|
| T139 | `TEAMAI_DEFAULT_PROVIDER` | CONFIGURES | C6 Git providers | provider for bare `owner/repo` | EXTRACTED | 1.0 | 03 §Configuration; `src/providers/registry.ts:53-68` |
| T140 | `GITLAB_URL` | CONFIGURES | C6 Git providers | self-hosted GitLab host and API base | EXTRACTED | 1.0 | 03 §Configuration; `src/providers/registry.ts:178-194` |
| T141 | `GITHUB_TOKEN` | CONFIGURES | C6 Git providers | GitHub REST fallback and auth | EXTRACTED | 1.0 | 03 §Configuration; `src/providers/github/gh-cli.ts:161-163` |
| T142 | `SOURCE_PULL_TTL_MS` | CONFIGURES | C2 Resource sync | fetch refresh window (24 h) | EXTRACTED | 1.0 | 07 §Configuration; `src/types.ts:458` |
| T143 | `SESSION_START_FETCH_COOLDOWN_MS` | CONFIGURES | C2 Resource sync | session-start reuse window | EXTRACTED | 1.0 | 07 §Configuration; `src/pull.ts:141` |
| T144 | `INLINE_LOCK_WAIT_MS` | CONFIGURES | C2 Resource sync | partition lock wait | EXTRACTED | 1.0 | 07 §Configuration; `src/pull.ts:138` |
| T145 | `workflows.driver` | CONFIGURES | C3 Workflow engine | default driver for score and hooks | EXTRACTED | 1.0 | 08 §Configuration; `src/default-driver.ts:23` |
| T146 | `TEAMAI_RUNTIME_PROTOCOL` | CONFIGURES | C10 Runtimes | runtime start gate | EXTRACTED | 1.0 | 05 §Configuration; `packages/runtime-kit/src/serve.ts:115-118` |
| T147 | runtime grace window (15 s) | CONFIGURES | C10 Runtimes | cancel after attempt deadline | EXTRACTED | 1.0 | `src/workflow/runtimes/stdio.ts:27` |
| T148 | `LOGIN_TOOLS` | CONFIGURES | C10 Runtimes | tools whose login a runtime may take | EXTRACTED | 1.0 | 05 §Configuration; `src/workflow/runtimes/login.ts:33` |
| T149 | `FOREGROUND_HOOK_TIMEOUT_MS` | CONFIGURES | C5 Hooks | foreground handler budget (4500 ms) | EXTRACTED | 1.0 | 10 §Configuration; `src/hook-handlers.ts:74` |
| T150 | `PULL_TIMEOUT_MS` | CONFIGURES | C5 Hooks | pull-based hook handlers | EXTRACTED | 1.0 | 10 §Configuration; `src/hook-handlers.ts:109` |
| T151 | `hooks.yaml builtin.disabled` | CONFIGURES | C5 Hooks | builtin hooks turned off | EXTRACTED | 1.0 | 10 §Configuration; `src/resources/hooks.ts:51-56` |
| T152 | `dashboard --port` | CONFIGURES | C4 Dashboard | bind port on 127.0.0.1 | EXTRACTED | 1.0 | 12 §Configuration; `src/index.ts:1453` |
| T153 | `KB_SUMMARY_TTL_MS` | CONFIGURES | C4 Dashboard | 30 s windows for summaries | EXTRACTED | 1.0 | 12 §Configuration; `src/dashboard.ts:45` |
| T154 | `DASHBOARD_PID_CHECK_INTERVAL_MS` | CONFIGURES | C4 Dashboard | session end detection | EXTRACTED | 1.0 | 12 §Configuration; `src/types.ts:2482` |
| T155 | `TEAMAI_CACHE_DIR` | CONFIGURES | C12 Shared utilities | repo cache root | EXTRACTED | 1.0 | 01 §Configuration; `src/utils/cache-index.ts:97` |
| T156 | `TEAMAI_NONINTERACTIVE` | CONFIGURES | C12 Shared utilities | disables prompts | EXTRACTED | 1.0 | 01 §Configuration; `src/utils/prompt.ts:27-30` |
| T157 | `TEAMAI_INIT_PUSH_TIMEOUT_MS` | CONFIGURES | C12 Shared utilities | git stall timeout | EXTRACTED | 1.0 | 01 §Configuration; `src/utils/git.ts:189` |
| T158 | `MAX_LOG_BYTES` | CONFIGURES | C12 Shared utilities | debug log rotation | EXTRACTED | 1.0 | 01 §Configuration; `packages/shared/src/debug-log.ts:18` |
| T159 | `STEP_LAUNCH_ADAPTERS` | CONFIGURES | C9 Tool adapters | tools a step may name | EXTRACTED | 1.0 | 04 §Configuration; `src/tools.ts:52` |
| T160 | `COPY_LOCK_RETRY_MS` | CONFIGURES | C9 Tool adapters | copy lock retry interval | EXTRACTED | 1.0 | 04 §Configuration; `src/session-flow/agent-session.ts:291` |
| T161 | `tools/<name>.yaml` | CONFIGURES | C9 Tool adapters | tool instance keys | EXTRACTED | 1.0 | 04 §Configuration; `packages/tool-core/src/instance.ts:22` |
| T162 | `FLEET_GUARDIAN_ENV` | CONFIGURES | C1 CLI core | runs fleet guardian instead of command table | EXTRACTED | 1.0 | 13 §CF-06; `src/cli.ts:6` |
| T163 | `teamai-mr-hint lookback_days` | CONFIGURES | Handler `mr-hint` | MR lookback days | EXTRACTED | 1.0 | 02 §Configuration; `src/default-folders.ts:80` |
| T164 | `teamai-finished-sessions idle` | CONFIGURES | C8 Sessions and scoring | idle time before taking a session | EXTRACTED | 1.0 | 02 §Configuration; `src/default-folders.ts:89` |
| T165 | `sessions.publish` | CONFIGURES | C8 Sessions and scoring | archive to team repo | EXTRACTED | 1.0 | 09 §Configuration; `src/session-flow/session-policy.ts:125` |
| T166 | scorer template variables | CONFIGURES | C8 Sessions and scoring | variables a team scorer may read | EXTRACTED | 1.0 | 02 §Configuration; `src/default-scorers.ts:23-27` |
| T167 | `CODE_COLLECTION_VERSION` | CONFIGURES | C7 Codebase knowledge | incremental runs after format change | EXTRACTED | 1.0 | 06 §Configuration; `src/wiki-engine/code-knowledge/code-collector.ts:28` |

### Error codes and owners
| ID | Subject | Predicate | Object | Protocol or scenario | Confidence | Score | Basis |
|---|---|---|---|---|---|---|---|
| T168 | `driver_running` | MAPS_TO | C3 Workflow engine | run lock held | EXTRACTED | 1.0 | 08 §Error codes; `src/workflow/drivers/local/local-driver.ts:500-503` |
| T169 | `wrong_attempt` | MAPS_TO | C3 Workflow engine | attempt not leased | EXTRACTED | 1.0 | 08 §Error codes; `src/index.ts:904-906` |
| T170 | `runtime_not_accepted` | MAPS_TO | C10 Runtimes | runtime not accepted on machine | EXTRACTED | 1.0 | 05 §Data Flow; `src/index.ts:885` (boundary with C3) |
| T171 | `runtime_exited` | MAPS_TO | C10 Runtimes | external runtime failed to start | EXTRACTED | 1.0 | `src/workflow/runtimes/stdio.ts:379` |
| T172 | `runtime_not_found` | MAPS_TO | C10 Runtimes | `use: skill` or unknown name | EXTRACTED | 1.0 | 05 §Common issues; `src/workflow/runtimes/locate.ts:305-311` |
| T173 | `tool_unsupported` | MAPS_TO | C9 Tool adapters | step names a tool without launch profile | EXTRACTED | 1.0 | 04 §Common issues; `packages/runtime-tools/src/step.ts:108` |
| T174 | `tool_unavailable` | MAPS_TO | C9 Tool adapters | platform cannot be written | EXTRACTED | 1.0 | 04 §Interface; `src/session-flow/agent-session.ts:358` |
| T175 | `copy_busy` | MAPS_TO | C9 Tool adapters | lock held by another copy | EXTRACTED | 1.0 | 04 §Interface; `src/session-flow/agent-session.ts:332` |
| T176 | `write_failed` | MAPS_TO | C9 Tool adapters | target write threw | EXTRACTED | 1.0 | 04 §Interface; `src/session-flow/agent-session.ts:377` |
| T177 | `GhRepoNotFoundError` | MAPS_TO | `RepoNotFoundError` (C6) | GitHub not-found mapping | EXTRACTED | 1.0 | 03 §Error classes; `src/providers/github/index.ts:45-56` |
| T178 | `NotInitializedError` | MAPS_TO | C1 CLI core | team required | EXTRACTED | 1.0 | 13 §BR-10; `src/index.ts:66-79` |
| T179 | `GitStalledError` | MAPS_TO | C12 Shared utilities | git no output for timeout | EXTRACTED | 1.0 | 01 §Interface; `src/utils/git.ts:384` |
| T180 | HTTP 403 local-write refusal | MAPS_TO | C4 Dashboard | non-local write | EXTRACTED | 1.0 | 12 §Error responses; `src/dashboard.ts:507` |
| T181 | HTTP 400 `Unknown workspace` | MAPS_TO | C4 Dashboard | workspace not known | EXTRACTED | 1.0 | 12 §Error responses; `src/dashboard.ts:526` |
| T182 | `No API key configured` | MAPS_TO | C2 Resource sync | http team repo without key | EXTRACTED | 1.0 | 07 §Error messages; `src/pull.ts:183` |
| T183 | `teamai's default ... is not a valid workflow folder` | MAPS_TO | C11 Default resources | shipped default broken (teamai bug) | EXTRACTED | 1.0 | 02 §Interface; `src/default-workflows.ts:47` |

### Cross-component write and spawn relations used by multi-hop paths
| ID | Subject | Predicate | Object | Protocol or scenario | Confidence | Score | Basis |
|---|---|---|---|---|---|---|---|
| T184 | C7 Codebase knowledge | DELIVERS_TO | team repo (External) | direct push for `--dir` | EXTRACTED | 1.0 | `src/import-from-repo.ts:501` |
| T185 | C7 Codebase knowledge | DELIVERS_TO | team repo (External) | MR for `--from-repo` | EXTRACTED | 1.0 | `src/import-from-repo.ts:480` |
| T186 | C8 Sessions and scoring | PUBLISHES | team repo (External) | sessions and scores | EXTRACTED | 1.0 | 09 §Data Model |
| T187 | C2 Resource sync | CALLS | C6 Git providers | PR create during push | EXTRACTED | 1.0 | 03 §Flow 1; `src/push.ts:474` |
| T188 | C4 Dashboard | WRITES | Store workspace config | skill exclusion (this workspace only) | EXTRACTED | 1.0 | 12 §BR-05; `src/dashboard.ts:836-900` |
| T189 | C2 Resource sync | CALLS | C8 Sessions and scoring | K1 matrix cell, not reproduced in pull.ts | AMBIGUOUS | 0.2 | K1 §5; no session-flow import in `src/pull.ts` (G1 D2) |

## Multi-hop dependency path index
Paths follow the triples above. Every hop is EXTRACTED or INFERRED. A path through an AMBIGUOUS edge is marked, not used as a fact.

| Query pattern | Example path | Confidence of path (weakest hop) |
|---|---|---|
| "Which stores does a session-start hook ultimately write?" | C5 (T094 dashboard-report) → Store events.jsonl; C5 → C2 (T034) → Store tombstones, ledger, last-fetch (T101-T103); C5 → C8 (T037) → Store captures (T110) | EXTRACTED |
| "Which tool homes does teamai pull change?" | C1 (T001) → C2 (T131) → C2 DELIVERS_TO tool home (T105); C2 → C5 (T013) → C5 DELIVERS_TO tool settings (T106) | EXTRACTED |
| "Does a dashboard exclusion write reach a tool directly?" | C4 (T135) → C2 → Store workspace config (T188). No edge to a tool home. Tool home changes only after pull (dashboard.ts:900) | EXTRACTED; the absence is the answer |
| "Which external hosts can a PR creation reach?" | C2 (T015) → C6 (T187) → SPAWNS gh (T080) or HTTPS api.github.com (T085), or SPAWNS cnb (T082) | EXTRACTED |
| "Which external processes can a workflow run start?" | C3 (T022) → External runtime binary; C3 (T091) → AI tool process; C10 (T090) → provider CLIs | EXTRACTED |
| "What does a change to C12 reach?" | C12 is called by C1, C2, C3 (I), C4, C5, C6, C7, C8 (I), C9, C10 (T066, T010, T018, T039, T042, T049, T062, T064); transitive reach is every component with a path | EXTRACTED for direct, INFERRED for K1-only edges |
| "Which config changes the behaviour of a team's import?" | CODE_COLLECTION_VERSION (T167) → C7 incremental; TEAMAI_CACHE_DIR (T155) → C12 → repo cache used by C7 (T046, stage) | EXTRACTED |
| "Which components can a team's default provider change reach?" | TEAMAI_DEFAULT_PROVIDER (T139) → C6 → C2 push (T015, T187) and C3 PR delivery (T019) | EXTRACTED |
| "Could an AMBIGUOUS edge carry a change?" | T026, T027, T061, T065, T189 are AMBIGUOUS. Do not rely on them without confirming (G1 D2-D7) | AMBIGUOUS |

## Reverse reachability index
For each target node, the nearest predecessors are the direct callers or writers with EXTRACTED or INFERRED edges (AMBIGUOUS excluded). Representative paths are capped at 8. Predecessors are capped at 32 and most targets have fewer.

| Target node | Reachable predecessors | Nearest predecessors (max 32) | Representative paths (max 8) |
|---|---|---|---|
| C1 CLI core | C2 (I), C4, C5, C6, C7, C8 (I), C9, C10 (A, excluded), C12, C13 | C2 (I), C4 (E), C5 (E), C6 (E), C7 (E), C8 (I), C9 (E), C12 (E), C13 (E) | `C5 → C1` (T040); `C6 → C1` (T041); `C7 → C1` (T043); `C9 → C1` (T058); `C12 → C1` (T066); `C4 → C1` (T028); `C8 → C1` (I); `C2 → C1` (I) |
| C2 Resource sync | C1, C3 (I), C4, C5, C7, C8 (I), C9, C12 (I), C13 | C1 (E), C3 (I), C4 (E), C5 (E), C7 (E), C8 (I), C9 (E), C12 (I), C13 (E) | `C1 → C2` (T001); `C4 → C2` (T029); `C5 → C2` (T034); `C7 → C2` (T048); `C9 → C2` (T059); `C13 → C2` (T073); `C8 → C2` (I, T054); `C3 → C2` (I) |
| C3 Workflow engine | C1, C2 (I), C4, C5, C7, C8, C12 (I), C13 (I) | C1 (E), C2 (I), C4 (E), C5 (E), C7 (E), C8 (E), C12 (I), C13 (I) | `C1 → C3` (T002); `C4 → C3` (T030); `C5 → C3` (T035); `C7 → C3` (T044); `C8 → C3` (T051); `C2 → C3` (T012); `C12 → C3` (I, T068) |
| C5 Hooks | C1, C2, C8 (I) | C1 (E), C2 (E), C8 (I) | `C1 → C5` (T004); `C2 → C5` (T013, T014); `C8 → C5` (I, T055) |
| C6 Git providers | C1, C2, C3, C4, C7 | C1 (E), C2 (E), C3 (E), C4 (E), C7 (E) | `C2 → C6` (T015); `C3 → C6` (T019); `C4 → C6` (T031); `C7 → C6` (T045); `C1 → C6` (T005) |
| C9 Tool adapters | C1, C2, C3, C4, C5, C7, C8, C10, C12 (I), C13 | C1 (E), C2 (E), C3 (E), C4 (E), C5 (E), C7 (E), C8 (E), C10 (E), C13 (E) | `C10 → C9` (T063); `C3 → C9` (T020); `C4 → C9` (T033); `C8 → C9` (T052); `C2 → C9` (T016); `C5 → C9` (T038) |
| C10 Runtimes | C1, C3, C7, C8, C12 (I), C13 | C1 (E), C3 (E), C7 (E), C8 (E), C13 (E) | `C3 → C10` (T021); `C7 → C10` (T046); `C8 → C10` (T053); `C13 → C10` (T076); `C1 → C10` (T009) |
| C11 Default resources | C1, C2, C3 (I), C7 (I), C13 | C1 (E), C2 (E), C3 (I), C7 (I), C13 (E) | `C1 → C11` (T011); `C2 → C11` (T017); `C3 → C11` (T025); `C13 → C11` (T077) |
| C12 Shared utilities | C1, C2, C3 (I), C4 (I), C5, C6, C7, C8 (I), C9 (I), C10 (I), C13 (I) | C1 (E), C2 (E), C3 (I), C4 (I), C5 (E), C6 (E), C7 (E), C8 (I), C9 (E), C10 (E), C13 (I) | `C6 → C12` (T042); `C5 → C12` (T039); `C7 → C12` (T049); `C9 → C12` (T062); `C10 → C12` (T064) |
| Store events.jsonl (S08) | C5 (writer), C4 (reader) | C5 (WRITES, T094), C4 (CONSUMES, T095) | `C5 → events.jsonl → C4 → browser` (T094, T095, T096) |
| Store tool homes (S15) | C2 (DELIVERS_TO T105), C5 (DELIVERS_TO T106), C1 (T107) | C2, C5, C1 | `C1 → C2 → tool home` (T001, T105); `C5 → tool settings` (T106) |

## Summary
Counts are taken over the Explicit triples table. The numbers below are checked by script against the table rows.

| Confidence | Count | Score range |
|---|---|---|
| EXTRACTED | 168 | 1.0 |
| INFERRED | 16 | 0.7 (3 rows) and 0.8 (13 rows) |
| AMBIGUOUS | 5 | 0.2 (2 rows) and 0.3 (3 rows) |

Total explicit triples: 189 (T001 to T189). Entity types used: Service, Handler, Config, API, ErrorCode, Store, External.

Rules a reader should apply:
- Only EXTRACTED rows are facts in the component documents. INFERRED rows are structural evidence. AMBIGUOUS rows are open questions listed in G1 deviations D2 to D7.
- A new triple requires a basis. Rows added without `path:line` or a document section are not valid and must be labelled INFERRED or AMBIGUOUS.
