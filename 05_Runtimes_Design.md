# Runtimes Internal Design
<!-- search-anchor: runtimes, step runtime, runtime protocol, runtime protocol 1, TEAMAI_RUNTIME_PROTOCOL, StepRuntime, serveRuntime, stdioStepRuntime, tools runtime, host slot, sandbox runtime, t3 runtime, paseo runtime, driver definition, sandbox profile -->
> Project: teamai-cli | Repository: https://github.com/Tencent/teamai-cli (`packages/runtime-*`, `src/workflow/runtimes/`, `runtimes/`, `sandboxes/`, `drivers/`) | Architecture layer: L3 Adapters and execution | Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.10 Runtimes](./teamai-cli-Technical-Architecture.md#410-runtimes)

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | Runs the step runtimes a driver names: the in-process `tools` runtime, the `host` command slot and `fleet`, and external stdio runtimes (sandbox, t3, paseo) that speak runtime protocol 1. |
| **Architecture layer** | L3 Adapters and execution → where a workflow step's work runs (this machine, a sandbox, or an external program). |
| **Upstream components** | Workflow engine C3 (44 import edges, `src/workflow/drivers/local/local-driver.ts:22`, `:739`); Dev and verification C13 (24 edges, verify harness); Codebase knowledge C7 (3 edges, `src/import-from-repo.ts`); CLI core C1 (2 edges); Sessions and scoring C8 (1 edge); Shared utilities C12 (1 edge). Correction to the K1 matrix: its Runtimes row shows a CALL into CLI core (C1), but `k1-work/matrix.json` has no Runtimes → CLI core edge; the only edge is CLI core → Runtimes (2). |
| **Downstream components** | Shared utilities C12 (80 edges, `@teamai/shared`; edge counts from the K1 matrix, not re-derived); Tool adapters C9 (34 edges, `packages/runtime-tools/src/confined.ts`, launch profiles); external processes: stdio child programs `teamai-runtime-{sandbox,t3,paseo}` (`src/workflow/runtimes/stdio.ts:377`) and provider CLIs such as docker, podman and sbx (`packages/runtime-sandbox/src/providers/cli.ts`). |
| **Code entry** | `src/workflow/runtimes/sources.ts:607` `openDriver()` → `src/workflow/runtimes/locate.ts:300` `locateRuntime()` → `src/workflow/runtimes/stdio.ts:147` `stdioStepRuntime()` (external) or `packages/runtime-tools/src/index.ts:101` `toolsStepRuntime()` (built in); child side `packages/runtime-kit/src/serve.ts:112` `serveRuntime()` |
| **Core mechanisms** | (1) Runtime protocol 1: JSON lines on stdio, gated by `TEAMAI_RUNTIME_PROTOCOL=1` (`packages/runtime-protocol/src/protocol.ts:92`, `packages/runtime-kit/src/serve.ts:115-118`); (2) layered lookup and acceptance before a runtime runs: personal, then team, then teamai default (`src/workflow/runtimes/locate.ts:313`, `:499`); (3) per-attempt deadlines with a 15 s grace before teamai cancels a runtime's op (`src/workflow/runtimes/stdio.ts:27`, `:365`) |
| **Mutual exclusion** | No lock. Concurrency is capped per runtime by its `max_parallel` option (`src/workflow/runtimes/sources.ts:69`), and the child runs each request as it arrives (`packages/runtime-kit/src/serve.ts:109`). |
| **Data flow** | Driver definition `drivers/<name>.yaml` (`src/workflow/runtimes/definitions.ts:239` `resolveDriver`) → runtime marker `runtimes/<x>.yaml` (`src/workflow/runtimes/locate.ts:39` `RuntimeMarkerSchema`) → spawn (`stdio.ts:377`) → JSON-line requests `init, open, exec, prompt, wake, cancel, collect, reattach, close` (`packages/runtime-protocol/src/protocol.ts:576`) → replies and results to the driver. Sandbox: `sandboxes/<name>.yaml` `provider` → provider CLI. |
| **Tech stack** | TypeScript, ESM, Node 20 target (`tsup.config.ts:63`), zod schemas (`packages/runtime-protocol/src/protocol.ts`), JSON lines over stdio, provider CLIs for sandboxing (docker, podman, sbx, bwrap, seatbelt, vercel) |
| **Scheduled tasks** | None. The only timer in the scanned runtime code is a 2-second keep-alive `setInterval(() => keepThisMachine(filters), 2000).unref()` in `packages/runtime-sandbox/src/providers/container.ts:139`, which is a process timer, not a scheduled task. |

## 📋 Project Overview
1. Defines what a step runtime is: a `StepRuntime` with `init`, `open`, `exec`, `prompt`, optional `wake`, and a place handle (`packages/runtime-protocol/src/step-runtime.ts:136`).
2. Ships three built-in names: `tools`, `local` (an alias of `tools`) and `fleet` (`src/workflow/runtimes/locate.ts:95`, `BUILT_IN_RUNTIMES`). A built-in runtime takes no options (`src/workflow/runtimes/sources.ts:355-358`).
3. Ships three external runtimes as resources, `runtimes/teamai-sandbox.yaml`, `runtimes/teamai-t3.yaml` and `runtimes/teamai-paseo.yaml`, each naming a bin `teamai-runtime-*` (`runtimes/*.yaml`, line 3 of each file). The bins are built from `packages/runtime-{sandbox,t3,paseo}/src/main.ts` (`tsup.config.ts:57-60`).
4. Ships seven drivers that choose runtimes: `drivers/teamai-local.yaml:5`, `teamai-claude.yaml:6`, `teamai-codex.yaml:6` and `teamai-opencode.yaml:6` use `tools`; `teamai-sandbox.yaml:5,7` uses `sandbox` then `tools`; `teamai-t3.yaml:5` uses `t3`; `teamai-paseo.yaml:5` uses `paseo`.
5. Ships seven sandbox profiles: `sandboxes/teamai-{bwrap,default,docker,podman,sbx,seatbelt,vercel}.yaml`. `teamai-default` uses provider `sbx` (`sandboxes/teamai-default.yaml:4`).
6. Runs a host command slot: a `host` step runtime that runs command steps on this machine (`src/workflow/runtimes/host.ts:159`, `hostStepRuntime`).

## 🏗️ Architecture Design

```
  driver definition (drivers/<name>.yaml)                              workflow engine (C3)
           │ resolveDriver (definitions.ts:239)                              │
           ▼                                                                 │
  locateRuntime(use) (locate.ts:300)                                         │
     ├── built in: tools | local | fleet            ── openDriver (sources.ts:607) ──┐
     └── resource: runtimes/<x>.yaml (personal > team > teamai default)                 │
           │ acceptRuntime (locate.ts:499), pinRuntime (locate.ts:419)                  │
           ▼                                                                            │
  StepRuntime<DriverCan>  (step-runtime.ts:136)  ◄──────────────────────────────────────┘
     ├── toolsStepRuntime (runtime-tools/src/index.ts:101) ─► stepLauncher (step.ts:99) ─► hostProcess (step.ts:46)
     ├── hostStepRuntime  (host.ts:159)                    ─► command steps on this machine
     ├── fleetStepRuntime (fleet/owner.js, imported sources.ts:11)
     └── stdioStepRuntime (stdio.ts:147) ── spawn (stdio.ts:377, TEAMAI_RUNTIME_PROTOCOL=1)
                                              │ JSON lines over stdin / stdout
                                              ▼
                     child: teamai-runtime-{sandbox,t3,paseo}  →  serveRuntime (serve.ts:112)
                                              │
                     sandbox: provider (sbx | docker | podman | seatbelt | bwrap | vercel)  (options.ts:45)
```

Core sub-modules and signatures:
- `interface StepRuntime<TCan>` (`packages/runtime-protocol/src/step-runtime.ts:136`): `name`, `init(request)`, `open(request, onAccepted)`, `keptHandle?`, `exec(request, events, kind)`, `prompt(request, events)`, and `wake` (for runtimes that launch fleet members).
- `type Initialized<TCan>` (`step-runtime.ts:128`): `{ ok: true, can, launchesAgents, unavailable?, ownLogins?, wakes?, runsOnToolHome?, keepsConversations? }` or `{ ok: false, failure }`.
- `serveRuntime({ name, input, env, ledger, handlers, holds, stopped, debug }): Promise<number>` (`packages/runtime-kit/src/serve.ts:112`). Resolves 2 when teamai did not start the process.
- `stdioStepRuntime({ name, command, args, cwd, secrets }): StepRuntime<DriverCan>` (`src/workflow/runtimes/stdio.ts:147`).
- `toolsStepRuntime<TCan>(deps: ToolsRuntimeDeps<TCan>): ToolsStepRuntime<TCan>` (`packages/runtime-tools/src/index.ts:101`).
- `stepLauncher(deps: StepLaunchDeps, { start, canReattach, resolveTool, resolveInstanceCommand }): StepLauncher` (`packages/runtime-tools/src/step.ts:99`).
- `hostStepRuntime({ config, can }): HostStepRuntime` (`src/workflow/runtimes/host.ts:159`).
- `locateRuntime(driver, use)` (`src/workflow/runtimes/locate.ts:300`), `builtInRuntime(use)` (`:103`), `acceptRuntime(source, { mode, canAsk, ask })` (`:499`), `pinRuntime(source, { config })` (`:419`).
- `locateSandboxProfile(driver, named)` (`src/workflow/runtimes/sandbox-profiles.ts:154`), `sandboxOptions(...)` (`:191`).
- `isStartedByTeamai(env)` (`packages/runtime-kit/src/serve.ts`, the check at `:115`).

## 📊 Data Model
No database. Persisted inputs are YAML markers and definitions, parsed with zod at load time.

Runtime marker (`src/workflow/runtimes/locate.ts:39-47`, `RuntimeMarkerSchema`, strict):
```
protocol: number                       # must equal RUNTIME_PROTOCOL (packages/runtime-protocol/src/protocol.ts:85)
entry: string | { command } | { bin }  # a file path, a command on PATH, or a bin name
exec?: boolean                         # false: the runtime runs no command, so a run without AI tools does not start it
```

Driver definition (`src/workflow/runtimes/definitions.ts:71`, `DriverDefinitionSchema`): `runtimes: [{ use, options, sandbox? }]`. `SANDBOX_RUNTIME = 'sandbox'` (`definitions.ts:53`).

Sandbox profile (`packages/runtime-sandbox/src/options.ts`): `provider` (`PROVIDERS` at `:45`: `sbx`, `docker`, `podman`, `seatbelt`, `bwrap`, `vercel`), plus `image` for docker and podman (`options.ts:17`).

Data flow:
```
driver YAML ──► runtime options (max_parallel, credentials) ──► EngineOptions (sources.ts:66-70)
              ──► runtime marker (protocol, entry, exec) ──► spawn argv (stdio.ts:377)
              ──► init request (mode, options, credentials, instances, homeEnv, checkout) ──► child
              ◄── Initialized (can, launchesAgents, ...) ◄── child
              ──► open ──► exec / prompt (stdin JSON lines) ──► results (stdout JSON lines) ──► driver
```

## 🔌 Interface Design

Runtime protocol 1 requests (`packages/runtime-protocol/src/protocol.ts:576`, `RuntimeRequestSchema`, discriminated on `type`):

| Request | Schema line | Served by |
|---|---|---|
| `init` | `protocol.ts:446` | `serveRuntime` dispatch (`packages/runtime-kit/src/serve.ts:134-145`) |
| `open` | `protocol.ts:455` | dispatch (`serve.ts:136`) |
| `exec` | `protocol.ts:492` | dispatch (`serve.ts:137`) |
| `prompt` | `protocol.ts:527` | dispatch (`serve.ts:138`) |
| `wake` | `protocol.ts:554` | dispatch (`serve.ts:139`); a runtime without a `wake` handler refuses it (`serve.ts:91`) |
| `cancel` | `protocol.ts:582` | dispatch (`serve.ts:141`) |
| `collect` | `protocol.ts:583` | dispatch (`serve.ts:144`) |
| `reattach` | `protocol.ts:587` | dispatch (`serve.ts:143`) |
| `close` | `protocol.ts:590` | dispatch (`serve.ts:145`) |

Environment and names:
- `TEAMAI_RUNTIME_PROTOCOL=1` is set on every spawned runtime (`src/workflow/runtimes/stdio.ts:377`); a runtime refuses to serve without it (`packages/runtime-kit/src/serve.ts:115-118`).
- `use` values the driver may name: `tools`, `local`, `fleet`, or a resource name. `skill` and `host` are refused as `use` (`src/workflow/runtimes/locate.ts:305-311`).
- Bins: `teamai-runtime-sandbox`, `teamai-runtime-t3`, `teamai-runtime-paseo` (`runtimes/teamai-sandbox.yaml:3`, `runtimes/teamai-t3.yaml:3`, `runtimes/teamai-paseo.yaml:3`).
- stdout carries protocol lines only; anything else makes teamai stop the runtime (`packages/runtime-kit/src/serve.ts:122-123`). Logs go to stderr.

## ⚙️ Core Flows

Opening a driver's runtimes:
```mermaid
sequenceDiagram
    participant Drive as workflow driver (C3)
    participant Open as openDriver (sources.ts:607)
    participant Loc as locateRuntime (locate.ts:300)
    participant Rt as StepRuntime (builtin or stdio)
    participant Child as teamai-runtime-* (serveRuntime)
    Drive->>Open: driver, purpose
    Open->>Loc: each use in driver.runtimes
    Loc-->>Open: builtin | external source (accepted by acceptRuntime, locate.ts:499)
    alt builtin (tools, local, fleet)
        Open-->>Drive: opened tools runtime (sources.ts:355-364); options rejected if given
    else external
        Open->>Rt: stdioStepRuntime (stdio.ts:147)
        Rt->>Child: spawn (stdio.ts:377) with TEAMAI_RUNTIME_PROTOCOL=1
        Rt->>Child: init { mode, options, credentials, instances, homeEnv, checkout }
        Child-->>Rt: Initialized { ok, can, ... }
        Rt->>Child: open (place) with onAccepted handle
        Child-->>Rt: Opened
        Drive->>Rt: exec / prompt per step
        Rt->>Child: cancel on attempt deadline + 15 s (stdio.ts:360-366)
        Rt->>Child: close when the driver is disposed
    end
```

Child lifecycle (`src/workflow/runtimes/stdio.ts`):
1. The spawned child's stderr is kept as a tail of at most 4000 characters (`stdio.ts:393`).
2. An exit, a kill or a stdio error calls `die` (`stdio.ts:169`), which fails every in-flight request with the reason from `ended` (`stdio.ts:388`).
3. After the child exits, `die` runs after `EXITED_DRAIN_MS` = 1000 ms so stdio can drain (`stdio.ts:20`, `:391`, `:399`).
4. A still-running op 15 s past the attempt's deadline is cancelled, with a warning (`stdio.ts:27`, `:365`).

Child side (`packages/runtime-kit/src/serve.ts`): `serveRuntime` refuses to run unless teamai started it (`:115-118`), sets stderr-only logging (`:124`), then dispatches each request to its handler as it arrives (`:109`, dispatch `:134-145`). A handler that throws answers the request with a failure (`failRequest`, `serve.ts:132`), so teamai never waits on a request with no reply.

Tools runtime step (built in): `src/workflow/drivers/local/local-driver.ts:739` builds `toolsStepRuntime` with `toolsLaunchDeps()` (`src/workflow/runtimes/sources.ts:46`), then a prompt step goes to `stepLauncher` (`packages/runtime-tools/src/step.ts:99`), which starts the tool through `hostProcess` (`step.ts:46`).

Sandbox step: the `sandbox` runtime resolves its profile (`sandbox-profiles.ts:154`), starts the child (`packages/runtime-sandbox/src/main.ts`), and the child serves protocol 1 with `serveRuntime({ name: 'sandbox', ... })` (`packages/runtime-sandbox/src/runtime.ts:555`). The provider that runs the attempt is chosen from the profile's `provider` (`packages/runtime-sandbox/src/providers/`); how each provider isolates the attempt was not read. The providers are bwrap, cli, container, native, sbx, seatbelt and vercel, and none was read here.

## 🔧 Configuration
| Item | Default | Description | Impact scope |
|---|---|---|---|
| `protocol` (runtime marker) | `1` (`RUNTIME_PROTOCOL`) | Protocol version the runtime speaks; must match teamai (`packages/runtime-protocol/src/protocol.ts:85`) | Whether the runtime starts |
| `entry` (runtime marker) | none, required | `{ bin }` names an executable on PATH; `{ command }` a command; a string a file (`locate.ts:39-47`) | How the child is spawned |
| `exec` (runtime marker) | unset, which counts as runs a command (`src/workflow/drivers/local/local-driver.ts:786` tests `exec !== false`) | `false` in `runtimes/teamai-t3.yaml:5` and `runtimes/teamai-paseo.yaml:5`. Whether a run without AI tools skips the runtime is open; `local-driver.ts:786-787` pins commands only when an external runtime with `exec !== false` is defined | Start-up of those runs |
| `max_parallel` (driver runtime option) | unset: no cap (`src/workflow/runtimes/sources.ts:110` sets the cap only when given) | Caps the runtime's open attempts (`src/workflow/runtimes/sources.ts:66-69`) | Concurrency of one runtime |
| `credentials` (driver runtime option) | none | `NAME: env:VARIABLE` values read from the member's environment, or `<tool>: login` for tools in `LOGIN_TOOLS` (`sources.ts:56`) | The runtime's child environment |
| `LOGIN_TOOLS` | `['codex']` | Tools whose login teamai may hand to a runtime (`src/workflow/runtimes/login.ts:33`) | Credentials |
| `ANSWER_WITHIN_MS` | `15_000` | Grace after an attempt deadline before teamai cancels an op (`src/workflow/runtimes/stdio.ts:27`) | Cancellation timing |
| `EXITED_DRAIN_MS` | `1000` | Wait after a child's exit before failing its requests (`stdio.ts:20`) | Failure reporting |
| `sandbox` profile `provider` | `sbx` in `teamai-default` | One of `sbx`, `docker`, `podman`, `seatbelt`, `bwrap`, `vercel` (`packages/runtime-sandbox/src/options.ts:45`) | Where a sandboxed step runs |
| `DEFAULT_PROFILE` | `'default'` | Profile name used when a driver names none (`src/workflow/runtimes/sandbox-profiles.ts:28`) | Sandboxed runs |
| `TEAMAI_RUNTIME_PROTOCOL` | set to `1` by teamai | Gate a runtime checks before it serves (`packages/runtime-protocol/src/protocol.ts:92`) | Runtime start |

## 📈 Monitoring and Alerting
No metrics are emitted. Observable signals:
- A warning when an op runs past its deadline: `Step runtime "<name>" still ran <type> <op> 15 s past the attempt's deadline, so teamai cancels it.` (`src/workflow/runtimes/stdio.ts:365`).
- Runtime start failures are reported as `runtime_exited` with the reason (`stdio.ts:379`).
- The runtime's stderr tail is kept for debugging (`stdio.ts:393`).

## 🐛 Common Issues and Troubleshooting
- **`Runtime <name> serves runtime protocol 1 only when teamai starts it`** (`packages/runtime-kit/src/serve.ts:116`). The bin was run by hand. Run it as the runtime of a driver instead.
- **`Step runtime "<name>" could not start`** (`src/workflow/runtimes/stdio.ts:379`). The bin is missing from PATH, or the marker's `entry` is wrong (see `locate.ts:40-45`).
- **`runtime_not_found`** for `use: skill` or `use: host` (`src/workflow/runtimes/locate.ts:305-311`), or for a name no layer defines (`locate.ts:331`). Use `tools`, or define the runtime under `runtimes/`.
- **Child exited.** `it exited with status N` or `it was killed by SIGNAL` (`src/workflow/runtimes/stdio.ts:388`). The in-flight requests fail with that reason; read the stderr tail.
- **Non-protocol output on stdout.** teamai stops a runtime that writes any non-protocol line to stdout (`packages/runtime-kit/src/serve.ts:122-123`). Move logs to stderr.
- **Sandbox provider options.** Provider keys are validated against `PROVIDERS` (`packages/runtime-sandbox/src/options.ts:45`) and the per-provider schemas that follow it.

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f
