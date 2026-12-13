# teamai-cli Deployment Architecture
<!-- search-anchor: teamai deployment, npm install, global install, team repo modes, git http self, workspace scope, user scope, data home, hooks install, dashboard port 3721, loopback, uninstall, release, verify world, runtime providers, fleet -->

> Project: teamai-cli 0.22.0 (`package.json:3`) | Repository: https://github.com/Tencent/teamai-cli | Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f` | Generated: 2026-11-28
> Type-3 overview: where teamai runs, what it writes, and how a change reaches a member. How it is built: [teamai-cli-Technical-Architecture.md](./teamai-cli-Technical-Architecture.md). What it does for a team: [teamai-cli-Business-Architecture.md](./teamai-cli-Business-Architecture.md). Index: [README.md](./README.md).

Teamai has no server deployment. A member installs one npm package per machine. The team's shared state lives in a git repo. Everything else is local files and short-lived processes, plus one loopback web server started on demand.

The template's environment matrix (production, test, staging) is adapted: "production" is a member machine, and "test" is the isolated verify world that the repository's own checks use.

---

## Reader navigation guide

| Reader | Read |
|---|---|
| Admin choosing a repo mode and scope | Section 3 |
| Member installing and checking a machine | Sections 1, 4 |
| Someone asking "what did teamai write on my machine" | Sections 5, 6 |
| Maintainer releasing a version | Section 4.4 |

---

## 1. Layered deployment architecture

```
 +--------------------------------------------------------------------------+
 | Member machine                                                           |
 |                                                                          |
 |  AI coding tool (host)  --fires hook-->  teamai hook-dispatch <event>    |
 |     ^  config, skills, rules,              (fast path, then full CLI)    |
 |     |  hook entries  <---- written by ----+                              |
 |     |                                     |                              |
 |     |                                     v                              |
 |     |                       teamai CLI  (npm global, bin "teamai")       |
 |     |                          |             |                |          |
 |     |  pull writes files  <----+             |                |          |
 |     |                                        v                v          |
 |     |                    data home     team repo clone   dashboard       |
 |     |                    ~/.teamai/... (git / http /     127.0.0.1:3721  |
 |     |                    config, state  self, see 3.2)   (on demand)      |
 |     +------------------------------------------------------------------+ |
 |                                                                          |
 |  Child processes started by teamai (on demand):                          |
 |    git, gh, gf, cnb (platform CLIs)  |  runtime children (stdio)         |
 |    provider CLIs for sandboxes (docker, podman, sbx ...)                 |
 +--------------------------------------------------------------------------+
            |                                         ^
            | git fetch / push / PR (git host)        | HTTP read (http mode)
            v                                         |
 +-----------------------------+     +----------------------------------+
 | Git host (GitHub, GitLab,   |     | Team HTTP endpoint (http mode,   |
 | GitCode, CNB, TGit, private)|     | read-only, API key)              |
 +-----------------------------+     +----------------------------------+
```

Sources: the install and config paths are cited in sections 2 to 5. The dashboard bind is `src/dashboard.ts:1036`. Hook dispatch is `src/bin.ts:13` and `src/builtin-hooks.ts:296`. The http mode is `src/init.ts:1063` and `src/source.ts:781`.

---

## 2. Service deployment matrix

Teamai's processes are not services. The matrix lists each process, how it starts, how many run at once, what it writes, and what it depends on.

| Process | How it starts | Instances | Writes | Depends on | Source |
|---|---|---|---|---|---|
| `teamai` CLI command | A member or an AI tool runs it | One per command | Data home, tool homes, team repo checkout | Node 20+, git, the team repo | `package.json:7`; [13_CLI_Core_Design.md](./13_CLI_Core_Design.md) |
| Hook dispatch (`teamai hook-dispatch <event>`) | The AI tool fires a hook entry | One per event that fires | Data home; hook state | The CLI | `src/bin.ts:13`; `src/builtin-hooks.ts:296`; [10_Hooks_Design.md](./10_Hooks_Design.md) |
| Background pull at session start | Spawned by the session-start hook, `background: true` | One per session start; the second start within 60 s reuses a fetch | Tool homes, data home | Git host (git mode) or endpoint (http mode) | `src/hook-handlers.ts:1360`; `src/pull.ts:141`; [07_Resource_Sync_Design.md](./07_Resource_Sync_Design.md) |
| Dashboard server | `teamai dashboard`, on demand | One per port; default 3721 | Machine dashboard dir (`events.jsonl`, `requests.jsonl`) | Session and config files on this machine | `src/index.ts:1453`; [12_Dashboard_Design.md](./12_Dashboard_Design.md) |
| Workflow driver | `teamai workflow start`, or a shortcut command | One per run | Run JSON under `<data home>/workflows/runs/` (`src/workflow/store.ts:55`); step workspaces | Driver definition; step runtime | `src/workflow-commands.ts:505`; [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md) |
| External step runtimes (`teamai-runtime-t3`, `teamai-runtime-paseo`, `teamai-runtime-sandbox` and its `teamai-sandbox-*` aliases) | Spawned over stdio by a driver | One child per runtime in use | Runtime-owned state; provider output | Provider CLI for sandboxes | `package.json:6-15`; `src/workflow/runtimes/stdio.ts:377`; [05_Runtimes_Design.md](./05_Runtimes_Design.md) |
| Fleet guardian | `cli.js` when `FLEET_GUARDIAN_ENV` is set | One per fleet step guardian | Fleet state | Fleet configuration | `src/cli.ts:6`; [13_CLI_Core_Design.md](./13_CLI_Core_Design.md) CF-06 |
| Git platform CLIs (`gh`, `gf`, `cnb`) and `git` | Spawned by the git provider | One per call | Platform state (PRs, branches) | Member's platform login | [03_Git_Providers_Design.md](./03_Git_Providers_Design.md) |
| Sandbox container providers (docker, podman, sbx and others) | Spawned by a sandbox runtime | Per sandbox run | Container state | The provider CLI installed on the machine | `packages/runtime-sandbox/src/providers/cli.ts` (see [05_Runtimes_Design.md](./05_Runtimes_Design.md)) |
| Local agent client | Outbound HTTP from teamai, on a team-configured endpoint | Per call | Local-agent state | The endpoint | `src/local-agent.ts:253-257`; the host is team-configured (`src/local-agent.ts:1117-1119`); none is in the repository |

Shipped binaries (`package.json:6-15`): `teamai`, `teamai-runtime-sandbox`, the sandbox aliases `teamai-sandbox-claude`, `teamai-sandbox-codex`, `teamai-sandbox-codebuddy`, `teamai-sandbox-opencode`, `teamai-runtime-t3`, and `teamai-runtime-paseo`. All are built from `dist/` (`tsup.config.ts:52-61`).

---

## 3. Environment configuration

### 3.1 Scope: where teamai installs

| Scope | Default | What it installs into | Data home | Source |
|---|---|---|---|---|
| Workspace | Yes (`init --scope workspace`) | The project directory; tool config files in the workspace | `~/.teamai/projects/<slug>` | `src/index.ts:218`; `src/utils/partition.ts:275`; `docs/guide/getting-started.md:36-52` |
| User | `init --scope user` | The member's home directory: `~/.claude`, `~/.codex` and so on | `~/.teamai` | `README.md:94-95`; `docs/dev/glossary.md:117-119`; `docs/dev/glossary.md:133` |

Scope and team repo mode are independent. Any mode works in either scope (`docs/dev/glossary.md:109-115`).

### 3.2 Team repo mode

| Mode | What it is | How teamai reads it | Source |
|---|---|---|---|
| `git` | A separate git repo that teamai clones | Fetch with a 24 h refetch window for an inline pull (`SOURCE_PULL_TTL_MS`) and a 60 s session-start cooldown | `docs/dev/glossary.md:109-115`; `src/types.ts:458`; `src/pull.ts:141`; [07_Resource_Sync_Design.md](./07_Resource_Sync_Design.md) |
| `http` | Read-only, through an API key | Endpoint checked by `assertHttpEndpoint`; API key read from `TEAMAI_API_TOKEN` | `docs/dev/glossary.md:110`; `src/init.ts:1063`; `src/source.ts:765`, `:781`; `src/pull.ts:183` |
| `self` | The repo teamai is set up in; `teamai init .` or `--self` | Config at `.teamai/teamai.yaml` with `mode: self` | `docs/dev/glossary.md:113-114`; `docs/guide/distribution.md:77-79`; `src/init.ts:1786`; `src/config.ts:1410` |

`http` mode is documented as read-only (`docs/dev/glossary.md:110`), and teamai reports a skill as `read-only` there (`src/skill-content.ts:176`). The endpoint's own behaviour is outside this document.

### 3.3 Production and test environments

| Aspect | Production (member machine) | Test (verify world) |
|---|---|---|
| Where | A member's own computer | A world built by `npm run verify:world`, with its own HOME |
| Config | `~/.teamai` and the member's tool homes | Empty environment; the world's ledger reports any run that reached the real HOME or this checkout (`AGENTS.md`, "Ways to hurt yourself", item 3) |
| How to run | `teamai` from npm | `npm run -s verify -- help` lists the verbs |
| Source | `README.md:76`; section 4 | `AGENTS.md` ("Ways to hurt yourself", items 1 to 3); [11_Dev_and_Verification_Design.md](./11_Dev_and_Verification_Design.md) |

A member must never run the test world's commands against their own HOME. The repository says so directly (`AGENTS.md`, "Ways to hurt yourself").

### 3.4 Settings

Member and team settings, their precedence, and the defaults are in the [Technical Architecture chapter 5](./teamai-cli-Technical-Architecture.md#5-configuration-management-and-service-discovery) and in `docs/guide/reference.md:15`, `:69`, `:103-105`. Two of the items that matter for deployment:

- `updatePolicy` (default `skip`, `docs/guide/diagnostics.md:39`) decides whether teamai updates itself. It acts on the whole machine (`docs/guide/reference.md:108`).
- `TEAMAI_API_TOKEN` is the key for `http` team repos (`src/pull.ts:183`).

---

## 4. Deployment process and change management

### 4.1 Install

```bash
npm install -g teamai-cli                                  # README.md:76
```

The package is published to npm by the release workflow when a tag `v*.*.*` is pushed, on Node 22, with `npm publish --access public` (`.github/workflows/release.yml:3-5`, `:25`, `:85`). The CLI itself needs Node 20 or later (`AGENTS.md`, top section).

Side effect: the CNB provider installs its CLI with `npm install -g @cnbcool/cnb-cli` when it is missing (`src/providers/cnb/cnb-cli.ts:132`). Install commands for other platform CLIs are not run by teamai.

### 4.2 Team admin: create the team repo and initialise

1. Create the repo on a supported host and protect the default branch (`docs/guide/getting-started.md:13`).
2. Run `teamai init <repo URL>` in the project (`docs/guide/getting-started.md:21-30`). `init` installs a session-start hook into the tools it finds, pulls, and registers the member (`docs/guide/getting-started.md:25`).
3. Check with `teamai doctor` (`docs/guide/getting-started.md:28`).

### 4.3 Member: join and daily operation

1. Run `teamai init <repo URL>`, with `--scope user` if the files should go to the home directory (`docs/guide/getting-started.md:36-52`).
2. Each session start runs a background pull. `teamai pull` runs one on demand (`docs/guide/member-guide.md:61-70`).
3. Resources a member changed locally are left alone by a later pull (`docs/guide/member-guide.md:65`).

### 4.4 Change management

| Change | Path | Who | Source |
|---|---|---|---|
| A team resource (skill, rule, agent, MCP, workflow) | Member pushes a branch; a pull request on the team repo; a reviewer merges | Member, then team reviewer | `docs/guide/getting-started.md:63-84` |
| A teamai default that a team wants to change | Put a folder of the same name at the team root | Team | `docs/dev/glossary.md:83-85` |
| The teamai CLI itself | Tag push `v*.*.*` runs `npm publish` | Maintainers | `.github/workflows/release.yml:3-5`, `:85` |
| Contributor changes to teamai | PR to `Tencent/teamai-cli`, from a worktree on `origin/main` | Contributors | `AGENTS.md` ("Git") |

A member picks up a merged team change on the next session start, not at merge time (`docs/guide/member-guide.md:61-63`).

### 4.5 Upgrade

`updatePolicy` controls teamai's own updates (`docs/guide/diagnostics.md:39`). `teamai update` lists the copies of teamai the machine has run (`docs/guide/diagnostics.md:44`). A machine can hold several copies.

### 4.6 Uninstall

- `teamai uninstall` removes the agent resources teamai installed. Files the member created stay (`docs/guide/faq.md:9`).
- It is refused while a driver runs a workflow on this machine; the message names the run (`docs/guide/faq.md:16`).
- A workspace uninstall can keep built-in hooks that other installs use (`docs/guide/faq.md:21`). `--keep-shared-hooks` keeps machine-wide hooks for legacy workspaces (`src/index.ts:778`).
- `--agent <name>` limits the uninstall to one tool in the current checkout (`src/index.ts:779`).
- The reverse of each pull step is listed in [10_Hooks_Design.md](./10_Hooks_Design.md) flow D and in `docs/guide/tool-support.md`.

---

## 5. Hooks installed into tools

teamai writes hook entries into each tool's own config file. The user-scope locations come from `docs/guide/tool-support.md` (user-scope table, "Hooks" column). A few examples:

| Tool | Hook file (user scope) | Source |
|---|---|---|
| Claude Code | `~/.claude/settings.json` | `docs/guide/tool-support.md:17` |
| Codex CLI | `~/.codex/hooks.json` | `docs/guide/tool-support.md:18` |
| Cursor | `~/.cursor/hooks.json` | `docs/guide/tool-support.md:23` |
| GitHub Copilot CLI | `~/.copilot/hooks/teamai.json` | `docs/guide/tool-support.md` (user-scope table) |
| JoyCode | `~/.joycode/hooks.json` | `docs/guide/tool-support.md` (user-scope table) |
| Qoder | `~/.qoder/settings.json` | `docs/guide/tool-support.md` (user-scope table) |

Project-scope hook files are in the second table of the same page. Git checkout hooks are installed by `init` and `pull` as well (`docs/guide/distribution.md:11-16`).

The hook command each tool runs is `teamai hook-dispatch <event> --tool <tool>` (`src/builtin-hooks.ts:296`). Pull rewrites the entries when a hook command or matcher changes (`src/hooks.ts:4059`; `src/pull.ts:3733`).

The mapping is generated per tool. Anything in the table above that is not checked against the current code is a snapshot at the baseline commit. For the authoritative list, run `teamai doctor` on a machine or read `TOOLS` in `src/tools.ts:67`.

---

## 6. Dashboard server

| Aspect | Value | Source |
|---|---|---|
| Start | `teamai dashboard [--port <n>]` | `src/index.ts:1451-1455` |
| Default port | 3721 | `src/index.ts:1453` |
| Bind address | `127.0.0.1` only | `src/dashboard.ts:1036` |
| Writes | Non-GET requests must pass the local-write check | `src/dashboard.ts:505` |
| CORS | `Access-Control-Allow-Origin: *`, so any origin can read the API; writes from other origins are refused | `src/dashboard.ts:499`, `:501-504`; [12_Dashboard_Design.md](./12_Dashboard_Design.md) CF-08 |
| Live updates | SSE on `/events` | `src/dashboard.ts:910` |
| Stored events | `<teamai home>/dashboard/events.jsonl` and `requests.jsonl` | [12_Dashboard_Design.md](./12_Dashboard_Design.md) CF-06 |
| Lifetime | Runs until the process stops | [12_Dashboard_Design.md](./12_Dashboard_Design.md) flow D |

Because the bind address is loopback, the dashboard is not reachable from other machines. The CORS header means a web page the member opens in another origin can still read the API responses from the member's browser; the repository records this as a read exposure (CF-08).

---

## 7. What teamai writes

| Place | Content | Created by | Removed by |
|---|---|---|---|
| `~/.teamai/config.yaml` | Machine settings | Member | `docs/guide/reference.md:69` |
| `~/.teamai` or `~/.teamai/projects/<slug>` | Data home: config, team repo clone state, locks, dashboard files, run records under `workflows/runs/` (`src/workflow/store.ts:55`) | `init`, `pull`, every command that writes state | `teamai uninstall` (partly, see 4.6) |
| Tool homes (`~/.claude`, `~/.codex`, ...) | Skills, rules, agents, hook entries, MCP config, instruction blocks | `pull`, `init` | `teamai uninstall`; `pull` for a resource the team removed: pull deletes its delivered copy unless the member edited it or the copy holds local VCS metadata, and keeps such a copy with a warning (`src/pull.ts:514-516`, `:559`, `:823-829`, `:865-878`) |
| Team repo checkout | The git-mode clone of the team repo at `<teamai home>/team-repo`: `~/.teamai/projects/<slug>/team-repo` for a workspace install inside a git repo, `~/.teamai/team-repo` for user scope, and `<project>/.teamai/team-repo` when the project has no git anchor (`src/init.ts:2276-2277`; home from `src/init.ts:2141`, `src/config.ts:1079-1084`, `src/types.ts:3962-3974`). Self mode uses `<repo>/.teamai` as its local path (`src/init.ts:1614`). | `init` | [Whether uninstall deletes the clone. A project still set up keeps its data home, which holds a workspace clone (`src/uninstall.ts:927-982`); the user-scope and `<project>/.teamai` clones are outside this document] it reads the clone for names (`src/uninstall.ts:1167-1178`) |
| Git checkout hooks | Git hooks for each checkout | `init`, `pull` (`docs/guide/distribution.md:11-16`) | `teamai uninstall` (full uninstall removes hooks recorded for every checkout, `docs/guide/distribution.md:17-18`) |
| Team repo (through PR or direct push) | Shared resources, sessions, codebase evidence; score labels on the `teamai-reports` orphan branch (`src/index.ts:215`) | `push`, `import`, `score --push` | Normal git history |

Where a tool moves its home with a variable (for example `CODEBUDDY_CONFIG_DIR`, `XDG_CONFIG_HOME`), teamai writes to the moved home (`docs/guide/reference.md:229`).

---

## 8. Not covered

- Team repo hosting, its permissions and its CI: owned by the git host and the team.
- The network path between the member and the git host, and any corporate proxy: not in the repository.
- Operating-system service managers: teamai installs no daemon. A team's own setup is outside the repository. A grep finds no launchd, systemd or cron installer in `src` or `packages`.
- Windows-specific paths: [docs/guide/windows.md](../teamai-cli/docs/guide/windows.md) is the user guide. `AGENTS.md` ("Hit every surface", OS) notes that Windows CI runs only a subset of the tests.
- Capacity, load and scale of the team repo: not in the repository.
