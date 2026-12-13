# teamai CLI Command Reference
<!-- search-anchor: teamai CLI Command Reference, src/index.ts, src/session-flow/session-cmd.ts, src/pkg/register-command.ts, src/global-options.ts, src/workflow-commands.ts, src/session-flow/session-migrate-cmd.ts, manifest/projects.yaml, src/benchmark/plan.ts, src/pkg/commands.ts, src/skill-cmd.ts, TEAMAI_COMMAND_TABLE_ONLY, judge_pending, invoke_denied, pkgInstall, requiredOption, rolesInit, contributeCheckHandler, mrHintHandler, session-start, exitCode, invalid_report, teamai-self-improvement -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md) (chapter 4.1 CLI core)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Lists every CLI command and option, with the registration that implements it |
| **Architecture layer** | L1 entry (CLI core), with each group mapped to its component in the section table |
| **Upstream components** | Shell and AI tools that run `teamai`, and hook callbacks through `teamai hook-dispatch` |
| **Downstream components** | Each command's implementing component, listed in the group table |
| **Code entry** | `src/index.ts` (root and nested `.command(` registrations); `src/session-flow/` and `src/pkg/` for the rest |
| **Core mechanisms** | Commander registration; session-flow commands register only when argv includes "session" |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per command in its implementing component document |
| **Tech stack** | TypeScript, Node.js, Commander |
| **Scheduled tasks** | None stated |


**Scope.** Every command the `teamai` CLI registers with commander, hidden ones included, at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f` of `Tencent/teamai-cli` (checkout at `/Users/blackened-blue/Desktop/codespaces/teamai-cli`). Hidden commands and hidden options are listed and marked.

**Verified against code.** The file is verified against the code, not copied from the reference. Every registration below cites `file:line`, and each cited line was located by grep over `src/`. Option lists were extracted from the `.option`, `.requiredOption` and `.addOption` calls between each registration and its `.action(`. The CLI-served reference (`skill-data/core/references/commands.md`, 751 lines, generated) was compared flag by flag with the code; the differences are in each section's **Corrections** list. Where the two disagree, the code is used.

**Counts.**

| Item | Count |
|---|---|
| Registrations in `src/index.ts` (`grep -c '\.command('`) | 164 |
| of which on the root program (parent is `program`) | 44 |
| of which nested under a parent command | 120 |
| Registrations in `src/session-flow/` (conditional, see below) | 9 |
| Registrations in `src/pkg/register-command.ts` | 2 |
| **Total registrations** | **175** |
| Hidden commands (`{ hidden: true }`), all in `src/index.ts` | 10 |
| Visible commands | 165 |
| Hidden options (`.hideHelp()`), all in `src/index.ts` | 21 |
| Corrections against the reference (listed in each section's Corrections list) | 24 |

**Conditional registration.** The nine `session` subcommands from `src/session-flow/` are registered only when the process argv includes `session`, or when `TEAMAI_COMMAND_TABLE_ONLY` is set (`src/index.ts:1413-1420`, `src/session-flow/register-gate.ts:3-8`). Their rows are listed anyway.

**Component column.** Components are C1 to C13 as numbered in `13_CLI_Core_Design.md` and chapter 4 of `teamai-cli-Technical-Architecture.md`. Chapter 4 names no owner for some commands (recall, models, mcp, stats and others). For those, the component is the best fit from the module that holds the action, and the row is tagged (best fit).

**Method note.** No command was executed. Purposes are the `.description()` text in code, shortened to one line. Action wiring was checked separately: all 431 named imports across 390 dynamic-import sites in these four files resolve to an `export` of the module they name. The one site that resolves relative to `src/pkg/` (`src/pkg/register-command.ts:32`) was checked by hand: `pkgInstall` is exported at `src/pkg/commands.ts:216`.

**Legend.** `(req)` = `requiredOption`. `(hidden)` = option hidden with `.hideHelp()`; it works but is absent from `--help`. `Hidden: yes` = command registered with `{ hidden: true }`.

---

## Quick Reference

| Command group | What it does | Component | Implementing file(s) | Registered at (file:line) |
|---|---|---|---|---|
| Root and global options | `--dry-run`, `-v`, `-V`; pre-action migration and dry-run guard | C1 CLI core | `src/index.ts`, `src/global-options.ts` | `src/index.ts:123-131` |
| init | Configure provider, clone team repo, register member | C1 CLI core | `src/init.ts` (imported) | `src/index.ts:209` |
| Resource sync | push, pull, status, list | C2 Resource sync | `src/push.ts`, `src/pull.ts`, `src/status.ts` | `src/index.ts:236, 269, 289, 299` |
| Skills | List and inspect skills; per-user exclusion | C2 Resource sync | `src/skill-cmd.ts`, `src/skill-content.ts`, `src/exclude.ts` | `src/index.ts:312-389` |
| Members, roles, projects, tags | Manage manifest and subscriptions | C2 Resource sync | `src/members.ts`, `src/roles-cmd.ts`, `src/projects-cmd.ts`, `src/tags.ts` | `src/index.ts:398-648` |
| Team resources | remove, env, packages, script, source | C2 Resource sync | `src/remove.ts`, `src/env-commands.ts`, `src/pkg/commands.ts`, `src/script-commands.ts`, `src/source.ts` | `src/index.ts:417, 673-867`; `src/pkg/register-command.ts:41, 50` |
| MCP servers | List, inject and remove team MCP servers in tool configs | C2 Resource sync (best fit) | `src/mcp-cmd.ts`, `src/mcp-reconcile.ts` | `src/index.ts:1204-1228` |
| Hooks and hook plumbing | Install and remove hooks; hidden hook entry points | C5 Hooks | `src/hooks-cmd.ts`, `src/hook-dispatch-cli.ts`, `src/usage-tracker.ts` | `src/index.ts:1168-1193`, `1351-1367`, `1473`, `1586`, `1655`, `1935` |
| Models | Share model profiles and switch agents to them | C9 Tool adapters (best fit) | `src/models-cmd.ts` | `src/index.ts:1290-1344` |
| Workflow engine | Start, advance, report, answer, retry, resume, publish, cancel runs | C3 Workflow engine | `src/workflow-commands.ts`, `src/workflow/` | `src/index.ts:878-980` |
| Self-improvement | Start the self-improvement workflow for a scorer | C3 Workflow engine | `src/workflow-commands.ts` | `src/index.ts:989-993` |
| Benchmark | Plan, run, try, report benchmark suites | C8 Sessions and scoring | `src/workflow-commands.ts`, `src/benchmark/` | `src/index.ts:1005-1042` |
| Scoring | Label passes and sessions with scorers; scorer verbs | C8 Sessions and scoring | `src/score-commands.ts`, `src/score-verbs.ts` | `src/index.ts:1050-1154` |
| Sessions | save; platforms, push, pull, list, show, resume, search, rollback, migrate | C8 Sessions and scoring | `src/index.ts` (save); `src/session-flow/session-cmd.ts`, `src/session-flow/session-migrate-cmd.ts` | `src/index.ts:1392-1396`; `src/session-flow/session-cmd.ts:349-1026`; `src/session-flow/session-migrate-cmd.ts:696` |
| Digest | Weekly team digest, and the failure list an improvement starts from | C8 Sessions and scoring | `src/digest.ts`, `src/digest-failures.ts` | `src/index.ts:1423` |
| Dashboard | Local web UI; hidden report entry point | C4 Dashboard | `src/dashboard.ts`, `src/dashboard-collector.ts` | `src/index.ts:1451, 1460` |
| Contribute and recall | Contribute learnings; search, toggle, maintain and promote learnings | C7 Codebase knowledge (best fit) | `src/contribute.ts`, `src/recall.ts`, `src/maintenance/` | `src/index.ts:1599-1646`, `2270-2575` |
| Import | Import knowledge from dirs, repos, orgs, MRs, rule files, iWiki; 16 step verbs | C7 Codebase knowledge | `src/import.ts`, `src/import-from-repo.ts`, `src/import-local.ts`, `src/import-from-mr.ts`, `src/import-iwiki.ts` | `src/index.ts:1668-1921` |
| Codebase knowledge | Teamwiki inspection, lint, deep enrich; 8 enrich verbs | C7 Codebase knowledge | `src/codebase-cmd.ts`, `src/deep-enrich.ts`, `src/enrich-with-ai.ts` | `src/index.ts:1948-2140, 2245` |
| Review | Inspect and process pending-review items | C7 Codebase knowledge | `src/review-cmd.ts`, `src/review-branch.ts` | `src/index.ts:2159` |
| CI | Extract knowledge from an MR and post or write it; 4 verbs | C7 Codebase knowledge | `src/ci/extract-mr.ts` | `src/index.ts:2187-2235` |
| Maintenance and machine | doctor, update, uninstall, stats | C1 CLI core | `src/doctor.ts`, `src/update.ts`, `src/uninstall.ts`, `src/stats.ts` | `src/index.ts:431, 765, 775, 1380` |
| Webhooks and project binding | Webhook endpoints; bind a workspace to a ClawPro project | C1 CLI core (best fit) | `src/webhook.ts`, `src/local-agent.ts` | `src/index.ts:1239-1266, 1571` |

---

## 1. Global options

An option is accepted only on the subcommand that registers it. Commander refuses an unknown option, so a flag placed on a sibling subcommand fails (for example `--drain` or `--verbose` on the wrong command). The one exception is `skill get`, which allows unknown options (`src/index.ts:338`). Check the option against the command's own `--help`.

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai --dry-run` | Preview mode, no changes made; a command with no preview exits 1 without running | global | `src/global-options.ts:7` (applied at `src/index.ts:130`) | no |
| `teamai -v, --verbose` | Verbose output | global | `src/global-options.ts:8` (applied at `src/index.ts:130`) | no |
| `teamai -V, --version` | Output the version number (commander built-in, from `.version(version)`) | global | `src/index.ts:128` | no |

Corrections: none.

---

## 2. init (C1 CLI core)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai init [repo]` | Initialize teamai (configure Git provider, clone repo, register member) | `[repo]` (positional); `--repo`, `--http`, `--provider`, `--self`, `--token`, `--replace-token`, `--scope`, `--inherit-user-scope`, `--no-inherit-user-scope`, `--role`, `--project`, `--agent` (repeatable), `--force` | `src/index.ts:209` | no |

Corrections:
- `--replace-token` (`src/index.ts:217`) is registered but missing from the reference.
- `--token` help (`src/index.ts:216`) adds "unless --replace-token is passed" to the sk- token sentence.
- `--agent` help (`src/index.ts:227`) adds that the first tool teamai launches becomes `ai.tool`, and that repeated runs ask before rewriting config (`--force` rewrites without asking).

---

## 3. Resource sync: push, pull, status, list (C2 Resource sync)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai push` | Push local resources to team repo | `--all`, `--skill`, `--role`, `--project`, `--shared`, `--branch`, `--file`, `--path`, `--carried` (repeatable) | `src/index.ts:236` | no |
| `teamai pull` | Pull team resources and inject into local AI tools | `--silent`, `--force`, `--team-ref` | `src/index.ts:269` | no |
| `teamai status` | Show local vs team repo diff | `--all` | `src/index.ts:289` | no |
| `teamai list [type]` | List resources (skills, rules, docs, env, agents, hooks, mcp, workflows) | `--source` (default `all`), `--agent`, `--reveal`, `--json` | `src/index.ts:299` | no |

Corrections:
- `push --file <local file>` and `push --path <team path>` (`src/index.ts:247`, `:249`) are registered but missing from the reference. `--file` pushes one file byte for byte as a pull request to the team path `--path` names; `--path` cannot combine with `--skill`, `--role`, `--project`, `--shared`, `--all` or `--carried`.
- `list --json` (`src/index.ts:304`) is registered but missing from the reference.
- `list` description (`src/index.ts:300`) adds that a team folder over a teamai default shows how many of its files are its own and how many it inherits.

---

## 4. skill and skill exclude (C2 Resource sync)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai skill` | List and inspect skills (default: repo, installed agents, then the CLI-served catalog) | none | `src/index.ts:312` | no |
| `teamai skill list` | List team and installed skills, then the built-in catalog | `--json` | `src/index.ts:321` | no |
| `teamai skill get [names...]` | Print built-in skill content served by the installed CLI | `--full`, `--all`; unknown options are reported, not fatal (`.allowUnknownOption()`, `src/index.ts:338`) | `src/index.ts:332` | no |
| `teamai skill path <name>` | Print the packaged directory of a built-in skill | none | `src/index.ts:345` | no |
| `teamai skill show <name>` | Show skill card: source, namespace, description, contributors, tags, primary path, read command, installed agents (`src/skill-cmd.ts:52-112`) | none | `src/index.ts:353` | no |
| `teamai skill exclude` | Manage per-user skill and MCP server exclusion | none | `src/index.ts:362` | no |
| `teamai skill exclude list` | List excluded skills and MCP servers | none | `src/index.ts:371` | no |
| `teamai skill exclude add <skills...>` | Add skill(s) or MCP server(s) to the exclude list | none | `src/index.ts:380` | no |
| `teamai skill exclude remove <skills...>` | Remove skill(s) or MCP server(s) from the exclude list | none | `src/index.ts:389` | no |

Corrections: none.

---

## 5. members, roles, projects, tags (C2 Resource sync)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai members` | Manage team members (default action lists them) | none | `src/index.ts:398` | no |
| `teamai members list` | List team members | none | `src/index.ts:408` | no |
| `teamai roles` | Manage team roles and resource namespaces (default action lists roles) | none | `src/index.ts:446` | no |
| `teamai roles init` | Create a roles manifest for the team repo (admin) | none | `src/index.ts:459-460` (`rolesInit`, `src/roles-cmd.ts:26`) | no |
| `teamai roles list` | List all defined roles and your current role | `--json` | `src/index.ts:464` | no |
| `teamai roles set <primary>` | Set your primary role (refused when manifest/members.yaml assigns roles) | `--add <roles...>` | `src/index.ts:473` | no |
| `teamai roles add <id>` | Add a new role to the manifest (admin) | `--namespaces` (req), `-d, --description` | `src/index.ts:483` | no |
| `teamai roles remove <id>` | Remove a role from the manifest (admin) | none | `src/index.ts:494` | no |
| `teamai roles update <id>` | Update a role in the manifest (admin) | `--add-namespaces`, `--remove-namespaces`, `-d, --description` | `src/index.ts:503` | no |
| `teamai projects` | Manage multi-project resource distribution (default action lists projects) | none | `src/index.ts:517` | no |
| `teamai projects list` | List defined projects and the ones active in this directory | none | `src/index.ts:527` | no |
| `teamai projects set [ids...]` | Set the projects active in this directory; empty to clear | none | `src/index.ts:536` | no |
| `teamai projects add <id>` | Add a project to manifest/projects.yaml (admin) | `--namespaces` (req), `--name`, `-d, --description` | `src/index.ts:545` | no |
| `teamai projects update <id>` | Update a project in manifest/projects.yaml (admin) | `--add-namespaces`, `--remove-namespaces`, `--name`, `-d, --description` | `src/index.ts:557` | no |
| `teamai projects remove <id>` | Remove a project from manifest/projects.yaml (admin) | none | `src/index.ts:570` | no |
| `teamai projects members <id>` | List members registered for a project | none | `src/index.ts:579` | no |
| `teamai tags` | Manage tag-based skill and rule filtering (default action lists tags) | none | `src/index.ts:590` | no |
| `teamai tags list` | List all available tags and subscription status | none | `src/index.ts:599` | no |
| `teamai tags subscribe <tags...>` | Subscribe to tags | none | `src/index.ts:607` | no |
| `teamai tags unsubscribe <tags...>` | Unsubscribe from tags | none | `src/index.ts:616` | no |
| `teamai tags add <type> <name> <tags...>` | Add tags to a skill or rule in tags.yaml (admin); type must be `skills` or `rules` | none | `src/index.ts:625` | no |
| `teamai tags remove <type> <name> <tags...>` | Remove tags from a skill or rule in tags.yaml (admin); type must be `skills` or `rules` | none | `src/index.ts:648` | no |

Corrections: none (flags and parents match the reference).

---

## 6. remove, packages, script, env, source (C2 Resource sync)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai remove <type> <names...>` | Remove resource(s) from team repo and all local AI tools (skills, rules, agents, mcp) | `--force`, `--role`, `--project` | `src/index.ts:417` | no |
| `teamai packages [target]` | Install team npm packages and Claude plugins declared in teamai.yaml | `-g, --global`, `--registry`, `--npm`, `--claude` | `src/pkg/register-command.ts:41` | no |
| `teamai packages install [target]` | Same as `packages`, as an explicit subcommand | `-g, --global`, `--registry`, `--npm`, `--claude` | `src/pkg/register-command.ts:50` | no |
| `teamai script` | Run a Node script the team declared in teamai.yaml | none | `src/index.ts:787` | no |
| `teamai script run <event>` | Run preInit, postInit, prePull, postPull or postDeploy for this checkout | none | `src/index.ts:791` | no |
| `teamai env` | Manage team environment variables (default action lists them) | `--reveal` | `src/index.ts:799` | no |
| `teamai env list` | List team environment variables | `--reveal` | `src/index.ts:810` | no |
| `teamai env add <key> [value]` | Add or update a team variable, or declare a secret with `--secret` | `-d, --description`, `--secret`, `--url`, `--role`, `--project` | `src/index.ts:819` | no |
| `teamai env remove <key>` | Remove a team variable or declared secret | `--secret`, `--role`, `--project` | `src/index.ts:833` | no |
| `teamai env set <key>` | Set your value for a secret or env variable, on this machine (prompts without echo) | `--stdin`, `--from-env`, `--global` | `src/index.ts:845` | no |
| `teamai env unset <key>` | Remove your value for a secret or env variable from this machine | `--global` | `src/index.ts:857` | no |
| `teamai env exec <command...>` | Run a command with this directory's team env variables and secrets (put `--` before the command) | none | `src/index.ts:867` | no |
| `teamai source` | Manage cross-team skill sources (default action lists them) | none | `src/index.ts:673` | no |
| `teamai source add <repo>` | Add a cross-team source repo | `--name` | `src/index.ts:681` | no |
| `teamai source remove <name>` | Remove a source and clean up its skills | none | `src/index.ts:691` | no |
| `teamai source add-http <endpoint>` | Add an HTTP source (report, sync, ack) alongside a git main repo | `--token`, `--replace-token`, `--agent`, `--force` | `src/index.ts:700` | no |
| `teamai source remove-http` | Remove the HTTP source and clean up its resources | none | `src/index.ts:713` | no |
| `teamai source list` | List all configured sources | none | `src/index.ts:746` | no |
| `teamai source browse <name>` | Browse public skills from a source | none | `src/index.ts:754` | no |
| `teamai source reconcile-plugins` | Run the plugin reconcile worker (called by the session_start hook) | none | `src/index.ts:722` | yes |
| `teamai source a2a-control` | Poll the HTTP source for A2A configuration (OpenClaw or Hermes; C1 local agent) | `--agent`, `--report` | `src/index.ts:730` | yes |

The two hidden source commands are absent from the reference by design; their implementation is in `src/local-agent.ts` (C1).

Corrections:
- `source add-http --replace-token` (`src/index.ts:703`) is registered but missing from the reference.
- `source add-http --agent` help (`src/index.ts:704`) differs. The reference says hooks are injected into that tool only; the code says each agent keeps its own sk- token, and a working token is kept unless `--replace-token` is passed.

---

## 7. Maintenance and machine: doctor, update, uninstall, stats, webhook, bind-project (C1 CLI core)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai doctor` | Diagnose configuration issues; print the run mode (attended or unattended) and what set it | `--json`, `--fix` | `src/index.ts:431` | no |
| `teamai update` | Check for updates and upgrade the teamai CLI | `--check` | `src/index.ts:765` | no |
| `teamai uninstall` | Remove all teamai-managed resources and hooks from this machine | `--force`, `--keep-shared-hooks`, `--agent` | `src/index.ts:775` | no |
| `teamai stats` | Show local skill usage statistics | `--by-repo`, `--by-time` | `src/index.ts:1380` | no |
| `teamai webhook` | Manage webhook integrations for team notifications | none | `src/index.ts:1239` | no |
| `teamai webhook list` | List configured webhook endpoints | none | `src/index.ts:1243` | no |
| `teamai webhook test` | Send a test event to webhook endpoints | `--url` | `src/index.ts:1266` | no |
| `teamai bind-project` | Enroll the current workspace in HTTP local-agent sync and bind it to a ClawPro project | `--project-id`, `--skip` | `src/index.ts:1571` | no |

Corrections:
- `uninstall --keep-shared-hooks` (`src/index.ts:778`) is registered but missing from the reference. It keeps machine-wide hooks during a workspace uninstall, for legacy workspaces not registered in this home.

---

## 8. mcp (C2 Resource sync)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai mcp` | Manage team MCP servers across AI tools | none | `src/index.ts:1204` | no |
| `teamai mcp list` | List team MCP servers and their per-tool install status | none | `src/index.ts:1208` | no |
| `teamai mcp inject` | Inject team MCP servers into all AI tool configs | `--dry-run`, `--force` | `src/index.ts:1217` | no |
| `teamai mcp remove` | Remove all teamai-managed MCP servers from AI tool configs | none | `src/index.ts:1228` | no |

Corrections: none.

---

## 9. Hooks and hook plumbing (C5 Hooks)

The hidden rows are the entry points AI tools and the CLI call themselves. They are not for typing.

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai hooks` | Manage teamai hooks in AI tool settings | none | `src/index.ts:1168` | no |
| `teamai hooks list` | List hook install status and the effective built-in (A) and team (B) hooks | none | `src/index.ts:1172` | no |
| `teamai hooks inject` | Inject teamai hooks into all AI tool settings | `--silent` | `src/index.ts:1181` | no |
| `teamai hooks remove` | Remove teamai hooks from all AI tool settings | none | `src/index.ts:1193` | no |
| `teamai track [toolName] [toolInput]` | Track a tool usage event (called by the PostToolUse hook) | `--stdin`, `--tool` | `src/index.ts:1351` | yes |
| `teamai track-slash` | Track a slash command usage (called by the UserPromptSubmit hook) | `--stdin`, `--tool` | `src/index.ts:1367` | yes |
| `teamai hook-dispatch <event> [hookArgs...]` | Unified hook dispatcher for all teamai hooks of one event. Several options are internal (`--copilot-global`, `--bg-only`, `--stdin-file`, `--team-hook-*`) and are visible in `--help` but documented as "Internal" | `--stdin`, `--tool`, `--matcher`, `--copilot-global`, `--bg-only`, `--stdin-file`, `--team-hooks`, `--team-hook-id`, `--team-hook-gate`, `--team-hook-command`, `--team-hook-timeout` | `src/index.ts:1473` | yes |
| `teamai contribute-check` | Check if a session qualifies for contribution (Stop hook: `src/hook-handlers.ts:1396` registers `contributeCheckHandler` on `stop`; the command's own description at `src/index.ts:1588` still says PostToolUse) component C7 (best fit) | `--stdin`, `--tool` | `src/index.ts:1586` | yes |
| `teamai todowrite-hint` | Remind the agent to invoke teamai-recall when TodoWrite is used (PostToolUse hook) | `--stdin`, `--tool` | `src/index.ts:1655` | yes |
| `teamai mr-hint` | Hint the AI about recently merged but un-imported MRs (SessionStart hook: `src/hook-handlers.ts:1365` registers `mrHintHandler` on `session-start`) component C7 (best fit) | `--stdin`, `--tool` | `src/index.ts:1935` | yes |

Corrections: none for the visible `hooks` rows. The hidden commands are absent from the reference by design.

---

## 10. models (C9 Tool adapters, best fit)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai models` | Share gateway model profiles and switch agents to them | none | `src/index.ts:1290` | no |
| `teamai models list [profile]` | Show team and personal profiles, or one profile, and the agents using them | none | `src/index.ts:1294` | no |
| `teamai models add <id>` | Add a personal model profile stored only on this machine | `--name`, `--protocol`, `--base-url`, `--model`, `--from-env`, `--api-key-stdin` | `src/index.ts:1299` | no |
| `teamai models configure <profile>` | Set the API key of a profile, or edit a personal profile | `--from-env`, `--api-key-stdin`, `--name`, `--base-url`, `--protocol`, `--model` | `src/index.ts:1310` | no |
| `teamai models switch [profile]` | Point agents at a model profile; omit the profile to pick one | `--agent` (repeatable), `--model`, `--dry-run` | `src/index.ts:1321` | no |
| `teamai models restore` | Restore agent model settings captured before the first TeamAI switch | `--agent` (repeatable), `--dry-run` | `src/index.ts:1333` | no |
| `teamai models remove <profile>` | Remove a personal model profile without changing agent settings | none | `src/index.ts:1344` | no |

Corrections: none.

---

## 11. workflow (C3 Workflow engine)

Workflow subcommands take a run id; `start` takes a workflow name. The `--driver` help text in the code now names `host` and driver definitions, which the reference does not.

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai workflow` | Run a validated workflow from `workflows/<name>.yaml` or `workflows/<name>/WORKFLOW.yaml` | none | `src/index.ts:878` | no |
| `teamai workflow start <name>` | Create a run and drive it (or print its describe reply with `--describe`) | `--describe`, `--driver`, `--parallel`, `--confirmed`, `--hitl`, `--no-judge`, `--tools`, `--auto-approve`, `--inputs`, `--timeout`, `--sandbox` | `src/index.ts:882` | no |
| `teamai workflow next <run>` | Get a lease, hitl, wait or done JSON envelope | `--prepare`, `--attempt`, `--adopt`, `--json`, `--driver`, `--wait`, `--takeover`, `--confirmed`, `--choice`, `--ack` | `src/index.ts:901` | no |
| `teamai workflow report <run>` | Report the outcome of a leased step; prints a JSON envelope | `--json`, `--driver`, `--attempt`, `--model-unavailable` | `src/index.ts:919` | no |
| `teamai workflow respond <run> <step> <choice>` | Answer a waiting approve (yes/no) or choose HITL request | `--json`, `--driver`, `--note`, `--pass` | `src/index.ts:931` | no |
| `teamai workflow retry <run> <step>` | Retry a leased or stopped step, or a HITL request, with a new pass and revision | none | `src/index.ts:943` | no |
| `teamai workflow resume [run]` | Continue a run with the local driver, or the current session with `--driver skill`; without a run id, lists resumable runs | `--next`, `--pool`, `--driver`, `--parallel`, `--hitl`, `--no-judge`, `--tools`, `--auto-approve`, `--no-auto-approve`, `--claim`, `--confirmed`, `--sandbox` | `src/index.ts:951` | no |
| `teamai workflow publish <run>` | Publish a run's state to teamai-reports so another member or a runner can continue it | `--sessions` | `src/index.ts:971` | no |
| `teamai workflow cancel <run> [step]` | Cancel a whole run, or one step and its open descendants | `--release <attempt>` | `src/index.ts:980` | no |

Corrections:
- `workflow resume --pool [name]` (`src/index.ts:954`) is registered but missing from the reference. With `--next`, it takes the oldest attempt a fleet pool offers instead of a run.
- `workflow cancel --release <attempt>` (`src/index.ts:982`) is registered but missing from the reference. It lets go of an attempt whose runtime cannot confirm its stop.
- `workflow start --driver` help (`src/index.ts:885`) adds `host` (a run whose steps need no AI tool) and driver definitions (`drivers/<name>.yaml`, or a shipped `teamai-<name>`).
- `workflow resume` description (`src/index.ts:952`), `--driver` help (`src/index.ts:955`) and `--confirmed` help (`src/index.ts:963`) differ from the reference: resume reruns with the driver definition last used, and mentions fleet attempts.
- `workflow cancel` description (`src/index.ts:981`) adds that an attempt on a fleet pool is withdrawn, or its member stops and pushes its work.
- `workflow next --json` help (`src/index.ts:906`) adds the `exec` key (false when the driver runs no command).
- `workflow report --json` help (`src/index.ts:921`) adds `exitCode` for command steps, with the `invalid_report` rule for benchmark check steps.

---

## 12. self-improvement (C3 Workflow engine)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai self-improvement` | Improve the team's harness from a scorer's repeated failures; one pull request per run | none | `src/index.ts:989` | no |
| `teamai self-improvement run <scorer>` | Start the workflow `teamai-self-improvement` with inputs `scorer` and `suite`, and drive it | `--suite` (default `benchmarks/regressions`), `--driver`, `--tools`, `--sandbox` | `src/index.ts:993` | no |

Corrections:
- `--suite` default is `benchmarks/regressions` (`src/index.ts:995`); the reference does not state the default.

---

## 13. benchmark (C8 Sessions and scoring)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai benchmark` | Run a benchmark suite, and the commands its run's steps run | none | `src/index.ts:1005` | no |
| `teamai benchmark run <suite>` | Plan the suite, then start the workflow `teamai-benchmark` and drive it | `--driver`, `--sandbox`, `--member-aliases`, `--task` (repeatable), `--arm` (repeatable), `--fail-on-regression` | `src/index.ts:1009` | no |
| `teamai benchmark try <task-file>` | Try one task file before it joins a suite; creates no run | none | `src/index.ts:1023` | no |
| `teamai benchmark plan <suite>` | First step of a benchmark run: freeze the team revision and print the plan | `--aliases`, `--tasks`, `--arms` | `src/index.ts:1031` | no |
| `teamai benchmark report` | Finally step of a benchmark run: classify trials and write the benchmark record | none | `src/index.ts:1042` | no |
| `teamai benchmark check` | Run the check of a benchmark step in its clone; `--baseline` or `--trial` (not a command: the check runs as a workflow step, `src/benchmark/plan.ts:430`, and `src/index.ts:1006` says check steps run each task's own check) | `--baseline`, `--trial` (per the reference) | **not registered** (no `.command('check')` in `src/`) | n/a |

Corrections:
- `benchmark check` is in the reference (with `--baseline` and `--trial`) but is not registered anywhere in `src/`. Grep for `.command('check'` and `command("check")` found nothing. A benchmark step reaches its check another way: `src/benchmark/plan.ts:430` adds a `check` step (`command: task.judge.check.run`, `workspace: 'continue'`) to each trial, and `src/index.ts:1006` says check steps run each task's own check. The reference line should be removed or the command restored.
- `benchmark run` description (`src/index.ts:1010`) adds that the command exits 1 on a checks gate (a baseline or trial check that could not run) and a results gate (no trial produced a result and a trial ended in an error).
- `benchmark report` description (`src/index.ts:1043`) adds the `unchecked` and `unmeasured` output fields.
- The `benchmark` parent description (`src/index.ts:1006`) adds that `check` steps run each task's own check.

---

## 14. score (C8 Sessions and scoring)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai score` | Label a workflow pass or a finished agent session with team scorers | `--run`, `--step`, `--pass`, `--session`, `--source`, `--team-session`, `--author`, `--label`, `--scorer` (repeatable), `--driver`, `--batch`, `--push`, `--drain` | `src/index.ts:1050` | no |
| `teamai score plan` | Step verb: sample each scorer on the subject and open the marks for the run | `--subject`, `--scorers`, `--batch`, `--demand` | `src/index.ts:1073` | no |
| `teamai score evidence` | Step verb: write the evidence of one group into `$TEAMAI_RUN_DIR` | `--subject`, `--scorers` | `src/index.ts:1085` | no |
| `teamai score stage <stage>` | Step verb: one stage that may decide a delivered pass before its judge (check, ci, protected) | `<stage>` (argument), `--evidence`, `--wait` | `src/index.ts:1095` | no |
| `teamai score label` | Step verb: the labels of one group, computed from the stage or the judge's answer | `--evidence`, `--answer`, `--judge` | `src/index.ts:1106` | no |
| `teamai score write` | Step verb: write labels to `scores/labels.jsonl` and the pending outbox | `--evidence` | `src/index.ts:1117` | no |
| `teamai score publish` | Step verb: stage pending labels into scores/<username> on teamai-reports | none | `src/index.ts:1126` | no |
| `teamai score settle` | Step verb: record a failed attempt of each scorer after a group's verb broke | `--subject`, `--scorers` | `src/index.ts:1134` | no |
| `teamai score report` | Step verb of a teamai-try-scorer run: the label each scorer file gave the session | `--labels`, `--control` | `src/index.ts:1144` | no |
| `teamai score subjects` | List subjects to start teamai-score on (`--run`, `--calibration`, `--lapsed`) | `--run`, `--step`, `--calibration`, `--lapsed` | `src/index.ts:1154` | no |

Corrections:
- The `score` description (`src/index.ts:1051`) adds that a scorer may be a folder, `scorers/<name>/SCORER.md`, as well as `scorers/<name>.md`. The reference describes only the file form.

---

## 15. session (C8 Sessions and scoring)

`save` is registered on the root program's `session` command (`src/index.ts`). The other nine subcommands are registered from `src/session-flow/` only when argv includes `session` (see the header).

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai session` | Session recording, cross-platform migration and team sync | none | `src/index.ts:1392` | no |
| `teamai session save` | Record a privacy-scrubbed summary of a session to a local monthly log | `--session-id`, `--push`, `--force`, `--include-prompt`, `--scope` | `src/index.ts:1396` | no |
| `teamai session platforms` | List supported and installed AI agent platforms | none | `src/session-flow/session-cmd.ts:349` | no |
| `teamai session push` | Push local sessions to the team repo | `--source`, `--session`, `--repo-root`, `--cwd`, `--limit` (default 5), `--all`, `-y, --yes`, `--scrub` | `src/session-flow/session-cmd.ts:366` | no |
| `teamai session pull` | Pull team sessions for the current project | `--repo-root`, `--cwd`, `--all` | `src/session-flow/session-cmd.ts:677` | no |
| `teamai session list` | List team sessions; with `--finished`, the finished sessions of this machine; with `--suite`, benchmark candidates | `--repo-root`, `--cwd`, `--author`, `--all`, `--finished`, `--idle`, `--within`, `--publish`, `--scorers`, `--suite`, `--sizes`, `--json` | `src/session-flow/session-cmd.ts:778` | no |
| `teamai session show <sessionId>` | Print a session's transcript (this machine's, or a pushed one with `--team-session`) | `--source`, `--team-session`, `--author`, `--suite`, `--cwd`, `--json` | `src/session-flow/session-cmd.ts:862` | no |
| `teamai session resume <sessionName>` | Restore a team session to a local platform | `--platform` (req), `--repo-root`, `--cwd`, `--author` | `src/session-flow/session-cmd.ts:877` | no |
| `teamai session search <query>` | Search team session content | `--repo-root`, `--cwd`, `--limit` (default 10), `--all` | `src/session-flow/session-cmd.ts:964` | no |
| `teamai session rollback <sessionId>` | Roll back a migration (delete the target session) | `--platform` (req), `--cwd` | `src/session-flow/session-cmd.ts:1026` | no |
| `teamai session migrate [sessionId]` | Migrate a session from one platform to another, or archive it on the same platform | `-s, --source`, `-t, --target`, `--cwd`, `--target-cwd`, `--push`, `--repo-root`, `--scrub`, `--all`, `--limit`, `-y, --yes`, `--json` | `src/session-flow/session-migrate-cmd.ts:696` (called from `src/session-flow/session-cmd.ts:362`) | no |

Corrections:
- `session list --idle` help (`src/session-flow/session-cmd.ts:785`) now says the default comes from teamai-finished-sessions' `params.yaml` (6h unless the team changed it), and the example is `1h`. The reference shows `6h` as the example.

---

## 16. digest (C8 Sessions and scoring)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai digest` | Generate weekly team activity digest; with `--json`, print what an improvement starts from | `--json`, `--scorer`, `--suite` (default `benchmarks/regressions`), `--proposal` | `src/index.ts:1423` | no |

Corrections: none. The `--suite` default is shown in code at `src/index.ts:1427`.

---

## 17. dashboard (C4 Dashboard)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai dashboard` | Start the AI coding session dashboard (Web UI) | `-p, --port` (default 3721) | `src/index.ts:1451` | no |
| `teamai dashboard-report` | Report session state to the dashboard (called by hooks) | `--stdin`, `--tool` | `src/index.ts:1460` | yes |

Corrections:
- The default port, 3721 (`src/index.ts:1453`), is not stated in the reference. The reference shows `-p, --port <port>` only.

---

## 18. contribute and recall (C7 Codebase knowledge, best fit)

`recall`, `contribute` and the maintenance verbs work on the team's learnings. Chapter 4 of the architecture names no owner for them. The recall module is documented in `15_Additional_Modules_Design.md` section 1 and `src/recall.ts`.

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai contribute` | Contribute session knowledge to the team repo; `projects list` shows the default destination | `--file`, `--title`, `--namespace`, `--session-id`, `--scope` | `src/index.ts:1599` | no |
| `teamai recall [query...]` | Search the team learnings knowledge base | `--depth` (default `context`), `--check`, `--caller` (hidden option) | `src/index.ts:1615` | no |
| `teamai recall disable` | Disable automatic knowledge-base recall | none | `src/index.ts:1628` | no |
| `teamai recall enable` | Enable automatic knowledge-base recall | none | `src/index.ts:1637` | no |
| `teamai recall status` | Show recall feature status | none | `src/index.ts:1646` | no |
| `teamai recall feedback` | Record manual feedback for a recalled document | `--positive`, `--negative` | `src/index.ts:2270` | no |
| `teamai recall maintenance` | Automatic maintenance of the team knowledge base (prune, confidence, quality drafts) | `--prune`, `--threshold`, `--archive`, `--confidence-writeback`, `--update-quality`, `--json`, `--dry-run` | `src/index.ts:2281` | no |
| `teamai recall maintenance stale` | Step verb of teamai-draft-learning-updates: list stale entries | none | `src/index.ts:2397` | no |
| `teamai recall maintenance draft-context` | Step verb: content of one stale entry and the learnings adopted instead | `--path` (req), `--doc-id` (req) | `src/index.ts:2411` | no |
| `teamai recall maintenance write-draft` | Step verb: write a draft update beside a stale entry | `--path` (req), `--draft` (req) | `src/index.ts:2430` | no |
| `teamai recall maintenance draft-report` | Step verb: report what drafting did | `--results` (req) | `src/index.ts:2441` | no |
| `teamai recall promote [learningId]` | List learnings ready to promote; with an id, start teamai-promote-learning | `--category` (`skills`, `rules`, `docs`), `--dry-run` | `src/index.ts:2451` | no |
| `teamai recall maintenance promote-candidate` | Step verb of teamai-promote-learning: the learning to promote | `--learning` (req) | `src/index.ts:2508` | no |
| `teamai recall maintenance promote-category` | Step verb: the category to promote to, and why | `--given`, `--chosen`, `--reason`, `--suggested` (all req) | `src/index.ts:2536` | no |
| `teamai recall maintenance promote-publish` | Step verb: write the promoted entry and open a pull request | `--learning`, `--category`, `--reason`, `--content`, `--content-failure` | `src/index.ts:2549` | no |
| `teamai recall maintenance promote-mark` | Step verb: mark the learning as promoted and publish the mark | `--learning`, `--published` | `src/index.ts:2575` | no |

Corrections: none. The flags match the reference.

Note: `--dry-run` is read from the root program here as well (`src/index.ts:2300`, `:2457`), so the command's own declaration does not set it.

---

## 19. import (C7 Codebase knowledge)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai import` | Import knowledge from local directories, repos, orgs, MRs, AI tools' rule files, or iWiki | `--dir`, `--from-tools`, `--from-claude` (hidden option), `--from-mr <url...>` (variadic), `--no-discussions`, `--from-iwiki`, `--resume` (hidden option), `--all`, `--output` (hidden option), `--from-repo`, `--ssh` (hidden option), `--domain` (hidden option), `--from-repo-list`, `--concurrency` (hidden option), `--incremental`, `--skip-enrich`, `--max-files`, `--from-org`, `--max-repos` (hidden option), `--exclude-archived` (hidden option), `--include-pattern` (hidden option), `--exclude-pattern` (hidden option), `--skip-import` (hidden option), `--iwiki-dual` (hidden option), `--require-review` (hidden option), `--cache-status`, `--cache-gc`, `--json`, `--max-bytes` (hidden option), `--stale-days` (hidden option) | `src/index.ts:1668` | no |
| `teamai import scan-rules` | Step verb of teamai-import-rules: list rule files of every AI tool | none | `src/index.ts:1744` | no |
| `teamai import read-candidate` | Step verb of teamai-import-learnings: read the start of a file to classify | `--file` (req) | `src/index.ts:1752` | no |
| `teamai import classify-reply` | Step verb: read what the AI tool said a file is | `--path` (req), `--reply` (req) | `src/index.ts:1761` | no |
| `teamai import write-learnings` | Step verb: write accepted items into rules/, docs/ or learnings/ | `--classified` (req), `--reviewed`, `--target` (req), `--by-type` (req) | `src/index.ts:1771` | no |
| `teamai import publish-rules` | Step verb of teamai-import-rules: commit and push what the import wrote | `--kept` (req), `--written` (req), `--target` (req), `--by-type` (req) | `src/index.ts:1783` | no |
| `teamai import fetch-mr` | Step verb of teamai-import-from-mr: read a merged MR or PR with its review threads | `--url` (req), `--mrs` (req), `--threads` | `src/index.ts:1796` | no |
| `teamai import draft-mr` | Step verb: keep the learning the AI tool wrote for an MR | `--url` (req), `--title` (req), `--reply` (req) | `src/index.ts:1807` | no |
| `teamai import publish-mr` | Step verb: publish accepted learnings and update the teamwiki | `--extracted` (req), `--reviewed`, `--target` (req), `--drafts` (req) | `src/index.ts:1818` | no |
| `teamai import finish-mr` | Step verb: sum up a run of several MRs | `--extracted` (req) | `src/index.ts:1830` | no |
| `teamai import fetch-iwiki` | Step verb of teamai-import-from-iwiki: download the pages of an iWiki space or page | `--source` (req), `--dual` | `src/index.ts:1840` | no |
| `teamai import publish-iwiki` | Step verb: link pages to the teamwiki and push what the import wrote | `--kept`, `--written`, `--target`, `--by-type`, `--documents` (all req) | `src/index.ts:1850` | no |
| `teamai import write-sections` | Step verb: write business API, external knowledge and glossary sections | `--source` (req), `--reply`, `--failure`, `--sections-dir` (req), `--review-dir` (req), `--review` | `src/index.ts:1863` | no |
| `teamai import stage` | Step verb of teamai-import-from-repo: fetch or read a repo and extract it into a staging teamwiki | `--item` (req), `--settings` (req), `--wiki-root` (req) | `src/index.ts:1878` | no |
| `teamai import publish` | Step verb: publish an item's staged evidence into the teamwiki | `--item`, `--settings`, `--wiki-root`, `--stage`, `--slug` (all req); `--narrative`, `--narrative-failure` | `src/index.ts:1889` | no |
| `teamai import finish-item` | Step verb: record how an item's deep enrich ended and the commit imported | `--item`, `--settings`, `--wiki-root`, `--mode`, `--slug` (all req); `--head`, `--deep`, `--deep-failure` | `src/index.ts:1905` | no |
| `teamai import finish` | Step verb: once every item settled, rebuild indexes, publish the batch and sum it up | `--mode`, `--wiki-root`, `--settings`, `--results` (all req); `--skipped` | `src/index.ts:1921` | no |

Corrections: none. Every flag in the reference matches a flag in code, and the hidden flags are marked hidden in both.

---

## 20. codebase and deep-enrich (C7 Codebase knowledge)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai codebase` | Inspect and maintain the teamwiki that `teamai import` writes | `--project` (hidden option), `--upgrade-wiki` (hidden option), `--lint`, `--reconcile`, `--deep-enrich`, `--fix` (hidden option), `--status`, `--severity` (hidden option), `--json`, `--output` (hidden option) | `src/index.ts:1948` | no |
| `teamai codebase deep-enrich-plan` | Step verb of teamai-codebase-deep-enrich: list components and what is missing | `--wiki-root` (req), `--codebase` (req), `--max-modules` | `src/index.ts:1986` | no |
| `teamai codebase deep-enrich-write` | Step verb: write one component's design doc, or the architecture overview | `--wiki-root` (req), `--codebase` (req), `--component`, `--architecture`, `--text`, `--failure` | `src/index.ts:2010` | no |
| `teamai codebase deep-enrich-graph` | Step verb: write the deterministic graph docs and say whether scenarios are needed | `--wiki-root` (req), `--codebase` (req), `--max-modules` | `src/index.ts:2039` | no |
| `teamai codebase deep-enrich-finish` | Step verb: write scenarios, indexes and quality reports; say which docs are missing | `--wiki-root` (req), `--codebase` (req), `--max-modules`, `--scenarios`, `--scenarios-failure` | `src/index.ts:2055` | no |
| `teamai codebase deep-enrich-publish` | Step verb: commit and push the codebase's evidence and docs | `--wiki-root` (req), `--codebase` (req) | `src/index.ts:2074` | no |
| `teamai codebase enrich-plan` | Step verb of teamai-codebase-enrich: list modules with at least five facts | `--wiki-root` (req), `--codebase` (req) | `src/index.ts:2112` | no |
| `teamai codebase enrich-summary` | Step verb: read the AI answers about each module for the domain prompt | `--codebase` (req), `--results` (req) | `src/index.ts:2126` | no |
| `teamai codebase enrich-write` | Step verb: write `_manifest.json` and `_domains.json` | `--wiki-root` (req), `--codebase` (req), `--results` (req), `--domain`, `--domain-failure` | `src/index.ts:2140` | no |
| `teamai deep-enrich` | Run deep AI knowledge generation for an imported repo, as `codebase --deep-enrich` does, without publishing | `--project` (req), `--wiki-root`, `--max-modules` | `src/index.ts:2245` | yes |

Corrections: none. The hidden `deep-enrich` command is absent from the reference by design.

---

## 21. review (C7 Codebase knowledge)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai review [id]` | Inspect and process `.teamai/pending-review.jsonl` items; with `--branch`, run read-only health checks on a team repo branch | `--apply`, `--reject`, `--reason`, `--all-apply`, `--max-risk` (default `medium`), `--branch`, `--json` | `src/index.ts:2159` | no |

Corrections: none.

---

## 22. ci (C7 Codebase knowledge)

| Command | Purpose | Options | Registered at | Hidden |
|---|---|---|---|---|
| `teamai ci` | CI pipeline integration commands | none | `src/index.ts:2187` | no |
| `teamai ci extract-mr` | Extract knowledge from an MR or PR and post it as a comment or write it to the team repo | `--url` (req), `--mode` (default `comment`), `--team-repo`, `--comment-marker`, `--write-mode`, `--output`, `--individual-comments`, `--no-discussions` | `src/index.ts:2191` | no |
| `teamai ci comment` | Step verb of teamai-ci-extract-mr: post the drafted learning on the MR | `--url`, `--learnings`, `--marker`, `--individual`, `--preview` (all req) | `src/index.ts:2209` | no |
| `teamai ci write` | Step verb: update the teamwiki and write the drafted learning, then commit and push | `--url`, `--learnings`, `--team-repo`, `--individual`, `--preview` (all req) | `src/index.ts:2222` | no |
| `teamai ci artifacts` | Step verb: write the drafted learning into a directory as `learning.md` | `--learnings` (req), `--dir` (req) | `src/index.ts:2235` | no |

Corrections: none.

---

## Not verified

1. **Behaviour.** No command was executed. Purposes come from each command's `.description()` text. Action bodies were checked only for the existence of the named import they call, not for what the callee does. Exit codes, JSON envelope shapes and step-verb contracts (for example `65` for input rejected, `judge_pending`, `invoke_denied`) are taken from help text and are (best fit) in behaviour. Checked in code, not run: `INPUT_REJECTED_EXIT = 65` (`src/workflow/protocol.ts:1099`), `judge_pending` (`src/scorers/score-answer.ts:178`), `invoke_denied` (`src/workflow/protocol.ts:293`); none was executed.
2. **`teamai benchmark check`.** Listed in the reference, not registered in `src/`. Its runtime path is the workflow `check` step (`src/benchmark/plan.ts:430`); see the benchmark table row.
3. **Session-flow commands** (`session platforms`, `push`, `pull`, `list`, `show`, `resume`, `search`, `rollback`, `migrate`). Their registration is conditional on argv containing `session`. Their behaviour was checked only as far as registration and option wiring; the command table was not built with `TEAMAI_COMMAND_TABLE_ONLY`.
4. **Internal hook flags.** The `hook-dispatch` flags marked "Internal" in their help (`--copilot-global`, `--bg-only`, `--stdin-file`, `--team-hook-*`) are visible in `--help`. Their effect was not traced.
5. **Reference provenance.** `commands.md` in the installed package was not matched to a specific build. The comparison assumes it reflects some older state of this commit; differences are reported as corrections, but its generation time is unknown (best fit). Checked: the repo copy `skill-data/core/references/commands.md` was last committed on 2026-11-18 (`git log`), and `scripts/check-docs.mjs` does not name it; the installed copy is not in the checkout.
6. **Component assignments** tagged as a best fit (contribute and recall, mcp, models, webhook and bind-project, contribute-check, mr-hint) are best fits, not confirmed against chapter 4 or the design documents. Checked: the component names used in the tables ("Resource sync", "Tool adapters") do not occur in `src/`, `docs/dev/` or `scripts/`; the C1 to C13 in `docs/dev/workflow-engine.md` are workflow transition rows, a different scheme.
7. **Hidden-option parity.** The 21 `.hideHelp()` options all appear in the reference, so the reference does not omit any hidden option. Options registered without `.hideHelp()` but described as internal are listed in the hook plumbing row and in the Not verified item 4.
