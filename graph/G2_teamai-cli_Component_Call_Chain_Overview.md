# teamai-cli Component Call Chain Overview and State Machines
<!-- search-anchor: call chain, state machine, end-to-end chain, API chain, workflow run state, runtime child lifecycle, operation constraint -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Answers the retrieval questions "which modules does command X pass through?" and "how do entity states transition, and what allows each operation?". |
| Core value | End-to-end call chains of 8 core commands, four state machines (three documented, one inferred), and two operation-state constraint matrices in ✅ / ❌ / ⚠️ form. |
| Use cases | Tracing a bug from a command to the module that owns it, checking whether an operation is allowed in a state, finding states with no exit. |
| Labels | `[E]` EXTRACTED (1.0): stated in a component document and cited. `[I]` INFERRED: derived from the cited code or document, not stated as a state. `[?]`: not traced. |

Component IDs (C1 to C13) match G1. Line numbers are repository paths at commit 56fabd9e, and document references are the component design documents by number.

## Core API end-to-end call chains
Each chain lists the modules in order. The sequence diagram for each chain is in G5 (scenario numbers in parentheses).

### Chain 1: `teamai pull` (scenario 1 in G5)
1. `src/index.ts:269` `.command('pull')`, options `--silent`, `--force`, `--team-ref` [E, 13 §Flow B].
2. `src/index.ts:278` dynamic import of `./pull.js`; `:283` calls `pull(...)` [E, 13 §Flow B].
3. `src/pull.ts:3777` `pull()`: rejects `--team-ref` with `--dry-run` at `:3790` [E, 07 §Flow A].
4. `refreshTeamRepo()` branches on repo kind: `http` returns without clone (`:188`), `self` reads HEAD (`:192-194`), `git` fetches via `src/team-ref.ts:109` [E, 07 §Flow A].
5. `pullForScope()` (`src/pull.ts:1866`) loops over resource types (`:2589`) and calls `getHandler(type)` (`src/pull.ts:2589-2591`, `src/resources/index.ts:36`) [E, 07 §Flow A].
6. `handler.scanTeamForPull()` lists desired items (`src/pull.ts:2804`) [E, 07].
7. `handler.pullItem()` per item inside `locatingOnce` (`src/pull.ts:2865`); placement from `locate()` (`src/locate.ts:358`) and `writable()` (`src/locate.ts:415`) [E, 07 §Flow A].
8. Hooks are reconciled: `injectHooksToAllTools` (`src/pull.ts:3733`) and `reconcileTeamHooksForConfig` (`src/pull.ts:4813`) [E, 10 §Flow C].
9. `cleanupTombstonedResources()` (`src/pull.ts:2910`) removes names listed in `.removed` tombstones [E, 07 §Flow A].

### Chain 2: session-start hook runs pull (scenario 2)
1. Tool host runs `teamai hook-dispatch session-start --tool <tool>` (`src/builtin-hooks.ts:296`) [E, 10 §Flow B].
2. `src/bin.ts:13` `runHookFastPath()` returns `full` for `session-start` (not in `FAST_EVENTS`) [E, 10 §Flow B].
3. `src/index.ts:1473` `hook-dispatch` action imports `hookDispatchCli` (`:1554`) [E, 10 §Flow B].
4. `src/hook-dispatch-cli.ts:461` `hookDispatchCli`; `:627` `filterHandlersForConfig(buildHandlerRegistry(), localConfig)` [E, verified 627].
5. `src/hook-handlers.ts:1360` registers `pullHandler` for `session-start`, background, timeout `PULL_TIMEOUT_MS` [E, verified 1360].
6. `src/hook-handlers.ts:148` dynamic import `./pull.js`; `:153` `pull({ silent: true, sessionStart: true })` [E, 07 §Interface].
7. Continues as Chain 1 from step 3 [E].
Exit: the handler is background, so the host does not wait on it (10 §Interface IF-01).

### Chain 3: `teamai workflow start <name>` on the local driver (scenario 4)
1. `src/index.ts:882` `.command('start <name>')`, action calls `workflowStart` at `src/index.ts:897` [E, 08 §Flow A].
2. `src/workflow-commands.ts:505` `workflowStart()` reaches `startDriven()` at `:676` (defined `:685`) [E, 08 §Flow A].
3. `src/workflow-commands.ts:191` `withPassScoring` calls `runLocalDriver` at `:208` [E, 08 §Flow A].
4. `src/workflow/drivers/local/local-driver.ts:491` `runLocalDriver()`, per-run lock at `:504` `withDriverLock` [E, 08 §Flow A].
5. `runPromptStep()` (`src/workflow/steps/prompt.ts:282`) calls `launchToolFor()` (`:114`) [E, 08 §Flow A].
6. `packages/runtime-tools` `stepLauncher` (`step.ts:99`) starts the tool via `hostProcess` (`step.ts:46`) [E, 05 §Architecture].
7. After settle, `withPassScoring` re-drives scoring runs through `runLocalDriver` (`src/workflow-commands.ts:191-215`) [E, 08 §Flow A step 6].
8. Steps between 4 and 5 (the driver loop body) [?: partly traced. `withDriverLock` (`src/workflow/drivers/local/local-driver.ts:504`) runs `driveRun` (`:682`); a lease is bound to its runtime slot in `bind` (`:847`); step turns are scheduled at `:1095-1114`. The loop as a whole is not traced, 08 §Flow A step 7].

### Chain 4: `teamai workflow next` from a coding session (`--driver skill`) (scenario 13)
1. `src/index.ts:901` `workflow next <run>` [E, 08 §Flow C].
2. `workflowNext()` at `src/workflow-commands.ts:1151` calls `leaseNext()` (`src/workflow/engine.ts:2367`) [E, 08 §Flow C].
3. `leaseNext()` returns no lease while the install is offering the run to a person or runner (`engine.ts:2369-2371`) [E, 08 §Flow C].
4. Before a protocol operation applies its transition, `reconcileRun()` (`engine.ts:1432`) applies passed deadlines (`engine.ts:1428-1431`) [E, 08 §Flow C].
5. The skill driver internals (`skill-driver.ts`, `skill-runner.ts`, `tick.ts`), traced in code: `runSkillCall` (`src/workflow/drivers/skill/skill-driver.ts:460`) → `answerOf` (`:475`) → `start` (`:524`) for describe and start. `runTick` (`src/workflow/drivers/skill/tick.ts:149`) → `stepTick` (`:248`), which applies effects through `applyEffects` (`:62`) and starts runners through `spawnRunner` (`:114`); `foreground` (`:636`) and `poll` (`:763`) answer the calls. A runner runs `runRunner` (`src/workflow/drivers/skill/skill-runner.ts:94`) → `runAttempt` (`:100`) → `prepare` (`:223`), `begin` (`:290`), `runCommand` (`:458`) or `runConfinedHere` (`:473`), then `report` (`:500`). The transitions are the R-rows in `transitions.ts` [E].

### Chain 5: `teamai import --dir <path>` (scenario 5)
1. `src/index.ts:1668` `.command('import')`; `--dir` option at `:1670` [E, 06 §Code entry].
2. `src/import.ts:96` `importCmd`; `opts.dir` branch at `:243`; path check `:247-249` [E, 06 §Core Flows].
3. `src/import-from-repo.ts:144` `runShortcut({ workflow: 'teamai-import-from-repo' })` [E, 13 §Flow E, verified `runShortcut` at `workflow-commands.ts:816`].
4. Per item, the workflow runs `teamai import stage` (`src/index.ts:1878`) [E, 06 §Core Flows].
5. `src/import-codebase.ts:433` `extractToStaging` calls `extractCodebase` (`src/codebase-extract.ts:807`) [E, 06].
6. `src/import-codebase.ts:460` `publishStaging` writes `evidence/code/<slug>` (`:310`) [E, 06].
7. `src/import-from-repo.ts:501` `autoPushTeamRepo` pushes the team repo directly for `--dir` [E, verified 501].

### Chain 6: `teamai dashboard` write (exclusion) (scenario 6 in G5)
1. `src/index.ts:1451` `.command('dashboard')`, port default `3721` at `:1453` [E, 12 §Flow D].
2. `src/dashboard.ts:52` `startDashboard`; `createServer` at `:1013`; `listen('127.0.0.1')` at `:1036` [E, 12 §Flow D].
3. `src/dashboard.ts:495` `handleRequest`; write guard `isLocalWrite` at `:505` [E, verified 505].
4. `POST /api/resources/skills/exclusions` route at `:836` calls `setSkillExclusion` [E, 12 §Interface API-22].
5. Response carries "applies on the next pull" [E, 12 §Business rules BR-05].

### Chain 7: `teamai init <repo>` (scenario 3)
1. `src/index.ts:209` `.command('init')`, action at `:229`, imports `./init.js` and calls `init()` at `:231-232` [E, 13 §Flow C].
2. `src/init.ts:2073` `init()`; provider registry import `src/init.ts:12` [E, 13 §Flow C].
3. "Cloning team repo" spinner at `src/init.ts:2459`; clone is `provider.cloneRepo` at `:2466` [E, 13 §Flow C].
4. Hook installation from init: `init` calls `reconcileHooksForInit` (`src/init.ts:1162`, defined at `:1196`), which runs `reconcileTeamHooksForConfig` (`:1205`) for the team config and the workspace's children [E]. The `reconcileHooks` calls at `src/init.ts:391` and `:436` remove hooks (`removeAll`) for a tool whose settings path or instance home changed; they do not install them [E].

### Chain 8: `teamai score <subject>` (scenario 11)
1. `src/score-commands.ts:252` `scoreCommand()`; `--drain` alone goes to `drainHere()` [E, 09 §Flow A].
2. A start is launched by `startScore()`; a try by `startTry()` [E, 09 §Flow A].
3. The run is `teamai-score` (`src/scorers/judging-workflows.ts:7`) [E, 09 §Flow A].
4. `plan` step runs `teamai score plan` on the host (`workflows/teamai-score.yaml:27-30`) [E, 09].
5. `judge` is a `prompt` step reading only the evidence directory and the scorer rubric (`workflows/teamai-score.yaml:71-88`) [E, 09 §Flow A].
6. `label`, `write`, `publish`, `settle` store the label (`workflows/teamai-score.yaml:89-112`) [E, 09].

### Chain 9: session copy between tools (scenario 9)
1. `src/session-flow/agent-session.ts:492` `copy(from, to, scrub)` [E, 04 §Core Flows].
2. `adapterFor(from.platform, 'read')` and `adapterFor(to.platform, 'write')` [E, 04].
3. `writeCopyOnce` (`:304`) acquires the lock file; `copy_busy` after the retry budget (`:332`) [E, 04].
4. `target.writeSession()` at `:367`; failure deletes the partial copy (`:372`) and returns `write_failed` (`:377`) [E, 04, verified 367].

### Chain 10: `post-tool-use` hook (fast path)
1. Tool host runs `teamai hook-dispatch post-tool-use --tool <tool>` [E, 10 §Flow A].
2. `src/bin.ts:13` `runHookFastPath()` (`src/hook-fast-path.ts:231`) reads the payload and starts a detached `--bg-only` child (`:372`) [E, 10 §Flow A].
3. `bin.ts` exits before `cli.js` loads [E, 10 §Flow A].
4. The detached child runs only background handlers (dashboard report, recall attribution, skill use, new checkout) [E, 10 §Flow A].
Fallback: a `TodoWrite` matcher or an attempt marker sends the payload to the full dispatch (`src/hook-fast-path.ts:107`) [E, 10 §BR-02].

## Complete state machines of core entities

### S1. Workflow run (inferred from the documented envelope kinds)
The documents do not enumerate run states. The envelope kinds `lease`, `hitl`, `wait` and `done` (08 §Interface, 08 §Flow C) and the verbs `start`, `next`, `report`, `respond`, `retry`, `resume`, `publish`, `cancel` (13 §Flow D, IF-12) are the evidence. Labels are `[I]`.

```mermaid
stateDiagram-v2
    [*] --> Admitted: workflow start (admitStart, engine.ts:1481) [I]
    Admitted --> Leased: driver takes a lease (leaseNext, engine.ts:2367) [I]
    Leased --> Settled: report closes an attempt (rememberSettledAttempt, engine.ts:3218) [I]
    Settled --> Leased: reconcileRun grants the next attempt (engine.ts:1432) [I]
    Leased --> Answering: envelope hitl, a person must answer [I]
    Answering --> Leased: respond (workflow respond verb) [I]
    Leased --> Waiting: envelope wait [I]
    Waiting --> Leased: deadline passed, applied by reconcileRun (engine.ts:1428-1431) [E]
    Settled --> Done: last step settles, envelope done [I]
    Leased --> Cancelled: cancel verb [I]
    Answering --> Cancelled: cancel verb [I]
    Waiting --> Cancelled: cancel verb [I]
    Done --> [*]
    Cancelled --> [*]
```

Exit guarantees, per non-terminal state:
| State | Exit | Evidence |
|---|---|---|
| Leased | attempt report, or a deadline passing inside `reconcileRun` | 08 §Flow C step 4 [E]. A lease expires at the earliest of its step, workflow, or run deadline (`src/workflow/limits.ts:164-172`); `expire` fails it with `timeout` (`limits.ts:179-200`). With none of those set it has no deadline, because no step timeout defaults (`src/workflow/types.ts:159`), so it stays leased until reported or cancelled [E]. |
| Answering | `respond` or `cancel` | Verbs exist (13 IF-12, 12 API-16) [E]. An unanswered question is a `waiting` step with no `expiresAt` (`src/workflow/step-state.ts:246-247`, `:349-351`), and `expire` checks only running and leased steps (`src/workflow/limits.ts:179-200`). Its only bound is the run deadline (`limits.ts:156-160`), which cancels every open step [E]. |
| Waiting | deadline, or `cancel` | 08 Flow C step 4 [E]. |
| Settled | next lease or `done` | 08 §Interface [I]. |

### S2. External step runtime child process (from the documented lifecycle)
```mermaid
stateDiagram-v2
    [*] --> Spawned: spawnCommand with TEAMAI_RUNTIME_PROTOCOL=1 (stdio.ts:377) [E]
    Spawned --> Initialized: init answered with ok (05 §Data Flow) [E]
    Spawned --> Failed: exits before init, runtime_exited (stdio.ts:379) [E]
    Initialized --> Open: open a place (05 §Core Flows) [E]
    Open --> Running: exec or prompt request [E]
    Running --> Running: next request [E]
    Running --> Cancelling: attempt deadline passed, grace 15 s (stdio.ts:27, :365) [E]
    Cancelling --> Exited: child ends [E]
    Running --> Exited: child exits or is killed (die, stdio.ts:169) [E]
    Open --> Closed: driver disposed, close request [E]
    Exited --> Failed: in-flight requests fail after 1000 ms drain (stdio.ts:20, :391) [E]
    Closed --> [*]
    Failed --> [*]
```
Exit guarantee: every state reaches `Closed` or `Failed`. The 15 s grace and the 1000 ms drain are the timers (05 §Core Flows).

### S3. Session copy into another tool (from the documented error codes)
```mermaid
stateDiagram-v2
    [*] --> Probing: copy (agent-session.ts:492) [E]
    Probing --> Reused: existing copy found, reused true [E]
    Probing --> Locking: acquire lock file [E]
    Locking --> Busy: retry budget spent, copy_busy (agent-session.ts:332) [E]
    Locking --> Writing: writeSession (agent-session.ts:367) [E]
    Writing --> Done: JSONL temp file renamed into place (fs.ts:249-250) [E]
    Writing --> Failed: throws, partial copy deleted, write_failed (agent-session.ts:372, :377) [E]
    Reused --> [*]
    Busy --> [*]
    Done --> [*]
    Failed --> [*]
```

### S4. Dashboard session liveness (inferred)
```mermaid
stateDiagram-v2
    [*] --> Active: session event appended to events.jsonl (12 §Data Model) [E]
    Active --> Active: more events, SSE push (12 §Flow C) [E]
    Active --> Ended: PID check finds the monitor process gone, every 15 s (dashboard.ts:196) [E]
    Ended --> [*]
```
The state names are [I]. The transitions are [E].

## Operation-state constraint quick matrix

### Workflow run operations
✅ allowed, ❌ refused, ⚠️ conditional or not stated in the documents.

| Operation \ Run state | Leased to a live driver | Answering (hitl) | Waiting (deadline) | Done | Cancelled |
|---|---|---|---|---|---|
| next (lease) | ⚠️ same driver gets its lease; another driver is refused (`wrong_attempt`, index.ts:904-906) | ❌ no lease while offered to a person (engine.ts:2369-2371) | ✅ after deadline is reconciled | ❌ [I] | ❌ [I] |
| report | ✅ closes the attempt | ❌ [I] | ❌ [E] refused as `wrong_attempt`: a report needs a leased step with its attempt (`src/workflow/engine.ts:3431-3438`) | ❌ [I] | ❌ [I] |
| respond | ❌ [I] | ✅ answers the waiting step (12 API-16) | ❌ [I] | ❌ [I] | ❌ [I] |
| cancel | ✅ [I] | ✅ [I] | ✅ [I] | ❌ [I] | ⚠️ idempotence not stated |
| resume | ❌ while another local driver holds the run lock (`driver_running`, local-driver.ts:500-503) | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| retry | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| publish | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ |

Rows marked ⚠️ for retry, publish and resume are not described in 08 or 13 beyond their existence. The matrix does not invent their semantics.

### Team-repo pull operations
| Operation \ Team binding | No team (not initialized) | git repo | http repo, no key | http repo, key set | self repo |
|---|---|---|---|---|---|
| `teamai pull` (inline) | ❌ NotInitializedError (13 BR-10, index.ts:66-79) | ✅ fetch unless fetched within 24 h (07 Flow C) | ❌ No API key (pull.ts:183) | ✅ no clone, http sync (pull.ts:188) | ✅ reads HEAD, no git pull (pull.ts:192-194) |
| `teamai pull --dry-run` | ❌ | ✅ | ❌ | ✅ | ✅ |
| `teamai pull --team-ref <ref> --dry-run` | ❌ refused in every mode (pull.ts:3790) | ❌ | ❌ | ❌ | ❌ |
| session-start pull (background) | ❌ handler dropped (10 BR-05) | ✅ reuses clone fetched within 60 s (pull.ts:242-246) | ❌ no key | ✅ | ✅ |
| `teamai pull --force` or `--team-ref` | ❌ | ✅ bypasses cooldown (pull.ts:242-244) | ❌ | ✅ | ✅ |

## AI state-judgement reasoning rules
The decision tree below is the order an AI should check when asked "can a workflow run take another attempt?". It is assembled from the cited refusals and gates. The ordering is [I]. Each node cites its source.

```mermaid
graph TD
    A[Run exists?] -->|no| R1[Refuse: unknown run]
    A -->|yes| B{Run done or cancelled?}
    B -->|yes| R2[Refuse: no lease, terminal run]
    B -->|no| C{Waiting for a person, hitl?}
    C -->|yes| R3[Refuse: answer first, engine.ts:2369-2371]
    C -->|no| D{Another live driver holds the lock?}
    D -->|yes| R4[Refuse: driver_running, local-driver.ts:500-503]
    D -->|no| E{Driver is the one the run leases to?}
    E -->|no| R5[Refuse: wrong_attempt, index.ts:904-906]
    E -->|yes| F{Passed deadline?}
    F -->|yes| G[Apply via reconcileRun, engine.ts:1432, then re-check]
    F -->|no| H{Runtime accepted for the driver use?}
    H -->|no| R6[Refuse: runtime_not_accepted, index.ts:885]
    H -->|yes| I{Prompt step tool launchable? STEP_LAUNCH_ADAPTERS}
    I -->|no| R7[Refuse: tool_unsupported, step.ts:108]
    I -->|yes| OK[Grant one attempt lease]
```

## Summary of exits and gaps
- Every documented non-terminal state in S1 to S4 has an exit. S1 has two gaps, both confirmed in code: a lease with no step, workflow, or run timeout never expires (`src/workflow/limits.ts:164-172`), and an unanswered `hitl` question has no timeout of its own, only the run deadline (`src/workflow/step-state.ts:246-247`, `src/workflow/limits.ts:179-200`). Both are flagged for G7 (R01, R02).
- The lock on a run (`runs/<id>.lock`, store.ts:62-63) has no documented stale-lock recovery, but the code has one: a lock whose owner process is gone reads as stale and is taken over (`src/update.ts:452-466`, used by `takeRunLock` at `src/workflow/store.ts:348-384`); a lock with no readable owner stays until removed by hand. It is held while a local driver drives the run (08 Data Model).
