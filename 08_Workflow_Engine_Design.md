# Workflow Engine Internal Design
<!-- search-anchor: Workflow Engine, C3, teamai workflow, workflow start, workflow next, runShortcut, driver, local driver, skill driver, step runtime, runtime protocol, stdio, lease, attempt, reconcileRun -->
> Project: teamai-cli | Repository: https://github.com/Tencent/teamai-cli | Architecture layer: L2 Orchestration (Run workflows with drivers and step runtimes)
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (branch main)
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.3 Workflow engine](./teamai-cli-Technical-Architecture.md#43-workflow-engine)

> Evidence tags: all `file:line` citations are relative to the repository root. A claim not traced to code in this pass is named as such.

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | Starts a workflow YAML as a run, then moves its steps forward through a driver (who takes the next attempt) and step runtimes (where each attempt's work runs). |
| **Architecture layer** | L2 Orchestration → workflow runs; every AI call goes through a workflow step (`src/workflow/`). |
| **Upstream components** | CLI core `workflow` commands (`src/index.ts:882` start, `src/index.ts:901` next); Sessions and scoring (`src/score-drain.ts`, `src/workflow/cli-start.ts:11` `startAsCli`); Hooks (`src/hook-dispatch-cli.ts`); C2 Resource sync (`syncWorkflows()` defined at `src/pull.ts:3741`).; C1 CLI core (reverse link from 13); C4 Dashboard (reverse link from 12); C5 Hooks (reverse link from 10); C7 Codebase knowledge (reverse link from 06) |
| **Downstream components** | Tool adapters for `prompt` steps (`src/workflow/steps/prompt.ts:114` `launchToolFor`, `packages/runtime-tools`); external step runtimes over stdio (`src/workflow/runtimes/stdio.ts:377`); C11 Default resources `workflows/`, `drivers/`, `runtimes/`, `sandboxes/` (`src/folder-markers.ts:16`).; C6 Git providers (reverse link from 03); C9 Tool adapters (reverse link from 04); C10 Runtimes (reverse link from 05) |
| **Code entry** | `src/workflow-commands.ts` → `workflowStart()` (line 505); shortcut path `runShortcut()` (line 816); local driver `src/workflow/drivers/local/local-driver.ts` → `runLocalDriver()` (line 491). |
| **Core mechanisms** | Run state machine with deadlines reconciled on every operation (`src/workflow/engine.ts:1432` `reconcileRun`); lease of one attempt per `workflow next` (`src/workflow/engine.ts:2367` `leaseNext`); driver chosen per run, not per process (`src/workflow-commands.ts:648`); external runtimes speak protocol 1 as JSON lines (`src/workflow/runtimes/stdio.ts:377`). |
| **Mutual exclusion** | Per-run driver lock on this machine (`src/workflow/drivers/local/local-driver.ts:504` `withDriverLock`); run cleanup lock (`src/workflow/store.ts:74`); delivery lock (`src/workflow/store.ts:87`). |
| **Data flow** | `workflow start` input → `admitStart` (`src/workflow/engine.ts:1481`) → run JSON under `<dataHome>/workflows/runs/` (`src/workflow/store.ts:55`) → driver takes a lease → step runs on a runtime → report → `reconcileRun` → next lease or run end. |
| **Tech stack** | TypeScript + zod (parse boundary, `src/workflow/parse.ts`) + YAML workflow files (`workflows/`) + child processes for external runtimes (`src/workflow/runtimes/stdio.ts`). |
| **Scheduled tasks** | None in the engine; a `setInterval` heartbeat exists in fleet member code (`src/workflow/fleet/member.ts:857`). The finished-sessions run starts from a hook, not a timer (`src/hook-handlers.ts:170-176`). |

## 📋 Project Overview
A workflow is a YAML file with a header (inputs, outputs, ends, timeout) and steps (`src/workflow/parse.ts:47-71`). A run is one start of a workflow. Steps are advanced by a driver. The default drivers are `local` (this process runs every step) and `skill` (the current coding session runs the commands each reply prints). Driver definitions under `drivers/` name the step runtimes that run each step.

1. A run is started by `workflow start` (`src/index.ts:882`) or by a feature shortcut through `runShortcut()` (`src/workflow-commands.ts:816`).
2. Step actions are `command`, `prompt`, `prompt_file`, `answer`, `answer_file` and `workflow` (`src/workflow/types.ts:241`). A `workflow` step runs another workflow as part of this run (`src/workflow/parse.ts:151-152`).
3. The shipped workflow set holds 21 workflows: 23 entries under `workflows/` minus the two README files.
4. Reserved driver names are `local`, `skill`, `none`, `fleet` and `host` (`src/workflow/reserved-drivers.ts:7`). `fleet` is refused until a driver for it exists (`src/workflow/reserved-drivers.ts:3-4`).
5. Seven shipped driver definitions exist under `drivers/` (`teamai-local`, `teamai-claude`, `teamai-codex`, `teamai-opencode`, `teamai-paseo`, `teamai-sandbox`, `teamai-t3`).

```
 workflow start / runShortcut / startAsCli
             │
             ▼
   admitStart → startRun → createRun        src/workflow/engine.ts:1481,1534,1577
             │                    run JSON: <dataHome>/workflows/runs/<id>.json
             ▼
   driver (local | skill | driver definition)
     ├── local: runLocalDriver → withDriverLock → drive steps   local-driver.ts:491,504
     └── skill: the coding session takes leases via `workflow next`  index.ts:901
             │
             ▼  leaseNext(run, driver)               engine.ts:2367
   step runtime
     ├── in-process tools runtime → runPromptStep / launchToolFor   prompt.ts:282,114
     └── external program, protocol 1 over stdio     stdio.ts:377
             │  report
             ▼
   reconcileRun(run, now)                            engine.ts:1432
```

## 🏗️ Architecture Design
### Sub-modules
| Module | Role | Key symbols (file:line) |
|---|---|---|
| Command surface | Starts runs, leases attempts, responds | `workflowStart` (`src/workflow-commands.ts:505`), `workflowNext` (`src/workflow-commands.ts:1151`), `runShortcut` (`src/workflow-commands.ts:816`) |
| CLI-initiated start | Automatic starts with no agent evidence | `startAsCli` (`src/workflow/cli-start.ts:11`) |
| Engine | Run state, admission, leases, reconcile | `reconcileRun` (`src/workflow/engine.ts:1432`), `admitStart` (`:1481`), `startRun` (`:1534`), `createRun` (`:1577`), `leaseNext` (`:2367`), `rememberSettledAttempt` (`:3218`) |
| Local driver | Headless driving of a run in this process | `runLocalDriver` (`src/workflow/drivers/local/local-driver.ts:491`), `withDriverLock` (`:504`), `localStrictCan` (`:549`) |
| Skill driver | Drives a run from a coding session | `src/workflow/drivers/skill/skill-driver.ts`, `skill-runner.ts`, `tick.ts` (file list only) (internals outside this document) |
| Prompt step | Launches the member's AI tool for a `prompt` step | `runPromptStep` (`src/workflow/steps/prompt.ts:282`), `launchToolFor` (`:114`) |
| Stdio runtime | Spawns an external step runtime and talks protocol 1 | `stdioStepRuntime` (`src/workflow/runtimes/stdio.ts`), `spawnCommand` call (`:377`), sources (`src/workflow/runtimes/sources.ts:419-420`) |
| Runtime contract | Interface an external runtime implements | `StepRuntime` (`packages/runtime-protocol/src/step-runtime.ts:136`) |
| Store | Run files, run and cleanup locks | `runsDirIn` (`src/workflow/store.ts:55`), `runFilePath` (`:58`), `runLockPath` (`:62`) |
| Default driver | Which driver `workflows.driver` names (score, drain and finished-session hook runs only; `workflow start` never reads it) | `resolveDefaultDriver` (`src/default-driver.ts:23`) |

### Step runtime kinds
- In-process `tools` runtime: the local driver imports `toolsStepRuntime` (`src/workflow/drivers/local/local-driver.ts:22`).
- External runtime: a runtime manifest names an entry binary, for example `runtimes/teamai-sandbox.yaml` with `protocol: 1` and `entry: { bin: teamai-runtime-sandbox }` (lines 2-3).
- Sandbox profiles are shipped under `sandboxes/` (seven files: bwrap, default, docker, podman, sbx, seatbelt, vercel).
- Driver definitions combine runtimes in order. `drivers/teamai-local.yaml` lists `use: tools`. `drivers/teamai-sandbox.yaml` lists `use: sandbox` with `max_parallel: 4`, then `use: tools` for judge and interactive steps.

## 📊 Data Model
No SQL tables. A run is one JSON file; locks are sibling files.

| Artifact | Path (code) | Notes |
|---|---|---|
| Run record | `<dataHome>/workflows/runs/<runId>.json` (`src/workflow/store.ts:55`, `:58`) | `RunState` with status, steps, settled attempts. |
| Where `<dataHome>` comes from | `getDataHome` (`src/types.ts:3876-3884`): the `dataHome` attached to the config when set (a partitioned workspace uses `~/.teamai/projects/<slug>`, `src/utils/partition.ts:274-275`), otherwise `getTeamaiHome(scope, projectRoot)` (user: `~/.teamai`; project: `<projectRoot>/.teamai`). |
| Run id | `r` + 8 or 16 hex digits (`src/workflow/store.ts:31`) | Validated by `RunIdSchema`. |
| Attempt id | `a` + 8 hex digits (`src/workflow/store.ts:36`) | Validated by `AttemptIdSchema`. |
| Driver lock | `runs/<id>.lock` (`src/workflow/store.ts:62-63`) | Held while a local driver drives the run. |
| Cleanup lock | `runs/<id>.cleanup.lock` (`src/workflow/store.ts:75`) | Held by `withCleanupLock` (`:74`). |
| Attempt directories | `attemptsDir(config, run)` (`src/workflow/store.ts:112`) | Per run, one directory per attempt. |
| Team workflow definition | `<dataHome>/workflows/cache/<name>.json` (`src/workflow/cache.ts:105`) | Written by pull's sync (`src/workflow/cache.ts:298`). Read at run start by `admitStart` through `loadCachedWorkflow` (`src/workflow/engine.ts:1488`, `src/workflow/cache.ts:173`), not from the team clone. |

Settled attempts: `settledAttempts` is a bounded dedup list capped at `SETTLED_ATTEMPTS_LIMIT` (32, `src/workflow/engine.ts:95`), while the cumulative count is kept in `settledCount` for the run record's iterations (`src/workflow/engine.ts:3218-3224`).

## 🔌 Interface Design
### CLI commands (entry points)
| Command | Behavior | Source |
|---|---|---|
| `teamai workflow start <name>` | Creates a run; `--driver` selects `skill`, `local`, `host`, or a driver definition name | `src/index.ts:882-885` |
| `teamai workflow next <run>` | Returns a lease, hitl, wait or done envelope | `src/index.ts:901-902` |
| Shortcut commands | Start the default workflow through `runShortcut`, adding no `--driver` flag. Outside a step and for a non-ephemeral run, the driver is the default driver (`driveByDefault`, `src/workflow-commands.ts:925`) | `src/workflow-commands.ts:816` |

### Internal functions
| Function | Signature (abbreviated) | Source |
|---|---|---|
| `workflowStart` | `(name: string, options: StartOptions): Promise<void>` | `src/workflow-commands.ts:505` |
| `runShortcut` | `({ workflow, inputs, command, json, nobodyAnswers, preview, teamRepo }: ShortcutRun)` | `src/workflow-commands.ts:816` |
| `startAsCli` | `(client, name, { mode, ...options })`, no agent evidence, `startedBy: 'cli'` | `src/workflow/cli-start.ts:11` |
| `runLocalDriver` | `(config, runId, cwd, options): Promise<WorkflowEnvelope>` | `src/workflow/drivers/local/local-driver.ts:491` |
| `leaseNext` | `(config, runId, driver, options): Promise<WorkflowEnvelope>` | `src/workflow/engine.ts:2367` |
| `reconcileRun` | `(run: RunState, now: string): Settled` | `src/workflow/engine.ts:1432` |
| `runPromptStep` | `({ config, lock, driver, lease, adapter, tools, ... })` | `src/workflow/steps/prompt.ts:282` |

### Error codes (as emitted or documented in code)
| Code | Meaning | Source |
|---|---|---|
| `driver_running` | Another local driver holds the run's lock | `src/workflow/drivers/local/local-driver.ts:500-503` |
| `runtime_exited` | An external runtime could not start | `src/workflow/runtimes/stdio.ts:377-379` |
| `runtime_not_accepted` | A team runtime not accepted on this machine; an unattended run fails | `src/index.ts:885` (option text) |
| `wrong_attempt` | `workflow next --attempt` names an attempt the run no longer leases to this driver | `src/index.ts:904-906` (option text) |
| `tool_unconfigured` | A prompt step names no tool and none is set: no `tool:`, no `--tools default=<tool>`, no `ai.tool` in the teamai config | `src/workflow/steps/prompt.ts:120` |
| `tool_unsupported` | The picked tool is not one teamai launches, or the step's runtime cannot run its tool headless, interactively, or as an instance of a tool that runtime does not launch | `src/workflow/steps/prompt.ts:93`, `:124`, `:398`, `:404`; `src/workflow/engine.ts:2079` |
| `tool_unavailable` | The run's driver cannot launch the step's tool, cannot run the step unattended, or the tool's recorded home is gone | `src/workflow/engine.ts:2150-2161`, `:2168`; `src/workflow/steps/prompt.ts:551` |

### Runtime protocol 1
- JSON lines over stdio, with `RUNTIME_PROTOCOL` imported from `@teamai/runtime-protocol` (`src/workflow/runtimes/protocol.ts:1`).
- Each message is validated against zod schemas (`src/workflow/runtimes/protocol.ts:40-42`).
- The child is spawned with `stdio: ['pipe','pipe','pipe']` and env `RUNTIME_PROTOCOL_ENV=1` (`src/workflow/runtimes/stdio.ts:377`).

## ⚙️ Core Flows
### Flow A: `teamai workflow start <name>` with the local driver
1. `workflowCmd.command('start <name>')` is registered at `src/index.ts:882`.
2. `workflowStart()` is called (`src/workflow-commands.ts:505`) and reaches `startDriven()` (`src/workflow-commands.ts:676`).
3. `startDriven()` drives the run when the driver is `local` or an opened driver (`src/workflow-commands.ts:700`).
4. `runLocalDriver()` takes the per-run driver lock through `withDriverLock()` (`src/workflow/drivers/local/local-driver.ts:491`, `:504`).
5. A `prompt` step runs through `runPromptStep()` (`src/workflow/steps/prompt.ts:282`), which picks the tool with `launchToolFor()` (`src/workflow/steps/prompt.ts:114`).
6. After the run settles, `withPassScoring()` re-drives any scoring runs it started, through `runLocalDriver()` (`src/workflow-commands.ts:191-215`).
7. Step internals between steps 4 and 5 are only partly traced. When no tool can launch a step's named tool on this machine, the tool is not on PATH (`onPath`, `src/workflow/drivers/local/local-driver.ts:554`, filter at `:717`), and no runtime of the run's only driver can take the step, `leaseNext` fails that step with `tool_unavailable` before a person is asked (`src/workflow/engine.ts:2651`, `:2691-2694`; `beyondSoleDriver` `:2070-2084`). The rest of the driver loop body was not traced end to end.

### Flow B: shortcut start (`runShortcut`)
1. `runShortcut()` sets stderr-only output (`src/workflow-commands.ts:816-817`).
2. A failure is written as an envelope when `--json` is set, or logged with `process.exitCode = 1` (`src/workflow-commands.ts:818-829`).
3. Inside a step, the run is part of that step's run; outside, the start is refused as `workflow start` would refuse it (`src/workflow-commands.ts:830`).
4. The work continues in `runShortcutIn()` (`src/workflow-commands.ts:891`).

### Flow C: lease from a coding session (`--driver skill`)
1. `workflow next <run>` is registered at `src/index.ts:901`.
2. `workflowNext()` (`src/workflow-commands.ts:1151`) calls `leaseNext()` (`src/workflow/engine.ts:2367`).
3. `leaseNext()` hands out no lease while this install is offering the run to a person or runner (`src/workflow/engine.ts:2369-2371`).
4. Before a protocol operation applies its transition, `reconcileRun()` applies deadlines that have passed (`src/workflow/engine.ts:1428-1431`, `:1432`).

### Flow D: external step runtime
1. A driver definition names `use: sandbox` (`drivers/teamai-sandbox.yaml`).
2. The runtime manifest gives the entry binary (`runtimes/teamai-sandbox.yaml:3`).
3. `stdioStepRuntime()` is built with the binary and `cwd` (`src/workflow/runtimes/sources.ts:419-420`).
4. The process is spawned with pipes (`src/workflow/runtimes/stdio.ts:377`).
5. Messages follow `StepRuntime` (`packages/runtime-protocol/src/step-runtime.ts:136`).

```mermaid
sequenceDiagram
  participant CLI as teamai workflow start
  participant E as engine
  participant D as local driver
  participant P as prompt step
  participant T as tool
  CLI->>E: admitStart, startRun, createRun
  CLI->>D: runLocalDriver (withDriverLock)
  D->>E: leaseNext (one attempt)
  D->>P: runPromptStep
  P->>T: launchToolFor, stepLauncher
  P-->>D: report
  D->>E: reconcileRun
```

## 🔧 Configuration
| Item | Default | Description | Impact scope | Source |
|---|---|---|---|---|
| `workflows.driver` | unset (local) | Driver that `teamai score`, `score --drain` and the finished-sessions hook start runs with | Member's scope and team config | `src/default-driver.ts:2-4`, `src/types.ts:802` |
| `workflows.retention` | unset | Run retention, read beside `workflows.driver` | Run files | `src/types.ts:801-802` |
| Driver rejected for default | skill, host | `workflows.driver` set to `skill` or `host` is ignored with a warning | Default-driver runs only | `src/default-driver.ts:27-33` |
| Step settled-attempt cap | 32 | Bound of the dedup list (cumulative count kept separately) | Run file size | `src/workflow/engine.ts:95` |
| Workflow timeout (teamai-score) | 336 h | Root run timeout for judging | Scoring runs | `workflows/teamai-score.yaml:7` |
| `--driver` | unset | `skill`, `local`, `host` or a driver definition name | One run | `src/index.ts:885` |
| Runtime protocol | 1 | Stdio protocol version for external runtimes | External runtimes | `runtimes/teamai-sandbox.yaml:2` |
| Allowed tools for steps | allow when unset | What a workflow step may use on this machine | Any driver | `src/types.ts:918-919` |

## 📈 Monitoring and Alerting
- Run state is readable from the run file (`src/workflow/store.ts:58`); the cumulative iteration count is kept in `settledCount` (`src/workflow/engine.ts:3218-3222`).
- Run and attempt identifiers are validated on every read (`src/workflow/store.ts:31`, `:36`).
- No metrics export is found in `src/workflow/` (grep for `metric` and `telemetry` returns no hits).

## 🐛 Common Issues and Troubleshooting
| Symptom | Cause | Where to look |
|---|---|---|
| "driver_running" on resume | A local driver already holds the run lock | `src/workflow/drivers/local/local-driver.ts:500-503` |
| `workflows.driver` ignored with a warning | Value is `skill` or `host`, which cannot drive a default run | `src/default-driver.ts:27-33` |
| `--driver fleet` refused | No fleet driver exists yet | `src/workflow/reserved-drivers.ts:3-4` |
| External runtime does not start | Spawn failed (missing binary) | `src/workflow/runtimes/stdio.ts:377-379` |
| `wrong_attempt` from `workflow next --attempt` | Run no longer leases that attempt to this driver | `src/index.ts:904-906` |
| Run appears to have few iterations | The list is capped at 32; the count is cumulative | `src/workflow/engine.ts:3218-3224` |

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version, generated from code at the baseline above.
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (main)
