# 18. CLI Behaviour: Remaining Commands, Machine Maintenance, MCP and Hooks
<!-- search-anchor: CLI Behaviour: Remaining Commands, Machine Maintenance, MCP and Hooks, src/index.ts, src/uninstall.ts, src/env-commands.ts, src/source.ts, src/remove.ts, src/local-agent.ts, src/hooks-cmd.ts, src/update.ts, src/types.ts, teamai.yaml, postInit, preInit, removeItem, usesBranchWorktree, post-tool-use, bind-project, track-slash, todowrite-hint, mr-hint, contribute-check, prePull, postPull -->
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



Behaviour reference for groups 6 to 9 of [16_CLI_Command_Reference.md](16_CLI_Command_Reference.md). File 16 lists names and options only. This file records what each command prints, its exit codes, its refusals, and what it writes.

- Code: `teamai-cli` at `56fabd9e8e7493efc140133ed095131e6ef26f8f`, read only. Paths are relative to the repository root.
- Citations are `file:line`. A range names the block that holds the cited text.
- `~` is the member home: `getUserHome()` returns the install override or `memberHome()`, which reads `HOME`, then `USERPROFILE`, then `os.homedir()` (`packages/shared/src/home.ts:42-44`, `:62-65`). `~/.teamai` is `getTeamaiHomeDir()` (`src/types.ts:1975-1977`).
- A claim I could not trace, or a branch I did not read in full, says so in place. The last section lists them.

## Conventions

- **Exit codes.** A command sets `process.exitCode`. An error that escapes the action is logged and sets exit 1 (`src/index.ts:91-97`, attached at `:2728`). Exit 2 appears only where a command sets it.
- **Prompts.** `isInteractive()` needs a TTY, and `CI` and `TEAMAI_NONINTERACTIVE` unset (`src/utils/prompt.ts:27-31`). `askConfirmation` returns its default, `false`, when not interactive (`src/utils/prompt.ts:178-184`). A confirmation in a script therefore prints `Cancelled` and exits 0 unless `--force` is given.
- **Not initialised.** `autoDetectInit` throws `teamai is not initialized. Run \`teamai init\` first.` (`src/config.ts:895`), which exits 1.
- **Read-only HTTP team repo.** `assertNotReadOnly` throws for `repo.kind === 'http'` (`src/read-only.ts:10-14`).

## Summary

| Command | Purpose | Exit 0 means | Exit 1 (or other) means | Main writes |
|---|---|---|---|---|
| `remove` | Remove team resources from the team repo and local tools | Removal branch pushed; cancelled; some names not found | Refusals; nothing removed; no PR where one is required | Team clone files; push branch and PR; tool skill copies; `state.json` |
| `packages`, `packages install` | Install declared npm packages and Claude plugins | Installed, or nothing declared | Bad flags, read-only repo, invalid manifest | `teamai.yaml` (with a target); `teamai.lock`; installs |
| `script run` | Run a team script | Script exited 0 | Script's exit code passed through; refusals exit 1 | Script's own writes; MCP sync after `postInit` |
| `env`, `env list` | List team variables and secrets | Listed | Not initialised; unreadable config | None |
| `env add`, `env remove` | Edit team `env` files in the team clone | Edited (then `teamai push`) | Invalid key, no value, refresh failure | Team clone `env/*.yaml` |
| `env set`, `env unset` | This member's own value on this machine | Stored or removed | Invalid key, undeclared key, unusable store | `~/.teamai/secrets/…json`, mode 0600 |
| `env exec -- <cmd>` | Run a command with team env | Child's exit code | 2 usage; 127 cannot start | None |
| `source`, `source list` | List git and HTTP sources | Listed | Unreadable config | None |
| `source add` | Add a git source | Added to `teamai.yaml` | Duplicate, inaccessible repo | Team clone `teamai.yaml`; source cache |
| `source remove` | Remove a source and its skills | Removed, or refused with a warning | Not found; detached clone | `teamai.yaml`; installed copies; installation record |
| `source add-http` | Add the HTTP source bypass | Added | Invalid endpoint; HTTP main repo | Local-agent `config.json`; `~/.teamai/token`; tool hooks |
| `source remove-http` | Remove the HTTP source | Removed, or nothing configured | Incomplete teardown | Local-agent state; installed resources |
| `source browse` | List a source's public skills | Listed | Not configured; inaccessible | Source cache |
| `doctor` | Diagnose configuration | All checks passed | Some checks failed; not initialised | None without `--fix` |
| `doctor --fix` | Also remove leftovers | As above | As above | Lock files; run leftovers; hook entries in HOME |
| `update`, `update --check` | Check for and install a newer teamai | Updated, current, skipped, or check only | Install outcome `failed` | `state.json`; global npm tree; `installations.json` |
| `uninstall` | Remove teamai from this machine or workspace | Removed, nothing to remove, or cancelled | 2 unknown `--agent`; 1 refusal or incomplete | Tool artifacts; `~/.teamai` (kept parts listed) |
| `stats` | Usage and session statistics | Shown | Thrown error | None in dry run |
| `webhook list`, `webhook test` | List endpoints; send a test event | Listed; all accepted | 1 if any endpoint fails (test) | HTTP POST only |
| `bind-project` | Enroll a workspace in HTTP local-agent sync | Enrolled or bound (including no project bound) | 1 if the local agent is not initialised | Local-agent `config.json` |
| `mcp list` | Show team MCP servers | Listed | 1 if entries do not resolve | None |
| `mcp inject` | Write team MCP servers into tool configs | Updated or current | 1 if unresolved or unparsed | Tool MCP configs; managed-MCP record |
| `mcp remove` | Remove teamai-managed MCP servers | Removed or nothing to remove | 1 if a config does not parse | Same files as `inject` |
| `hooks list` | Show hook status | Listed | Thrown error | None |
| `hooks inject` | Install hooks in tool settings | Injected | 1 if reconcile is not ok | Tool settings; adapter files; Codex trust |
| `hooks remove` | Remove hooks from tool settings | Removed | 1 if hooks are left | Tool settings; adapter files |
| `hook-dispatch` (hidden) | Run every teamai handler for one event | 0 except the team-hook branch | Team-hook CodeBuddy failure: 1 | Handler effects; detached child |
| `track`, `track-slash` (hidden) | Record usage | 0 | Thrown error | `usage.jsonl` |
| `todowrite-hint`, `mr-hint`, `contribute-check` (hidden) | Hook hints | 0 | Thrown error | Hint and contribute state |

---

## 6. remove, packages, script, env, source

### `teamai remove <type> <names...>`

**Purpose.** Remove named skills, rules, agents or MCP servers from the team repo and every local tool, through a branch and a pull request.

**Registration.** `src/index.ts:417-421` (`--force`, `--role`, `--project`). Entry `src/remove.ts:16-82`; core `src/remove.ts:93-399`.

**Success output.**
- `<name> was published as <ns>/<name>` when a placement record resolves a bare name (`src/remove.ts:180`).
- `Not found (skipping): <names>`, a warning, when some names are missing (`src/remove.ts:240`).
- `Will remove N <type>:`, then `  - <name>` lines, then `From: team repo + all local AI tool directories` (`src/remove.ts:267-274`).
- Dry run: `Dry run — no changes made` (`src/remove.ts:277-278`).
- Without `--force`: `Are you sure? [y/N] ` (`src/remove.ts:287`). Declined or no TTY: `Cancelled` (`src/remove.ts:290`).
- `No changes to push` (`src/remove.ts:353`) or `Removed N <type> from M location(s)` (`src/remove.ts:355`).

**Exit codes.**
- 0: PR opened; `No changes to push`; some names not found while one was found (`src/remove.ts:240`, no code set); cancelled (`src/remove.ts:290-291`); dry run (`src/remove.ts:277-278`).
- 1: unsupported type (`src/remove.ts:24-25`); no names (`src/remove.ts:31-32`); `--role`/`--project` on a non-MCP type (`src/remove.ts:38-39`); no match (`src/remove.ts:253-260`); ambiguous name (`src/remove.ts:246-247`); nothing removed (`src/remove.ts:320-322`); git push failed (`src/remove.ts:375-376`); pushed with no PR where the provider opens PRs (`src/remove.ts:369`); detached clone or dirty preview (`src/remove.ts:65-75`).

**Refusals.**
- `Unsupported resource type: <type>. Supported types: skills, rules, agents, mcp` (`src/remove.ts:24`).
- `The team repo could not be refreshed (…) … Nothing was removed.` (`src/remove.ts:85-90`), raised when `pullRepo` fails (`src/remove.ts:108-110`) by `refuseUnrefreshedRemoval` (`src/remove.ts:84`), which sets exit 1 (`:90`).
- `Could not bring this machine's placement records up to date (…) … Nothing was removed.` (`src/remove.ts:133-137`).
- `"<name>" names agents in several places (…)`, then `Nothing was removed.` (`src/remove.ts:213-216`, `:246`).
- MCP: `Cannot tell which MCP file defines …` (`src/remove.ts:453-456`); `MCP server "<name>" is not defined at the root of mcp/ but in several namespaces` (`src/remove.ts:462-465`).
- `No matching resources found to remove`, then the available names (`src/remove.ts:253-258`).
- Read-only HTTP repo: thrown at `src/remove.ts:46`.

**Writes.**
- Team clone: `removeItem` deletes the team source. Skills: `<repo>/skills/[<namespace>/]<name>` or `<name>.md` (`src/resources/skills.ts:1566-1576`). Rules, agents, MCP: `removeItem` at `src/resources/rules.ts:666`, `src/resources/agents.ts:1118`, `src/resources/mcp.ts:414`. Rules: `rules/<name>.md` at the team root, with namespace copies under `rules/<ns>/` (`rules.ts:670`, `:662-664`). Agents: the `agents/` root, with `<ns>/` copies (`agents.ts:1121`, `:1115-1116`). MCP: `mcp/<ns>/mcp.yaml` for a namespaced server, the root file for a bare name (`mcp.ts:409-410`).
- Tool directories: teamai's copy in each tool's skills directory (`src/resources/skills.ts:1598-1600`). Per-tool paths are outside this note: the code reads the directories from `locate(tool, 'skills', install)` and `writesOf(where)` (`skills.ts:1595`, `:1600`), and the per-tool values sit in each tool's `TOOLS` entry (`src/tools.ts:67`). I did not enumerate them tool by tool.
- Marketplace file refreshed after a skill removal (`src/remove.ts:307-311`).
- Git: a new branch (`src/remove.ts:330`), commit `[teamai] Remove N <type>: … by <username>` (`src/remove.ts:336`), staging `<type>/`, `rules/`, `.codebuddy-plugin/` (`src/remove.ts:338-345`), PR or MR (`src/remove.ts:358`), then `checkoutMaster` (`src/remove.ts:372`). Nothing lands on the default branch.
- State: `pushedSkills` and `pushedRules` lose the names and the state is saved (`src/remove.ts:382-398`). Placement records are kept until the PR merges (`src/remove.ts:392-396`). Placement records are reconciled and saved first (`src/remove.ts:126-131`).
- Self mode without a dry run runs the removal body in `withKnowledgeWorktree`; a dry run of any mode runs it in `withDefaultBranchPreview` (`src/remove.ts:53-60`).
- Self mode and dry run work in a knowledge worktree or preview checkout (`src/remove.ts:52-60`). A dry run of any mode uses a preview checkout in the OS temp dir, `teamai-preview-*` (`remove.ts:57-58`; `src/utils/reports-branch.ts:494`). A non-dry-run self-mode removal uses a knowledge worktree at `<repo.localPath>/knowledge-wt` (`remove.ts:59-60`; `reports-branch.ts:307-308`; `KNOWLEDGE_WORKTREE_DIRNAME = 'knowledge-wt'`, `src/types.ts:3808`).

**Options.**
- `--force` skips the prompt (`src/index.ts:419`; `src/remove.ts:286`).
- `--role <ns>`, `--project <id>`: MCP only, choose the namespace file (`src/index.ts:420-421`; `src/remove.ts:421-444`).
- Agents and MCP can be named `<ns>/<name>` (`src/remove.ts:155-157`). A bare agent name that matches several namespaces is refused (`src/remove.ts:209-216`).

### `teamai packages [target]`, `teamai packages install [target]`

**Purpose.** Install the npm packages and Claude plugins that `teamai.yaml` declares. With a target, declare it first.

**Registration.** `src/pkg/register-command.ts:41`, `:50`. Options `-g/--global`, `--registry`, `--npm`, `--claude` (`src/pkg/register-command.ts:9-13`).

**Success output.**
- With a target: `Declared <target> in teamai.yaml (<ecosystem>)` (`src/pkg/commands.ts:316`), then `TeamAI packages installed; wrote teamai.lock` (`src/pkg/commands.ts:320`).
- Nothing declared: `No packages are declared in teamai.yaml` (`src/pkg/commands.ts:243`), exit 0, no lock written.
- Dry run: `Dry run — no manifest or lockfile changes made` (`src/pkg/commands.ts:309`).

**Exit codes.** 0 on success. 1 on a thrown refusal (`src/index.ts:2728`).

**Refusals.** `--npm and --claude are mutually exclusive` (`src/pkg/commands.ts:228`); `--global and --registry only apply to npm package targets` (`src/pkg/commands.ts:232`); `--global, --registry, --npm, and --claude require a package target` (`src/pkg/commands.ts:236`); read-only repo with a target (`src/pkg/commands.ts:239`); invalid manifest (`src/pkg/commands.ts:248`).

**Writes.**
- `teamai.yaml` in the team clone, only with a target (`src/pkg/commands.ts:315`; `src/pkg/manifest.ts:137-161`).
- `teamai.lock` in the package lock directory (`src/pkg/commands.ts:319`). The name is `src/pkg/manifest.ts:22`; the path is `src/pkg/manifest.ts:28-30`; the directory is the data home, or a legacy project directory tracked by git (`src/pkg/manifest.ts:44-58`).
- npm and Claude plugin installs through `NpmAdapter` and `ClaudePluginAdapter` (`src/pkg/commands.ts:283-304`). Install locations: npm runs in `context.cwd` (`src/pkg/adapters/npm.ts:264-266`), with `--global` for global specs (`npm.ts:243`); Claude runs its `claude plugin` commands with `cwd: context.cwd` (`src/pkg/adapters/claude-plugin.ts:278`, `:297`). The directories written are chosen by npm and the Claude CLI, not by this repo. The dry-run flag is in the install context (`src/pkg/commands.ts:252-257`). Adapter handling on dry run: npm logs `[dry-run] Would run` and returns the local snapshot without executing (`npm.ts:249-256`); Claude logs the same and returns an empty section (`claude-plugin.ts:202-223`).

### `teamai script` and `teamai script run <event>`

**Purpose.** Run the script the team declares under `scripts.<event>`. Members use `run` to repeat one, or to run `postInit` after a non-interactive init skipped it (`src/script-commands.ts:1-5`).

**Registration.** `src/index.ts:787` (`script`, no action); `:791` (`run <event>`).

**Events.** `preInit`, `postInit`, `prePull`, `postPull`, `postDeploy` (`src/team-scripts.ts:38`). `preInit` and `postInit` read the terminal (`src/team-scripts.ts:42`, `:49-51`).

**Success output.** None on exit 0 (`src/script-commands.ts:68`). `postInit` then syncs MCP (`src/script-commands.ts:66`).

**Messages and exit codes.**
- `Unknown script "<event>". Expected one of: …`, exit 1 (`src/script-commands.ts:16-19`).
- `No teamai config here. Run \`teamai init\` first.`, exit 1 (`src/script-commands.ts:26-27`).
- `This team does not declare scripts.<event>.`, exit 1 (`src/script-commands.ts:36-37`).
- `scripts.<event> reads from the terminal. …`, exit 1, for `preInit` and `postInit` without a TTY (`src/script-commands.ts:42-44`).
- `scripts.<event> was not found: …` or `… was not run because its path leaves the team repo.`, exit 1 (`src/script-commands.ts:55-61`).
- `scripts.<event> did not run.` or `… is still running. This command stopped waiting.`, exit 1 when the code is null (`src/script-commands.ts:70-77`).
- `scripts.<event> exited <code>.`, and the process exits with that code (`src/script-commands.ts:81-82`).

**Writes.** None by teamai. The script runs under `process.execPath` (`src/team-scripts.ts:247`) with `TEAMAI_SCRIPT_TIMEOUT_SEC` set (`src/team-scripts.ts:151-152`). The `postDeploy` budget is 15 s (`src/team-scripts.ts:36`). `prePull` and `postPull` use `POST_PULL_BUDGET_SEC` = 90 s (`src/team-scripts.ts:150`; `src/post-pull.ts:48`). `preInit` and `postInit` are prompted and have no budget (`src/team-scripts.ts:42`, `:269-282`).

**Options.** None.

**Bare `teamai script`.** No action is registered (`src/index.ts:787-789`), so commander shows help. A group with no action exits 1 after showing help, in a test with the commander bundled in the local VS Code install. Commander 12 is declared (`package.json:75`) but not installed in this checkout (no `node_modules`), and `src/index.ts` sets no `exitOverride` or `configureOutput`. The exit code therefore comes from commander's own source, which is not in this repo.

### `teamai env`, `teamai env list`

**Purpose.** List team variables and declared secrets. The bare `env` runs the same listing (`src/index.ts:799-801`).

**Options.** `--reveal` prints variable values in plaintext (`src/index.ts:801`).

**Success output.**
- `No env variables defined` (`src/env-commands.ts:55`).
- Per variable: `  NAME=<value>  <source>  <origin>`, the value masked unless `--reveal` (`src/env-listing.ts:99`).
- With `--reveal`: `[warn] Env values will be shown in plaintext` on stderr (`src/env-commands.ts:60`).
- `Team secrets (N):`, then `  <name>  <state>  (<origin>)`. Secret values are never printed, only the state (`src/env-listing.ts:111-115`).

**Masking.** Values of four or more characters show their first two characters, then `****`. Shorter values show `****` (`maskEnvValue`, `src/resources/env.ts:147-151`).

**Exit codes.** 0 when listed. 1 when the scope cannot be chosen: an unreadable project config (`Cannot tell which team this directory belongs to: …`, `src/env-commands.ts:270`) or not initialised (`src/env-commands.ts:284`). Read only (`src/env-commands.ts:36`).

### `teamai env add <key> [value]`

**Purpose.** Add or update a team variable in `env.yaml`, or declare a secret (`--secret`) in `secrets.yaml`. Changes stay in the team clone until `teamai push`.

**Options.** `-d/--description`, `--secret`, `--url <url>`, `--role <ns>`, `--project <id>` (`src/index.ts:819-832`).

**Success output.**
- Variable: `Added env variable<where>: <key>=<value>` or `Updated env variable…` (`src/env-commands.ts:551-552`), then `Run \`teamai push\` to sync to team repo.` (`src/env-commands.ts:553`). The line includes the value of the variable. Variables are not secrets, but the value is printed.
- Secret: `Declared secret<where>: <key>` or `Updated secret…` (`src/env-commands.ts:609-610`).
- Dry run: `[dry-run] Would add/update env variable…` (`src/env-commands.ts:543`); `[dry-run] Would update/declare secret…` (`src/env-commands.ts:603`).

**Exit codes.** 0 on success and dry run. 1 on each refusal, through `fail()` (`src/env-commands.ts:414-417`).

**Refusals.**
- `Invalid env variable name "<key>": use letters, digits and underscores…` (`src/env-commands.ts:410-412`, used at `:424-430`). Keys must be shell identifiers because `env.sh` exports them.
- `A secret has no value in the team repo, so --secret takes none.` (`src/env-commands.ts:439-442`).
- `--url says where a member gets a secret's value, so it needs --secret.` (`src/env-commands.ts:445-448`).
- `No value for "<key>"…` (`src/env-commands.ts:450-455`).
- Refresh of the team repo fails for a project-scoped add: `The team repo could not be refreshed (…) … Nothing was changed.` (`src/env-commands.ts:773`, via `src/env-commands.ts:758-772`). Without a project the failure is a warning and the add continues (`src/env-commands.ts:766`).
- Detached team clone: exit 1 (`src/env-commands.ts:758-760`).

**Writes.** `env/env.yaml` or `env/<ns>/env.yaml` in the team clone, through `envHandler.writeEnvYaml` (`src/env-commands.ts:549`). The entry that is stored is built by `secretInput` (`src/env-commands.ts:383`) from `--from-env`, piped stdin or the hidden prompt. An unparseable `env.yaml` fails with exit 1 and writes nothing (`src/env-commands.ts:785-792`). Secrets go to `env/secrets.yaml` or its namespace copy (`src/env-commands.ts:560-618`). Nothing is pushed.

### `teamai env remove <key>`

**Purpose.** Remove a team variable, or a declared secret, from the team clone.

**Options.** `--secret` (declared secret only), `--role <ns>`, `--project <id>` (`src/index.ts:834-844`).

**Success output.** `Removed env variable<where>: <key>` (`src/env-commands.ts:672`) or `Removed secret<where>: <key>` (`src/env-commands.ts:704`), then the push hint (`src/env-commands.ts:673`, `:705`).

**Refusals (exit 1).** `No env variables defined (<path> not found)` (`src/env-commands.ts:649`); `Env variable "<key>" not found<where>` (`src/env-commands.ts:660`).

**Writes.** The team clone's `env.yaml` (`src/env-commands.ts:670`) or `secrets.yaml` (`src/env-commands.ts:681-705`). Nothing is pushed.

### `teamai env set <key>`

**Purpose.** Store this member's value for a secret the team declares, or for a variable the team sets, on this machine. Team scope by default; `--global` covers every team on the machine.

**Options.** `--stdin` (piped value), `--from-env <VAR>` (store a reference, read each time, no copy), `--global` (`src/index.ts:845-856`).

**Where values go.**
- Team scope: `~/.teamai/secrets/teams/<sha256 of the repo identity>.json` (`src/secret-store.ts:63-71`).
- Global: `~/.teamai/secrets/machine.json` (`src/secret-store.ts:145-147`).
- Mode 0600 on every write (`src/secret-store.ts:196-197`).
- Each entry is a literal value or a variable reference, with a `kind` (`src/secret-store.ts:8-20`).

**Value input.** `--from-env` needs no prompt (`src/env-commands.ts:387`). `--stdin` needs a pipe; on a terminal it refuses (`src/env-commands.ts:390`). Otherwise a hidden prompt (`src/env-commands.ts:383-408`; `src/utils/prompt.ts:109-112`). With no terminal: `Cannot prompt for <key> without a terminal. …` (`src/env-commands.ts:404`).

**Success output.**
- `Set <key> for this team (<file>).` (`src/env-commands.ts:182`); for a reference, `<key> now reads <VAR> from your environment …` (`src/env-commands.ts:178`), with a warning when `<VAR>` is unset (`src/env-commands.ts:180`).
- No team scope with `--global`: `No teamai scope here, so no team declares <key> yet.` (`src/env-commands.ts:193`).
- Dry run: `[dry-run] Would set <key> … in <file>` (`src/env-commands.ts:160`).

**Refusals (exit 1, nothing changed).**
- `Pass either --stdin or --from-env, not both.` (`src/env-commands.ts:93`).
- Key not declared with `--global`: `… is not a secret this directory's team declares …` (`src/env-commands.ts:122`).
- Key neither secret nor variable: `… is neither a secret nor an env variable this directory's team declares …` (`src/env-commands.ts:143`).
- Team config unreadable for this check: `Cannot tell whether <key> is a secret …` (`src/env-commands.ts:111`, `:133`).
- Store unusable: `<reason> Nothing was changed.` (`src/env-commands.ts:157`).

**Follow-up.** A value change in team scope prints a pull hint for MCP, and for variables `env.sh` (`src/env-commands.ts:325-338`). Set text: `Run \`teamai pull\` to update MCP servers and env.sh.` for a variable, `... update MCP servers.` otherwise (`env-commands.ts:187-189`). If MCP was reconciled, only the env.sh line prints, `Run \`teamai pull\` to update env.sh.` (`:335`); otherwise the caller's pull line prints (`:330`).

### `teamai env unset <key>`

**Purpose.** Remove this member's stored value for a key.

**Options.** `--global` (`src/index.ts:859`).

**Success output.** `Removed <key>'s <value> (<file>).` (`src/env-commands.ts:237`). Nothing stored: `<key> has no <value>. Nothing was changed.` (`src/env-commands.ts:206`). Dry run: `[dry-run] Would remove …` (`src/env-commands.ts:215`).

**Exit codes.** 0 on success, unchanged, or dry run. 1 on an invalid key or a store that cannot be updated (`src/env-commands.ts:198-226`).

**Writes.** The same store file as `env set` (`src/env-commands.ts:209-236`), rewritten with mode 0600 (`src/secret-store.ts:196-197`).

### `teamai env exec -- <command>`

**Purpose.** Run a command with this directory's team variables and secrets in its environment. teamai prints nothing itself.

**Exit codes.**
- The child's exit code (`src/env-exec.ts:127-134`). A signal gives `128 + signal number` (`src/env-exec.ts:134`), and teamai then re-raises the signal to itself (`src/env-exec.ts:136`) except for SIGPIPE and SIGUSR1.
- 2 when `--` is missing or a word before it is not a flag (`src/env-exec.ts:92-96`), or when no command follows (`src/env-exec.ts:100-104`, message `No command to run. Usage: teamai env exec -- <command> [args...]`, printed by `envExec`). The words after `exec` come from `process.argv` after `exec` (`src/index.ts:872-874`), not from a Commander argument, because Commander drops them.
- 127 when the command cannot start (`src/env-exec.ts:375-376`, `:400-401`).

**Environment.** `commandEnvironment` resolves the scope from the working directory (`src/env-exec.ts:148-173`). With no scope, or an unreadable project config, it warns and runs with the inherited environment (`src/env-exec.ts:166-170`). A teamai-exported value from `env.sh` is removed in that case (`src/env-exec.ts:157`, `:168`).

**Dry run.** `[dry-run] Would run <file> with this directory's team env`, exit 0 (`src/env-exec.ts:106-110`).

**Writes.** None. Stdio is inherited (`src/env-exec.ts:372`).

### `teamai source`, `teamai source list`

**Purpose.** List git cross-team sources and the HTTP source, if any (`src/index.ts:673-680`).

**Success output.** `Git cross-team sources (N):`, then per source `  <name> (synced)` or `(not yet synced)` and its repo URL (`src/source.ts:718-727`). HTTP: `HTTP source (report/sync/ack):`, the endpoint, resource counts and bound projects (`src/source.ts:730-739`). None configured: `No sources configured. Use \`teamai source add <url>\` …`, exit 0 (`src/source.ts:712-715`).

**Exit codes.** 0. An unreadable config is rethrown, exit 1 (`src/source.ts:698-707`).

**Writes.** None. The config is read in dry-run mode (`src/source.ts:700`).

### `teamai source add <repo> [--name <name>]`

**Purpose.** Add a git repo as a cross-team source. The change reaches the team after `teamai push`.

**Options.** `--name`; otherwise the name comes from the URL (`src/index.ts:681-689`, `src/source.ts:466`).

**Success output.** `Added source "<name>" (<repo>)` (`src/source.ts:544`), then `Run \`teamai push\` to share this change with your team.` (`src/source.ts:545`). Possible warnings about a source that shares nothing (`src/source.ts:518-520`).

**Exit codes.** 0 on success and dry run (`src/source.ts:497-500`). 1 on each refusal, through `refuse()` (`src/source.ts:92-95`), and on a detached team clone (`src/source.ts:77-89`).

**Refusals.**
- `Could not derive source name from URL. Use --name to specify one.` (`src/source.ts:469`).
- `Invalid source name "<name>": …` (`src/source.ts:477`).
- `Source "<name>" already exists. Use a different name or remove it first.` (`src/source.ts:486`).
- `Source repo "<url>" already configured (as "<name>").` (`src/source.ts:492`).
- `Could not access the source repo. Check the URL and your git credentials.` (`src/source.ts:504-507`). The repo is cloned to test access.
- `Could not read teamai.yaml` (`src/source.ts:527`); a `teamai.yaml` whose `sources` is not a list (`src/source.ts:536`).

**Writes.**
- Team clone `teamai.yaml`: `{name, repo}` appended and the file rewritten with `YAML.stringify` (`src/source.ts:541-542`).
- Source cache `~/.teamai/source-repos/<sha256 of the URL>/repo` (`src/source.ts:119-125`, `:421-440`), with `last-pull.json` (`src/source.ts:370-374`).
- Lock `~/.teamai/.source-lifecycle-lock` (`src/source.ts:58-60`, `:62-67`).

### `teamai source remove <name>`

**Purpose.** Remove a source from `teamai.yaml` and remove this scope's installed copies of its skills.

**Success output.** `Removed source "<name>"` (`src/source.ts:684`), then the push hint when the subscription was removed (`src/source.ts:686`).

**Exit codes.**
- 0: removed; dry run (`src/source.ts:632-634`); and two refusals that only warn and set no exit code: unrecorded destinations (`src/source.ts:574-577`) and ambiguous ownership (`src/source.ts:580-585`). Both remove nothing.
- 1: `Source "<name>" not found. Run \`teamai source list\` …` when there is neither a config entry nor a record (`src/source.ts:568-571`); detached clone (`src/source.ts:554`); malformed `teamai.yaml` (`src/source.ts:644-654`).

**Behaviour.**
- The subscription is removed only when the installation belongs to the source's current repository (`src/source.ts:590`). Otherwise the config stays, with `Keeping source "<name>" configuration: this installation does not belong to its current repository.` (`src/source.ts:592-594`).
- Skills that overlap team, builtin or nested source content are retained with a warning (`src/source.ts:612-618`, `:676-678`).

**Writes.**
- `teamai.yaml`: the entry is filtered out (`src/source.ts:638-660`).
- Installed skill copies in tool directories, from the installation record (`src/source.ts:604-630`, removed at `:663`).
- The installation record is rewritten with retained paths, or deleted (`src/source.ts:666-682`). Path `~/.teamai/sources/<name>/installations/<sha256>.json` (`src/source.ts:149-156`).

### `teamai source add-http <endpoint>`

**Purpose.** Add a personal HTTP source (report, sync and acknowledge) beside a git main repo, through the local-agent bypass (`src/source.ts:742-750`).

**Options.** `--token <key>` (see Secrets), `--replace-token` (needs `--token`, `src/local-agent.ts:6984-6989`), `--agent <name>` (hooks for that tool only), `--force` (`src/index.ts:700-711`).

**Success output.** `HTTP source added (<endpoint>).` (`src/source.ts:801`), then `It will report/sync on the next AI session in each workspace where \`teamai bind-project\` ran once …` (`src/source.ts:802`). The local-agent init also prints `HTTP local agent initialized at <path>` and a bind-project hint (`src/local-agent.ts:7030-7031`).

**Exit codes.** 0 on success and dry run. 1 on refusals, and when the local-agent init throws.

**Refusals.**
- `Endpoint is required. Usage: teamai source add-http <endpoint> --token <key>` (`src/source.ts:758`).
- A non-http(s) endpoint: the message from `assertHttpEndpoint` (`src/source.ts:765-773`; `src/local-agent.ts:588`).
- `Your main team repo is already an HTTP backend …` (`src/source.ts:781-784`).
- `--replace-token requires --token <key>.` (`src/local-agent.ts:6989`).
- `An access token works for one agent only. Re-run with --agent <tool> …` (`src/local-agent.ts:7095-7098`).
- `The HTTP local agent is busy. …` (`src/local-agent.ts:7043`).

**Behaviour to know.**
- The call passes `force: true` (`src/source.ts:800`). The check `HTTP local agent is already initialized. Re-run with --force to overwrite.` (`src/local-agent.ts:7088-7090`) is therefore skipped. An existing endpoint is replaced by a different one without `--force`. The guard `assertNoLocalAgentReplacement` is called by `init --http` (`src/init.ts:965`), not here.
- Replacing an endpoint first removes the old endpoint's A2A plugins (`src/local-agent.ts:7169-7170`).

**Writes.**
- Local-agent `config.json` at `~/.teamai/local-agent/config.json` (`src/local-agent.ts:152`, `:541-543`). It holds the endpoint, the shared credential and the per-agent credentials (`src/local-agent.ts:7160-7162`), written at `:7183`. Mode 0600 by default, or the existing mode (`src/utils/fs.ts:392-415`, `:402-406`).
- Token file `~/.teamai/token`, mode 0600, written when a token is given (`src/local-agent.ts:6854-6857`, `:7185-7186`; path `src/types.ts:2014-2016`).
- Tool hook settings for the selected tools (`src/local-agent.ts:7023-7027`). Paths come from `scopedToolPaths(teamConfig, { scope: 'user', toolRoots })` (`src/types.ts:3717-3735`), which rebases each tool's user-scope paths onto the member's tool roots (`types.ts:3726`).
- Lock `~/.teamai/.local-agent-sync-lock` (`src/local-agent.ts:513-515`, `:7043`).

### `teamai source remove-http`

**Purpose.** Uninstall what the HTTP source installed, then clear its config.

**Success output.** `HTTP source removed (resources uninstalled, config cleared).` (`src/local-agent.ts:7680`). Nothing configured: `No HTTP source configured — nothing to remove.`, exit 0 (`src/local-agent.ts:7364-7367`).

**Exit codes.**
- 1: the lock is not acquired: `Could not lock HTTP source state at <path>; nothing was removed.` (`src/local-agent.ts:7392-7394`).
- 1: removal incomplete, `HTTP source disabled, but removal is incomplete: kept the record of … Fix the files named above, then run \`teamai source remove-http\` again.` (`src/local-agent.ts:7673-7677`).

**Behaviour.**
- Every resource the manifest records (skills, rules, CLAUDE.md blocks, across scopes) is uninstalled (`src/local-agent.ts:7496-7508`, with failures logged at `:7508`).
- Plugin teardown, OpenClaw and Hermes hooks, git exclude blocks and workspace models follow: OpenClaw and Hermes hook removal at `src/local-agent.ts:7488-7489`, plugin teardown at `:7493`, git exclude blocks and workspace models at `:7524-7525`.
- The config becomes a disabled marker first, so no sync writes during teardown (`src/local-agent.ts:7486`). Afterwards `config.json` is `{ "disabled": true }`, or keeps the removing config for a retry (`src/local-agent.ts:7655`).
- Other files in `~/.teamai/local-agent/` are deleted unless a record must remain (`src/local-agent.ts:7630-7660`).
- `~/.teamai/token` is not deleted: `getTokenPath()` is only written (`src/local-agent.ts:7186`; `src/types.ts:2014-2016`).

### `teamai source browse <name>`

**Purpose.** Show the public skills a configured source declares.

**Success output.** `Public skills from "<name>" (N):`, then each skill (`src/source.ts:891` for the header; `:893-895` for each skill line, with ` — description` when present).

**Exit codes and messages.**
- `Source "<name>" not found. …`, exit 1 (`src/source.ts:826-829`).
- `Could not access source "<name>".`, exit 1, not in dry run (`src/source.ts:847-850`).
- `Source "<name>" has no teamai.yaml.` (`src/source.ts:858`).
- `Source "<name>" has not declared any public skills.` (`src/source.ts:867`).

**Writes.** Refreshes the source cache through `ensureSourceRepo` (`src/source.ts:847`), nothing else.

### Hidden source commands

- **`source reconcile-plugins`** (`src/index.ts:722-728`). Runs the plugin reconcile worker. It returns at once without a local-agent config (`src/local-agent.ts:1985-1986`), and without work when the lock stays held for 30 s (`src/local-agent.ts:1988-1989`). No exit code is set by the command.
- **`source a2a-control`** (`src/index.ts:730-744`). `--agent` must be `openclaw` or `hermes` (`src/index.ts:736`). Exit 1 when the control run returns false (`src/index.ts:742`). Runs `src/local-agent.ts:3288-3294`.

---

## 7. Maintenance and machine

### `teamai doctor`

**Purpose.** Run configuration checks, and report the run mode and what set it (`src/index.ts:431-440`).

**Options.** `--json` prints the report as JSON (`src/doctor.ts:1158-1160`). `--fix` runs cleanup before the checks (`src/doctor.ts:1226-1243`).

**Output (text).** `Running diagnostics...` (`src/doctor.ts:1190`); `Scope:` line (`src/doctor.ts:1219-1222`). Each check prints `  ✔ <name>` or `  ✖ <name>` with its fix beneath, and `⚠` for warnings (`src/doctor.ts:1167-1181`). Ends with `All checks passed!` (`src/doctor.ts:1339`) or `Some checks failed. See suggestions above.` (`src/doctor.ts:1341`).

**Output (`--json`).** A report with `ok`, `scope`, `runMode`, `checks`, `memberSettings`, and optional `packages` and `notes` (`src/doctor.ts:1306`; `packages` set at `:1309`, `notes` at `:1311`).

**Exit codes.** 0 when every check passes (`src/index.ts:440`). 1 when a check or a package report fails (`src/doctor.ts:1251`, `:1256`). 1 when not initialised: the single check `TeamAI is not initialized`, then `Initialization is required before diagnostics can run.` (`src/doctor.ts:1197-1213`).

**Writes without `--fix`.** None that the code read shows. The checks are built in `buildChecks` (`src/doctor.ts:857`), and not every closure was read, so writes inside the closures are outside this note. Searched: `doctor.ts` has no direct file-write call (grep for `writeFile`, `writeJson`, `ensureDir`, `mkdir`, `fs.rm`, `remove(`, `unlink`, `rename(`, `spawn(` found none in `doctor.ts`), but `buildChecks` awaits about 30 builders in other modules (for example `doctor-delivery.ts`, `doctor-agent-models.ts`, `hooks.ts`), and their bodies were not traced. Codex trust spawns `codex app-server` (`src/doctor.ts:1248`).

**Writes with `--fix`.**
- Lock files left by dead processes: `removeZombieLocks` (`src/update.ts:1000`), called from `doctor` at `src/doctor.ts:1227-1228`, before `runChecks`.
- Workflow run leftovers swept per `workflows.retention`: branches, worktrees and refs (`src/doctor.ts:1137-1155`).
- Team hook entries left in HOME by a removed checkout (`src/doctor.ts:1239-1243`; `src/hooks.ts:1953`).

### `teamai update`, `teamai update --check`

**Purpose.** Check the registry for a newer teamai and install it (`src/index.ts:765-773`).

**Options.** `--check` reports only (`src/index.ts:767`).

**Output.**
- `--check` or dry run: `Update available: v<cur> → v<latest>. Run "teamai update" to upgrade.` or `Already up to date (v<cur>)` (`src/update.ts:1564-1568`); `Registered installations:` and one line per copy (`src/update.ts:1547-1549`).
- Install: `Updated teamai to v<latest>` (`src/update.ts:1453`), then `Refreshed hooks with new version` (`src/update.ts:1468`).
- Prompt declined, or no TTY: `Update skipped` (`src/update.ts:1379`).
- Lock held: `Another update is in progress, skipping` (`src/update.ts:1268`, `:1390`).
- Failure: `Permission denied. Run "teamai update" manually …` (`src/update.ts:1492`); `Update was interrupted. Try again later.` (`src/update.ts:1494`); `Update failed: <msg>. Run "teamai update" manually.` (`src/update.ts:1496`); `Hook refresh after update skipped: …` (`src/update.ts:1470`).

**Exit codes.** 1 only when the install outcome is `failed` (`src/update.ts:1578-1579`). `--check`, up to date, skipped and unreachable all exit 0.

**Running copy is current (skipped).** The run prints `Already up to date (v<cur>)` and ends `skipped` (`src/update.ts:1245-1247`). It does the same when another registered copy is older but the policy is not `auto`, or `updateOtherInstallations` is not `true` (`src/update.ts:1256-1262`). With the registry unreachable and no older copy, the outcome is `unreachable` (`src/update.ts:1242-1243`). Both exit 0.

**Other installed copy.** Picked by `selectOtherInstallation` (`src/update.ts:1240`): an npm-global record with a prefix, not the running copy, and older than the latest version. Never-tried copies come first, then the one tried longest ago (`src/installations.ts:179-195`). Under the opt-in, the update takes the update lock; a held lock prints `Another update is in progress, skipping` and ends `skipped` (`src/update.ts:1265-1271`). Then `updateRegisteredCopy` (`src/update.ts:1274-1279`, `:1116`):
- Volta-managed copy: not installed. It is recorded `skipped` with `Update skipped: the registered copy at <prefix> is managed by Volta. Upgrade it with "volta install <pkg>@latest".` (`src/update.ts:1127-1135`). Returns success, so the outcome is `ok` and the exit is 0 (`src/update.ts:1281`).
- Otherwise npm installs into its prefix (`src/update.ts:1151-1163`). An npm error is recorded `failed` (`src/update.ts:1164-1181`). A version read back that is not the latest is `failed` with `npm reported success, but the copy at ...` (`src/update.ts:1187-1205`). Both make the outcome `failed` and the exit 1 (`src/update.ts:1281`, `:1578-1579`).
- Success is recorded `updated` with `Updated the registered TeamAI copy at <prefix> to v<latest>` (`src/update.ts:1207-1210`).

**Writes.**
- `state.json`: `lastUpdateCheck` and `availableUpdate`, not written in dry run (`src/update.ts:1068-1073`; path `src/types.ts:1993-1995`).
- Lock `~/.teamai/.update-lock` (`src/update.ts:735`; `src/types.ts:2019-2021`).
- Global npm install `<pkg>@<latest>` with `--prefix` and `--registry` (`src/update.ts:1401-1407`). Layout: the prefix comes from `resolveInstallPrefix()` (`src/update.ts:1312`, `:145-146`), which uses `prefixFromEntryPath` (`src/install-prefix.ts:17-29`); a missing prefix refuses the update (`src/update.ts:1314-1318`).
- Hook refresh: runs `teamai hooks inject --silent` (`src/update.ts:1459-1468`).
- `~/.teamai/installations.json` (`src/installations.ts:44-46`), via `setInstallationUpdate` (`src/update.ts:1473`, `:1480`, `:1518`).
- Other installed copy: `npm install -g <pkg>@<latest> --prefix=<its prefix>` (`src/update.ts:1151-1163`), and its record in `installations.json` (`src/update.ts:1133`, `:1141`, `:1178`, `:1202`, `:1210`). Its hooks are not refreshed (`src/update.ts:1113-1114`).

### `teamai uninstall`

**Purpose.** Remove teamai-managed resources and hooks from this machine, or one workspace (`src/index.ts:775-780`).

**Options.**
- `--force` skips the prompt (`src/uninstall.ts:3855`).
- `--agent <name>` uninstalls one tool in this checkout. Shared resources go only when it is the last tool: `includeShared = targetHasResources && !othersHaveResources` (`src/uninstall.ts:1574-1589`). The call site is `src/index.ts:779`, and the sibling-checkout step is `src/uninstall.ts:3803-3812`.
- `--keep-shared-hooks` keeps machine-wide hooks in a workspace uninstall (`src/index.ts:778`; `src/uninstall.ts:1352`).
- The team hook file is kept at project scope and removed at user scope: the project-scope path keeps the team-only hook file (`src/uninstall.ts:789-790`, `:2957-2966`).

Two paths exist. With a valid config, a scope removal is planned (`src/uninstall.ts:3766-3875`). Without one, `~/.teamai/` is removed, with a keep list (`src/uninstall.ts:4447-4570`).

**Output (workspace path).**
- `teamai configuration not found or invalid` when config fails to load (`src/uninstall.ts:3776`); the home-only path then runs.
- `Nothing to uninstall` (`src/uninstall.ts:3831`).
- A summary by category (`src/uninstall.ts:2061-2281`).
- `Dry run — no changes made` (`src/uninstall.ts:3849`).
- `Confirm uninstall? [y/N] `; declined: `Cancelled`, exit 0 (`src/uninstall.ts:3855-3858`).
- `Uninstall incomplete: …` and `teamai uninstalled` (`src/uninstall.ts:4350-4353`).

**Output (home-only path).** `Nothing to uninstall` when `~/.teamai` is absent (`src/uninstall.ts:4458`). `Removed ~/.teamai/` or `Removed ~/.teamai/ but <kept>`, then `teamai uninstalled` (`src/uninstall.ts:4567-4568`).

**Exit codes and refusals.**
- 2: unknown `--agent` on the workspace path, `Unknown tool "<agent>". Available tools: …` (`src/uninstall.ts:3792-3793`); `--agent` on the home-only path (`src/uninstall.ts:4449-4450`).
- 1, thrown: `--keep-shared-hooks requires a workspace install …` (`src/uninstall.ts:3779-3780`).
- 1: `Another teamai pull or push is in progress …` (`src/uninstall.ts:3868-3869`).
- 1: a live workflow run holds a place, or a driver runs. `refusedForLiveRuns` prints `Cannot uninstall while teamai drives run <run> …` (`src/uninstall.ts:3996`) and sets exit 1 (`src/uninstall.ts:4001-4002`). A dry run only warns.
- 1: model restore incomplete (`src/uninstall.ts:4168-4169`; home path `:4522-4523`).
- 1: MCP records kept for retry (`src/uninstall.ts:4196-4198`; home path `:4548-4550`).
- 1: Codex dispatchers still run after `--agent codex` (`src/uninstall.ts:4130-4132`).
- 1: teardown incomplete (`src/uninstall.ts:4350-4351`).
- 1: a step runtime or driver holds a run lock, in either path (`src/uninstall.ts:4038`); model restore throws (`src/uninstall.ts:4528-4529`).
- Home path: `Failed to remove <home>: …` is a warning with no exit code set (`src/uninstall.ts:4569-4571`). The home-only path is `uninstallHomeOnly`, called from `uninstall()` at `src/uninstall.ts:3889` with nothing after it that sets an exit code, so this failure leaves the process status unchanged.

**What it removes (workspace path, no `--agent`).** The plan is `buildRemovalPlan` (`src/uninstall.ts:1152-1680`), summarised in `src/uninstall.ts:2061-2281`, executed by `removeConfirmed` (`src/uninstall.ts:4116`).
- Tool hook entries in each tool's settings (`src/uninstall.ts:133-137`; `:2077-2085`). Adapter files: OpenClaw (`:2087`), OpenCode (`:2097`), OMP (`:2114`), Hermes (`:2121-2131`), Kiro (`:2137`), Antigravity (`:2139`), bridged team hooks (`:2142`), Pi (`:2150`), DeepSeek Harness (`:2157`).
- Instruction-file blocks; a file teamai generated entirely is removed (`src/uninstall.ts:160`; `:2163`).
- Delivered skills, rules, agents, MCP entries and shell env blocks (`src/uninstall.ts:2173-2218`).
- The docs directory when it is teamai's, judged by history (`src/uninstall.ts:201-202`, `:2228`; removal `:3335`), and the docs whitelist block (`:2234`).
- Git exclude blocks, git hook entries, and workflow worktrees whose commits stay on their branches (`src/uninstall.ts:2241-2267`).
- The TeamAI home directory, removed last (`src/uninstall.ts:2273-2277`, `:3411-3440`), except the keep list (`src/uninstall.ts:3434`, `:3440`).

**What it keeps (workspace path).**
- Files the member edited after delivery: legacy rule copies (`src/uninstall.ts:3816`), flat copies (`:3818`), and skill or agent files that are not teamai's (`:3824`; `src/uninstall.ts:169-176`).
- Worktrees a failed, cancelled or waiting run keeps (`src/uninstall.ts:224-226`, `:2260-2262`).
- Branches holding commits origin lacks (`src/uninstall.ts:241`; `:2290-2299`).
- Other projects still set up here, and the shared files they read (`src/uninstall.ts:942-982`; printed `:985-996`).
- The member's own drivers, runtimes, sandbox profiles and tool instances (`src/uninstall.ts:234`, `:4433-4441`; `:2274-2277`).
- Other installs' exclude blocks in shared files (`src/uninstall.ts:2522`, `:2553`).
- Model profiles are restored, not deleted (`src/uninstall.ts:4153`).
- The team clone is not removed by name (`src/uninstall.ts:202`, `:3335`). Its default path is `<teamaiHome>/team-repo` (`src/init.ts:2276`), which lies in the data home from `getDataHome` (`src/uninstall.ts:1155`). The workspace sweep empties that home except the kept entries (`src/uninstall.ts:3431-3439`).

**What it removes and keeps (home-only path).**
- Everything in `~/.teamai/` except the keep list (`src/uninstall.ts:4560-4568`).
- Keep list: project data homes and shared files they read (`src/uninstall.ts:942-982`), the member's own folders (`src/uninstall.ts:4433-4441`), run-removal locks (`src/uninstall.ts:4566`).
- Before deletion: model profiles restored (`src/uninstall.ts:4517-4529`); the HTTP local agent shut down (`src/uninstall.ts:4538-4541`); MCP records and exclude blocks removed (`src/uninstall.ts:4543`); sandbox warm images removed when their state is not kept (`src/uninstall.ts:4555-4559`).

**`--dry-run`.** Prints the plan and writes nothing (`src/uninstall.ts:3849`, `:4476-4478`).

### `teamai stats`

**Purpose.** Show local skill usage and session statistics, merged with what the team already holds (`src/stats.ts:253-258`).

**Options.** `--by-repo` (`src/index.ts:1382`), `--by-time` (`src/index.ts:1383`). The global dry-run flag is passed through (`src/index.ts:1387`).

**Output.**
- Nothing recorded: `No usage data yet.` and `Usage tracking starts automatically via hooks.` (`src/stats.ts:320-321`).
- `Skill Usage Statistics:` with `  <name>  N uses   last: <when>` (`src/stats.ts:329-339`), `Total: N events across M skill(s)` (`src/stats.ts:344`), and `(N pending upload)` (`src/stats.ts:347`).
- `Recall (last N sessions):` (`src/stats.ts:354`); `Session & Usage Statistics:` with sessions, turns, tokens and interventions (`src/stats.ts:373-404`); `--by-repo` and `--by-time` sections (`src/stats.ts:413-447`).

**Exit codes.** 0 normally. A thrown error exits 1.

**Writes.** None in dry run: "no owners seed, no reports refresh" (`src/stats.ts:245`). Otherwise the owner file is seeded with an exclusive create when it is missing (`src/session-owners.ts:393-395`; read at `src/stats.ts:271`), and the reports checkout is refreshed when `usesBranchWorktree` holds (`src/stats.ts:66-68`; `src/utils/reports-branch.ts:116`). A dry run reads the checkout as it is (`src/utils/reports-branch.ts:110-113`).

**Input.** Usage events come from `<data home>/usage.jsonl`, or `~/.teamai/user-usage.jsonl` for user scope (`src/usage-tracker.ts:34-41`).

**Reported totals file.** `stats/<username>.yaml` (`src/stats.ts:73`), under the reports branch worktree when `usesBranchWorktree` holds (`src/stats.ts:64-68`), else under the team repo checkout. A leftover `stats/` on the default-branch clone is ignored (`src/stats.ts:61-63`).
- Username: the `username` of the local config (`src/stats.ts:73`; `src/types.ts:1056`), set at init from the provider's authentication (`src/init.ts:2242-2252`, `:1701-1705`). For the `git` provider that is the Git identity (`src/providers/git/index.ts:80-81`). For GitHub it is the `gh` account (`src/providers/github/index.ts:31-39`).
- Contents the reader requires: `username`, and `skills` mapping each name to `count` and `lastUsed` (`src/types.ts:2170-2173`). Other fields come from the stats push and are kept (`src/types.ts:2191-2193`). The push writes this file (`src/team-push.ts:1202`, `:1230`).
- A missing file, a parse error, or a file without `username` or `skills` gives no reported totals (`src/stats.ts:74-84`; `src/types.ts:2180-2184`).

### `teamai webhook list`, `teamai webhook test`

**Purpose.** List webhook endpoints, and send a test event to them (`src/index.ts:1239-1276`).

**Config.** `sharing.webhooks` in `teamai.yaml`: `enabled` and `endpoints[]` with `url`, `type`, `secret`, `events`, `timeout` and `retries` (`src/types.ts:4332-4340`).

**`list` output.** `No webhook endpoints configured.` (`src/index.ts:1250`), or `Configured webhook endpoints:` with `URL`, `Type` and `Events` per endpoint (`src/index.ts:1255-1262`). It prints each URL as stored and never the secret. Reads only (`src/webhook.ts:162-165`).

**`test` output.**
- Dry run: `[dry-run] Would send a test webhook to N endpoint(s).` (`src/webhook.ts:177-179`).
- None configured, or none matching `--url` (exact match, `src/webhook.ts:173-175`): `No webhook endpoints configured.`, warning, exit 0 (`src/webhook.ts:183-186`).
- Per endpoint: `Testing webhook to <url>...`, then `Webhook test successful: <url>` or `Webhook test failed: <url>` (`src/webhook.ts:199-204`).

**Exit codes.** 0 when every endpoint accepts. 1 if any fails (`src/webhook.ts:205`). A send failure never throws (`src/webhook.ts:51-53`). `sendToEndpoint` returns `true` on a 2xx response, and `false` when a 4xx other than 429 is not retried or the last attempt fails (`src/webhook.ts:96`, `:102`, `:123`).

**Request.** Event `webhook-test` (`src/webhook.ts:189-196`). The body is redacted with the configured environment secrets (`src/webhook.ts:62`). With a `secret`, the header `X-TeamAI-Signature` carries an HMAC of the body (`src/webhook.ts:68-76`). Retries use 2^n s backoff (`src/webhook.ts:80-121`, delay `:115`). A 4xx other than 429 is not retried (`src/webhook.ts:99-102`).

**Writes.** None local; HTTP POST only.

**Other triggers.** `push` and `pull` send a webhook after they finish (`src/index.ts:104-111`). Hook handlers send on session start (`sessionstart`), stop and session end (both as `session-stop`) (`src/hook-handlers.ts:1274-1278`, `:1338-1342`). The post-tool-use handler sends only `skill-use`, when a skill is credited (`src/hook-handlers.ts:598`).

**Secret handling.** The HMAC secret is a field in `teamai.yaml` (`src/types.ts:4339`), so it lives in a team-repo file. Whether a real team commits one is team practice, which the code does not show. Searched `docs/guide` for `secret`; the first matches were CI secret examples, not guidance on webhook secrets.

### `teamai bind-project`

**Purpose.** Enroll this workspace in HTTP local-agent sync, and bind it to a project or mark it skipped (`src/index.ts:1571-1581`).

**Dry run.** `bind-project` is in `NO_DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:119`, "writes the local-agent binding"), so `--dry-run` is refused with `teamai bind-project has no --dry-run preview, nothing was run` and exit 1 (`src/dry-run-guard.ts:192-193`, `src/index.ts:156-158`). **No config.** Without a local-agent config, `bindCurrentProject` throws `Local agent not initialized. Run \`teamai init --http\` first.` (`src/local-agent.ts:7695-7697`), which `reportCommandError` prints and turns into exit 1 (`src/index.ts:91-97`).

**Options.** `--project-id <id>` (at least 1, `src/index.ts:1578`); `--skip` (`src/index.ts:1574`).

**Output.**
- `Workspace enrolled for local-agent sync: <path>` for a new, unbound workspace (`src/local-agent.ts:7718-7719`).
- `Skipped binding; this workspace will not be prompted again.` (`src/local-agent.ts:7702`).
- `Workspace bound to project: <name> [id=<id>]` (`src/local-agent.ts:2252`).
- `No project bound.` (`src/local-agent.ts:7725`).
- Without a terminal and without `--project-id`: `Available projects:` and a numbered list, then nothing bound (`src/local-agent.ts:2089-2099`).

**Exit codes.** 0 for every path above. 1, thrown: `Cannot resolve current workspace path.` (`src/local-agent.ts:7689`); `Local agent not initialized. Run \`teamai init --http\` first.` (`src/local-agent.ts:7696`, `:7712`).
- An id that matches no project also ends in `No project bound.` with exit 0: `projects.find` returns nothing and `bindWorkspaceToProject` returns null (`src/local-agent.ts:2237-2241`).

**Behaviour.**
- A workspace not yet bound, and not inheriting from a sibling worktree, is recorded as pending `__pending__` (`src/local-agent.ts:7717-7719`; name at `:215`).
- `--skip` records `__skipped__` for the whole project, worktrees included (`src/local-agent.ts:7701`).
- The project list is fetched over HTTP from the endpoint (`src/local-agent.ts:2235`, `:1618-1620`). An interactive run asks `Bind to a project? [y/N] ` (`src/local-agent.ts:2101`) and then `Select a project number (1-N, 0 to skip): ` (`:2113`). Without a terminal, the list prints and nothing is asked (`:2090-2097`).

**Writes.** `~/.teamai/local-agent/config.json`: each binding, keyed by the workspace path, repository anchor and workspace root, with `projectId`, `projectName` and `boundAt` (`src/local-agent.ts:2137-2166`, saved at `:2163`).

### `teamai mcp list`, `teamai mcp inject`, `teamai mcp remove`

**Purpose.** Show, write or remove team MCP servers across AI tool configs (`src/index.ts:1204-1233`).

**`mcp list`.**
- `No team MCP servers reach this directory (…)` (`src/mcp-cmd.ts:67`).
- `Team MCP servers — mcp/ (N):`, then per server its transport, endpoint, source, secret names with state, and installed tools (`src/mcp-cmd.ts:88-112`). Secret values are not printed (`src/mcp-cmd.ts:107-108`).
- `MCP-capable tools detected:` and each tool's config location (`src/mcp-cmd.ts:129-139`).
- Exit 1 when the entries do not resolve (`src/mcp-cmd.ts:44-46`, `:62-63`). No writes.

**`mcp inject [--dry-run] [--force]`.**
- Output: `MCP inject (dry run):` or `MCP inject:` (`src/mcp-cmd.ts:176`), one line per change, `<action> <tool>/<server>` or `skipped <tool>/<server> — <reason>`, or `(no changes)` (`src/mcp-cmd.ts:148-156`). Then `MCP servers updated. Restart your AI tool session to load them.` (`src/mcp-cmd.ts:186`) or `Already up to date.` (`src/mcp-cmd.ts:187`).
- Exit 1 when the team entries do not resolve; the reason is already reported (`src/mcp-cmd.ts:169-171`).
- Exit 1 when a tool config cannot be read or parsed: `MCP injection incomplete: …` (`src/mcp-cmd.ts:180-181`).
- Exit 1, thrown, when the lock times out: `Timed out waiting to sync MCP configs (<lock>).` (`src/mcp-reconcile.ts:2967-2970`).
- A name collision with a server teamai does not manage is skipped with `a server with this name already exists and is not managed by teamai` (`src/mcp-reconcile.ts:151`, `:3947-3952`). Only `--force` overwrites it (`src/mcp-reconcile.ts:3996`, `:4924`). The skip does not set an exit code.
- Dry run takes no lock and writes nothing (`src/mcp-reconcile.ts:2962`).

**`mcp remove`.** Removes every teamai-managed server from every tool config: `mcpRemove` (`src/mcp-cmd.ts:190`) calls `reconcileMcpForConfig` with `removeAll: true` (`src/mcp-cmd.ts:193-196`). It releases clean git exclude blocks for MCP (`src/mcp-cmd.ts:199`). Output: `MCP remove:` or `MCP remove (dry run):` (`src/mcp-cmd.ts:201`), the changes, then `teamai-managed MCP servers removed.` or `Nothing to remove.` (`src/mcp-cmd.ts:211-212`). Exit 1 on `MCP removal incomplete: …` (`src/mcp-cmd.ts:205-206`). No `--force`.

**Writes (inject and remove).**
- Tool MCP config files, written per tool format (`src/mcp-reconcile.ts:1010-1020`, `:1203`). The per-tool file list is outside this note: the write helpers are read (`writeJsonDoc`, `writeMcpJson`, `src/mcp-reconcile.ts:1202-1203`), but the list of files per tool sits in each tool's `TOOLS` entry and `locate`, and I did not enumerate it. A server file that holds a resolved secret is written with mode 0600 (`src/mcp-reconcile.ts:4110`).
- Managed-MCP record: `~/.teamai/managed-mcp.json` for user scope, or `<data home>/managed-mcp.json` and `<data home>/workspaces/<id>/managed-mcp.json` (`src/types.ts:1849-1865`; written at `src/mcp-reconcile.ts:1777`, `:3299`).
- Lock `~/.teamai/.mcp-lock`, taken only for writes (`src/mcp-reconcile.ts:2962-2967`).

---

## 8. hooks and hook plumbing

### `teamai hooks list`

**Purpose.** Show per-tool hook install status, then the built-in (A) and team (B) hook definitions (`src/hooks-cmd.ts:189-191`).

**Output.**
- A table with `tool`, `status` and `settings` (`src/hooks-cmd.ts:47-63`). Status is `installed`, `missing` or `not configured` (`src/hooks-cmd.ts:25`; `src/hooks.ts:233`). Paths show `~` for the home (`src/hooks-cmd.ts:35-45`).
- `Built-in hooks (A) — teamai operational, per tool:` (`src/hooks-cmd.ts:301`), with `  (none)` where empty (`src/hooks-cmd.ts:331`).
- `Team hooks (B) — hooks/ (N):` and `  [<id>] <event>…  →  <command>  (tools: …)  from <origin>` (`src/hooks-cmd.ts:346-357`), then `runs in` and `not in` lines (`src/hooks-cmd.ts:361-363`).

**Skip rules.** The tool loop (`src/hooks-cmd.ts:223`) leaves a tool out before it gets a row when:
- It is disabled, or outside the `enabledAgents` whitelist (`isAgentExcluded`, `src/hooks-cmd.ts:224`; `src/types.ts:3296-3303`). `doctor` applies the same filter to this path table (`src/hooks-cmd.ts:220`).
- Kiro, when `~/.kiro` does not exist (`src/hooks-cmd.ts:226-227`), or Antigravity (`agy`), when its `agy-hooks` adapter directory does not exist (`src/hooks-cmd.ts:232-233`). The code gives no reason. That the check means "tool not installed on this machine": the code tests only directory existence (`src/hooks-cmd.ts:227`, `:233`), and no comment states the intent.
- Its settings file is already listed for an earlier tool (`src/hooks-cmd.ts:256-258`). One settings file is one install, listed once for the enabled target that owns it (`src/hooks-cmd.ts:209-219`; Qoder CN shares Qoder's project file).

**Exit codes.** 0. An uninitialised machine throws (`src/hooks-cmd.ts:191`), exit 1.

**Writes.** None. Dry-run config read (`src/hooks-cmd.ts:190-191`).

### `teamai hooks inject [--silent]`

**Purpose.** Write teamai's hooks into every AI tool's settings (`src/index.ts:1181-1191`).

**Options.** `--silent` suppresses the success line and the Codex trust report (`src/index.ts:1183`; `src/hooks-cmd.ts:164`, `:181`). The top-level command also sets a global silent mode first (`src/index.ts:1187`), and reconcile receives it as a pass-through (`src/hooks-cmd.ts:156`). When Codex cannot be reached (for example no `codex` on PATH), the trust report prints the Codex review reminder (`codexTrustReminder`, `src/hooks.ts:295-297`), not the reason; the reason (`codex is not on PATH`) is logged only at debug level (`src/hooks.ts:306-330`). The exit code is 1 only when reconcile fails (`src/hooks-cmd.ts:169-171`).

**Output.** `Hooks injected into all AI tool settings` (`src/hooks-cmd.ts:181`). Dry run: `[dry-run] Would inject hooks into configured AI tool settings.` (`src/hooks-cmd.ts:176`).

**Exit codes.** 1 when the reconcile is not ok or some hooks were not written, with the reason already reported (`src/hooks-cmd.ts:169-171`). 0 otherwise.

**Behaviour.** An explicit run ignores `sharing.hooks.autoApply` (`src/hooks-cmd.ts:150-155`). Codex trust runs after the reconcile, even when it failed (`src/hooks-cmd.ts:156-165`).

**Writes.** Tool settings for each enabled tool (`src/hooks-cmd.ts:191-199`); adapter files for OpenCode, OMP, Hermes, DeepSeek Harness and OpenClaw (`src/hooks-cmd.ts:72-111`); Antigravity's `hooks.json` is written only when the Antigravity tool home exists (`injectHooksToAllTools`, `src/hooks.ts:4059`, checks `pathExists(toolHome('agy'))` at `:4082` before calling `reconcileAgyHooks`, `src/agy-hooks.ts:62`); Codex trust (`src/hooks-cmd.ts:162`, `trustCodexForScope` at `src/hooks.ts:4999`) does not write `config.toml` itself. It sends `config/batchWrite` edits of `hooks.state` to `codex app-server` (`src/codex-trust.ts:468-477`, `:612`, `:689-701`), and Codex reads trust from `$CODEX_HOME/config.toml` (`src/codex-trust.ts:21-23`). Where Codex persists the edit is Codex's code, outside this repo, so not verified here. teamai saves its own trust state with `saveStateForScope` (`src/hooks.ts:5009-5010`, `:5035`, `:5055`).

### `teamai hooks remove`

**Purpose.** Remove every teamai hook from tool settings and adapter files (`src/index.ts:1193-1197`). It first calls `migrateLegacyManagedHooks` directly (`src/hooks-cmd.ts:378`). It does not call `reconcileTeamHooksForConfig`; only `hooksInject` does.

**Output.** `Hooks removed from all AI tool settings` (`src/hooks-cmd.ts:488`). A file that cannot be changed: `Failed to remove hooks from <path>: <error>` (`src/hooks-cmd.ts:408`).

**Exit codes.** 1 with `Hooks remove incomplete: teamai hooks are left for <tools>. …` (`src/hooks-cmd.ts:482-483`). Uninitialised: thrown, exit 1 (`src/hooks-cmd.ts:376`).

**Writes.** Removes entries from tool settings. Pi (`src/hooks-cmd.ts:469`), Kiro (`src/hooks-cmd.ts:472`), and Antigravity with `removeAll` (`src/hooks-cmd.ts:476`) are handled explicitly.

### `teamai hook-dispatch <event> [hookArgs...]` (hidden)

**Purpose.** One process that runs every teamai handler for one tool event. Each AI tool's hook command calls it (`src/index.ts:1473-1487`). Handlers are in `src/hook-handlers.ts`.

**Options.** `--tool <name>` (default `claude`, `src/index.ts:1488`), `--matcher`, `--team-hooks` (`src/index.ts:1481`); `--bg-only`, `--stdin-file`, `--copilot-global` and `--team-hook-*` are internal (`src/index.ts:1473-1487`).

**Fast path.** `bin.ts` tries `runHookFastPath` before loading the CLI (`src/bin.ts:13-18`). It handles only `post-tool-use` and `prompt-submit` with `--tool`, plus `--matcher` for `post-tool-use` (`src/hook-fast-path.ts:91-100`). A `done` result exits 0 (`src/bin.ts:20`).

**Exit codes.**
- `--team-hooks`: exits with the runner's code (`src/index.ts:1509`, `:1529`). A runner error prints `teamai: team hooks did not run: …` to stderr (`src/index.ts:1521`). The code is 1 for CodeBuddy and 0 for the rest, which keep a fail-open wrapper (`src/index.ts:1524-1527`). Exit 2 is a hook's blocking decision and is passed through (`src/index.ts:1491`).
- Otherwise: `process.exit(0)` in a `finally`, whatever the dispatch did (`src/index.ts:1566`). Handler errors are logged at debug (`src/hook-dispatch-cli.ts:442`) and never change the exit code.
- A 7 s hard exit on the foreground process (`src/index.ts:1544-1550`), not for `--bg-only` or `--tool git` (`src/index.ts:1549`).

**Dispatch rules.**
- A session teamai launched for itself is not dispatched; only a workflow step's session is (`src/hook-dispatch-cli.ts:484-486`).
- Claude hooks are skipped when Cursor or Copilot CLI has its own teamai hooks (`src/hook-dispatch-cli.ts:495`).
- Git hooks (`--tool git`) run silently with repository variables cleared (`src/hook-dispatch-cli.ts:502-506`).
- With no config, `requiresConfig` handlers are dropped; for an HTTP team, `gitOnly` handlers are dropped (`src/hook-handlers.ts:1472-1485`).

**Handlers by event (registry `src/hook-handlers.ts:1354-1470`).**
- `session-start`: pull (background), session-capture, dashboard-report, team-rules, cursor-user-rules, mr-hint, mr-hint-stash, package-hint, team-env-hint, local-agent, webhook (`src/hook-handlers.ts:1360-1373`).
- `session-end`: dashboard-report, webhook, votes-sync, votes-push (`src/hook-handlers.ts:1378-1384`).
- `stop`: update, votes-sync, votes-push, contribute-check, dashboard-report, session-end, local-agent, webhook (`src/hook-handlers.ts:1393-1400`).
- `subagent-start` and `subagent-stop`: team rules, local-agent instructions, votes-sync (`subagent-start` at `src/hook-handlers.ts:1404-1405`, `subagent-stop` at `:1412`).
- `post-tool-use`: dashboard-report, recall-attribution, todowrite-hint, local-agent, skill-use, new-checkout (`src/hook-handlers.ts:1421-1428`).
- `prompt-submit`: pending-hint, package-pending-hint, mr-hint-pending, skill-mention, dashboard-report, local-agent (`src/hook-handlers.ts:1433-1440`).
- Git: new-worktree and git-pull on `post-checkout`; git-pull on `post-merge` and `post-rewrite` (`src/hook-handlers.ts:1444-1447`).

**Writes.** Depends on the handler; handler bodies are outside this note. Only the registry at `src/hook-handlers.ts:1400-1447` was read; the handler functions it names were not opened. Background handlers run in a detached `--bg-only` child (`src/hook-dispatch-cli.ts:48-66`). On Windows the payload is written to the OS temp directory and removed by the child (`src/hook-dispatch-cli.ts:206-214`, `:327`); stale payloads are swept (`src/hook-dispatch-cli.ts:342`).

### `teamai track [toolName] [toolInput]`, `teamai track-slash` (hidden)

**Purpose.** Record a tool call (`track`, PostToolUse) or a slash-command mention (`track-slash`, UserPromptSubmit) (`src/index.ts:1351-1373`).

**Behaviour.**
- `track --stdin` credits the tool call from the hook payload (`src/usage-tracker.ts:461-472`). `track <name> <json>` returns quietly when the JSON does not parse (`src/usage-tracker.ts:416-423`).
- `track-slash --stdin` credits prompt mentions (`src/usage-tracker.ts:475-486`).
- No teamai config for the directory: nothing is written (`src/usage-tracker.ts:429`).

**Exit codes.** 0, or 1 on an escaped error.

**Writes.** One JSON line appended to `usage.jsonl` (`src/usage-tracker.ts:217`; path `:34-41`). Known skill names in `~/.teamai/known-skills.json` (`src/usage-tracker.ts:45`, `:351`).

### `teamai todowrite-hint`, `teamai mr-hint`, `teamai contribute-check` (hidden)

- **`todowrite-hint`** (`src/index.ts:1655-1663`). Silent when `TEAMAI_RECALL_DISABLED=1` (`src/todowrite-hint.ts:139`) or no payload arrives (`src/todowrite-hint.ts:143-147`). Runs only with `--stdin`. Output: one `hookSpecificOutput` JSON line with `additionalContext` on stdout (`src/todowrite-hint.ts:166-173`). The function writes no file (`src/todowrite-hint.ts:138-174`).
- **`mr-hint`** (`src/index.ts:1935-1943`). Calls `mrHint` (`src/mr-hint.ts:710`), which hints about merged, un-imported MRs. Output: a `hookSpecificOutput` JSON line on stdout (`src/mr-hint.ts:758`; built at `:574`). Writes: the hint cache through `saveCache` (`src/mr-hint.ts:133-139`), and the pending hint file through `stashMrHint` (`src/mr-hint.ts:603-612`).
- **`contribute-check`** (`src/index.ts:1586-1594`). Runs `contributeCheck` (`src/contribute-check.ts:850`) only with `--stdin`. Per-session state through `readContributeState` and `writeContributeState` (`src/contribute-check.ts:146`, `:180`). Path: `<session state dir>/<sanitized session id>.json` (`src/contribute-check.ts:114-116`), where the state dir is `~/.teamai/sessions` (`src/types.ts:2009-2010`).

---

## Secrets

No command in this file prints a secret value. Paths and modes only.

- **Member values** (`env set`): `~/.teamai/secrets/teams/<sha256>.json` or `~/.teamai/secrets/machine.json`, mode 0600 (`src/secret-store.ts:63-71`, `:145-147`, `:196-197`). Entered at a hidden prompt or piped, never as an argument (`src/env-commands.ts:383-408`).
- **Team declarations** (`env add --secret`): `env/secrets.yaml` holds names, descriptions and URLs. A value is refused (`src/env-commands.ts:439-442`).
- **Listings**: variables masked to two characters (`src/resources/env.ts:147-151`); secrets show a state only (`src/env-listing.ts:115`).
- **Dry run of `env add`** prints a variable's value (`src/env-commands.ts:543`). Variables only.
- **Child environment** (`env exec`): passed to the child only (`src/env-exec.ts:148-173`). The directory's scope is found by `resolveConfigForDir` (`src/config.ts:1126`), imported at `src/env-exec.ts:21`; `commandEnvironment` (`:148`) is its caller.
- **Agent credential** (`source add-http --token`): `~/.teamai/token` at mode 0600 (`src/local-agent.ts:6854-6857`, `:7185-7186`; `src/types.ts:2014-2016`). `~/.teamai/local-agent/config.json` also holds the credential in `token` and `agentTokens` (`src/local-agent.ts:7160-7162`, `:7183`), at mode 0600 by default (`src/utils/fs.ts:392-415`).
- **API key** `~/.teamai/apikey`: written by init, mode 0600 (`src/api-key.ts:21-24`, `:46-58`). `source add-http` does not write it.
- **MCP configs** holding a resolved secret: mode 0600 (`src/mcp-reconcile.ts:4110`).
- **Webhook secret**: each endpoint's `secret` in `teamai.yaml` (`src/types.ts:4339`), used to sign requests (`src/webhook.ts:68-76`). Whether a real team commits it is team practice, which the code does not settle.

---

## Not verified

- **Bare `teamai script`** and the `source a2a-control` error path: commander 12 is declared (`package.json:75`) but not installed, so the exit codes here come from the commander test above, and the `a2a-control` path is not tested. The `a2a-control` error at `src/index.ts:736` also goes through commander's `error()`. `src/index.ts` has no `exitOverride`, so the codes come from commander's source, which this repo does not contain.
- **`doctor` check closures**: the check runner and names were read (`src/doctor.ts:857`, `:1120-1135`), not every closure, so writes without `--fix` are outside this note. `doctor.ts` has no direct write call, but the builders it awaits live in other modules and were not traced.
- **Per-tool file paths** for hooks, MCP configs, skill and rule copies: they come from each tool's `TOOLS` entry and `locate`. Not traced tool by tool.
- **`remove` for rules, agents and MCP**: `removeItem` in `src/resources/rules.ts:666`, `agents.ts:1118`, `mcp.ts:414` was located, not read.
- **`uninstall` plan and removal**: `buildRemovalPlan` (`src/uninstall.ts:1152-1680`) and `removeConfirmed` (`src/uninstall.ts:4116-4353`) were read in part. The plugin teardown and `removeTeamDocs` were not read in full.
- **Team clone location**: a workspace uninstall empties `getDataHome` (`src/types.ts:3876-3883`) except its kept entries (`src/uninstall.ts:1155`, `:3431-3439`). The default clone is `<teamaiHome>/team-repo` (`src/init.ts:2276`), so it goes unless a kept entry names it.
- **Hook handler bodies**: only the registry (`src/hook-handlers.ts:1354-1485`) was read.
- **`update`**: npm global layout and `updateRegisteredCopy` (`src/update.ts:1116-1215`) were not traced in full.
- **`stats`**: `readSessionOwnerState` seeds the owner file when it is missing and not in dry run (`src/session-owners.ts:388-395`). The owner file is `~/.teamai/dashboard/session-owners.jsonl` (`src/session-owners.ts:77`), one `{sessionId, dataHomeKey}` line per session, kept on this machine and not published to teamai-reports. The reports checkout refreshes when `usesBranchWorktree` holds, not in dry run (`src/stats.ts:66-68`; `src/utils/reports-branch.ts:105-116`).
- **Windows**: the WMI spawn's stdio and payload hand-off are in `33_Module_Detail_Root_B.md`.
- **Team script kill**: `runBudgeted` (`src/team-scripts.ts:288`) does not kill a script that outlives its budget. `detachChild` unrefs it and detaches its pipes (`src/team-scripts.ts:302-308`; `packages/shared/src/exec.ts:204-210`), and it is logged as still running (`src/team-scripts.ts:305`). The child runs on as an orphan when teamai exits too (`packages/shared/src/exec.ts:199-203`). The comment at `packages/shared/src/exec.ts:185-190` says a child that keeps writing after its read end closes gets SIGPIPE, so by the same reasoning a child that writes after teamai exits meets a closed pipe.
- **Exact text** of some messages I did not print in full, such as the `source browse` lines.
- **No command was run.** Every statement comes from reading the source. Nothing was written to the repository or to a home directory.
