# teamai-cli Core Config Parameter Index
<!-- search-anchor: config parameters, config index, config changes, environment variables, team config, params.yaml, effect mode, hot reload, restart required, rollback -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Answers "how do I change config XX, and what does it affect?" |
| Core value | The configuration layers from built-in defaults to code constants, every core parameter with its owner, default, affected behaviour, change risk, and effect mode, plus a change-impact table with rollback. |
| Use cases | Changing a team default, setting a provider host or token, tuning a timeout, changing the dashboard port, planning a rollout. |
| Effect modes | `hot reload`: the next command, pull, run or hook picks it up, with no process restart. `restart required`: read when a long-running process starts (the dashboard), or fixed at build time (code constants). |
| Change risk | 🟢 low, 🟡 medium, 🔴 high. Judgments are `[I]` unless the source document states the level. |

Labels: `[E]` EXTRACTED (document or code, 1.0). `[I]` INFERRED. `[?]` effect or default not stated.

Basis codes: `02 §Configuration` is `02_Default_Resources_Design.md`. `path:line` is repository code at commit 56fabd9e.

## Layered configuration architecture
Precedence is per kind of setting. Resources follow the layer order. Config keys follow the order in `src/default-driver.ts:2-5`.

```mermaid
graph TD
    L1[Layer 1: teamai defaults, package files<br/>workflows, hooks params.yaml, scorers, drivers, runtimes, sandboxes] -->|replaced by name| L2[Layer 2: team root in the team repo<br/>hooks/hooks.yaml, tools/name.yaml, workflow params, teamai.yaml]
    L2 -->|replaced by name| L3[Layer 3: active namespace<br/>namespace folder chosen by role]
    subgraph MemberConfig[Member config, per scope]
        F[CLI flags, for example --driver] --> SC[Scope config, workspace .teamai]
        SC --> UC[Member config ~/.teamai/config.yaml]
        UC --> TY[Team teamai.yaml]
        TY --> LOC[Built-in default, local]
    end
    ENV[Environment variables<br/>read per call] --> SVC[Platform, runtime and cache services]
    CODE[Code constants<br/>change with a new build] --> ALL[Timeouts, budgets, limits]
    L3 --> RUN[Resolved definition used by pull, runs and hooks]
    MemberConfig --> RUN
    SVC --> RUN
    ALL --> RUN
```

Sources: 02 §Architecture (layers, replacement by name), 02 §Flow 5 and `src/default-driver.ts:2-5` (driver order), 03 §Configuration and 12 §Configuration (environment and constants).

## Layer 1: teamai defaults (package files)
Defaults are read from the installed package. A team changes one by a file or folder of the same name (02 §Architecture). The parameter columns below are the code-owned contracts (02 §Parameter contracts).

| Config item | Owning component | Default | Range | Affected behaviour | Change risk | Effect mode | Source |
|---|---|---|---|---|---|---|---|
| `workflows/teamai-finished-sessions/params.yaml` `idle` | C8 Sessions and scoring | `6h` | 10m to 7d | How long a session must be idle before it is judged | 🟡 | hot reload (next scheduled run) | 02 §Configuration; `src/default-folders.ts:89` |
| `workflows/teamai-codebase-deep-enrich/params.yaml` `concurrency` | C7 Codebase knowledge | 5 | 1 to 20 | Parallel component runs | 🟡 | hot reload (next run) | 02 §Configuration; `src/default-folders.ts:90` |
| `workflows/teamai-promote-learning/params.yaml` `min_confidence` | C3 Workflow engine (learning workflow) | 0.9 | 0 to 1 | Confidence before promotion | 🟡 | hot reload (next run) | 02 §Configuration; `src/default-folders.ts:92` |
| `workflows/teamai-promote-learning/params.yaml` `min_users` | C3 | 2 | 1 to 1000 | Distinct users before promotion | 🟢 | hot reload (next run) | 02 §Configuration |
| `hooks/teamai-friction-reminder/params.yaml` `min_tools` | C5 Hooks | 15 | 1 to 1000 | Minimum tool calls before a reminder | 🟢 | hot reload (next hook run) | 02 §Configuration; `src/default-folders.ts:70` |
| `hooks/teamai-friction-reminder/params.yaml` `min_score` | C5 | 20 | 1 to 1000 | Minimum friction score to fire | 🟢 | hot reload (next hook run) | 02 §Configuration; `src/default-folders.ts:71` |
| `hooks/teamai-friction-reminder/params.yaml` `low_quality_threshold` | C5 | 5.0 | 0 to 100 | Score below which a bonus applies | 🟢 | hot reload (next hook run) | 02 §Configuration; `src/default-folders.ts:78` |
| `hooks/teamai-mr-hint/params.yaml` `lookback_days` | C5 | 7 | 1 to 90 | Days of merged MRs scanned | 🟢 | hot reload (next hook run) | 02 §Configuration; `src/default-folders.ts:80` |
| `hooks/teamai-mr-hint/params.yaml` `max_mrs` | C5 | 10 | 1 to 100 | MRs listed | 🟢 | hot reload (next hook run) | 02 §Configuration; `src/default-folders.ts:80` |
| `scorers/*.md` template variables | C8 with C11 contract | fixed list | see G9 | Only these variables may be read by a team replacement | 🔴 if a team file reads others | next pull or workflow start, which both run the scorer sync | 02 §Configuration; `src/default-scorers.ts:23-27` |
| `drivers/teamai-sandbox.yaml` `max_parallel` | C3 with C10 | 4 | not stated | Open attempts for the sandbox runtime | 🟡 | hot reload (next run) | 08 §Architecture; `src/workflow/runtimes/sources.ts:66-69` |
| `runtimes/teamai-t3.yaml` and `teamai-paseo.yaml` `exec` | C10 | `false` | boolean | Whether a run with no AI tools starts the runtime. The manifest comment states it (`runtimes/teamai-t3.yaml:4-5`, `runtimes/teamai-paseo.yaml:4-5`); the code confirms the skip for a non-built-in `exec: false` runtime on a run that needs no AI tool (`src/workflow/runtimes/sources.ts:591-598`, `:637`; `needsAiTool` from `src/workflow/describe.ts:58`) | 🟢 | hot reload (next run) | 05 §Configuration; `local-driver.ts:786` tests the flag |
| `sandboxes/teamai-default.yaml` `provider` | C10 | `sbx` | one of six providers | Where sandboxed steps run | 🟡 | hot reload (next run) | 05 §Architecture; `packages/runtime-sandbox/src/options.ts:45` |

## Layer 2: team root (team repo)
Values the team sets for all members, applied on the next pull.

| Config item | Owning component | Default | Affected behaviour | Change risk | Effect mode | Source |
|---|---|---|---|---|---|---|
| `hooks/hooks.yaml` `builtin.disabled` | C5 Hooks | `[]` | Names of builtin hooks turned off | 🟡 | next pull (hot reload through pull) | 10 §Configuration CF-09; `src/resources/hooks.ts:51-56` |
| `hooks/hooks.yaml` `builtin.overrides.<name>.timeout` | C5 | none | Per-builtin timeout, seconds | 🟡 | next pull | 10 §CF-10 |
| `hooks/hooks.yaml` hook entries (`id`, `event`, `command`, `matcher`, `timeout`, `tools`) | C5 | none | Team hook command per tool | 🟡 | next pull | 10 §Data Model (TeamHookSchema) |
| `tools/<name>.yaml` (keys `schemaVersion`, `name`, `extends`, `command`, `home`, `paths`) | C9 Tool adapters | none | Tool instance of a shipped tool | 🟡 | [E] on each load of `teamai.yaml`: `loadTeamConfig` (`src/config.ts:309-321`) reads team instances through `withToolInstances` (`src/tool-instances.ts:601-606`) and personal ones from `tools/` (`:340`, `:348`); `teamToolIds` reads them when `teamai.yaml` is absent (`src/config.ts:339-340`) | 04 §Configuration; `packages/tool-core/src/instance.ts:22` |
| `teamai.yaml` `workflows.driver` | C3 Workflow engine | `local` | Driver for score and hook-started runs | 🟡 | hot reload (next run) | 08 §Configuration; `src/default-driver.ts:23` |
| `sharing.docs.localDir` | C2 Resource sync | `.teamai/docs/` | Where team docs land in a workspace | 🟢 | next pull | 07 §Configuration; `src/index.ts:270` |
| Roles and namespaces (active namespace from role) | C2 Resource sync | none | Which namespace layer resolves | 🟡 | next pull | 07 §Core mechanisms; `src/namespace-resolver.ts:7-8` |

## Layer 3: member and scope config
Per member, and per scope (workspace or user).

| Config item | Owning component | Default | Affected behaviour | Change risk | Effect mode | Source |
|---|---|---|---|---|---|---|
| `init --scope` | C1 CLI core | `workspace` | `workspace` writes under `<cwd>/.teamai`; `user` writes under `~/.teamai` | 🟡 | at init; re-running init reads the existing config of the scope it resolves (`src/init.ts:874-882`) [E] | 13 §CF-05; `src/index.ts:218` |
| `init --repo`, `--http`, `--provider`, `--agent`, `--force` | C1 with C2, C6 | none | Team repo location and mode, provider, agent, overwrite | 🔴 | at init | 13 §Flow C; `src/index.ts:209-230` |
| `workflows.driver` (member config) | C3 | `local` | Driver for runs the member starts through scoring and hooks | 🟡 | hot reload (next run) | 08 §Configuration; `src/default-driver.ts:2-4` |
| `workflows.retention` | C3 | unset (effective `14d`, `src/workflow/retention.ts:13`) | Run file retention | 🟢 | runs that settled longer ago than the retention are swept (`src/workflow/retention.ts:34`, `:58`) [E] | 08 §Configuration; `src/types.ts:801-802` |
| `sessions.publish` | C8 | `ask` attended, `auto` unattended | Whether finished sessions are archived to the team repo | 🟡 | hot reload (next run) | 09 §Configuration; `src/session-flow/session-policy.ts:125` |
| `scoring.sessions` (team `scorers/scoring.yaml`; member `config.yaml`) | C8 | `{ attended: off, unattended: auto }` (`src/scorers/settings.ts:189`) | Whether sessions are scored | 🟡 | next finished-session run | 09 §Configuration; `src/scorers/settings.ts:4-10`; `src/types.ts:988`; `workflows/teamai-finished-sessions/WORKFLOW.yaml:11-12` |
| Skill exclusion (dashboard POST) | C2 with C4 | not excluded | Stops one skill for this workspace | 🟡 | next pull | 12 §BR-05; `src/dashboard.ts:836-900` |
| `--driver` flag | C3 | unset | Driver for one run | 🟢 | the run it starts | 08 §Interface; `src/index.ts:885` |

## Layer 4: environment variables
Read per call unless stated. A changed value applies to the next command, not to a running dashboard.

| Variable | Owning component | Default | Affected behaviour | Change risk | Effect mode | Source |
|---|---|---|---|---|---|---|
| `TEAMAI_DEFAULT_PROVIDER` | C6 Git providers | unset | Provider for bare `owner/repo`; must be default-eligible | 🟡 | hot reload (next command) | 03 §Configuration; `src/providers/registry.ts:53-68` |
| `GITLAB_URL` | C6 | unset | Self-hosted GitLab host and API base. A wrong host sends tokens to another instance | 🟡 | hot reload (next command) | 03 §Configuration; `src/providers/registry.ts:178-194` |
| `TEAMAI_GITLAB_HOST` | C6 | unset | Overrides `GITLAB_URL` for the host | 🟡 | hot reload | 03 §Configuration; `src/providers/registry.ts:181-183` |
| `GITLAB_API_PREFIX` | C6 | `api/v4` | GitLab API path prefix | 🟢 | hot reload | 03 §Configuration |
| `GITHUB_TOKEN` or `GH_TOKEN` | C6 | unset | GitHub REST fallback and auth. A wrong account opens PRs as that account | 🔴 | hot reload | 03 §Configuration; `src/providers/github/gh-cli.ts:161-163` |
| `GITLAB_TOKEN`, `GITLAB_PRIVATE_TOKEN`, `GITLAB_PAT` | C6 | unset | GitLab REST token | 🔴 | hot reload | 03 §Configuration; `src/providers/gitlab/gitlab-api.ts:96-102` |
| `GITCODE_TOKEN` or `GC_TOKEN` | C6 | unset | GitCode token | 🔴 | hot reload | 03 §Configuration; `src/providers/gitcode/gitcode-api.ts:44` |
| `TGIT_TOKEN` | C6 | unset | TGit REST token | 🔴 | hot reload | 03 §Configuration; `src/providers/tgit/rest-auth.ts:41` |
| `CNB_TOKEN`, `CNB_ACCESS_TOKEN`, `CNB_USERNAME` | C6 | unset | CNB authentication | 🔴 | hot reload | 03 §Configuration; `src/providers/cnb/cnb-cli.ts:150,185` |
| `TEAMAI_CNB_HOST` | C6 | `cnb.cool` | CNB host | 🟡 | hot reload | 03 §Configuration; `src/providers/cnb/cnb-cli.ts:40` |
| `TEAMAI_API_TOKEN` | C2 Resource sync | unset | API key for http team repos | 🔴 | hot reload | 07 §Configuration; `src/pull.ts:183` |
| `TEAMAI_CACHE_DIR` | C12 Shared utilities | `~/.teamai/cache/repos` | Root of the repo cache. Changing it leaves the old cache unreferenced | 🟡 | hot reload | 01 §Configuration; `src/utils/cache-index.ts:97` |
| `TEAMAI_CACHE_MAX_BYTES` | C12 | `DEFAULT_MAX_BYTES` | Cache size cap | 🟢 | hot reload | 01 §Configuration; `src/utils/cache-index.ts:311` |
| `TEAMAI_INIT_PUSH_TIMEOUT_MS` | C12 | `30000` | Stall timeout for git in init and push | 🟢 | hot reload | 01 §Configuration; `src/utils/git.ts:189` |
| `TEAMAI_NONINTERACTIVE`, `CI` | C12 | unset | Either set makes prompts non-interactive | 🟡 | hot reload | 01 §Configuration; `src/utils/prompt.ts:27-30` |
| `TEAMAI_AGENT_SESSION_ID` | C12 | unset | Session identity from the agent environment | 🟢 | hot reload | 01 §Configuration |
| `HOME`, `USERPROFILE` | C12 | from environment | Member home when no install home is set; every `~/.teamai` path | 🔴 | [E] read on each call: `memberHome` tries HOME, then USERPROFILE, then `os.homedir()` (`packages/shared/src/home.ts:62-65`); an install home set by `useInstallHome` takes precedence (`:42-44`) | 01 §Configuration; `packages/shared/src/home.ts:62-65` |
| `TEAMAI_HOOK_LOGIN` (`LOGIN_DEFERRED_ENV`) | C5 | unset | Hook command defers the login shell when `deferred` | 🟢 | hot reload (per hook) | 10 §CF-08 |
| `TEAMAI_LAUNCHED_BY` and `TEAMAI_WORKFLOW_ATTEMPT` | C5 with C3 | unset | Hooks run only for workflow launches | 🟡 | hot reload (per hook call) | 10 §BR-03 |
| `FLEET_GUARDIAN_ENV` | C1 | unset | Runs fleet guardian instead of the command table | 🟢 | restart required (read at process start) | 13 §CF-06; `src/cli.ts:6` |
| `TEAMAI_COMMAND_TABLE_ONLY` | C1 | unset | Loads the command table for docs | 🟢 | restart required (process start) | 13 §CF-03; `src/index.ts:2711` |
| `TEAMAI_DRY_RUN` | C1 | set by `--dry-run` | Preview mode for children | 🟢 | the command it starts | 13 §CF-01; `src/index.ts:2720` |

## Layer 5: code constants (changed by a new build)
Changing one needs a new build. A long-running process keeps the old value until it restarts.

| Constant | Owning component | Value | Affected behaviour | Change risk | Effect mode | Source |
|---|---|---|---|---|---|---|
| `SOURCE_PULL_TTL_MS` | C2 | 24 h | Refetch window for an inline pull | 🟡 | restart required (new build) | 07 §Configuration; `src/types.ts:458` |
| `SESSION_START_FETCH_COOLDOWN_MS` | C2 | 60 000 ms | Session-start pull reuses a recent fetch | 🟢 | restart required (new build) | 07 §Configuration; `src/pull.ts:141` |
| `INLINE_LOCK_WAIT_MS` | C2 | 60 000 ms | Inline pull waits for the partition lock | 🟢 | restart required (new build) | 07 §Configuration; `src/pull.ts:138` |
| `FOREGROUND_HOOK_TIMEOUT_MS` | C5 | 4500 ms | Foreground handler budget | 🟡 | restart required (new build) | 10 §Configuration CF-01; `src/hook-handlers.ts:74` |
| `PULL_TIMEOUT_MS` | C5 | 120 000 ms | Pull-based hook handlers | 🟡 | restart required (new build) | 10 §CF-05; `src/hook-handlers.ts:109` |
| `TODOWRITE_HINT_TIMEOUT_MS`, `LOCAL_AGENT_TIMEOUT_MS`, `VOTES_PUSH_TIMEOUT_MS` | C5 | 2500, 15000, 30000 ms | Hook row budgets | 🟡 | restart required (new build) | 10 §Configuration CF-02 to CF-04 |
| `UPDATE_BUDGET_MS` | C5 | sum of update timeouts plus 10 s | Stop-hook update budget | 🟢 | restart required (new build) | 10 §CF-06; `src/update-policy.ts:10` |
| `PIPED_PAYLOAD_MAX_BYTES` | C5 | 16 KiB | Payloads above it go to a temp file | 🟢 | restart required (new build) | 10 §CF-07; `src/hook-fast-path.ts:59` |
| `FULL_DISPATCH_TOOLS` | C5 | `copilot`, `agy`, `git` | Tools that always take the full dispatch | 🟡 | restart required (new build) | 10 §BR-02; `src/hook-fast-path.ts:66` |
| `ANSWER_WITHIN_MS` | C10 | 15 s | Grace after an attempt deadline before cancel | 🟡 | restart required (new build) | 05 §Configuration; `src/workflow/runtimes/stdio.ts:27` |
| `EXITED_DRAIN_MS` | C10 | 1000 ms | Wait after child exit before failing requests | 🟢 | restart required (new build) | 05 §Configuration; `src/workflow/runtimes/stdio.ts:20` |
| `LOGIN_TOOLS` | C10 | `['codex']` | Tools whose login a runtime may take | 🟡 | restart required (new build) | 05 §Configuration; `src/workflow/runtimes/login.ts:33` |
| `SETTLED_ATTEMPTS_LIMIT` | C3 | 32 | Dedup list cap for settled attempts | 🟢 | restart required (new build) | 08 §Data Model; `src/workflow/engine.ts:95` |
| `STEP_LAUNCH_ADAPTERS` | C9 | `claude, codex, opencode, codebuddy, agy` | Tools a step may name | 🟡 | restart required (new build) | 04 §Configuration; `src/tools.ts:52` |
| `ASSUMED_OPENCODE_MAJOR` | C9 | 2 | OpenCode major when `--version` prints none | 🟡 | restart required (new build) | 04 §Configuration; `packages/tool-core/src/launch.ts:29` |
| `COPY_LOCK_RETRY_MS` | C9 | 100 ms | Copy lock retry interval | 🟢 | restart required (new build) | 04 §Configuration; `src/session-flow/agent-session.ts:291` |
| `INTERVENTION_SCAN_MAX_BYTES` | C9 | 50 MB | Scan limit for token and intervention reads | 🟢 | restart required (new build) | 04 §Configuration; `packages/tool-core/src/tokens.ts:101` |
| `MIGRATION_TRIGGER_COMMANDS` | C1 | `init`, `pull`, `push`, plus queueing commands | Which commands migrate a legacy checkout | 🔴 | restart required (new build) | 13 §CF-04; `src/index.ts:25` |
| `CODE_COLLECTION_VERSION` | C7 | 2 | Evidence format; incremental runs refuse other versions | 🟡 | restart required (new build) | 06 §Configuration; `src/wiki-engine/code-knowledge/code-collector.ts:28` |
| `PROVIDER_SLUG_PREFIXES` | C7 | `github__`, `gitlab__`, `tgit__` | Evidence slug prefixes | 🟡 | restart required (new build) | 06 §Configuration; `src/import-codebase.ts:134` |
| Reserved driver names | C3 | `local`, `skill`, `none`, `fleet`, `host` | Names a driver may not take | 🟡 | restart required (new build) | 08 §Overview; `src/workflow/reserved-drivers.ts:7` |
| Hook handler table (`buildHandlerRegistry`) | C5 | 44 rows | What runs on each hook event, foreground or background | 🟡 | restart required (new build) | 10 §Handler table; `src/hook-handlers.ts:1354-1485` |
| `MAX_LOG_BYTES` | C12 | 5 MB | Debug log rotation size | 🟢 | restart required (new build) | 01 §Configuration; `packages/shared/src/debug-log.ts:18` |
| `execCommand` default timeout | C12 | 120 000 ms | Deadline when the caller passes none | 🟡 | restart required (new build) | 01 §Configuration; `packages/shared/src/exec.ts:51` |
| `KB_SUMMARY_TTL_MS` | C4 | 30 s | Summary, workspace and context windows | 🟢 | restart required (dashboard process) | 12 §CF-03; `src/dashboard.ts:45` |
| `DASHBOARD_PID_CHECK_INTERVAL_MS` | C4 | 15 000 ms | Session end detection | 🟢 | restart required (dashboard process) | 12 §CF-05; `src/types.ts:2482` |
| Events poll | C4 | 1000 ms | Stat poll that catches missed watch events | 🟢 | restart required (dashboard process) | 12 §CF-04; `src/dashboard.ts:142-144` |
| `dashboard --port` | C4 with C1 | 3721 | Port on 127.0.0.1 | 🟢 | restart required (process start) | 12 §CF-01; `src/index.ts:1453` |
| Team clone `--team-ref` pin | C2 | unset (default branch) | Pins the workspace to a branch, tag or commit | 🟡 | next pull | 07 §Configuration; `src/index.ts:273` |

## How to answer "how do I change config XX"
Every answer must state the six items below. Examples follow the template.

1. Config file location.
2. Impact scope.
3. Effect mode.
4. Rollback strategy.
5. Change risk.
6. Whether a canary rollout is needed.

### Worked example A: `GITLAB_URL`
1. Location: the member's shell environment (or CI secret store). Not a file.
2. Impact: host detection for self-hosted GitLab and API base for every GitLab call (C6).
3. Effect: hot reload, next command.
4. Rollback: unset the variable and run the command again.
5. Risk: 🟡. A wrong host sends the token to that host (03 §Configuration).
6. Canary: yes, on one member's machine first, because a wrong value leaks a token.

### Worked example B: `workflows.driver`
1. Location: `~/.teamai/config.yaml` (member) or the team `teamai.yaml` (team). `--driver` on the command overrides both.
2. Impact: which driver starts runs for scoring and the finished-session hook (C3, C8).
3. Effect: hot reload, next run.
4. Rollback: restore the previous value. `skill` and `host` are ignored with a warning for defaults (`src/default-driver.ts:27-33`).
5. Risk: 🟡. A remote driver runs defaults elsewhere (02 §Configuration).
6. Canary: yes, for a team-level change, on one member first.

### Worked example C: `dashboard --port`
1. Location: a command-line flag. No file.
2. Impact: the port the dashboard listens on, on 127.0.0.1 (C4).
3. Effect: restart required. The port is read at process start (12 §Configuration).
4. Rollback: restart with the old port (`src/dashboard.ts:1026-1031` prints the next port on conflict).
5. Risk: 🟢.
6. Canary: not needed.

### Worked example D: `idle` in `teamai-finished-sessions/params.yaml`
1. Location: `workflows/teamai-finished-sessions/params.yaml` in the team repo, which replaces the default folder of the same name (02 §Configuration).
2. Impact: how long a session must be idle before it is judged (C8).
3. Effect: hot reload, next scheduled run. Applied on the next pull, then the next run.
4. Rollback: revert the file in the team repo and pull.
5. Risk: 🟡. Sessions may be scored mid-work.
6. Canary: yes, on a test namespace first if the team uses namespaces.

## Config change impact quick reference
| Change type | Impact scope | Effect mode | Rollback strategy |
|---|---|---|---|
| Set or change `GITLAB_URL` or a token | Provider calls on this machine | hot reload (next command) | Unset or restore the previous value |
| Change `workflows.driver` | Runs started on this machine or by the team default | hot reload (next run) | Restore previous value |
| Edit `builtin.disabled` in `hooks.yaml` | Builtin hooks in every member's tool settings | next pull | Remove the entry, then pull |
| Change a team folder's `params.yaml` | The default it replaces | next run or next hook run | Revert the file, then pull |
| Change `tools/<name>.yaml` | The tool instance on members' machines | [E] from the next load of `teamai.yaml`, which no longer reads the reverted file (`src/tool-instances.ts:601-606`, `src/config.ts:321`) | Revert the file, then pull |
| Change `TEAMAI_CACHE_DIR` | Where the repo cache is read and written | hot reload | Restore the variable; the old cache is still on disk |
| Change `TEAMAI_API_TOKEN` | http team repo sync | hot reload | Restore previous token |
| Change `dashboard --port` | Dashboard listener | restart required | Restart with the old port |
| Change any constant in section Layer 5 | Behaviour of that component in all installs | restart required (new build) | Ship the previous build |
| Change `init --scope` or `--repo` | Where teamai installs or which team it joins | at init | `--scope` [E]: re-running init reads the config of the scope it resolves (`src/init.ts:874-882`); `--repo` reversal [?]; re-run init |
| Change `sessions.publish` | Whether finished sessions reach the team repo | hot reload (next run) | Restore previous value |

## Gaps in this index
- Effect modes for `tools/<name>.yaml`, `workflows.retention`, and `HOME` are not stated in the documents.
- Team `scoring.sessions` default: `{ attended: off, unattended: auto }` when no team, member or machine setting names it (`src/scorers/settings.ts:189`) [E].
- Code constants have no runtime override. Any change ships as a build.
