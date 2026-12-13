# 17. CLI Behaviour: Setup, Sync and Team Admin Commands
<!-- search-anchor: CLI Behaviour: Setup, Sync and Team Admin Commands, src/init.ts, src/push.ts, src/index.ts, src/pull.ts, src/status.ts, src/tags.ts, src/roles-cmd.ts, src/projects-cmd.ts, src/types.ts, src/push-file.ts, reportNotInitialized, teamai-reports, excludedSkills, lastPullRev, reportCommandError, updateReports, runTeamScript, requireInit, pushManifestChange, pushCore, exitOverride, CommanderError -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md) (chapter 4.1 CLI core)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Describes what each CLI command prints, returns as exit code, refuses, and writes to disk |
| **Architecture layer** | L1 entry (CLI core) with its command groups mapped to components |
| **Upstream components** | Shell and AI tools that run `teamai`; hook callbacks through `teamai hook-dispatch` |
| **Downstream components** | Each command's implementing component, listed in the summary table |
| **Code entry** | Command registrations in `src/index.ts`, with handlers in the files cited per command |
| **Core mechanisms** | Commander registration; exit codes set by handlers or the top-level error mapping |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per command in its "Writes" entries |
| **Tech stack** | TypeScript, Node.js, Commander |
| **Scheduled tasks** | None stated |



Behaviour reference for the commands in groups 2 to 5 of [16_CLI_Command_Reference.md](16_CLI_Command_Reference.md): `init`, `push`, `pull`, `status`, `list` (including `list --json`), `skill` and `skill exclude`, `members`, `roles`, `projects`, `tags`. The reference file lists names, options and registrations. This file adds what each command prints, its exit codes, its refusals, and what it writes.

## Method and conventions

- Source: teamai-cli at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read-only. No command was run.
- Every `path:line` is relative to the teamai-cli repository root. Lines were checked with grep or sed against that commit.
- Output stream: `log.info`, `log.success`, `log.warn` and `log.dim` write to stdout; `log.error` writes to stderr (`packages/shared/src/log.ts:53-98`, see section 1.2).
- A claim the code reading could not trace to a line, or a runtime fact that needs execution, is named as such.
- Messages with `${...}` show the placeholder name.

---

## Summary

| Command | Purpose (one line) | Success exit | Typical refusal exit | Main writes |
|---|---|---|---|---|
| `init` | Set up config and clone the team repo. | 0 | 1; 0 for a re-init refused with no terminal | config, team clone, member roster (`teamai-reports`), `~/.teamai/apikey` |
| `push` | Send local resources to the team repo as a branch and PR. | 0 | 2 usage/destination; 1 runtime | team clone, `teamai/push/...` branch, PR, `state.json` |
| `pull` | Refresh the team repo and deliver resources to AI tools. | 0 | 1 for team-ref, config and env failures; 0 for hook-started team-repo failures | team clone, `state.json`, `env.sh`, docs, git-exclude block, tool homes |
| `status` | Show scope, repo state, sync state, unpushed resources. | 0 | 1 | none |
| `list [type]` | List team and installed resources. | 0 | 1 bad type or options; 2 bad `--agent` | none |
| `list --json` | Print the team repo resources as JSON (env excluded). | 0 | 1 (combined with `--source local` or `--agent`) | none |
| `skill` / `skill list` | List team, installed and built-in skills. | 0 | 1 config unreadable | none |
| `skill get` / `path` / `show` | Print or locate built-in skill content; show metadata. | 0 | 1 not found, blocked | none |
| `skill exclude` (`list`, `add`, `remove`) | Keep named skills or MCP servers out of this user's sync. | 0 | 1 not initialized | config `excludedSkills`, `state.json` |
| `members` / `members list` | List registered team members. | 0 | 1 checkout refused | git mode: `git pull` in the clone |
| `roles` family | Read or change roles; manifest edits open a PR. | 0 | 1 | local config (`set`); manifest PR (others) |
| `projects` family | Read or change active projects; manifest edits open a PR. | 0 | 1 | local config (`set`); manifest PR (others) |
| `tags` family | Subscribe to tags, or set resource tags. | 0 | 1 | local config; `tags.yaml` in clone (not pushed) |

### Findings a maintainer might miss

1. `init` re-run without `--force` in a session with no terminal prints a warning and exits 0 with nothing changed (`src/init.ts:72-86`, `src/init.ts:2185`). A script that expects a failure will not see one.
2. `tags add` and `tags remove` write `tags.yaml` into the team clone and then stop. Neither calls a push or a PR function (`src/tags.ts:256-257`, `src/tags.ts:323-324`); a later push does not carry it. `push` stages only the pushed items, `rules/`, `.codebuddy-plugin/` and `teamai.yaml` (`src/push.ts:1064`, `git.add` at `src/utils/git.ts:1238`), and `pushCore` refuses to push while `tags.yaml` is uncommitted, because only `teamai.yaml`, env files and `.sync-lock` are exempt from its dirty-tree check (`src/push.ts:1844-1856`, `src/push.ts:629-650`).
3. `push` without `--all` in a session with no terminal selects every item and sends it (`src/push.ts:2856-2857`, `src/utils/prompt.ts:255-256`).
4. `init --dry-run` is refused before `init` runs, by the dry-run allowlist, not by the `init` code's own check (`src/index.ts:155-159`, `src/dry-run-guard.ts:114`). The check at `src/init.ts:1578-1579` is therefore not reached from the CLI.
5. `skill exclude` writes the same `excludedSkills` list that MCP reconciliation reads (`src/mcp-reconcile.ts:1363`, `src/namespaced-entries.ts:490`). The help text's "skill and MCP server" is accurate.

---

## 1. Shared rules

### 1.1 Exit codes and the top-level error mapping

| Situation | Exit | Where |
|---|---|---|
| Command succeeds, no `process.exitCode` set | 0 | e.g. `src/init.ts:3059-3068` (end of `init`) |
| A command action throws or rejects | 1 | `reportCommandError` sets `process.exitCode = 1` and prints one line on stderr (`src/index.ts:91-96`), attached to the whole parse at `src/index.ts:2728` (`program.parseAsync().catch(reportCommandError)`) |
| A "not initialized" error from a wrapped command | 1 | `reportNotInitialized` prints the error and sets exit 1 (`src/index.ts:66-75`). Wrapped commands: `push` (`src/index.ts:263`), `status` (`src/index.ts:295`), `list` (`src/index.ts:308`). `NotInitializedError` is thrown at `src/config.ts:895` and `src/config.ts:1512`. Other commands in this file reach exit 1 through `reportCommandError` instead, with the same one-line result. |
| `--dry-run` on a command with no preview | 1 | `src/index.ts:155-159` calls `thisCommand.error(refusal, { exitCode: 1 })`; the message comes from `src/dry-run-guard.ts:192-194`, the rule from `src/dry-run-guard.ts:197-220` |
| Current directory missing | 1 | `src/index.ts:175` |
| Failed auto-migration | 1 | `process.exit(1)` at `src/index.ts:190` and `src/index.ts:203` |
| Commander usage error (unknown option, missing argument) | 1 (tested with the bundled commander) | Commander is `^12.1.0` (`package.json:75`), but its source is not in this checkout (no `node_modules/commander`; no `exitOverride` or `CommanderError` in `src/`). Tested with the commander bundled in the local VS Code install: an unknown option and a missing argument both exit 1 (`commander.unknownOption`, `commander.optionMissingArgument`). |
| Usage or destination refusal inside a command | 2 | Set explicitly by `push` (for example `src/push.ts:1278`), `push --file/--path` (`src/push-file.ts:87-90`, used at `src/push-file.ts:102`), `list --agent` (`src/status.ts:348`) |
| Workflow verb input rejected | 65 | `INPUT_REJECTED_EXIT = 65` (`src/workflow/protocol.ts:1099`). Used by workflow verbs (`src/index.ts:1980-1981`), not by the commands in this file. |

`process.exit(n)` calls skip the trailing cleanup in a command. `init` uses it in many places (section 2.4).

### 1.2 Output streams and silence

- `log.info`, `log.success`, `log.warn`, `log.dim`: stdout through `writeInfoLine` (`packages/shared/src/log.ts:55-62`). Each returns early when silent mode is on (`packages/shared/src/log.ts:66-81`, `:96-98`).
- `log.error`: stderr, always, even in silent mode (`packages/shared/src/log.ts:86-89`).
- `log.persist`: debug log only, no console (`packages/shared/src/log.ts:83-85`).
- Every `log.error` also appends to `~/.teamai/debug.log` (`packages/shared/src/log.ts:88`; path `packages/shared/src/debug-log.ts:27`; append `packages/shared/src/debug-log.ts:89-98`).
- `pull --silent` turns on silent mode (`src/index.ts:277`, `packages/shared/src/log.ts:15-16`).

### 1.3 Interactive or not

- `isInteractive()` is false when stdin is not a TTY, when `CI` is set, or when `TEAMAI_NONINTERACTIVE` is set (`src/utils/prompt.ts:27-30`).
- `askSelection` without a terminal returns "all" when `defaultAll` is set and null otherwise (`src/utils/prompt.ts:255-256`). Callers that pass `defaultAll` therefore act on every item.

### 1.4 Dry run

- The allowlist of commands with a preview is `DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:14-54`). Every command in this file is on it, with its subcommands, except `init`.
- `init` is in `NO_DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:114`), so `teamai init --dry-run` exits 1 before any code runs (`src/index.ts:155-159`).
- A dry run of `push` passes `dryRun` to the lock, which reads the lock's state and does not create it (`src/push.ts:1431-1433`, comment at `src/push.ts:1357-1360`). `pull` does the same (`src/pull.ts:3869-3871`).

### 1.5 Team repo modes

- `git`: a clone under the install's data home, pulled and pushed through git. The default.
- `http`: no clone; reads are served over HTTP. `init --http` needs an API key (`src/init.ts:1038-1039`). `pull` for http needs `TEAMAI_API_TOKEN` or the saved key (`src/pull.ts:183`).
- `self`: the current repo is the team repo; knowledge lives on its default branch under `.teamai/` (`initSelfMode`, `src/init.ts:1565`; refusals in section 2.4).

### 1.6 Scope

- `user` scope: `~/.teamai/config.yaml` (`src/types.ts:1988-1990`). `workspace` scope: the legacy `<projectRoot>/.teamai/config.yaml` (`src/types.ts:3962-3972`, `src/types.ts:4005-4007`). A new install writes to the per-project partition instead (`src/config.ts:996-1003`, `src/init.ts:1791`).
- Data home (state, lock, env output): `getDataHome` (`src/types.ts:3876-3882`); a config's `dataHome` wins.
- Scope names: `InstallScopeSchema` accepts `user`, `workspace` and `project` (`src/types.ts:92-96`). `workspace` is normalised to `project` (`src/types.ts:95-96`). Other values are refused with the unknown-scope error (`src/types.ts:94`).

---

## 2. init

**Purpose.** Set up teamai on this machine: choose scope, clone or refresh the team repo, register the member, write the local config, and deliver tools and hooks.

**Registration.** `src/index.ts:209-234`. Action calls `init` (`src/index.ts:229-233`).

### 2.1 Options that change behaviour

| Option | Effect | Where |
|---|---|---|
| `[repo]` / `--repo` | Team repo. Both given with different values: refused. | `src/init.ts:795-808`, conflict at `src/init.ts:804` |
| `.` or `--self` | Routes to self mode (`initSelfMode`). | `src/init.ts:2118-2119` |
| `--http <url>` | Routes to `initHttp`. | `src/init.ts:2109-2110` |
| `--provider <name>` | Forces the git provider. Refused with `--http`. | `src/init.ts:2099-2101` (message at `src/init.ts:2100`), `resolveInitProvider` at `src/init.ts:815` |
| `--replace-token` | Refused without `--http`. | `src/init.ts:2096-2097` |
| `--token <key>` | Saved to `~/.teamai/apikey` in HTTP mode, mode 0600. | `src/init.ts:1030-1033`, `src/api-key.ts:49-56`, `src/api-key.ts:22-24` |
| `--scope workspace\|user` | Chooses the install location. Default: workspace in a repo; user when cwd is `$HOME`. | `src/init.ts:727-776` (`resolveInitScope`), `src/types.ts:99-105` |
| `--inherit-user-scope` / `--no-inherit-user-scope` | Workspace only. | `src/init.ts:777-794`, refusal at `src/init.ts:783` |
| `--role <id>` | Non-interactive role choice. | `src/index.ts:221` (option), used in `promptForRoleProfile` (`src/init.ts:485`) |
| `--project <ids>` | Active projects; `all` expands to every project the manifest declares. | `src/index.ts:222` (option), `resolveProjectsForInit` at `src/init.ts:672` |
| `--agent <name>` (repeatable) | Tools to enable. Sets `enabledAgents`. The first becomes `ai.tool` (help text). | `src/index.ts:227` (option), `src/init.ts:2918-2922` (`disabledAgents` filter from `requestedAgents`) |
| `--force` | Rewrites an existing config without asking. | `src/init.ts:72-74` (`mayRewriteConfig`), `src/init.ts:2183` (log line) |
| `--dry-run` | Refused (section 1.4). | `src/index.ts:155-159` |

### 2.2 Success output (workspace or user scope, git repo)

Messages in order, as printed on a first run. Lines are from `init()` (`src/init.ts:2073`) unless noted.

| Message | Where |
|---|---|
| `Initializing teamai...` | `src/init.ts:2123` |
| `Clone path: ${localPath}` (no existing clone) | `src/init.ts:2451` |
| `Repo already exists at ${localPath}, using existing clone` (clone present) | `src/init.ts:2413` |
| `Cloning team repo...` (spinner), then `Team repo cloned` | `src/init.ts:2459`, `src/init.ts:2467` |
| `teamai.yaml not found in repo. Creating default config...` (empty repo only) | `src/init.ts:2605` |
| `Registered as team member: ${username}` (new member) | `src/init.ts:2771` |
| `Updated member roster: ${username} (projects: ...)` (existing member changed) | `src/init.ts:2772` |
| `Member ${username} already registered` | `src/init.ts:2777` |
| `Local config saved to ${teamaiHome}/config.yaml` (workspace) | `src/init.ts:2954` |
| `Local config saved to ${getTeamaiHomeDir()}/config.yaml` (user) | `src/init.ts:2964` |
| `Configured ${n} reviewer(s): ...` (only if the reviewers prompt is answered) | `src/init.ts:2812` |
| `teamai initialized successfully!` (last success line before the info lines) | `src/init.ts:3059` |

A failed roster push is a warning, not an init failure (`src/init.ts:2765-2769`).

### 2.3 Exit codes

- Success: 0 (`src/init.ts:3059-3068`, no `exitCode` set).
- Failures that call `process.exit(1)` directly: the sites in section 2.4. Each one prints one `log.error` first.
- Re-init without `--force` and no terminal: `mayRewriteConfig` warns and returns false (`src/init.ts:77-80`). `init()` then returns (`src/init.ts:2185`) with no exit code set. **Exit 0.** (The same path in self mode: `src/init.ts:1657`.)
- Re-init without `--force` at a terminal, and the user answers no: `Aborted. Existing config is unchanged.` (`src/init.ts:85`), exit 0.
- Lock held by another command writing queued learnings: `process.exit(1)` at `src/init.ts:64` with the message at `src/init.ts:61-63`.

### 2.4 Refusals

| Condition | Message (quoted) | Exit | Where |
|---|---|---|---|
| `--replace-token` without `--http` | `--replace-token requires --http.` | 1 | `src/init.ts:2096`, exit `src/init.ts:2104` |
| `--provider` with `--http` | `--provider cannot be combined with --http: an HTTP team repo has no git provider.` | 1 | `src/init.ts:2100`, exit `src/init.ts:2104` |
| Scope `workspace` in `$HOME` | `Cannot use the workspace scope in your home directory (paths would collide with user scope). ...` | 1 | `src/init.ts:741`, caught at `src/init.ts:2136` |
| Invalid scope value | `Invalid scope "${value}". Use "workspace" or "user".` | 1 | `src/types.ts:102` |
| `--inherit-user-scope` outside workspace scope | `--inherit-user-scope can only be used with workspace scope.` | 1 | `src/init.ts:783`, caught at `src/init.ts:2164` |
| Positional and `--repo` differ | `Conflicting repo values: positional "${pos}" vs --repo "${flag}". Pass only one.` | 1 | `src/init.ts:804`, caught at `src/init.ts:2195` [exit line not re-read] |
| No repo, no terminal to ask | `Repo is required. Pass it as the argument (\`teamai init <owner/repo \| url>\`) or with --repo.` | 1 | `src/init.ts:2208`, exit `src/init.ts:2209` |
| Existing clone points at another repo, not confirmed | `Aborted. The cached clone belongs to a different repo. Remove ${localPath} manually or re-run with --force to replace it.` | 1 | `src/init.ts:2341-2345` |
| Existing clone cannot be refreshed (detached or divergent) | `Failed to refresh existing clone at ${localPath}: ... The local clone was left unchanged.` | 1 | `src/init.ts:2431-2440` |
| Repo missing and creation declined | `Aborted. Please provide an existing repo or confirm creation.` | 1 | `src/init.ts:2504-2505` |
| Organization missing | web guidance from `guideWebCreation` (`src/init.ts:2048-2071`) | 1 | `src/init.ts:2494` |
| Token cannot create repo | `No permission to create repo "${ce.repo}" from the CLI` (spinner) | 1 | `src/init.ts:2525`, exit `src/init.ts:2527` |
| Clone failed (after retry) | `Clone failed: ...` | 1 | `src/init.ts:2548-2549`, `src/init.ts:2552-2553` |
| Team repo is a self-mode repo | `${repoInput} is a repo in self mode: its config is .teamai/teamai.yaml. Clone the repository and run \`teamai init --self\` in it.` | 1 | `src/init.ts:2579-2582` (the clone is removed first if this run cloned it, `src/init.ts:2575`) |
| Agent id not valid for the team's tools | (message from `validateGitInitAgentIds`, `src/init.ts:275-293`) | 1 | `src/init.ts:2597` |
| Existing config, no terminal, no `--force` | `No one is at a terminal to confirm rewriting the existing config, so init changed nothing. Run the same command with --force to rewrite it: it keeps the settings init does not set.` | **0** | `src/init.ts:77-80` |

Self mode (`initSelfMode`, `src/init.ts:1565`):

| Condition | Message | Exit | Where |
|---|---|---|---|
| `--dry-run` | `teamai init has no --dry-run preview, nothing was run` | 1 | `src/init.ts:1578-1579` (not reached from the CLI, see Findings 4) |
| `--scope user` | `--scope user is not supported in self mode (...)` | 1 | `src/init.ts:1589`, exit `src/init.ts:1595` |
| Not inside a git repo | `Self mode requires a git repository. Run \`teamai init .\` inside your project repo.` | 1 | `src/init.ts:1606-1607` |
| No `origin` remote | `Could not read the business repo \`origin\` remote. Add a remote first, then re-run \`teamai init .\`.` | 1 | `src/init.ts:1664-1665` |
| Remote cannot be parsed | `Could not parse the business repo remote "...": ...` | 1 | `src/init.ts:1692-1693` |
| Config file cannot be written | `Failed to write a valid .teamai/teamai.yaml. Check filesystem permissions.` | 1 | `src/init.ts:1765-1766` |
| Already initialized, no terminal, no `--force` | as above | 0 | `src/init.ts:1653`, `src/init.ts:1657` |

HTTP mode (`initHttp`, `src/init.ts:936`):

| Condition | Message | Exit | Where |
|---|---|---|---|
| No key | `No API key found. Pass --token <key> to \`teamai init --http\`, or set TEAMAI_API_TOKEN.` | 1 | `src/init.ts:1038-1039` |
| Stub `teamai.yaml` not written | `Failed to write a valid teamai.yaml stub. Check filesystem permissions.` | 1 | `src/init.ts:1056-1057` |

### 2.5 Writes

| Path (pattern) | When | Where |
|---|---|---|
| `~/.teamai/` (directory) | every user-scope init | `src/init.ts:2948` (`ensureDir(getTeamaiHomeDir())`) |
| `~/.teamai/config.yaml` | user scope | `src/types.ts:1988-1990`, `src/config.ts:781-785` (`saveLocalConfig`), called at `src/init.ts:2950-2951` |
| `<projectRoot>/.teamai/config.yaml` | workspace scope | `src/types.ts:3962-3972`, `src/config.ts:996` (`saveLocalConfigForScope`), `src/init.ts:2951` |
| `<teamaiHome>/.gitignore` (workspace) | workspace, file missing | `src/init.ts:2958-2961` (`buildProjectScopeGitignore`, `src/init.ts:1333`) |
| `<teamaiHome>/team-repo/` | clone (`src/init.ts:2276`, clone at `src/init.ts:2466`) | `src/init.ts:2276` |
| `<clone>/teamai.yaml` and `.gitkeep` placeholders | empty remote only | `src/init.ts:2605-2631` |
| `members/<username>.yaml` on the `teamai-reports` branch | every init that is not a dry run | `src/init.ts:2733-2752` (`updateReports`, `writeFile` at `src/init.ts:2752`) |
| `members/<username>.yaml` on the `teamai-reports` branch, self-bootstrap registration (commit `[teamai] Register member: <name>`) | self-bootstrap in self mode | `src/bootstrap.ts:338-358` (`updateReports`, `members/` folder at `:340`) |
| `<clone>/teamai.yaml` `reviewers` key | only if the reviewers prompt is answered | `src/init.ts:2792-2812` |
| `~/.teamai/apikey` (mode 0600) | `--token` with `--http` | `src/api-key.ts:22-24`, `src/api-key.ts:49-56`, `src/init.ts:1030-1032` |
| `state.json` (`lastPullRev` reset) | every successful init | `src/init.ts:2971-2972`; path `src/types.ts:4014-4016` |
| Tool homes record | every init | `src/init.ts:2940` (`recordToolHomes('init')`) [record file not traced] |
| AI tool roots (workspace, with `--agent`) | workspace and `--agent` | `src/init.ts:2985` (`createProjectToolRoots`, `src/project-agent-root.ts:57`) |
| AI tool hooks | every init with a team config | `src/init.ts:3017` (`reconcileHooksForInit`, `src/init.ts:1196`) [per-tool files not traced] |
| Built-in teamai skill | every init with a team config | `src/init.ts:3024` (`deployBuiltinSkills`) [target paths not traced] |
| Team-repo `git pull` on an existing clone | existing clone, same remote | `src/init.ts:2423` (`pullRepoFastForward`) |
| Git exclude block | every init with a team config | `src/init.ts:3050-3056` (`syncDeliveredGitExclude`, `src/pull.ts:4471`) |

## 3. push

**Purpose.** Send new or edited local skills, rules, agents, docs and other resources to the team repo, as one branch per run and one PR, or update an open PR.

**Registration.** `src/index.ts:236-252`. Wrapped in `reportNotInitialized` (`src/index.ts:263`). Calls `pushFile` when `--file` or `--path` is given (`src/index.ts:263`, `src/push-file.ts:47-49`), otherwise `push` (`src/push.ts:1266`).

### 3.1 Success output

| Message | Where |
|---|---|
| `Pushed branch ${branchName}` (spinner, a new branch was pushed) | `src/push.ts:1119`, `src/push.ts:3087` |
| `Pull Request created: ${prUrl}` | `src/push.ts:485` |
| `Existing PR updated: ${prUrl}` (the open PR was updated by the force-push) | `src/push.ts:1130` |
| `Branch ${branchName} has been pushed. You can create a PR manually.` (PR creation failed; exit 1) | `src/push.ts:490` |
| `Cancelled` (selection left empty) | `src/push.ts:2866` |
| Push-file: `Updated pull request ${prUrl}` / `Would propose ${source} as ${teamPath}.` (dry run) | `src/push-file.ts:154`, `src/push-file.ts:237` |
| `No new or modified resources to push` (nothing to send, exit 0) | `src/push.ts:2688` |
| `No changes to push (files already up to date)` (spinner) | `src/push.ts:1111` |
| `${n} resource(s) already belong to an open PR. Keeping them selected updates that PR instead of opening a duplicate; deselect them to leave it untouched.` | `src/push.ts:2825` |

Selection: without `--all` and with a terminal, the user picks items by number, `all` or empty for all (`src/push.ts:2859-2866`). Without a terminal, every item is selected (`src/push.ts:2856-2857`, `src/utils/prompt.ts:255-256`).

### 3.2 Exit codes

- 0: success, no-change, dry run, cancelled (`src/push.ts:2688-2690`, `src/push.ts:2848-2850`, `src/push.ts:2866-2868`), and a PR that was created or updated.
- 1: runtime failures. Examples: pinned workspace (`src/push.ts:1292`), invalid package declarations (`src/push.ts:1345`), lock held (`src/push.ts:1365-1366`, `src/push.ts:1436-1437`), lost env files (`src/push.ts:1755`), invalid model catalog (`src/push.ts:1910`), no pull record (`src/push.ts:2709`), a failed PR in a group (`src/push.ts:1148`), a failed group (`src/push.ts:2974-2976`), push-file lock contention (`src/push-file.ts:143-144`).
- 2: usage and destination refusals. Examples: `--shared` with `--role` or `--project` (`src/push.ts:1278`), `--role` and `--project` together (`src/push.ts:1330`), no `manifest/projects.yaml` (`src/push.ts:1956`), unknown project (`src/push.ts:1965`), role placement error (`src/push.ts:1989`), a scan error (`src/push.ts:2233`), a folder marker refusal (`src/push.ts:2311`), a destination for agents (`src/push.ts:2349`), a generated file or a shipped skill (`src/push.ts:2385`, `src/push.ts:2392`), an ambiguous open PR (`src/push.ts:2448`, `src/push.ts:2462`), an invalid `--role` (`src/push.ts:2576`), an invalid skill name (`src/push.ts:2607`), a placed path that exists (`src/push.ts:2624`).
- Missing skill at `--skill <path>`: `Skill not found at path: ${path}` then `process.exit(1)` (`src/push.ts:2505`, `src/push.ts:2513`).

### 3.3 Refusals (selected, with message text)

| Condition | Message | Exit | Where |
|---|---|---|---|
| `--shared` with `--role` or `--project` | `Use --shared without --role or --project.` | 2 | `src/push.ts:1277-1278` |
| `--role` and `--project` together | `Use either --role or --project, not both.` | 2 | `src/push.ts:1329-1330` |
| Workspace pinned to a team ref | `This workspace is pinned to team ref "${ref}", so its skill, rule and agent changes were not pushed: ...` | 1 | `src/push.ts:1291-1292` |
| `--branch` is the default branch (push-file) | `--branch ${defaultBranch} is the team repo's default branch, so the file would skip review. ...` | 2 | `src/push-file.ts:188` |
| `--branch` exists on origin without an open PR (push-file) | `--branch ${branch} already exists on origin and teamai found no open pull request of it, so it is not rebuilt. ...` | 2 | `src/push-file.ts:250` |
| `--file` or `--path` without the other | `--file and --path go together: ...` | 2 | `src/push-file.ts:102` |
| `--path` with a selector | `--path names the destination, so it cannot be combined with --skill, --role, --project, --shared, --all or --carried.` | 2 | `src/push-file.ts:108` |
| `--file` is not a file | `${file} is not a file. Give the local file to push with --file.` | 2 | `src/push-file.ts:125` |
| Another pull or push holds the lock | `Another teamai pull/push is in progress for this project. Re-run once it finishes.` | 1 | `src/push.ts:1436`, `src/push-file.ts:143` |
| Self-mode lock held | `Another teamai pull/push/migration is in progress for this project. Re-run once it finishes.` | 1 | `src/push.ts:1365` |
| Invalid package declarations | `Cannot push invalid package declarations: ...` | 1 | `src/push.ts:1344` |
| Shipped skill named | `${requestedPath} is a skill the teamai CLI ships and is never pushed. ...` | 2 | `src/push.ts:2391` |
| Generated file named | `${requestedPath} was generated by teamai pull from workflow ... and is never pushed. ...` | 2 | `src/push.ts:2384` |
| Team already has a different skill at the path | `[skills] ${name} cannot be placed: ${placedAt} already exists in the team repo, and this is a new skill, so pushing it there would overwrite that copy. ...` | 2 | `src/push.ts:2619` |
| Unsure which edit is yours (no pull record) | `This checkout has no pull record yet, so a teammate's update cannot be told from your edit (...). Nothing was pushed. ...` | 1 | `src/push.ts:2703` |
| Local env edit lost on reset | `Could not put back ${lost} after resetting the team repo ... Nothing more was pushed.` | 1 | `src/push.ts:1751-1755` |
| Invalid model catalog | `Cannot push with an invalid model catalog: ${reason}` | 1 | `src/push.ts:1909-1910` |
| `--project` has no manifest | `This team repo defines no projects (no manifest/projects.yaml).` | 2 | `src/push.ts:1955-1956` |

### 3.4 Writes

| Path or object | When | Where |
|---|---|---|
| Team clone (`repo.localPath`) | every push: reset to the default branch, branch, commit, reset | `src/push.ts:1431-1437` (lock), `src/push.ts:1168`, `src/push.ts:2937`, `src/push.ts:3106` (`checkoutMaster`) |
| Remote branch `teamai/push/<username>/<YYYYMMDD-HHMMSS>` (unless `--branch`) | real push | `src/utils/git.ts:1700` (`PUSH_BRANCH_PREFIX`), `src/utils/git.ts:1705-1711` (`generateBranchName`), `src/push.ts:3064` (team config), `src/push.ts:1071` (resources) |
| Pull request or merge request (provider) | when the provider opens PRs | `src/push.ts:436-531` (`createPrWithFallback`), `src/push.ts:485` |
| `state.json`: `lastPush`, pending pushes | when a group reaches the remote and at the end | `src/push.ts:2181` (load), `src/push.ts:2544` and `src/push.ts:2971` (save on failure), `src/push.ts:2989-2990` (`lastPush`); `src/types.ts:4014-4016` (path) |
| `.sync-lock` in the data home | every real push (and a dry run reads it) | `src/push.ts:1362`, `src/push.ts:1431`; `src/types.ts:3847`, `src/types.ts:3876` |
| `teamai.yaml` in the worktree or clone (team config changes) | when team config is pushed | `src/push.ts:3046` (`pushTeamConfigOnly`), `src/push.ts:2937-2960` [partly traced] |
| Push-file: temporary git index in the OS temp dir | `--file` push | `src/push-file.ts:255` (`fs.mkdtemp(os.tmpdir(), ...)`), removed in its `finally` |

### 3.5 Options that change behaviour

| Option | Behaviour | Where |
|---|---|---|
| `--all` | Skip the selection prompt; push every item. | `src/index.ts:238`, `src/push.ts:2856-2857` |
| `--skill <path>` | Push only that skill by path. Missing path: exit 1 (section 3.2). | `src/index.ts:239`, `src/push.ts:2505-2513` |
| `--role <id>` | Namespace for every new resource. With `manifest/roles.yaml` the role must declare the type. | `src/index.ts:240-242`, `src/push.ts:1988-1991` |
| `--project <id>` | Each new resource goes to that project's namespace for its type. | `src/index.ts:243-244`, `src/push.ts:1955-1967` |
| `--shared` | New resources at the shared root. Cannot combine with `--role` or `--project`. | `src/index.ts:245`, `src/push.ts:1277-1278` |
| `--branch <name>` | Push to this branch instead of a generated one. Refused when it is the default branch (push-file) or an unrelated existing branch (push-file). | `src/index.ts:246`, `src/push.ts:1300-1305`, `src/push-file.ts:188`, `src/push-file.ts:250` |
| `--file <local>` and `--path <team>` | Push one file byte for byte to that path as a PR. Route is `pushFile`, not `push`. | `src/index.ts:247-250`, `src/push-file.ts:47-49`, `src/push-file.ts:100-125` |
| `--carried <path@blob>` | Override for a push that would overwrite or delete a placed agent file a teammate changed. A value that names no file the push stops for is refused with nothing pushed (`src/push.ts:1599-1611`); the stop is dropped only when the placed path and the default-branch blob both match (`src/push.ts:1655-1664`). | `src/index.ts:251-253` |

---

## 4. pull

**Purpose.** Refresh the team repo and deliver its resources, env, docs, rules, hooks and agents into every local AI tool for each scope (user, workspace, self).

**Registration.** `src/index.ts:269-276`. Not wrapped in `reportNotInitialized`. `--silent` calls `setSilent(true)` (`src/index.ts:277`). The webhook fires only for a non-silent completed run (`src/index.ts:279-283`).

### 4.1 Success output

Pull prints one line per stage, prefixed with its scope (`[user]` or `[workspace]`, from `installScopeName`, `src/types.ts:108-110`). It has no final summary line.

| Message | Where |
|---|---|
| `[${scope}] Team repo: ${label}` (spinner, label from the refresh) | `src/pull.ts:1923` |
| `refreshed within 60 seconds, not refetched` (session-start cooldown) | `src/pull.ts:246` |
| `fetched within the TTL, not refetched` / `read as last fetched, not refetched` (inline hook) | `src/pull.ts:233-235` |
| `[${scope}] Already synced at ${rev}, skipping` (fast path) | `src/pull.ts:2396` |
| `[${scope}] Synced ${n} ${type} (all updated)` / `(${added} new, ${updated} updated)` / `Synced ${n} ${type}` | `src/pull.ts:652-658` (`logSyncDetail`) |
| `[${scope}] Synced ${n} rule(s)` | `src/pull.ts:2624` |
| `[${scope}] Synced ${n} ${type} (${held} held)` | `src/pull.ts:2889` |
| `[${scope}] Synced ${count} to ${dataHome}/env.sh` | `src/pull.ts:2670` |
| `[${scope}] Synced ${n} docs` | `src/pull.ts:2726` |
| `Synced team culture` | `src/pull.ts:3609` |
| `[${scope}] Synced shared instructions (${n} file(s))` | `src/pull.ts:3611` |
| `Pinned to team ref "${ref}" at ${commit}. Run teamai pull --team-ref ${branch} to follow the default branch again.` | `src/team-ref.ts:33-35`, shown at `src/pull.ts:4387` |
| `[${scope}] Could not refresh env variables: ...` (warning) | `src/pull.ts:1014` |
| `[${scope}] sync in progress elsewhere — skipped (another pull/push holds the lock)` | `src/pull.ts:3898` |
| `Nothing was synced: ${reason}` (unreadable workspace config) | `src/pull.ts:3939` |

### 4.2 Exit codes

- 0: normal runs, fast path, lock contention in an unpinned scope (`src/pull.ts:4380-4382` sets exit 1 only when a pin is required and delivery is not complete).
- 1: the list in 4.3.
- Hook-driven pulls: the team-repo failure exit is set only for a pull a person started, a pinned workspace, or a detached recovery (`src/pull.ts:1936`). A hook pull writes the same reason to the debug log (`src/pull.ts:3939-3941`, `log.persist`) and exits 0.

### 4.3 Refusals and failures

| Condition | Message (quoted) | Exit | Where |
|---|---|---|---|
| `--team-ref` with `--dry-run` | `--team-ref cannot be previewed: a dry run would show the workspace's current team revision, not "${ref}". ...` | 1 | `src/pull.ts:3790`, exit `src/pull.ts:3793` |
| Workspace config unreadable | `Nothing was synced: ${describeUnreadableConfig(problem)}` | 1 | `src/pull.ts:3939`, exit `src/pull.ts:3945` |
| Tool-home record invalid | `describeInvalidToolHomes(...)` | 1 | `src/pull.ts:3955`, exit `src/pull.ts:3959` |
| `--team-ref` not allowed here | from `teamRefBlocker`: `--team-ref needs a teamai workspace here. Run teamai init --scope workspace here first.` (no workspace); `--team-ref pins one workspace, but this team also reaches it through user scope...` (user scope); `--team-ref does not apply in self mode...` (self); `--team-ref needs a git team repo. This team is served over HTTP.` (http) | 1 | `src/team-ref.ts:19-31`, exit `src/pull.ts:3975` |
| Team repo refresh fails | `[${scope}] Pull failed: ${message}` | 1 only when a person started it, the workspace is pinned, or the pull was `--team-ref`; otherwise 0 | `src/pull.ts:1927`, exit `src/pull.ts:1936` |
| Pinned pull not delivered | (no message; exit) | 1 | `src/pull.ts:4382` |
| Env write fails | `log.error` in the env stage, then rethrow | 1 | `src/pull.ts:2668-2676` (exit at `src/pull.ts:2675`) |
| Env scopes unreadable | (`EnvScopesUnreadableError`) | 1 | `src/pull.ts:4040`, `src/pull.ts:4070` |
| Env refresh on the fast path fails | `[${scope}] Could not refresh env variables: ...` | 1 | `src/pull.ts:1012` |
| HTTP without a key | `No API key configured. Re-run \`teamai init --http <url> --token <key>\` or set TEAMAI_API_TOKEN.` | (thrown; see refresh) | `src/pull.ts:183` |
| Another process holds the scope lock | `sync in progress elsewhere — skipped (another pull/push holds the lock)` | 0 (unpinned) | `src/pull.ts:3898-3900` |

### 4.4 Writes

| Path or object | When | Where |
|---|---|---|
| Team clone (`repo.localPath`): fetch, reset to the pinned or default revision | every real pull, unless the TTL or cooldown skips the fetch | `src/pull.ts:174` (`refreshTeamRepo`), `src/pull.ts:230-246` (skip conditions) |
| `state.json` (`lastPullRev`, `lastPullTargets`, `lastPullByWorkspace`, `autoReportPendingSince`) | after each scope | `src/pull.ts:1492`, `src/pull.ts:1550`, `src/pull.ts:1652`, `src/pull.ts:1695`, `src/pull.ts:1772`, `src/pull.ts:4400-4416`; path `src/types.ts:4014-4016` |
| `<dataHome>/env.sh` | when env is synced | `src/pull.ts:2670` (`EnvHandler.writeResolvedEnv`) |
| Docs directory (`sharing.docs.localDir`; `.teamai/docs/` in a workspace by default) | docs sync | `src/index.ts:270`, `src/pull.ts:2726` |
| Delivered git-exclude block in the project checkout | every pull, fast path included | `src/pull.ts:4471-4480` (`syncDeliveredGitExclude`) |
| `.sync-lock` in each scope's data home | held for the whole pull, released at the end | `src/pull.ts:3860-3905` (`lockScope`), `src/types.ts:3847` |
| AI tool config files, rules, hooks, agents, skills, MCP | per scope, through the tool adapters | Adapter targets are traced as calls (for example `reconcileMcpAllScopes` at `src/pull.ts:4125`, hook reinjection at `src/pull.ts:4104` (function at `src/pull.ts:3712`), rule rewrite at `src/pull.ts:1699`); the `TOOLS` table (`src/tools.ts:67`) was located, its per-tool targets are outside this note |
| `scripts.prePull`, `scripts.postDeploy`, `scripts.postPull` | team-declared scripts | `src/pull.ts:4029` and `:4055` (prePull, via `runTeamScript`), `src/pull.ts:4440` (postDeploy, via `runTeamScript`). `postPull` is not a `runTeamScript` call: pull keeps the config in `postPullRepo` (`src/pull.ts:3853`) and runs it at the end of `pull()` through `runDeclaredPostPull` (`src/post-pull.ts`). Not run with `--inline`. |

### 4.5 Options that change behaviour

| Option | Behaviour | Where |
|---|---|---|
| `--silent` | Suppresses non-error lines; errors go to stderr and the debug log; no webhook. | `src/index.ts:271`, `src/index.ts:277`, `src/index.ts:279-283` |
| `--force` | Skips the unchanged-revision fast path and the session-start cooldown. | `src/index.ts:272`, `src/pull.ts:240-241`, `src/pull.ts:2324` |
| `--team-ref <ref>` | Pins a workspace to a branch, tag or commit. Refused on dry run, in user scope, in self mode and over HTTP. The default branch unpins. | `src/index.ts:273`, `src/pull.ts:3790`, `src/team-ref.ts:19-31` |

### 4.6 Fast path

- The unchanged-revision skip runs only when `--force` is off, not a dry run, and no submodule changed (`src/pull.ts:2324`). It also needs the recorded revision, targets and places to match (`src/pull.ts:2367`, `src/pull.ts:2394-2395`).
- Commands that change config reset `lastPullRev` to null, so the next pull is full: `exclude` (`src/exclude.ts:29`), `tags` (`src/tags.ts:44`), `roles set` and `projects set` (`src/scope-selection.ts:24`), `recall enable` and `recall disable` (`src/recall-toggle.ts:169-176`, `awaitFullSync`), `init` (`src/init.ts:2971`), `bootstrap` (`src/bootstrap.ts:295`). See `src/pull.ts:2328`.

---

## 5. status

**Purpose.** Show scope, team repo state, sync timestamps, team resource counts, and local resources that have not been pushed.

**Registration.** `src/index.ts:289-292`. Wrapped in `reportNotInitialized` (`src/index.ts:295`).

### 5.1 Output (in order)

| Line | Where |
|---|---|
| `Scope: ${user\|workspace} (${projectRoot})` | `src/status.ts:73` |
| `  data: ${dataHome}` | `src/status.ts:76` |
| Pinned-team-ref notice | `src/status.ts:82` |
| `Team repo status:` then `  repo:`, `  local:`, `  ahead: N commit(s)`, `  behind: N commit(s)`, `  modified: N file(s)`, or `  up to date` | `src/status.ts:87-104` |
| `Could not check git status: ...` (warning) | `src/status.ts:106` |
| `Sync state:` then `  last push: ...` and `  last pull: ...` (`never` when unset) | `src/status.ts:111-113` |
| `  auto-report: pending since ...; run \`teamai pull --verbose\` to retry and see why` | `src/status.ts:116` |
| `Team resources:` then per-type counts and scorers | `src/status.ts:121-183` |
| `Local resources not yet pushed:` then `  [type] N new` and item names, or `(none)` | `src/status.ts:187-218` |
| `--all`: `Project data partitions (${root}):` and one line per partition | `src/status.ts:245-256`, `src/status.ts:312-313` |

### 5.2 Exit codes and refusals

- 0: normal.
- 1: not initialized (`src/config.ts:895`, wrapped at `src/index.ts:295`), or a config that cannot be read.
- Scan failures per type print a warning and continue (`src/status.ts:199`).

### 5.3 Writes

None. The command loads config with `dryRun: true` (`src/status.ts:70`), so no migration is saved (comment at `src/status.ts:62-68`). No file-write or pull call exists in `src/status.ts`. Git calls are reads.

### 5.4 Options

| Option | Behaviour | Where |
|---|---|---|
| `--all` | Lists every project data partition under `~/.teamai/projects` and flags stale or orphan ones. | `src/index.ts:291`, `src/status.ts:58-60`, `src/status.ts:245` |

---

## 6. list and list --json

**Purpose.** List resources of one type, or all types, from the team repo and, for skills, from installed AI tool directories.

**Registration.** `src/index.ts:299-310`. Wrapped in `reportNotInitialized` (`src/index.ts:308`).

Types (`RESOURCE_TYPES`): `skills`, `rules`, `docs`, `env`, `agents`, `hooks`, `mcp`, `models`, `claudemd`, `learnings`, `wiki`, `workflows`, `prompts`, `scorers`, `benchmarks` (`src/types.ts:2023-2040`).

### 6.1 Output

- Repo sections: `=== REPO ${TYPE} ===` per type (`src/status.ts:401-402`), then the rows.
- Local agents section for skills: `=== LOCAL AGENTS ===` and `  [id]  path  N skills` (`src/status.ts:665-666`, `src/status.ts:691`). With `--verbose`, each agent's skills (`src/status.ts:694-706`).
- Env values are masked unless `--reveal` (`src/index.ts:303`). With `--reveal`, a warning goes to stderr: `[warn] Env values will be shown in plaintext` (`src/status.ts:491`).
- `list --json` (`src/status.ts:378-395`): prints one JSON object, keys = every resource type except `env` (`src/status.ts:387`), each `{ "items": [...], "notes": [...] }` (interface at `src/status.ts:434-437`). Env is left out on purpose (`src/status.ts:386`).

### 6.2 Exit codes and refusals

| Condition | Message (quoted) | Exit | Where |
|---|---|---|---|
| `--source` not repo, local or all | `Invalid --source: ${source}. Must be one of: repo, local, all.` | 1 | `src/status.ts:336-337` |
| `--agent` not a safe name | `Invalid --agent: ...` | 2 | `src/status.ts:347-348` |
| `--agent` or `--source local` with a non-skill type | `--source local / --agent only apply when listing skills.` | 1 | `src/status.ts:359-360` |
| Unknown type | `Unknown resource type: ${type}. Supported: ...` | 1 | `src/status.ts:368-369` |
| `--json` with `--source local` or `--agent` | `--json lists the team repo's resources; leave out --source local and --agent.` | 1 | `src/status.ts:378-379` |
| `--agent` unknown | `Agent "${agent}" is unknown. Use \`teamai list --source local\` to see installed agents.` | 1 | `src/status.ts:651-652` |
| `--agent` not installed | `Agent "${agent}" is not installed (no directory at ~/.${agent}/).` | 1 | `src/status.ts:658-659` |
| Not initialized | `teamai is not initialized. Run \`teamai init\` first.` | 1 | `src/config.ts:895`, `src/index.ts:308` |

### 6.3 Writes

None (same as `status`, section 5.3). `list` calls `autoDetectInit` with `dryRun: true` (`src/status.ts:330`).

### 6.4 Options

| Option | Behaviour | Where |
|---|---|---|
| `[type]` | One type; default all types. | `src/index.ts:299`, `src/status.ts:369-372` |
| `--source repo\|local\|all` | Repo, installed agents, or both. Default `all`. Only applies to skills for `local`. | `src/index.ts:301`, `src/status.ts:336-360` |
| `--agent <name>` | Only that installed agent; skills only. | `src/index.ts:302`, `src/status.ts:651-661` |
| `--reveal` | Plaintext env values, with a stderr warning. | `src/index.ts:303`, `src/status.ts:491` |
| `--json` | JSON for the team repo resources; env left out. | `src/index.ts:304`, `src/status.ts:376-395` |
| `--verbose` (global) | Adds per-file detail and per-agent skills. | `src/status.ts:445`, `src/status.ts:694` |

---

## 7. skill and skill exclude

### 7.1 `skill` and `skill list`

**Purpose.** List team skills, installed skills and the built-in catalog the installed CLI serves.

**Registration.** `src/index.ts:312-326`. Not wrapped. `skill` with no subcommand calls `skillList` (`src/index.ts:313-317`).

| Case | Output or behaviour | Exit | Where |
|---|---|---|---|
| `--json` | `{ "skills": [...] }` of the built-in catalog | 0 | `src/skill-cmd.ts:169-175` (`console.log` at `src/skill-cmd.ts:173`) |
| Team configured | `=== BUILT-IN SKILLS (served by the CLI) ===` list, then team and installed skills via `list('skills', { source: 'all' })` | 0 | `src/skill-cmd.ts:184`, `src/skill-cmd.ts:194-204` |
| No team (`team.kind === 'none'`) | `Not initialized: run \`teamai init\` to list team and installed skills.` (dim) | 0 | `src/skill-cmd.ts:186` |
| Empty catalog | `(none — the installed package ships no skill content)` | 0 | `src/skill-cmd.ts:198` |

### 7.2 `skill get`, `skill path`, `skill show`

**Purpose.** Print built-in skill content, print its packaged directory, or show one skill's metadata.

**Registration.** `src/index.ts:332-359`.

| Command | Output | Refusal (message, exit) | Where |
|---|---|---|---|
| `skill get <names...>` | Content to stdout; several names joined by `\n---\n\n`, written once after all are rendered. Each skill emits its `SKILL.md` (frontmatter kept, `{SKILL_DIR}` replaced), then with `--full` the `references` and `templates` files in that order (`src/skill-content.ts:444-450`, `:574-578`) | `Skill not found: <name>` plus `Available:` list (stderr), exit 1 | `src/skill-content.ts:578` (stdout), `src/skill-content.ts:464-469` (`notFound`) |
| `skill get --all` | Every servable skill | as above | `src/skill-content.ts:499-580` |
| `skill get` with no name | `No skill name provided. Usage: teamai skill get <name> [--full], or --all` (stderr), exit 1 | 1 | `src/skill-content.ts:565-568` |
| `skill get` for a blocked skill | headline and hint from `blockMessage`, exit 1 | 1 | `src/skill-content.ts:483-488` |
| `skill get --full` | Appends `references/` and `templates/` files | 0 | `src/index.ts:334`, `src/skill-content.ts:444` |
| Packaged content missing | `Packaged skill content not found.` + reinstall hint | 1 | `src/skill-content.ts:471-475` |
| `skill path <name>` | the packaged directory | blocked: same refusal; not found: `notFound` | `src/skill-content.ts:588-600` |
| `skill show <name>` | Card: source, namespace, description, contributors, tags, primary path, read command, installed agents. Not found: exit 1 (`src/skill-cmd.ts:72-76`, `src/skill-cmd.ts:108-110`); config unreadable: exit 1 (`src/skill-cmd.ts:95-96`) | `src/skill-cmd.ts:52-112`, card at `src/skill-cmd.ts:293-329` |

Writes: none for any of the three. `skill show` loads config with `dryRun: true` (`src/skill-cmd.ts:56`).

### 7.3 `skill exclude` (`list`, `add`, `remove`)

**Purpose.** Keep named skills (and MCP servers, which share the same list) out of this user's sync, without changing the team repo.

**Registration.** `src/index.ts:362-395`. Not wrapped. Bare `skill exclude` and `skill exclude list` both call `excludeList` (`src/index.ts:362-377`).

**Config resolution.** `resolveExcludeScope`: the workspace config if one is found, else `requireInit` (`src/exclude.ts:12-14`). Not initialized: `teamai is not initialized...` through `reportCommandError`, exit 1 (`src/config.ts:895`, `src/index.ts:91-96`).

| Command | Success output | Other output and exit | Where |
|---|---|---|---|
| `list` | `Excluded (N):` then each name (dim) | `Nothing is excluded. (pull syncs all role skills)`, exit 0 | `src/exclude.ts:36-49` (`:42`, `:47`) |
| `add <names...>` | `Excluded: <names>` then `Run \`teamai pull\` to remove them from local AI tools.` | `Already excluded.` exit 0 (`src/exclude.ts:64`); dry run: `[dry-run] Would exclude: ...`, no write (`src/exclude.ts:70`) | `src/exclude.ts:52-78` |
| `remove <names...>` | `Removed from exclude list: <names>` then `Run \`teamai pull\` to sync them again.` | `None of those were excluded.` exit 0 (`src/exclude.ts:86`); dry run: `[dry-run] Would remove from exclude list: ...` (`src/exclude.ts:92`) | `src/exclude.ts:80-103` |

**Writes.** The `excludedSkills` list in the config (user `~/.teamai/config.yaml` or the workspace config) via `saveLocalConfig` or `saveLocalConfigForScope` (`src/exclude.ts:18-22`). An empty list is stored as absent (`src/exclude.ts:97-99`). Then `state.lastPullRev = null` (`src/exclude.ts:29`), so the next pull is full. `excludedSkills` is read by MCP reconciliation (`src/mcp-reconcile.ts:1363`) and namespaced entries (`src/namespaced-entries.ts:490`).

**Options.** None beyond the global ones.

---

## 8. members

**Purpose.** List registered team members. Members live in `members/<username>.yaml` on the `teamai-reports` branch (or the default-branch clone for members registered before that).

**Registration.** `src/index.ts:398-415`. `members` with no subcommand calls `listMembers` (`src/index.ts:399-404`). Not wrapped in `reportNotInitialized`.

| Case | Output | Exit | Where |
|---|---|---|---|
| Members found | `Team members (N):` then `  username — Display Name (you)`; with `--verbose`, `    registered: <time>` | 0 | `src/members.ts:159-177` |
| None | `No team members registered` (info) | 0 | `src/members.ts:153` |
| Invalid member file | `Invalid member file: <file>` (warning) | 0 | `src/members.ts:179` |
| Reports checkout refused (another repo's, or old one in the way) | refusal already printed by the checkout code | 1 | `src/members.ts:122-128` |

**Writes.** Git mode: `git pull` in the team clone (`src/members.ts:134`, `pullRepo`). Reports mode: reads a reports worktree that the checkout code prepares (`src/members.ts:122`, `readableReportsWorktree`) It refreshes the checkout and creates it when missing, without publishing a missing branch (`src/utils/reports-branch.ts:105-116`, `refresh` with `pushIfCreated: false`), through `openWorktree` and `git worktree add` (`src/utils/branch-worktree.ts:240`, `:321`, `:329`, `:338`). The code comment says it "refreshed from origin" and "never publish[es] a missing reports branch" (`src/members.ts:110-113`). No config write.

**Options.** `--verbose` (global) adds `registered:` lines (`src/members.ts:176`).

---

## 9. roles

**Purpose.** Show and set the roles that decide which namespaces this machine syncs. The manifest (`manifest/roles.yaml`) is team-owned. Assignments for a member live in `manifest/members.yaml` (`src/role-assignments.ts:13`).

**Registration.** `src/index.ts:446-505`. Bare `roles` lists roles (`src/index.ts:446-453`).

### 9.1 Read-only: `roles`, `roles list`

- Output (non-JSON): `Roles manifest (version N):` with each role, then the caller's primary and additional roles, or `You hold no roles...` / `You have no role configured...` (`src/roles-cmd.ts:234-261`).
- `--json`: effective roles and `assignmentFile` (`src/roles-cmd.ts:217`). Printed even when the manifest cannot be read (comment at `src/roles-cmd.ts:214-215`).
- Manifest unreadable (non-JSON): the error line, then `Run \`teamai roles init\` to create a roles manifest.`, exit 1 (`src/roles-cmd.ts:227-229`).
- Writes: none (`dryRun: true` at `src/roles-cmd.ts:209`, comment at `src/roles-cmd.ts:208`).

### 9.2 `roles init` (admin)

- Pulls the team clone first, except on a dry run and in self mode (`src/roles-cmd.ts:36-37`).
- Refuses to overwrite: `Roles manifest already exists at ${manifestPath}` (warning), then asks; `Aborted. Existing manifest is unchanged.` (`src/roles-cmd.ts:48-52`).
- No roles: `No roles defined. Aborting.`, exit 1 (`src/roles-cmd.ts:115-116`).
- Success: `Manifest written to <repo>/manifest/roles.yaml` (`src/roles-cmd.ts:149`), then a PR branch with `[teamai] Initialize roles manifest with N role(s)` (`src/roles-cmd.ts:146`, `src/manifest-edit.ts:68-113`).
- Writes: `manifest/roles.yaml` in the checkout (`src/roles.ts:218`), then a branch and PR (section 9.6).

### 9.3 `roles set <primary>` (local)

| Case | Output | Exit | Where |
|---|---|---|---|
| Roles assigned by the team (`manifest/members.yaml`) | `Roles are assigned in manifest/members.yaml in the team repo. Yours: ... To change them, open a merge request against that file, or ask a code owner of manifest/ to.` | 1 | `src/roles-cmd.ts:278-280`, text at `src/roles-cmd.ts:197-201` |
| Manifest unreadable | error, then `Run \`teamai roles init\` to create a roles manifest first.` | 1 | `src/roles-cmd.ts:289-291` |
| Unknown primary role | `Unknown role "${primary}". Valid roles: ...` | 1 | `src/roles-cmd.ts:300-301` |
| Unknown `--add` role | `Unknown additional role "${id}". Valid roles: ...` | 1 | `src/roles-cmd.ts:311-312` |

**Writes.** The scope's config (`primaryRole`, `additionalRoles`, `resourceProfileVersion`) via `saveScopeSelection` (`src/roles-cmd.ts:333`, `src/scope-selection.ts:15-20`), then `state.lastPullRev = null` (`src/scope-selection.ts:22-27`).

**Options.** `--add <roles...>` (`src/index.ts:475`).

### 9.4 `roles add <id>` (admin)

- `--namespaces` required (`src/index.ts:483-486`). Missing: `At least one namespace is required. Use --namespaces common,hai`, exit 1 (`src/roles-cmd.ts:353-354`).
- Existing id: `Role "${id}" already exists. Use \`teamai roles update ${id}\` to modify it.`, exit 1 (`src/roles-cmd.ts:376-377`).
- Success: `Added role: <id> (namespaces: ...)` (`src/roles-cmd.ts:404`), then the manifest branch and PR with `[teamai] Add role "<id>"` (`src/roles-cmd.ts:406`).
- New role gets the same namespaces for `knowledge`, `skills` and `agents` (`src/roles-cmd.ts:382-388`).

### 9.5 `roles remove <id>` and `roles update <id>` (admin)

- `remove`: unknown id `Role "${id}" not found. Valid roles: ...` (`src/roles-cmd.ts:439-440`); last role `Cannot remove the last role. The manifest requires at least one role.` (`src/roles-cmd.ts:448-449`). Success `Removed role: <id>` then the warning `Members with primaryRole="<id>" will fall back to unfiltered sync on next pull.` (`src/roles-cmd.ts:466-467`).
- `update`: nothing to change `Nothing to update. Use --add-namespaces, --remove-namespaces, or --description.` (`src/roles-cmd.ts:495-496`); unknown id (`src/roles-cmd.ts:519-520`); removing every namespace `Cannot remove all namespaces. A role must have at least one namespace.` (`src/roles-cmd.ts:546-547`). Success `Updated role: <id> (namespaces: ...)` (`src/roles-cmd.ts:579`).

### 9.6 Manifest edits: shared path

`roles init/add/remove/update` and the `projects` manifest commands run through `runManifestEdit` (`src/manifest-edit.ts:30-64`):

- Real run: pulls the team clone (`src/manifest-edit.ts:37`), then runs the edit (`src/manifest-edit.ts:38`). Self mode runs the edit in a knowledge worktree (`src/manifest-edit.ts:51`).
- Dry run: a throwaway checkout of the default branch, no pull (`src/manifest-edit.ts:43-51`).
- Any error: printed, exit 1 (`src/manifest-edit.ts:53-64`, exit at `src/manifest-edit.ts:64`).
- `pushManifestChange` (`src/manifest-edit.ts:68-113`): branch from `unusedBranchName` (`src/manifest-edit.ts:76`), commit only `manifest/` (`src/manifest-edit.ts:79-80`). No changes: `No changes to push (manifest unchanged)` (`src/manifest-edit.ts:87`). Pushed: `Pushed branch <name>` (`src/manifest-edit.ts:92`), then a PR (`src/push.ts:436`). A provider that opens PRs but made none: exit 1 (`src/manifest-edit.ts:106`). Failure: `Push failed: ...`, exit 1 (`src/manifest-edit.ts:110-111`).

---

## 10. projects

**Purpose.** Choose which projects (from `manifest/projects.yaml`) this directory syncs, and maintain the manifest.

**Registration.** `src/index.ts:517-588`. Bare `projects` lists projects.

### 10.1 Read: `projects`, `projects list`

- Output: `Projects manifest (version N):` and each project (`src/projects-cmd.ts:68-83`), with the line `Contributes to: <destination>   --namespace accepts: ...` built at `src/projects-cmd.ts:56`, `Your active projects (this directory): ...` or `No active projects in this directory. Run \`teamai projects set <id>\` to set them.` (`src/projects-cmd.ts:89-91`), then the contribution target (`src/projects-cmd.ts:95`) and any workspace children (`src/projects-cmd.ts:103-111`).
- No manifest: `This team repo defines no projects (no manifest/projects.yaml).` and `Projects are optional — resources fall back to roles + shared learnings.` (`src/projects-cmd.ts:59-60`), exit 0.

### 10.2 `projects set [ids...]` (local)

| Case | Output | Exit | Where |
|---|---|---|---|
| No manifest | `This team repo defines no projects (no manifest/projects.yaml).` | 1 | `src/projects-cmd.ts:126-127` |
| Unknown id | `Unknown project "${id}". Valid projects: ...` | 1 | `src/projects-cmd.ts:137-138` |
| Set | `Active projects set to: ...` | 0 | `src/projects-cmd.ts:159` |

Writes: `projects` in the scope config via `saveScopeSelection` (`src/projects-cmd.ts:156`), and `lastPullRev` reset (`src/scope-selection.ts:24`). Overwrite semantics, not append (`src/projects-cmd.ts:144`). An unknown id returns at the first unknown one, before the save, so nothing is written (`src/projects-cmd.ts:135-141`).

### 10.3 `projects members <id>` (read)

- Git mode: `pullRepo` on the knowledge clone; a failure is ignored (`src/projects-cmd.ts:200`).
- Reports mode: reads the reports worktree; refusal exits 1 (`src/projects-cmd.ts:189-195`).
- Unknown project: `Project "${id}" is not defined in manifest/projects.yaml.` (warning, `src/projects-cmd.ts:206`).
- Output: `No members registered for project "${id}".` (`src/projects-cmd.ts:241`) or `Members of project "${id}" (N):` and names (`src/projects-cmd.ts:243-247`).

### 10.4 `projects add`, `update`, `remove` (admin)

All three run `runManifestEdit` and `pushManifestChange` (section 9.6). Refusals:

| Command | Condition | Message | Exit | Where |
|---|---|---|---|---|
| `add` | no namespace | `At least one namespace is required. Use --namespaces common,<id>` | 1 | `src/projects-cmd.ts:349-350` |
| `add` | exists | `Project "${id}" already exists. Use \`teamai projects update ${id}\` to modify it.` | 1 | `src/projects-cmd.ts:359-360` |
| `update` | nothing to change | `Nothing to update. Use --add-namespaces, --remove-namespaces, --name, or --description.` | 1 | `src/projects-cmd.ts:393-394` |
| `update` | removes every namespace | `Cannot remove every namespace from project "${id}". Use \`teamai projects remove ${id}\` to delete it.` | 1 | `src/projects-cmd.ts:421-422` |
| `remove` | unknown or no manifest | `unknownProjectMessage` or `This team repo defines no projects...` | 1 | `src/projects-cmd.ts:447-448` |

Success and writes: `saveProjectsManifest` (called at `src/projects-cmd.ts:328`, defined at `src/projects.ts:174`, writes the manifest file), `log.success(done)` (`src/projects-cmd.ts:329`), `pushManifestChange` (`src/projects-cmd.ts:332`). `remove` warns that directories with the project active will fall back to role-only filtering (`src/projects-cmd.ts:460`), and that the namespace content stays in the team repo (`src/projects-cmd.ts:461`).

Options: `--namespaces` (`src/index.ts:546-560`), `--add-namespaces`, `--remove-namespaces`, `--name`, `-d, --description` (`src/index.ts:548-562`).

---

## 11. tags

**Purpose.** Subscribe this machine to tags (so only tagged skills and rules sync), and set the tags on skills and rules in the team's `tags.yaml`.

**Registration.** `src/index.ts:590-660`. Bare `tags` lists tags (`src/index.ts:590-598`).

### 11.1 Read: `tags`, `tags list`

- No `tags.yaml`: `No tags.yaml found in team repo. Tags are not configured yet.` (info, exit 0; `src/tags.ts:70`).
- Unreadable `tags.yaml` (exists, does not parse): `tags.yaml in <repo> could not be read. Fix it in the team repo, then run the command again.`, exit 1 (`src/tags.ts:64-65`).
- Empty file: `tags.yaml exists but contains no tags.` (`src/tags.ts:78`).
- Subscriptions: `Your subscriptions: ...` or `You have no tag subscriptions (pulling all resources).` (`src/tags.ts:87-89`). Then a table of tags with subscribed marks (`src/tags.ts:92-109`).
- Read-only (`resolveTagsScope({ dryRun: true })`, `src/tags.ts:57`).

### 11.2 `tags subscribe <tags...>` and `tags unsubscribe <tags...>` (local)

Pull-side filter: `resolveDesiredSkills` (`src/resources/desired.ts:392`) reads `subscribedTags` (`:401`) when `usesMemberFilters` holds, and filters the delivered resources by those tags.

| Command | Success | Other | Exit | Where |
|---|---|---|---|---|
| `subscribe` | `Subscribed to: <tags>` | no tags given: `Please specify at least one tag. Example: teamai tags subscribe hai gpu` (exit 1, `src/tags.ts:121-122`); all already subscribed: `Already subscribed to all specified tags.` (exit 0, `src/tags.ts:140`); dry run `[dry-run] Would subscribe to: ...` (`src/tags.ts:146`) | 0 | `src/tags.ts:119-158` |
| `unsubscribe` | `Unsubscribed from: <tags>` | no tags given: `Please specify at least one tag. Example: teamai tags unsubscribe hai` (exit 1, `src/tags.ts:166-167`); none subscribed: `Not subscribed to any of the specified tags.` (exit 0, `src/tags.ts:185`); dry run (`src/tags.ts:191`) | 0 | `src/tags.ts:164-203` |

Writes: `subscribedTags` in the scope config via `saveTagsScopeConfig` (`src/tags.ts:33-38`, called at `src/tags.ts:156` and `src/tags.ts:201`), then `state.lastPullRev = null` (`src/tags.ts:44`), so the next pull is full.

### 11.3 `tags add <type> <name> <tags...>` and `tags remove <type> <name> <tags...>` (admin)

Scope: `resolveTagsScope` (`src/tags.ts:24-27`) uses the project config when one is detected, otherwise the user config from `requireInit`. The type check is `Type must be "skills" or "rules"` (console error, `process.exit(1)`) at `src/index.ts:638` for `tags add` and `:661` for `tags remove`.

- `type` must be `skills` or `rules` (per help text; `src/index.ts:625-647`).
- No tags given: `Please specify at least one tag. Example: teamai tags add skills hai-deploy hai infra` (exit 1, `src/tags.ts:217-218`); remove: `Please specify at least one tag to remove.` (exit 1, `src/tags.ts:271-272`).
- Unreadable `tags.yaml`: `tags.yaml in <repo> could not be read, so it was left unchanged. Fix it, then run the command again.` (add, exit 1, `src/tags.ts:232-233`); remove: `tags.yaml in <repo> could not be read, so nothing was removed. ...` (exit 1, `src/tags.ts:285-288`); missing file on remove: `No tags.yaml found in team repo.` (`src/tags.ts:286-287`, exit 1).
- Success: `Set <type>/<name> tags: ...` (`src/tags.ts:257`) or `Updated <type>/<name> tags: ...` or `(removed all)` (`src/tags.ts:324`).
- Dry run prints `[dry-run] Would set ...` or `[dry-run] Would update ...` (`src/tags.ts:251`, `src/tags.ts:318`).
- **Writes `tags.yaml` in the team clone and stops.** `saveTagsConfig` (`src/utils/tags.ts:113-121`) is called at `src/tags.ts:256` and `src/tags.ts:323`. Neither function calls a push, a commit or a PR. A later `teamai push` does not carry this file: it is not among the staged files (`src/push.ts:1064`, `src/utils/git.ts:1238`), and an uncommitted `tags.yaml` makes `pushCore` refuse the push (`src/push.ts:1844-1856`; exempt paths at `src/push.ts:629-650`).

---

## Not verified

- **Commander usage errors.** Exit code for unknown options and missing arguments is 1, tested with the bundled commander (the declared commander is not in this checkout: no `node_modules/commander`, no `exitOverride` or `CommanderError` in `src/`; `package.json:75`).
- **`init` self mode and HTTP mode, final lines.** Refusals are in section 2.4. The last success lines after `src/init.ts:1855` and `src/init.ts:1181` were not traced.
- **Pull with no config.** No error path was found in `src/pull.ts` (it does not call `requireInit`; grep finds none). `pull()` (`src/pull.ts:3777`) loads optional configs with `detectProjectConfig` (`src/pull.ts:3922`) and `loadLocalConfigForScope` (`src/pull.ts:4005`); the null branches were not traced. Expected: exit 0, no output. Not run.
- **Tool-adapter writes.** Pull and init call adapters (rules, hooks, agents, skills, MCP). Only the call sites in `src/` were read; per-tool files in `packages/tool-*` were not.
- **Reports-branch worktree.** The paths and on-disk effects of `readableReportsWorktree` and `updateReports` (`src/utils/reports-branch.ts`) were not read.
- **Push pending-push records.** The shape of `pendingPushes` in `state.json` and its reconcile step (`src/push.ts:2181`, `src/push.ts:2989`) were not read in full.
- **`push --carried` mechanism.** Only the help text (`src/index.ts:251-253`) was read.
- **`list --reveal` rendering.** The masked and plaintext rendering was not read (only the warning at `src/status.ts:491`).
- **`status --all` partition detail.** Only the listing (`src/status.ts:245-323`) was read; flags for stale or orphan partitions were not traced.
- **Whether `tags.yaml` edits reach the remote.** See section 11.3. Not verified.
- **No command was executed.** Everything above comes from source reading at the commit named at the top.
