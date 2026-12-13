# teamai-cli Cross-Component Interaction Scenarios
<!-- search-anchor: cross component scenario, sequence diagram, interaction, pull scenario, workflow scenario, quota, write operation, read operation, exception handling -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Answers the retrieval question "how does a core scenario pass between components, and what happens on each failure?" |
| Core value | 13 scenarios, each with a mermaid sequence diagram, a normal flow, and its exception branches. Covers the main write operations (pull, init, import, score, push, session copy, workflow start, skill lease) and the key read operations (dashboard views and live updates, the hook fast path). |
| Use cases | Tracing a bug across components, estimating blast radius of a change to one hop, writing a test that crosses a boundary, explaining a flow to a member. |
| Labels | Each step in a flow is EXTRACTED unless a line says `[I]`. Sequence diagrams show the documented order; participants that run in the same process are shown as separate lanes for clarity. |

Component IDs match G1. Sources are the component documents by number and `path:line` at commit 56fabd9e.

## Scenario 1: `teamai pull` (write: delivers team resources)
```mermaid
sequenceDiagram
    actor Member
    participant C1 as CLI core
    participant C2 as Resource sync
    participant Clone as Team clone
    participant H as Handler per type
    participant C9 as Tool adapters
    participant C5 as Hooks
    participant Tool as Tool home
    Member->>C1: teamai pull
    C1->>C2: pull (src/index.ts:283)
    C2->>Clone: refreshTeamRepo, TTL check (pull.ts:231-236)
    loop each resource type
        C2->>H: getHandler(type) (pull.ts:2589)
        H->>H: scanTeamForPull, resolve layers (resolver.ts:528)
        H->>C9: locate and writable (locate.ts:358, :415)
        H->>Tool: write copy, record ledger
    end
    C2->>C5: injectHooksToAllTools (pull.ts:3733)
    C2->>C5: reconcileTeamHooksForConfig (pull.ts:4813)
    C2->>C2: cleanupTombstonedResources (pull.ts:2910)
    C2-->>Member: summary, post-pull checks
```
**Normal flow**: pull refreshes the team clone, resolves each resource type over the teamai default, the team root and the active namespace, delivers into each tool home, reconciles hooks, and removes tombstoned names. Sources: 07 §Flow A, 10 §Flow C, 13 §Flow B.

**Exception handling**
- `--team-ref` with `--dry-run` is refused before any work (`src/pull.ts:3790`) [E, 07 §Flow A].
- No team configured prints `NotInitializedError` as one line and exits 1 (13 §BR-10) [E].
- http team repo without a key stops with "No API key configured" (`src/pull.ts:183`) [E, 07].
- A partition lock held by another writer makes an inline pull wait up to 60 s (`src/pull.ts:138`), then fails [E, 07 §Exception handling].
- A git submodule failure keeps the old revision so the next pull retries (`src/pull.ts:162-165`) [E, 07 §Flow C].
- A copy with no ledger record is kept, not overwritten (`src/resources/delivered-copies.ts:16-23`) [E].

## Scenario 2: session-start hook runs pull (write, background)
```mermaid
sequenceDiagram
    participant Host as AI tool host
    participant Bin as bin.ts fast path
    participant CLI as hook-dispatch CLI
    participant HH as Hook handlers
    participant C2 as Resource sync pull
    participant C8 as Sessions and scoring
    Host->>Bin: hook-dispatch session-start
    Bin->>CLI: full dispatch, session-start not in FAST_EVENTS (hook-fast-path.ts:72)
    CLI->>HH: buildHandlerRegistry, filter by config (hook-dispatch-cli.ts:627)
    HH->>C2: pull silent sessionStart (hook-handlers.ts:148-153)
    HH->>C8: startFinishedSessions after pull (hook-handlers.ts:170, :440)
    HH-->>Host: foreground output only, pull is background
```
**Normal flow**: the session-start hook runs the pull handler in the background, then starts finished-session judging in the same handler pass, so the host is not blocked. Sources: 10 §Flow B, 07 §Flow B, 09 §Flow B.

**Exception handling**
- A clone fetched within 60 s is reused by the session-start pull (`src/pull.ts:242-246`) [E].
- A handler flagged `requiresConfig` is dropped when no team config is found (`src/hook-handlers.ts:1476-1478`) [E, 10 §BR-05].
- Handler budget `PULL_TIMEOUT_MS` is 120 s (`src/hook-handlers.ts:109`) [E].
- A failing handler does not fail the others; dispatch settles and exits 0 (`src/index.ts:1549-1566`) [E, 10 §Flow B].
- Hook fired by a session teamai launched for itself does nothing (`src/hook-dispatch-cli.ts:484-486`) [E].

## Scenario 3: `teamai init <repo>` (write: creates the team clone and config)
```mermaid
sequenceDiagram
    actor Member
    participant C1 as CLI core init
    participant C6 as Git providers
    participant Host as Git host
    participant Clone as Team clone
    Member->>C1: teamai init repo-url
    C1->>C1: migrate legacy checkout if any (index.ts:182)
    C1->>C6: detectProvider (registry.ts:84)
    alt unknown self-hosted host
        C6-->>Member: set GITLAB_URL and run again (registry.ts:131-137)
    else known host
        C1->>C6: cloneRepo (init.ts:2466)
        C6->>Host: git clone or platform CLI
        C6->>Clone: working copy, credential helper (cnb-cli.ts:308-309)
    end
    C1-->>Member: team initialized, scope workspace or user
```
**Normal flow**: init detects the provider from the URL, clones the team repo, and records the workspace or user scope (default workspace, `src/index.ts:218`). Sources: 13 §Flow C, 03 §Flow 1 and §Interface.

**Exception handling**
- Unknown host triggers a probe; a self-hosted GitLab asks the member to set `GITLAB_URL` (`src/providers/registry.ts:125-140`) [E, 03].
- Interactive credential prompts are suppressed when `CI` or `TEAMAI_NONINTERACTIVE` is set (`src/utils/prompt.ts:27-30`), so auth fails rather than blocks [E, 03 §Exception handling].
- Init refuses in a linked worktree that holds a queued learning (`src/index.ts:199-203`) [E, 13 §BR-11].
- Migration failure leaves the source intact and exits 1 (`src/index.ts:186-190`) [E, 13 §BR-01].
- Hook installation from init: `init` calls `reconcileHooksForInit` (`src/init.ts:1162`, `:1196-1205`), which runs `reconcileTeamHooksForConfig` for the team config and the workspace's children [E].

## Scenario 4: `teamai workflow start` on the local driver (write: AI work)
```mermaid
sequenceDiagram
    actor Member
    participant C1 as CLI core
    participant C3 as Workflow engine
    participant Store as Run store
    participant C10 as Runtimes tools
    participant C9 as Tool adapters
    participant Tool as AI tool process
    Member->>C1: workflow start name
    C1->>C3: workflowStart (workflow-commands.ts:505)
    C3->>Store: admitStart, createRun (engine.ts:1481, :1577)
    C3->>C3: withDriverLock (local-driver.ts:504)
    loop each step
        C3->>C3: leaseNext, one attempt (engine.ts:2367)
        C3->>C10: runPromptStep (prompt.ts:282)
        C10->>C9: launchToolFor (prompt.ts:114)
        C10->>Tool: stepLauncher starts tool (step.ts:99)
        Tool-->>C10: result file
        C3->>Store: reconcileRun (engine.ts:1432)
    end
    C3->>C3: withPassScoring re-drives scoring (workflow-commands.ts:191)
    C3-->>Member: done envelope
```
**Normal flow**: a run is admitted, the local driver takes the run lock, takes one attempt lease per step, runs each prompt step through the tools runtime, reconciles the run after each report, then re-drives scoring runs that the pass started. Sources: 08 §Flow A, 04 §Prompt step, 05 §Core flows.

**Exception handling**
- Another live driver holds the lock: `driver_running` (`local-driver.ts:500-503`) [E].
- Runtime not accepted for this machine: `runtime_not_accepted`; an unattended run fails (`src/index.ts:885`) [E].
- Tool has no launch profile: `tool_unsupported` (`packages/runtime-tools/src/step.ts:108`) [E].
- Passed deadlines are applied by `reconcileRun` before the next transition (`engine.ts:1428-1431`) [E].
- `skill` and `host` drivers are refused as the default (`src/default-driver.ts:27-33`) [E].

## Scenario 5: `teamai import --dir <path>` (write: codebase evidence to the team repo)
```mermaid
sequenceDiagram
    actor Member
    participant C1 as CLI core import
    participant C7 as Codebase knowledge
    participant C3 as Workflow engine
    participant C12 as Shared utilities
    participant Repo as Team repo
    Member->>C1: teamai import --dir path
    C1->>C1: directory exists check (import.ts:247-249)
    C1->>C7: ImportFromRepo.start, lock teamwiki (import-from-repo.ts:130)
    C7->>C3: runShortcut teamai-import-from-repo (import-from-repo.ts:144)
    C3->>C7: stage, extractToStaging (import-codebase.ts:433)
    C7->>C12: git and file helpers
    C3->>C7: publish, publishStaging (import-codebase.ts:460)
    C3->>C7: finish, rebuild indexes (import-from-repo.ts:425)
    C7->>Repo: autoPushTeamRepo (import-from-repo.ts:501)
```
**Normal flow**: the import locks the teamwiki, runs the import workflow once per item, extracts and publishes evidence into `evidence/code/<slug>`, rebuilds indexes, and pushes the team repo directly for `--dir`. Sources: 06 §Core Flows, 13 §Flow E.

**Exception handling**
- Missing directory: `Directory not found` (`src/import.ts:248`) [E].
- Dry run prints the slug and returns (`src/import.ts:254`) [E].
- Evidence owned by another source is refused rather than overwritten (`src/import-codebase.ts:236-245`) [E].
- Symlink `source-manifest.json` refused (`src/codebase-extract.ts:829`) [E].
- Unchanged input prints "no changes, skipped" and returns false (`src/codebase-extract.ts:867`) [E].
- Import lock held by another run: `ImportLockHeldError` (`src/utils/import-lock.ts`) [E, 01].
- `--from-repo` and batch modes publish by MR instead of direct push (`src/import-from-repo.ts:480,459`) [E, 06 §Common issues].

## Scenario 6: dashboard skill exclusion (write: local POST)
```mermaid
sequenceDiagram
    actor Member
    participant Page as Dashboard page
    participant C4 as Dashboard server
    participant C2 as Resource sync skills
    participant Cfg as Workspace config
    Member->>Page: toggle skill exclusion
    Page->>C4: POST /api/resources/skills/exclusions, JSON, Origin
    C4->>C4: isLocalWrite (dashboard.ts:505)
    C4->>C4: readJsonBody, zod schema (dashboard.ts:853-863)
    C4->>C2: setSkillExclusion (dashboard.ts:836)
    C2->>Cfg: write this workspace exclusion only
    C4-->>Page: ok, note applies on next pull
```
**Normal flow**: the dashboard accepts a same-origin local POST, validates the body, writes the exclusion to this workspace only, and tells the member it applies on the next pull. Sources: 12 §Flow A, 12 §BR-05.

**Exception handling**
- Non-local or non-JSON write: 403 "Write requests must come from the local dashboard." (`src/dashboard.ts:507`) [E].
- Body not JSON: 400 `invalid_json` (`src/dashboard.ts:853`) [E].
- Body fails the schema or no workspace config: 400 `invalid_request` (`src/dashboard.ts:863`) [E].
- Unknown skill name: result `unknown_skill` [E, 12 §Flow A].
- Unhandled route error: generic 500 "Internal error", detail to debug log (`src/dashboard.ts:1019`) [E].

## Scenario 7: dashboard read and live update (read: views and SSE)
```mermaid
sequenceDiagram
    participant Hook as Dashboard report hook
    participant EV as events.jsonl
    participant C4 as Dashboard server
    participant Page as Browser page
    Hook->>EV: appendEvent (src/dashboard-collector.ts, events path at :1375)
    C4->>EV: fs.watch and 1 s stat poll (dashboard.ts:133-144)
    C4->>C4: schedulePush, debounce 200 ms (dashboard.ts:124-132)
    C4->>C4: pushSessions, rebuildSessions (dashboard.ts:101-107)
    C4-->>Page: data, session list over /events (dashboard.ts:910-935)
    Page->>C4: GET /api/sessions (dashboard.ts:538)
    C4-->>Page: JSON sessions for workspace
```
**Normal flow**: a hook appends an event, the dashboard notices the change through fs.watch or the 1 s poll, debounces, rebuilds sessions and pushes them over SSE. Read routes serve the same data as JSON. Sources: 12 §Flow B and C.

**Exception handling**
- fs.watch misses an event: the 1 s stat poll pushes it (`src/dashboard.ts:137-144`) [E].
- A session whose monitor process is gone is ended by the PID check every 15 s (`src/dashboard.ts:196`) [E].
- Unknown `?workspace=` returns 400 "Unknown workspace" (`src/dashboard.ts:526`) [E].
- Port already in use: prints the port and exits 1 (`src/dashboard.ts:1026-1031`) [E].
- Workspace list is cached for 30 s, so a new workspace can be missing for that long (`src/dashboard.ts:71-76`) [E].

## Scenario 8: `post-tool-use` hook on the fast path (write: background, no CLI bundle)
```mermaid
sequenceDiagram
    participant Host as AI tool host
    participant Bin as bin.ts
    participant FP as Fast path
    participant Child as Detached child bg-only
    participant HH as Background handlers
    Host->>Bin: hook-dispatch post-tool-use
    Bin->>FP: runHookFastPath (hook-fast-path.ts:231)
    FP->>FP: argvVerdict, readStdin (hook-fast-path.ts:91)
    FP->>Child: spawnBackgroundChild (hook-fast-path.ts:372)
    FP-->>Bin: done
    Bin-->>Host: exit 0 before cli.js loads
    Child->>HH: dashboard report, recall attribution, skill use, new checkout
```
**Normal flow**: the fast path reads the payload, starts a detached child that runs only background handlers, and exits before the CLI bundle loads. Sources: 10 §Flow A.

**Exception handling**
- Payload is not a JSON object or has no session id: full dispatch (`src/hook-fast-path.ts:123`, 10 §BR-04) [E].
- `TodoWrite` matcher or an attempt marker: full dispatch (`src/hook-fast-path.ts:107`) [E].
- Windows, and tools `copilot`, `agy`, `git`: full dispatch (`src/hook-fast-path.ts:93`, `:66`) [E].
- Payload over 16 KiB goes to a temp file (`src/hook-fast-path.ts:59`) [E].
- A parent killed before its child starts leaves a payload file; the next background pass sweeps it (`src/hook-dispatch-cli.ts:342`) [E].

## Scenario 9: session copy into another tool (write: target tool store)
```mermaid
sequenceDiagram
    actor Member
    participant C8 as Session flow copy
    participant C9 as Tool adapters
    participant Lock as Copy lock file
    participant Dst as Target tool store
    Member->>C8: copy from to scrub
    C8->>C9: adapterFor source read, adapterFor target write
    C8->>Lock: writeCopyOnce (agent-session.ts:304)
    alt lock busy
        Lock-->>C8: copy_busy (agent-session.ts:332)
    else lock acquired
        C8->>Dst: existingCopyId probe
        alt copy already exists
            C8-->>Member: done, reused true
        else new copy
            C8->>Dst: writeSession, temp file then rename (fs.ts:249-250)
            alt write throws
                C8->>Dst: deleteSession partial (agent-session.ts:372)
                C8-->>Member: write_failed (agent-session.ts:377)
            else success
                C8-->>Member: done, reused false
            end
        end
    end
```
**Normal flow**: the source is read through its adapter, the target is written through its adapter under a lock file, and the write is atomic. Sources: 04 §Core flows, 04 §Interface.

**Exception handling**
- Another copy holds the lock: `copy_busy` (`src/session-flow/agent-session.ts:332`) [E].
- Target is read-only: `ToolUnavailableError` from Hermes, Copilot, Muse and Pi; Agy throws `READ_ONLY` [E, 04 §Common issues].
- Write throws: partial copy deleted, `write_failed` returned [E].

## Scenario 10: external step runtime over stdio (write: sandbox run)
```mermaid
sequenceDiagram
    participant C3 as Workflow driver
    participant Loc as Runtime locator
    participant Stdio as Stdio runtime client
    participant Child as teamai-runtime-sandbox
    participant Prov as Provider CLI
    C3->>Loc: locateRuntime sandbox (locate.ts:300)
    Loc-->>C3: accepted external source (locate.ts:499)
    C3->>Stdio: stdioStepRuntime (stdio.ts:147)
    Stdio->>Child: spawn with TEAMAI_RUNTIME_PROTOCOL=1 (stdio.ts:377)
    Stdio->>Child: init, then open
    Child-->>Stdio: Initialized, Opened
    C3->>Stdio: prompt per step
    Child->>Prov: run attempt in provider (providers/cli.ts)
    Child-->>Stdio: results as JSON lines
    C3->>Stdio: close when driver disposed
```
**Normal flow**: the driver opens the sandbox runtime, the child serves protocol 1 over stdio, and each step is a `prompt` or `exec` request. Sources: 05 §Core flows, 08 §Flow D.

**Exception handling**
- Child exits: in-flight requests fail after a 1000 ms drain (`src/workflow/runtimes/stdio.ts:20,391`) [E].
- Attempt deadline passes: cancel after a 15 s grace (`stdio.ts:27,365`) [E].
- Non-protocol line on stdout: runtime is stopped (`packages/runtime-kit/src/serve.ts:122-123`) [E].
- Runtime started by hand: refuses to serve (`packages/runtime-kit/src/serve.ts:115-118`) [E].
- Binary missing: `Step runtime "<name>" could not start` (`stdio.ts:379`) [E].
- Provider CLI failure: the child replies with a failure, never silence (`packages/runtime-kit/src/serve.ts:132`) [E, 05 §Child side].

## Scenario 11: `teamai score` (write: label and optional publish)
```mermaid
sequenceDiagram
    actor Member
    participant C1 as CLI core
    participant C8 as Sessions and scoring
    participant C3 as Workflow engine
    participant C9 as Tool adapters
    participant Store as Label store
    Member->>C1: teamai score subject
    C1->>C8: scoreCommand (score-commands.ts:252)
    C8->>C3: start teamai-score run (judging-workflows.ts:7)
    loop each plan group
        C3->>C3: plan, evidence, gates (teamai-score.yaml:27-70)
        C3->>C9: judge prompt step, evidence only (teamai-score.yaml:71-88)
        C9-->>C3: verdict
        C3->>Store: label, write (teamai-score.yaml:89-112)
    end
    C3->>C8: publish, settle
    C8-->>Member: label stored, pending if not pushed
```
**Normal flow**: the score command starts a `teamai-score` run per subject; each group gathers evidence, passes the gates, runs one judge prompt over the evidence and rubric, and stores the label. Sources: 09 §Flow A.

**Exception handling**
- An agent session cannot start a score; the person runs it in a terminal (`src/score-commands.ts:295`) [E, 09 §Common issues].
- A try run with `store: false` writes no mark, label, vote or outbox entry (`workflows/teamai-score.yaml:20-25`) [E].
- Drain exits 1 only when a judgment or publish failed (`src/score-drain.ts:472-473`) [E].
- Lapsed subjects are skipped so nothing is judged twice (`workflows/teamai-finished-sessions/WORKFLOW.yaml:33`) [E].
- A label not pushed stays pending (`src/index.ts:1063`) [E].

## Scenario 12: push opens a pull request (write: PR to the host)
```mermaid
sequenceDiagram
    actor Member
    participant C1 as CLI core
    participant C2 as Resource sync push
    participant C6 as Git providers
    participant Host as Git host PR API
    Member->>C1: teamai push
    C1->>C2: push (push.ts)
    C2->>C6: getProvider (push.ts:445)
    alt reuseExisting and host supports PR lookup
        C2->>C6: findOpen (push.ts:462-463)
        C6->>Host: lookup open PR
    end
    alt no open PR
        C2->>C6: createPullRequest (push.ts:474)
        C6->>Host: gh pr create or REST
        Host-->>C6: PR URL
    end
    C6-->>Member: PR URL printed
```
**Normal flow**: push picks the provider from config, looks for an open PR when asked to reuse one, creates a PR otherwise, and reports its URL. Sources: 03 §Flow 1 and §Flow 3.

**Exception handling**
- `gh` missing and no token: "Cannot create PR" (`src/providers/github/gh-cli.ts:570-582`) [E].
- Generic git host: creation throws by design (`src/providers/git/index.ts:117-127`) [E].
- PR lookup failure is swallowed by the caller (`src/push-file.ts:345`) [E, 03 §Monitoring].
- A host with no PR lookup (CNB, generic git) has `pullRequests` null, so no open-PR check (`packages/provider-core/src/contract.ts:74-89`) [E].

## Scenario 13: skill-driver lease from a coding session (write: attempt lease)
```mermaid
sequenceDiagram
    participant Agent as Coding session
    participant C1 as CLI core
    participant C3 as Workflow engine
    participant Store as Run store
    Agent->>C1: workflow next run
    C1->>C3: workflowNext (workflow-commands.ts:1151)
    C3->>Store: reconcileRun (engine.ts:1432)
    alt run is waiting for a person
        C3-->>Agent: no lease, hitl or wait envelope (engine.ts:2369-2371)
    else attempt available
        C3->>Store: leaseNext (engine.ts:2367)
        C3-->>Agent: lease envelope, one attempt
        Agent->>C1: workflow report run attempt
        C1->>C3: settle attempt
        C3-->>Agent: next lease or done envelope
    end
```
**Normal flow**: the coding session asks for a lease, runs the step's commands, reports the attempt, and gets the next lease or the done envelope. Sources: 08 §Flow C, 08 §Interface.

**Exception handling**
- No lease while the run is offered to a person or runner (`src/workflow/engine.ts:2369-2371`) [E].
- `workflow next --attempt` for an attempt no longer leased to this driver: `wrong_attempt` (`src/index.ts:904-906`) [E].
- Passed deadlines are applied before the transition (`src/workflow/engine.ts:1428-1431`) [E].
- `workflow report` on an attempt already settled is refused as `repeated_report` before any lease check (`src/workflow/engine.ts:3421-3423`); one for an attempt that is not leased is `wrong_attempt` (`:3438`) [E].

## Scenario coverage summary
| Scenario | Kind | Components touched | Write or read |
|---|---|---|---|
| 1 pull | Write | C1, C2, C5, C9, C11 | Write |
| 2 session-start hook | Write (background) | C5, C2, C8 | Write |
| 3 init | Write | C1, C6 | Write |
| 4 workflow start | Write | C1, C3, C9, C10 | Write |
| 5 import --dir | Write | C1, C3, C7, C12 | Write |
| 6 dashboard exclusion | Write (local POST) | C4, C2 | Write |
| 7 dashboard views and SSE | Read | C4, C5, C8 | Read |
| 8 post-tool-use fast path | Write (background) | C5 | Write |
| 9 session copy | Write | C8, C9 | Write |
| 10 external runtime | Write | C3, C10 | Write |
| 11 score | Write | C1, C3, C8, C9 | Write |
| 12 push PR | Write | C1, C2, C6 | Write |
| 13 skill-driver lease | Write | C1, C3 | Write |

Operations not covered by a sequence diagram: `teamai uninstall` (13 lists it, 10 §Flow D says the ordering is unverified), `teamai hooks inject` and `remove`, and the recall commands. Partly traced in code. `uninstall` builds its plan (`src/uninstall.ts:1147`), keeps tracked copies (`:2327`), refuses while runs are live (`:3962`), confirms, takes the sync lock (`:2869`), then runs `removeConfirmed` (`:4116`), which withdraws grants and excludes (`:4280-4286`), calls `executeRemoval` (`:4288`) and forgets tool paths (`:4297`); the order inside `executeRemoval` is not traced. `hooks inject` runs `reconcileTeamHooksForConfig` in `hooksInject` (`src/hooks-cmd.ts:147-154`), and `hooks remove` reconciles in `hooksRemove` (`src/hooks-cmd.ts:374`, `:402-440`) [E]. The recall commands are not traced [?].
