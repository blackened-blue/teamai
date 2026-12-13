# teamai-cli Business Rule Constraint Matrix
<!-- search-anchor: business rules, constraint matrix, operation constraints, operation preconditions, AI reasoning, can I do, precondition, quota, hardware constraint, billing constraint -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Answers "can operation X be performed here, and if not, which rule refuses it?" |
| Core value | Per-operation preconditions (state, hardware, billing, quota, other), per-instance restrictions (tools, platforms, repo modes), a decision tree for one operation, and a layer-by-layer reasoning order for any operation. |
| Use cases | Explaining a refusal to a member, checking that a change keeps a rule, deciding whether an AI may run an operation on the member's behalf. |
| Billing | No component document states a billing constraint. Each billing cell says so rather than inventing one. |
| Hardware | Only OS and runtime limits stated in the documents appear. Sandbox providers are per OS: seatbelt is macOS only (`packages/runtime-sandbox/src/providers/seatbelt.ts:8`), bwrap is Linux only (`packages/runtime-sandbox/src/providers/bwrap.ts:9`), every provider is refused on Windows (`packages/runtime-sandbox/src/main.ts:104-105`), and docker, podman, sbx and vercel have no OS check in `providerOf` (`main.ts:109-127`) [E]. |

Symbols: ✅ allowed, ❌ refused, ⚠️ conditional or not stated. Labels: `[E]` EXTRACTED (1.0), `[I]` INFERRED, `[?]` not traced.

Basis codes: `13 §BR-01` is `13_CLI_Core_Design.md`, section Business rules, rule BR-01. `path:line` is repository code at commit 56fabd9e.

## Operation precondition matrix
| Operation | State requirement | Hardware constraint | Billing constraint | Quota constraint | Other constraints |
|---|---|---|---|---|---|
| `teamai pull` (inline) | Team configured, or `NotInitializedError` (13 §BR-10) [E]. http repo needs a key (`src/pull.ts:183`) [E]. | Node 20+ (AGENTS.md) [E] | None stated | Fetch skipped within 24 h TTL (`src/types.ts:458`) [E]. Partition lock wait 60 s (`src/pull.ts:138`) [E]. | `--team-ref` refused with `--dry-run` (`src/pull.ts:3790`) [E]. |
| `teamai pull --dry-run` | Same as inline pull | Same | None stated | No write, so no lock | Preview only; a command with no preview is refused (13 §BR-03) [E]. |
| `teamai pull --force` or `--team-ref` | Same as inline pull | Same | None stated | Bypasses the 60 s cooldown (`src/pull.ts:242-244`) [E] | `--team-ref` pins the workspace revision [E]. |
| Session-start pull (background hook) | Team config present for the cwd, else the handler is dropped (10 §BR-05) [E]. Not run for `gitOnly` rows in http repos (10 §BR-06) [E]. | None stated | None stated | One fetch per 60 s (`src/pull.ts:242-246`) [E]. Handler budget 120 s (`src/hook-handlers.ts:109`) [E]. | Hook fired by a session teamai launched for itself does nothing (10 §BR-03) [E]. |
| `teamai init` | Repo mode and scope (`src/index.ts:209-230`) [E]. Refused in a linked worktree that holds a queued learning (13 §BR-11) [E]. | Installs `@cnbcool/cnb-cli` with `npm install -g` for CNB, 120 s timeout (03 §Flow 7) [E] | None stated | None stated | Non-interactive when `CI` or `TEAMAI_NONINTERACTIVE` is set (`src/utils/prompt.ts:27-30`) [E]. Migration runs once (13 §BR-01) [E]. |
| `teamai workflow start` (local driver) | Driver name valid; `skill` and `host` refused as default (`src/default-driver.ts:27-33`) [E]. Runtime accepted (`src/index.ts:885`) [E]. Run lock free (`driver_running`) [E]. | Sandbox provider chosen per profile (05 §Architecture) [E]. OS limits of providers as in the Hardware row [E]. | None stated | `max_parallel` caps open attempts (`src/workflow/runtimes/sources.ts:66-69`) [E]. Judge timeout 336 h (`workflows/teamai-score.yaml:7`) [E]. | A prompt step needs a launch profile and a name in `STEP_LAUNCH_ADAPTERS` (04 §Common issues) [E]. |
| `teamai workflow next` (skill driver) | Run not waiting for a person; no lease while offered to a person (`src/workflow/engine.ts:2369-2371`) [E]. | None stated | None stated | One attempt per lease (08 §Core mechanisms) [E] | `--attempt` must match the lease, else `wrong_attempt` (`src/index.ts:904-906`) [E]. |
| `workflow respond` (dashboard POST) | Run waiting for an answer [E, 12 §API-16]. `Origin` header present (`src/dashboard.ts:362`) [E]. | None stated | None stated | None stated | Local write guard applies first (`src/dashboard.ts:505`) [E]. |
| `teamai import --dir` | Directory exists (`src/import.ts:247-249`) [E]. Teamwiki writable (`src/import.ts:270`) [E]. Import lock free (`ImportLockHeldError`) [E, 01]. | Tree-sitter grammars run in the CLI process (06 §Tech stack) [E] | None stated. AI narrative and enrich steps call the member's tool, whose cost is outside teamai [I]. | `--max-files` 200 default (`src/codebase-extract.ts:811`) [E]. Deep enrich concurrency 5 (06 §Configuration) [E]. Narrative timeout 600 s (`workflows/teamai-import-from-repo/WORKFLOW.yaml:40`) [E]. | `--dir` pushes the team repo directly (`src/import-from-repo.ts:501`) [E]. |
| `teamai import --from-repo` (MR) | Teamwiki writable [E]. Provider allows MR (generic git refused) [E, 03 §Common issues 4]. | Clone depth 1 by default (06 §Configuration) [E] | None stated | Same as `--dir` | Publishes by MR (`src/import-from-repo.ts:480`) [E]. |
| `teamai score <subject>` | Not started by an agent session; the person runs it in a terminal (`src/score-commands.ts:295`) [E]. Scorers present (`src/default-scorers.ts`) [E]. | None stated | None stated | Judgment runs through a workflow with a 336 h timeout [E] | `store: false` writes nothing (`workflows/teamai-score.yaml:20`) [E]. |
| `teamai score --drain` | Runs in every scope the directory reaches [E, 09 §Flow C]. | None stated | None stated | Driver from `workflows.driver`, else local [E, 09 §Flow C] | Exit 1 only when a judgment or publish failed (`src/score-drain.ts:472-473`) [E]. |
| Session copy into another tool | Source readable; target writable. Read-only targets refused: Hermes, Copilot, Muse, Pi, Agy [E, 04 §Common issues]. | None stated | None stated | Copy lock with 100 ms retry (`src/session-flow/agent-session.ts:291`) [E] | Scrub before publish (`src/session-flow/scrub.ts:314`) [E]. |
| Publish session to team repo | Policy `sessions.publish`: `ask` attended, `auto` unattended (`src/session-flow/session-policy.ts:125`) [E]. | None stated | None stated | None stated | Scrubbed transcript only [E, 09 §Data Model]. |
| `teamai push` (PR) | Provider supports PR creation: GitHub, GitLab, TGit, CNB, GitCode yes; generic git no [E, 03 §Capability matrix]. Credentials present for the host [E]. | `gh` CLI or REST for GitHub [E] | None stated | None stated | PR lookup used only when the provider supports it, else `pullRequests` is null [E, 03]. |
| Dashboard skill exclusion (POST) | Local origin and JSON content type (`src/dashboard/http.ts:31-45`) [E]. Workspace config exists, else 400 (`src/dashboard.ts:863`) [E]. Skill exists, else `unknown_skill` [E]. | None stated | None stated | None stated | Takes effect on the next pull (`src/dashboard.ts:900`) [E]. |
| Dashboard distribution write | Only `/preview`, `/roles`, `/projects` with POST (`src/dashboard.ts:218-220`) [E]. | None stated | None stated | None stated | Local write guard applies [E]. |
| Hook fast path (`post-tool-use`, `prompt-submit`) | Payload is a JSON object with a session id (10 §BR-04) [E]. | Not on Windows (`src/hook-fast-path.ts:93`) [E] | None stated | One detached child per event [E] | Not for `TodoWrite` matcher or attempt marker (`src/hook-fast-path.ts:107`) [E]. |
| Hook full dispatch | Handler's `requiresConfig` needs team config (`src/hook-handlers.ts:1476-1478`) [E]. `gitOnly` dropped in http repos (`src/hook-handlers.ts:1480-1482`) [E]. | None stated | None stated | Per-row budgets (10 §Configuration) [E] | Background rows print nothing to the host (10 §BR-08) [E]. |
| `teamai verify world` (dev) | Not on Windows (`scripts/verify/world.ts:362`) [E]. | Refused on Windows [E]. | None | World lock wait 30 s (`scripts/verify/world.ts:514`) [E] | Checkout build is frozen in the world (11 §BR-05) [E]. |
| `teamai uninstall` | Reads the delivery ledger to decide what to remove (`src/uninstall.ts:1215`) [E]. | None stated | None stated | None stated | Top-level order traced (`src/uninstall.ts:4116`, `:4288`, `:4297`); the order inside `executeRemoval` is not [?, 10 §Flow D]. |

## Constraint decision tree for `workflow start`
The tree names the checks in the order the code applies them. Node labels cite the refusal; a path that reaches "allowed" means no documented refusal fires.

```mermaid
graph TD
    A[workflow start name --driver d] --> B{Team config present?}
    B -->|no| R1[Refuse: NotInitializedError, index.ts:66-79]
    B -->|yes| C{Driver name reserved or skill or host as default?}
    C -->|yes| R2[Refuse or ignore with warning, default-driver.ts:27-33, reserved-drivers.ts:3-4]
    C -->|no| D{Runtime use accepted for this machine?}
    D -->|no| R3[Refuse: runtime_not_accepted, index.ts:885]
    D -->|yes| E{Run lock free for this run?}
    E -->|no| R4[Refuse: driver_running, local-driver.ts:500-503]
    E -->|yes| F{Prompt steps name tools in STEP_LAUNCH_ADAPTERS?}
    F -->|no| R5[Refuse at step: tool_unsupported, step.ts:108]
    F -->|yes| G{Sandbox profile valid for its provider?}
    G -->|no| R6[Refuse: provider options invalid, options.ts:45]
    G -->|yes| H{Attempts within max_parallel?}
    H -->|no| W[Wait for an open attempt, sources.ts:66-69]
    H -->|yes| OK[Start run, grant lease, engine.ts:2367]
```

Each refusal above is EXTRACTED from the cited line. The order is INFERRED from the code path in 08 §Flow A and 05 §Core flows.

## Special instance type constraint summary
| Instance or resource type | Restricted operations | Reason | Symbol |
|---|---|---|---|
| Read-only session platforms: Agy, Copilot, Hermes, Muse, Pi | Copy into them (write) | `writeSession` throws (`packages/tool-hermes/src/session-adapter.ts:266-267`, `packages/tool-copilot/src/session-adapter.ts:218-219`, `packages/tool-muse/src/session-adapter.ts:255-256`, `packages/tool-pi/src/session-adapter.ts:406-407`, `packages/tool-agy/src/session-adapter.ts:232-233`) | ❌ write, ✅ read |
| Writable session platforms (claude-code, codex, others with `writeSession`) | Copy into them | Atomic JSONL write (`packages/tool-core/src/sessions/fs.ts:238`) | ✅ write |
| Tool with no step launch adapter (dsh has an empty launch table; kiro has one but is not a step adapter) | Prompt steps | dsh: `packages/tool-dsh/src/index.ts:6`; kiro: `packages/tool-kiro/src/launch.ts:4-8` and `packages/tool-kiro/src/index.ts:6`; a step runs only a tool whose launch names a `STEP_LAUNCH_ADAPTERS` adapter (`src/tool-registry.ts:101-105`, `src/tools.ts:52`) | ❌ step, both [E] |
| Launchable tools not in `STEP_LAUNCH_ADAPTERS` (for example copilot, cursor) | Named in a workflow step | The step list is the gate (`src/tools.ts:52`) | ❌ step |
| Steps that name claude, codex, opencode, codebuddy, agy | Prompt steps | Listed in `STEP_LAUNCH_ADAPTERS` | ✅ step |
| Cursor | Token reads | Family declares `tokens: {}` (04 §Architecture) | ❌ tokens |
| `codex` login | Handed to a runtime | Only tool in `LOGIN_TOOLS` (`src/workflow/runtimes/login.ts:33`) | ✅ codex, ❌ others |
| Codex hooks | Applied | Trust-gated (`src/hooks.ts:250,283`) | ⚠️ until trusted |
| Claude-format hook owned by Cursor or Copilot | Runs in the Claude host | Skipped by `claudeHookRunsInAnotherHost` (`src/hook-dispatch-cli.ts:494`) | ❌ |
| GitHub | PR create, lookup, checks | Via `gh` or REST (03 §Capability matrix) | ✅ all three |
| GitLab | PR create, lookup, checks | REST (03 §Capability matrix) | ✅ all three |
| TGit (`git.woa.com`) | Checks | No `checks` method (`src/providers/tgit/index.ts:20`) | ✅ create and lookup, ❌ checks |
| CNB (`cnb.cool`) | PR lookup | `pullRequests` is null (`src/providers/cnb/index.ts:28`) | ✅ create, ❌ lookup |
| GitCode (`gitcode.com`) | Checks | Not stated in 03 | ✅ create and lookup, ⚠️ checks |
| Generic git hosts | PR create, repo create, PR lookup | Transport only (`src/providers/git/index.ts:68,117-127`) | ❌ all three |
| Team repo, git mode | Fetch and pull | `git fetch` (`src/team-ref.ts:109`) | ✅ |
| Team repo, http mode | Clone | No clone (`src/pull.ts:188`) | ❌ clone, ✅ sync with key |
| Team repo, self mode | `git pull` | Reads HEAD only (`src/pull.ts:192-194`) | ❌ git pull, ✅ read |
| `gitOnly` hook rows | Any http repo | Dropped (`src/hook-handlers.ts:1480-1482`) | ❌ |
| Runtime `t3` and `paseo` (`exec: false`) | Runs with no AI tools | Skipped when the run needs no AI tool and the runtime is external with `exec: false` in its manifest; a team runtime also needs its revision accepted (`src/workflow/runtimes/sources.ts:637` skips the entry; `isSkippedWithoutAi` at `:591-598`; `needsAiTool` at `src/workflow/describe.ts:58`) | ❌ no-AI run, ✅ AI run |
| Driver `skill` or `host` as a runtime `use` | Runtime use | `runtime_not_found` (`src/workflow/runtimes/locate.ts:305-311`) | ❌ |
| Driver `fleet` | Any use | Reserved, refused until a driver exists (`src/workflow/reserved-drivers.ts:3-4`) | ❌ |
| Sandbox profile with unknown provider | Sandboxed steps | Keys validated against `PROVIDERS` (`packages/runtime-sandbox/src/options.ts:45`) | ❌ unknown, ✅ six known |
| Tool instance file with an unknown key | Loaded | Refused at load (`packages/tool-core/src/instance.ts:22`) | ❌ |
| Default workflow or hook folder with executable bit | Shipped default | Refused as a teamai bug (`src/default-workflows.ts:51-57`) | ❌ |

## Operation and state matrix for session publication and copy
✅ allowed, ❌ refused. The source is any platform that can be read. Target is the platform the copy writes to.

| Source \ Target | Writable platform | Read-only platform (Agy, Copilot, Hermes, Muse, Pi) | Team repo (scrubbed) |
|---|---|---|---|
| Readable platform | ✅ copy, lock taken | ❌ `ToolUnavailableError` or `READ_ONLY` | ✅ publish when policy allows (`sessions.publish`) |
| Read fails | ❌ no source | ❌ no source | ❌ no source |
| Copy already exists | ✅ reused, no write | ⚠️ depends on whether the existing-copy probe runs before the writability check (`src/session-flow/agent-session.ts:304-367`, not traced) | ⚠️ publish state not traced |

## AI reasoning rules quick reference
The order below is the check sequence an AI should follow when judging "can operation X be performed?". It applies to every operation in the matrix. The sequence is INFERRED from the rules in 13 §Business rules, 08 §Flow A, 10 §Business rules and 12 §Business rules. Each step names where its rule lives.

```mermaid
flowchart LR
    S1[1 Scope and team present] --> S2[2 Repo mode allows it]
    S2 --> S3[3 Credentials for the host]
    S3 --> S4[4 Flag combination allowed]
    S4 --> S5[5 Lock or queue free]
    S5 --> S6[6 Quota within limit]
    S6 --> S7[7 Target writable]
    S7 --> S8[8 Tool capability for this step]
    S8 --> S9[9 Actor allowed: agent or person]
    S1 -.-> X1[Refuse: NotInitializedError]
    S2 -.-> X2[Refuse: http clone, self git pull, gitOnly]
    S3 -.-> X3[Refuse: no token or gh]
    S4 -.-> X4[Refuse: team-ref with dry-run]
    S5 -.-> X5[Wait or refuse: driver_running, import lock]
    S6 -.-> X6[Wait: max_parallel, cooldown]
    S7 -.-> X7[Refuse: read-only platform, origin not local]
    S8 -.-> X8[Refuse: tool_unsupported]
    S9 -.-> X9[Refuse: agent may not run score]
```

Rules a reasoning step must follow:
- Do not state a billing constraint. None is documented.
- Do not state a hardware constraint beyond the OS and runtime limits in the table.
- When a refusal has a message, quote it. When it does not, name the file and line.
- Use ⚠️ for any cell the documents leave open. Do not default it to allowed.

## Constraint coverage gaps
- Billing: no component document states a billing rule. Sandbox and AI tool usage costs are outside teamai [I].
- Quota on the `uninstall` path and the dashboard write path is not stated.
- Publishing an already copied session is not refused: a session this data home recorded is skipped (`src/session-flow/session-publish.ts:221`; record at `:35-38`), and the dashboard counts it as archived (`src/dashboard/session-sharing.ts:70-72`) [E].
- Sandbox provider OS mapping: see the Hardware row (`packages/runtime-sandbox/src/main.ts:104-105`) [E].
