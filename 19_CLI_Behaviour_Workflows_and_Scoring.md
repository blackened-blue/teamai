# CLI Behaviour: models, workflow, self-improvement, benchmark, score, session, digest
<!-- search-anchor: CLI Behaviour: models, workflow, self-improvement, benchmark, score, session, digest, src/workflow-commands.ts, src/index.ts, src/models-cmd.ts, src/workflow/engine.ts, src/score-verbs.ts, src/workflow/store.ts, src/score-commands.ts, src/workflow/run-controls.ts, src/benchmark/start.ts, src/dry-run-guard.ts, invalid_arguments, nested_workflow, run_unreadable, teamai-benchmark, invalid_json, invalid_inputs, teamai-self-improvement, confirm_needed, workflow_not_found, workflow_namespace_conflict, not-installed, invoke_denied -->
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



Behaviour reference for CLI groups 10 to 16 of `16_CLI_Command_Reference.md`. The reference gives names and options. This file gives what each command prints, its exit codes, its refusal rules, and what it writes.

- Code: `/Users/blackened-blue/Desktop/codespaces/teamai-cli`, commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`.
- Paths are relative to the repo root. A citation `src/<file>.ts:12` means line 12 of `/Users/blackened-blue/Desktop/codespaces/teamai-cli/src/<file>.ts`.
- Method: read-only. Each command was traced from its Commander registration in `src/index.ts` into its handler and the engine modules it calls. No `teamai` command was run.
- A claim the trace did not reach is named as such. See "Not verified" at the end.
- Generated 2026-11-28.

## Summary

| Command | Purpose | Exit 0 | Exit 1 | Writes |
|---|---|---|---|---|
| `models list` | Show profiles | list printed | profile cannot resolve | none |
| `models add <id>` | Add a personal profile | saved | duplicate id throws | `models/models.yaml`, `models/values.json` |
| `models configure <profile>` | Set a key or edit a personal profile | saved | team edit, no key | values or profiles file |
| `models switch [profile]` | Point agents at a profile | no failed or skipped result | any `failed` or `skipped` | agent settings, `managed.json` |
| `models restore` | Undo TeamAI model switches | results printed | any `failed` or `skipped` | agent settings |
| `models remove <profile>` | Delete a personal profile | saved | team profile or unknown id | profiles and values files |
| `workflow start <name>` | Create a run and drive it | run `succeeded` | refusal, or run `failed`/`cancelled` | run file, locks, folder pins |
| `workflow next <run>` | Lease the next step (JSON) | envelope | error envelope | run file, prepared places |
| `workflow report <run>` | Report a leased step | envelope | error envelope | run file, attempt results |
| `workflow respond <run> <step> <choice>` | Answer a HITL request | answered | error envelope | run file |
| `workflow retry <run> <step>` | Re-run a stopped step | retried | error envelope | run file, cleanup lock |
| `workflow resume [run]` | Continue a run here, or list | driven to end, or list | refusal, bad option | run file, handoff claim |
| `workflow publish <run>` | Publish run state | data envelope | error envelope | teamai-reports |
| `workflow cancel <run> [step]` | Cancel a run or step | cancelled | error envelope | run file, attempt stop |
| `roles set <role>` (not under `workflow`) | Set this member's roles | success | assigned, bad manifest, unknown role | local config, pull state |
| `self-improvement run <scorer>` | Start `teamai-self-improvement` | run `succeeded` | refusal, or run `failed`/`cancelled` | run file, whatever the workflow writes |
| `benchmark run <suite>` | Start `teamai-benchmark` | no `finally` step failed | preflight refusal, failed `finally` | run file, benchmark record |
| `benchmark try <file>` | Check one task, no run | envelope | error envelope | temporary commit cache under `os.tmpdir()`, removed after (`src/benchmark/start.ts:689`, `:708`) |
| `benchmark plan <suite>` | Plan step of a run | plan JSON | `code: message` on stderr | commit cache under the data home, `benchmarks/objects/<sha256(repo)[:16]>.git` (`src/workflow/place/clone.ts:131-132`) |
| `benchmark report` | Report step of a run | report JSON | `code: message` on stderr | `benchmark.json`, publish queue |
| `benchmark check` | Not registered | n/a | n/a | n/a |
| `score` | Label a pass or session | envelope with labels | refusal, conflict, failed run | run via workflow, labels |
| `score --drain` | Drain finished sessions | lines printed | any drain failure | archive, labels |
| `score plan` ... `subjects` (9 verbs) | Steps of teamai-score | JSON on stdout | error JSON, stderr line | evidence, labels, marks |
| `session platforms` | List agent platforms | list printed | none | none |
| `session save` | Local summary, optional push | after write | config or push failure | session log, teamai-reports |
| `session push` | Archive sessions to teamai-reports | after push | refusal, failed push | archive commit and push |
| `session pull` | Pull and index team sessions | after pull | busy, failed pull | reports checkout |
| `session list` | List sessions | list printed | refusal | none |
| `session show <id>` | Print a transcript | transcript | not found | none |
| `session resume <name>` | Restore to a platform | restored | load or write failure | agent session files |
| `session search <query>` | Search team sessions | results printed | none | none |
| `session rollback <id>` | Delete a migrated copy | deleted or not found | unsafe id, adapter error | agent session files |
| `session migrate [id]` | Copy to another platform | migrated | confirmation refused, ambiguous id | agent session files |
| `digest` | Weekly activity digest | digest printed | generation failure | reports checkout refresh |
| `digest --json` | Failure data for self-improvement | `{"data"}` | `{"error"}` with `--scorer` | reports checkout refresh |

## Shared rules

- **Envelope and exit code (workflow).** `writeEnvelope` prints one JSON line. It exits 1 on `error`, or when `data.done.outcome` is `failed` or `cancelled` (`src/workflow-commands.ts:58-72`).
- **Refusal before a driver answers.** `refuse` prints the envelope with secrets masked (`src/workflow-commands.ts:298-300`). `refuseSkill` adds `next: null` (`src/workflow-commands.ts:303-306`). Option errors become `invalid_arguments` (`src/workflow-commands.ts:1147-1149`).
- **Nested calls.** Inside a workflow attempt, most commands refuse with `nested_workflow` (`src/workflow-commands.ts:290-295`, error built at `src/workflow/attempt-marker.ts:141`).
- **Agent gating.** An agent session's start or continue passes `invokeRefusal` (`src/workflow/protocol.ts:277-323`): `invoke_denied` (line 293), `unattended_denied` (lines 298, 303), `confirm_needed` (lines 299, 307, 308).
- **Workflow lookup.** `workflow_not_found` (`src/workflow/protocol.ts:391-392`). `workflow_namespace_conflict` (`src/workflow/engine.ts:1493`).
- **Not initialized.** `not_initialized` (`src/workflow-commands.ts:308-322`, code at line 317). Unusable `workflows.allow` is refused the same way (`src/workflow-commands.ts:352-356`).
- **`--dry-run`.** The global guard runs before the action (`src/index.ts:155-158`). Listed in `NO_DRY_RUN_PREVIEW`, a command is refused with `teamai <cmd> has no --dry-run preview, nothing was run` and exit 1 (`src/dry-run-guard.ts:192-193`, `:219`). In that list: `digest` (`:113`), `models add`, `configure`, `remove` (`:116-118`), `score` and its verbs (`:134-143`), `workflow start` (`:133`), `next`, `report`, `respond`, `retry`, `cancel`, `resume`, `publish` (`:177-183`), `benchmark run`, `try`, `plan`, `report` (`:184-187`), `self-improvement run` (`:188`). In the preview list: `models list`, `switch`, `restore` (`:77-79`), every `session` subcommand (`:80-89`), `roles set` (`:41`).
- **Model errors.** `runModelsCommand` prints a thrown error with `log.error` and sets exit 1 (`src/index.ts:1277-1285`).
- **Run files.** `<data home>/workflows/runs/<runId>.json`, lock `<runId>.lock` (`src/workflow/store.ts:49-64`). Run ids are `r` plus 8 or 16 hex digits (`src/workflow/store.ts:25`). Run writes go through `updateRun` (`src/workflow/store.ts:558`, `:581`).
- **Scorer data.** `<data home>/scores/` (`src/scorers/home.ts:6-8`).

---

## 1. models

Team profiles live in the team repo. Personal ones are at `models/models.yaml` and `models/values.json` under the teamai home (`src/models/profile.ts:194-200`). The switch manifest is `~/.teamai/models/managed.json` (`src/models/switch.ts:91-93`) and is written under a lock (`src/models/switch.ts:1515-1523`). Registration: `src/index.ts:1289-1346`.

**models list [profile]**
- Output: `  Models:`, `  Agents: ...`, `  Active: ...`, `  API key: ...` per profile (`src/models-cmd.ts:384-401`). `No model profiles found.` when empty (`src/models-cmd.ts:370`). Keys are never printed (`src/models-cmd.ts:344-345`).
- Exit 1 when team entries cannot resolve (`src/models-cmd.ts:87-91`). Unknown profile: `Unknown <source> model profile: <id>` from `resolveProfileRef` (`src/models/profile.ts:761-763`), which `models configure` calls at `src/models-cmd.ts:358`; `reportCommandError` (`src/index.ts:91-97`) prints it and exits 1.
- Writes: none. Reads run with `dryRun: true` (`src/models-cmd.ts:350`).

**models add <id>**
- Refusals: `Local model profile already exists: <id>` (`src/models-cmd.ts:463-465`). `The team already has a model profile named <id>; choose another ID` (`src/models-cmd.ts:467-469`). Unknown protocol (`src/models-cmd.ts:246`) or agent (`src/models-cmd.ts:239`).
- Prompts for each missing field (`src/models-cmd.ts:471-477`, key at `:484`).
- Success: `Added local model profile local:<id>. Run \`teamai models switch local:<id>\` to use it.` (`src/models-cmd.ts:491`).
- Writes: key into `values.json` under `local:<id>` (`src/models-cmd.ts:486-488`), profile into `models.yaml` (`src/models-cmd.ts:489-490`).
- Options: `--name`, `--protocol`, `--base-url`, `--model`, `--from-env`, `--api-key-stdin` (`src/index.ts:1301-1306`).

**models configure <profile>**
- Refusals: editing a team profile's fields: `Team model profiles are read-only; only their API key can be configured locally.` (`src/models-cmd.ts:509-511`). No key: `Profile <key> has no API key. Pass --from-env <ENV> or --api-key-stdin.` (`src/models-cmd.ts:543-544`). A team key while an unadopted legacy file exists (`src/models-cmd.ts:548`, check at `:127`).
- Success: `Configured <key>...`, then either `Run \`teamai models switch <key>\` to apply it to <agents>.` or `Agent settings were not changed.` (`src/models-cmd.ts:570-572`).
- Writes: team key under a lock (`src/models-cmd.ts:550-556`), personal key `values.json` (`:560`), personal edit `models.yaml` (`:566`).
- Options: `src/index.ts:1312-1317`.

**models switch [profile]**
- Without a profile, the person picks one (`chooseProfile`, `src/models-cmd.ts:585`). No profiles: throws (`src/models-cmd.ts:603`).
- Refusals: empty key entered: `Profile <key> needs an API key` (`src/models-cmd.ts:662`). First use with no key and no terminal: `Profile <key> has no API key...` (`src/models-cmd.ts:680-681`).
- Each agent prints `<status> <message>` (`src/models-cmd.ts:331`). Statuses (`src/models/switch.ts:80`): `switched`, `restored`, `unchanged`, `skipped`, `not-installed`, `unsupported`, `failed`. Examples: `unsupported` (`src/models/switch.ts:1564`), `not-installed` (`:1569`), `skipped` when settings changed outside TeamAI (`:1613`), `failed` on error (`:1711`).
- Exit 1 when any result is `failed` or `skipped`. With `--agent`, `not-installed` and `unsupported` also exit 1 (`src/models-cmd.ts:329-341`).
- Dry run: a pending interrupted update is reported `skipped` (`src/models/switch.ts:1542-1544`). Dry run writes nothing.
- Writes: agent settings files at the paths returned by `agentSettingsPath` and `ownSettingsPath` (`src/models/switch.ts:195-217`): Claude `settings.json` (`:133`), Codex `config.toml` (`:137`), OpenCode `opencode.json` (`:145`), Pi `models.json` (`:160`), Oh My Pi `models.yml` (`:182`), Muse `settings.json` (`:187`), Antigravity `settings.json` (`:192`), CodeBuddy `models.json` (`:215`), other agents `~/.<agent>/models.json` (`:217`); `managed.json`, and a key into the values file when one is entered.
- Options: `--agent` (repeatable), `--model`, `--dry-run` (`src/index.ts:1321-1325`).

**models restore**
- Success: `No TeamAI-managed model settings to restore.` when nothing is left, unless `--agent` is given (`src/models-cmd.ts:697-701`). Otherwise the per-agent lines (`src/models-cmd.ts:703`). Status `restored` at `src/models/switch.ts:1812`.
- Exit 1 on `failed` or `skipped` (`src/models-cmd.ts:336-340`).
- Options: `--agent`, `--dry-run` (`src/index.ts:1335-1336`).

**models remove <profile>**
- Refusals: `Team model profiles are read-only. Remove them in models/models.yaml.` (`src/models-cmd.ts:707`). `Unknown local model profile: <id>` (`src/models-cmd.ts:712`).
- Success: `Removed local model profile local:<id>. Existing agent settings were not changed.` (`src/models-cmd.ts:718`).
- Writes: `models.yaml` (`src/models-cmd.ts:716`) and `values.json` (`src/models-cmd.ts:717`).

---

## 2. workflow

Run owner config is found by `runOwner` (`src/workflow-commands.ts:391-410`), so the team can differ from the current directory. Subcommand registration: `src/index.ts:877-986`. The `workflow` parent has no action.

**workflow start <name>**
- Output:
  - `--describe`: an envelope `data` with `name`, `description`, `alias`, `source`, `invoke`, `inputs` (`src/workflow-commands.ts:586-604`), printed at line 604. Creates no run.
  - Started and driven here: `Run <id> started. If it stops before it ends, continue it here with: teamai workflow resume <id>, or hand it to another machine with: teamai workflow publish <id>` (`src/workflow-commands.ts:745`; text at `src/workflow/runtimes/retry-command.ts:15`). Skipped when the config is ephemeral, meaning no `teamai init` (`src/workflow-commands.ts:743`).
  - The run's `done` envelope, one JSON line (`src/workflow-commands.ts:766`, `writeDriven` at `:82`).
- Exit: 0 when the run `succeeded` or started without a local drive. 1 on any error envelope, or when the run ends `failed` or `cancelled` (`src/workflow-commands.ts:58-72`).
- Refusals, in order (`src/workflow-commands.ts:544-680`):
  1. `nested_workflow` (`src/workflow-commands.ts:549`, `:290-295`).
  2. Driver not `local`, `skill`, or a definition: `unsupported_driver` (`refusedDriver(asked, ['local'])` at `src/workflow-commands.ts:609-615` refuses any driver other than `local` on this path, so the skill and definition forms are handled before it), `Driver "<name>" is not available. Use --driver local or --driver skill.` (`src/workflow-drive.ts:44-46`, applied at `src/workflow-commands.ts:609-615`).
  3. Bad `--tools`: `invalid_tools` (`src/workflow-commands.ts:617-623`, message `:437`). `--tools` is comma-separated `name=tool` pairs, each side trimmed (`src/workflow-commands.ts:427-442`). A piece with no `=`, an empty name, or an empty tool refuses the call. A repeated name keeps its last tool. Unset `--tools` gives an empty map. `lint=claude, review=codex` gives `{ lint: 'claude', review: 'codex' }`.
  4. Bad `--inputs`: `invalid_json` from `parseInputsFlag` (`src/workflow-commands.ts:626-632`), message `Could not parse --inputs as JSON` (`src/workflow/drivers/skill/skill-driver.ts:309-317`, message at `:315`). `parseInputsFlag` never returns `invalid_inputs`; that code comes from admission (item 7).
  5. Agent refused by invoke: `invoke_denied`, `unattended_denied`, `confirm_needed` (`src/workflow-commands.ts:638-645`).
  6. Definition does not resolve (`src/workflow-commands.ts:648-655`).
  7. Admission: `workflow_not_found` (`src/workflow/engine.ts:1495`), `workflow_namespace_conflict` (`:1493`), `invalid_inputs` (`:1501`), or the admission's own code (`:1509`). Printed at `src/workflow-commands.ts:658-665`.
  8. Driver cannot open (`src/workflow-commands.ts:667-673`).
  9. Create refuses: `requirement_unmet` (`src/workflow/engine.ts:1585`), `invalid_inputs` (`:1588`, `:1591`), `busy` (`:1636`), `run_unreadable` (`:1638`).
  10. Run id missing after start: `run_unreadable` (`src/workflow-commands.ts:733-738`).
  - Bad `--timeout`: `--timeout must be a positive duration, such as 500ms, 30s, 10m, 2h, or 14d` (`src/workflow-commands.ts:489`, applied at `:493` and `:555-558`).
  - `--parallel`, `--hitl`, `--no-judge` without `--driver skill`: `needs --driver skill` (`src/workflow-commands.ts:494-496`).
- Writes:
  - Run file, created with `status: 'running'` and `revision: 1` (`src/workflow/engine.ts:1598-1604`), written at `src/workflow/engine.ts:1630` through `src/workflow/store.ts:581`.
  - Team pin patch when the tree differs (`src/workflow/team-pin.ts:103`, `src/workflow/engine.ts:1629`).
  - Pinned folder files (`src/workflow/folder.ts:186`, called from `src/workflow/engine.ts:1545`).
  - Run lock and driver lock (`src/workflow/store.ts:62-64`, `:102`, `:348`).
  - Attempt runtime records (`src/workflow/runtimes/attempt.ts:190`).
- Options: `--describe` (`src/index.ts:884`), `--driver` (`:885`), `--confirmed` (`:887`, sets `caller.confirmed` at `src/workflow-commands.ts:701`, which lifts `confirm_needed` for `invoke: ask` at `src/workflow/protocol.ts:291`), `--tools` (`:890`), `--auto-approve` (`:891`), `--inputs` (`:892`), `--timeout` (`:893`), `--sandbox` (`:894`).
- Dry run: refused (`src/dry-run-guard.ts:133`).

**workflow next <run>**
- Output: one envelope on stdout (`src/workflow-commands.ts:1213`) from `leaseNext` (`src/workflow/engine.ts:2367`). Data is one of:
  - `lease` (`src/workflow/engine.ts:2735`, `:2809`).
  - `hitl` (`src/workflow/engine.ts:2552`).
  - `wait` with `reason` (`src/workflow/engine.ts:2473`, `:2558`, `:2743`).
  - `done` (`src/workflow/engine.ts:2455`, `:2481`, `doneData` at `:748`).
  - Each reply also carries `cancelled`, and `deadlines` when queued attempts restart (`src/workflow/engine.ts:2441-2443`).
- Exit: 0 for data. 1 for an error envelope.
- Refusals:
  - `nested_workflow` (`src/workflow-commands.ts:1156`).
  - Skill flags without `--driver skill`: `--wait needs --driver skill`, `--takeover needs --driver skill`, `--confirmed on next needs --driver skill --takeover`, `--choice needs --driver skill`, `--ack needs --driver skill` (`src/workflow-commands.ts:1052-1058`). `next takes --driver skill, not --driver <name>` (`src/workflow-commands.ts:1044`).
  - `--adopt` without `--attempt`, `--attempt` without `--prepare`, malformed attempt id (`src/workflow-commands.ts:1064-1065`, `:1080`). Printed as `invalid_arguments` (`src/workflow-commands.ts:1167-1170`).
  - Bad driver JSON: `invalid_json` (`src/workflow-commands.ts:1176-1179`, `:1184-1188`).
  - Run not found or unreadable (`src/workflow-commands.ts:1190-1196`).
  - `--claim` refused by invoke or takeover (`src/workflow-commands.ts:1202-1211`, `src/workflow/protocol.ts:332-348`).
  - In `leaseNext`: `run_unreadable` (`src/workflow/engine.ts:2486`, `:2514`); a run another install claimed (`src/workflow/engine.ts:2384-2386`).
  - In `prepare`: `wrong_attempt` (`src/workflow/protocol.ts:565`, `:923`), `busy` for a place held by another attempt (`:963`), `adopt_mismatch` (`:961`), `workspace_base` (`:542`).
- Writes: run file under the run lock (`src/workflow/engine.ts:2420`, `src/workflow/store.ts:558`). Deliveries drained first (`src/workflow/engine.ts:2410`). Clone receipts (`src/workflow/place/clone.ts:202`, `:227`), place record (`src/workflow/place/record.ts:161`), unrestored-branch marker (`src/workflow/worktree.ts:1986`). Clone sweep (`src/workflow/protocol.ts:748`).
- Options: `--prepare` (`src/index.ts:903`), `--attempt` and `--adopt` (`:904-905`), `--json` (`:906`).

**workflow report <run>**
- Output: the report envelope (`src/workflow-commands.ts:1263`, `reportAttempt` at `src/workflow/engine.ts:3563`).
- Exit: 0 for data. 1 for error. 1 when the settled run is `failed` or `cancelled` (`src/workflow-commands.ts:67-71`).
- Refusals:
  - `nested_workflow` unless an attempt runner (`src/workflow-commands.ts:1219-1221`).
  - `--attempt`, `--model-unavailable` without `--driver skill`; `report takes --driver skill, not --driver <name>` (`src/workflow-commands.ts:1091-1096`).
  - Bad JSON: `invalid_json` (`src/workflow-commands.ts:1238-1244`). Schema failure: `invalid_report` (`src/workflow-commands.ts:1246-1250`, `src/workflow/protocol.ts:756`).
  - In `reportAttempt`: `confined_report_mismatch` (`src/workflow/engine.ts:3549`, `:3553`, `:3557`), `invalid_output` (`:3521`, `:3530`, `:3632`, `:3641`), `budget_unmeasured` (`:3615`).
- Writes: run file (`src/workflow/store.ts:558`), attempt outcome (`src/workflow/store.ts:203`), attempt result (`src/workflow/attempt-result.ts:20`).
- Options: `--json` (`src/index.ts:921`), `--driver`, `--attempt`, `--model-unavailable` (`:922-924`).

**workflow respond <run> <step> <choice>**
- Output: `{ answered: { step, pass, choice, channel, agent }, run }` (`src/workflow/run-controls.ts:272`), plus `ignored` when the driver sent any (`src/workflow-commands.ts:1337-1339`).
- Exit: 0 on success, 1 on error.
- Refusals:
  - `nested_workflow` (`src/workflow-commands.ts:1289`).
  - `respond takes --driver skill, not --driver <kind>` (`src/workflow-commands.ts:1297-1301`).
  - `invalid_pass` for `--pass` not a positive integer (`src/workflow-commands.ts:1306-1309`).
  - `invalid_json` for bad `--json` (`src/workflow-commands.ts:1314-1329`).
  - In `respondToHitl` (`src/workflow/run-controls.ts:217-274`): `run_settled` (check `:219`, message `:92`), `run_unreadable` (`:224`), `step_not_found` (`:234`, message `:96`), `stale_response` (`:240`), `repeated_response` (`:244`), `not_hitl` (`:246`, `:251`), `not_waiting` (`:248`), `invalid_choice` (`:253`), `agent_in_path` for a required HITL answered by an agent (`:256`, messages `:196-212`).
- Writes: run file under the lock (`src/workflow/run-controls.ts:49-64`). If the answer settles the run: `publishRunEnd` (`:80`), `publishRunRecords` (`:82`), `cleanUpSucceededRun` (`:86`).
- Options: `--note` (`src/index.ts:935`), `--pass` (`:936`), `--json` (`:933`), `--driver skill` (`:934`).

**workflow retry <run> <step>**
- Output: the retried envelope (`src/workflow/run-controls.ts:851`). When other steps run again, stderr says `Retrying <step> runs again: <ids>` (`src/workflow-commands.ts:1346-1348`).
- Exit: 0 on success, 1 on error.
- Refusals (`src/workflow/run-controls.ts`): `busy`, cleanup removing branches (`:860`). `run_expired` (`:711`). `not_retryable` for an isolated run (`:715`), a running `finally` (`:718`), a `finally` step (`:721`), a process the attempt left that cannot be confirmed ended (`:744`, `:746`), a step cancelled before it ran (`:760`), a skipped step (`:763`), a running step (`:765`), any other state (`:767`), a stopped runtime (`:805`), a step replaced during the check (`:897`). `branches_not_restored` (`:839`). `run_unreadable` (`:883`).
- Writes: run file and cleanup lock (`src/workflow/run-controls.ts:851-870`, `src/workflow/store.ts:74`).

**workflow resume [run]**
- Purpose: continue a run with the definition, `--tools`, `--auto-approve` and `--sandbox` this install last used, unless a flag overrides one (`src/index.ts:952`). Without a run id: list resumable runs. With `--next`: take the oldest offered run.
- Output without a run id: a table `RUN WORKFLOW STATUS OWNER WHERE` (`src/workflow-commands.ts:1880`), or `No runs to resume here: this machine has no running run, and teamai-reports offers none for <repo>.` (`src/workflow-commands.ts:1879`). Then a fleet attempt table when attempts exist (`src/workflow-commands.ts:1882-1885`). Function at `src/workflow-commands.ts:1871`.
- Output with a run: the local driver's lines ``runLocalDriver` (`src/workflow/drivers/local/local-driver.ts:491`) only wraps `withDriverLock`. Its lines are logged at many sites (for example `:151`, `:165`, `:1728` in that file); they are not enumerated here`.
- Exit: 0 when the drive ends `succeeded`. 1 when `failed` or `cancelled`, or on error.
- Refusals:
  - `--pool` without `--next` (`src/workflow-commands.ts:1471-1474`).
  - `--next` with a run id (`src/workflow-commands.ts:1692`). `--claim` with or without `--next` (`src/workflow-commands.ts:1695-1699`). `--pool` with `--driver skill` (`src/workflow-commands.ts:1701-1703`).
  - `--driver` not local or skill: `unsupported_driver` (`src/workflow-commands.ts:1502-1508`).
  - `invalid_run`, `Run id must look like r followed by 8 or 16 hex digits` (`src/workflow-commands.ts:1521-1525`).
  - `invalid_tools` (`src/workflow-commands.ts:1529-1531`).
  - A benchmark plan this install cannot run any more (`src/workflow-commands.ts:1536-1543`).
  - Agent refused by invoke or takeover (`src/workflow-commands.ts:1545-1552`).
  - Definition does not open (`src/workflow-commands.ts:1557-1563`).
- Writes: run file and driver lock (`src/workflow-commands.ts:1566`, `src/workflow/store.ts:102`). With `--claim` or `--next`: `resumeRun` (`src/workflow/handoff.ts:989`) and the claim (`src/workflow-commands.ts:305`).
- Options: `--next` (`src/index.ts:953`), `--pool [name]` (`:954`), `--driver` (`:955`), `--parallel`, `--hitl`, `--no-judge` (`:956-958`), `--tools` (`:959`), `--auto-approve`, `--no-auto-approve` (`:960-961`), `--claim` (`:962`), `--confirmed` (`:963`), `--sandbox` (`:964`).

**workflow publish <run>**
- Output: `{ data: { ...published } }` (`src/workflow-commands.ts:1453`). With unreadable sessions, stderr warns `Could not read <tool> session <id> on this machine, so they were not archived...` (`src/workflow-commands.ts:1448-1451`).
- Exit: 0 on data, 1 on error.
- Refusals: `nested_workflow` (`src/workflow-commands.ts:1417`). `invalid_run` (`src/workflow-commands.ts:1429-1433`). A driver of the run running a step here: the `busy` branch (`src/workflow-commands.ts:1437-1444`), `runRemovalRefusal` (`src/workflow/store.ts:272`).
- Writes: teamai-reports, via `publishRun` (`src/workflow/handoff.ts:266`). With `--sessions`, the sessions archive (`src/workflow-commands.ts:1437`).
- Options: `--sessions` (`src/index.ts:973`).

**workflow cancel <run> [step]**
- Output: `{ cancelled: { steps, attempts }, run }` (`src/workflow/run-controls.ts:344`). For a settled run whose attempts were stopped now: `{ run: { id, status }, closed?, released? }` (`src/workflow-commands.ts:1373-1381`).
- Exit: 0 on success, 1 on error.
- Refusals:
  - `invalid_arguments`, `--release takes an attempt id, such as a0123abcd, not <value>.` (`src/workflow-commands.ts:1365`).
  - `not_cancellable`, `Step "<id>" is <status>; only pending, waiting, leased, running or delivering steps can be cancelled` (`src/workflow/run-controls.ts:328`).
  - `run_settled` (`src/workflow/run-controls.ts:298`), unless the attempts can still be stopped (`src/workflow-commands.ts:1373-1379`).
  - `step_not_found` (`src/workflow/run-controls.ts:326`, `:331`).
- Writes: run file (`src/workflow/run-controls.ts:297-298`), run lock held for the cancel (`src/workflow-commands.ts:1371`), stop of cancelled attempts on their runtimes (`src/workflow-commands.ts:1374`), `endRunsPartOfCancelled` (`src/workflow-commands.ts:1376`, `:1401-1411`).
- Options: `--release <attempt>` (`src/index.ts:982`). With a live local driver, the release does not happen; stderr says `A driver of run <id> is still live, so attempt <id> is not released...` (`src/workflow-commands.ts:1388`).

### roles set (not a `workflow` command)

The request listed `workflow roles set`. No such command exists. It is `teamai roles set <primary>` (`src/index.ts:472-479`, handler `rolesSet` at `src/roles-cmd.ts:267`).

- Exit: 0 on success and on `--dry-run`. 1 on each refusal below.
- Refusals, in order (`src/roles-cmd.ts:267-315`):
  1. Roles assigned by the team: when `localConfig.roleAssignment` is set, it logs `Roles are assigned in <file> in the team repo...` and exits 1 (`src/roles-cmd.ts:277-281`, text `:197-201`). The check reads the local config, not the manifest file.
  2. Roles manifest cannot load: the error, then `Run \`teamai roles init\` to create a roles manifest first.` (`src/roles-cmd.ts:286-293`).
  3. Unknown primary: `Unknown role "<id>". Valid roles: ...` (`src/roles-cmd.ts:299-304`).
  4. Unknown `--add` role: `Unknown additional role "<id>". Valid roles: ...` (`src/roles-cmd.ts:310-315`).
- Dry run: `[dry-run] Would set primary role to: ...`, exit 0, nothing written (`src/roles-cmd.ts:318-322`).
- Success: `Primary role set to: <role>` (`src/roles-cmd.ts:335`), `Additional roles: ...` (`:338`), `Run \`teamai pull\` to sync resources for your new role.` (`:341`).
- Writes: the scope's local config (`src/scope-selection.ts:15-20`), and the pull state's `lastPullRev` is reset so the next pull is a full sync (`src/scope-selection.ts:22-25`).
- Option: `--add <roles...>` (`src/index.ts:475`).

---

## 3. self-improvement

**self-improvement run <scorer>**
- Purpose: start `teamai-self-improvement` for a scorer's repeated failures. The workflow opens or updates one pull request. TeamAI does not merge it (`src/index.ts:990`, `:994`).
- Output: the run's `done` envelope, printed by the driver (`src/workflow-commands.ts:2190` via `startWorkflow`, `:766` in `startDriven`).
- Exit: 0 when `succeeded`. 1 when `failed` or `cancelled` (`src/workflow-commands.ts:67-71`), or on refusal.
- Refusals (`src/workflow-commands.ts:2151-2191`):
  - Config not loadable: `refuse(loaded)` (`:2155-2157`).
  - `workflow_not_found` or `workflow_namespace_conflict` (`:2164-2167`).
  - A team file that replaces the default and lacks input `scorer` or `suite`: `invalid_inputs`, `The team's <file> replaces teamai's self-improvement workflow and takes no input ...` (`:2171-2178`).
  - `nested_workflow` for a driver other than local inside a command step (`src/workflow-commands.ts:2199-2202`).
  - Then the `workflow start` refusals.
- Writes: run file, and whatever the workflow's steps write (clone, branch `teamai/self-improvement/<scorer>`, pull request). The steps are in `workflows/teamai-self-improvement.yaml:6-37`.
- Options: `--suite` default `benchmarks/regressions` (`src/index.ts:995`), `--driver` (`:996`), `--tools` (`:997`), `--sandbox` (`:998`, sets `start.sandbox` at `src/workflow-commands.ts:2189`).
- Dry run: refused (`src/dry-run-guard.ts:188`).
- The threshold, as the default workflow states it (`workflows/teamai-self-improvement.yaml:14-15`): the `improve` step, which changes files and opens the pull request, runs when the scorer has two or more failures a task can start from, or one such failure while a proposal is already open on origin.
- Enforcement: no code constant holds the number. The engine evaluates the step's `if` as written, and skips the step with its text when false (`src/workflow/engine.ts:944`). `SelfImprovement.wouldImprove` evaluates the same `if` on the plan's output (`src/self-improvement.ts:44-57`), and the dashboard reads it as `isReady` (`src/dashboard/self-improvement.ts:458`). The inputs come from `teamai digest --json --scorer` (`src/index.ts:1426`; `src/self-improvement.ts:163-206`). A team file of the same name replaces the threshold, since the workflow holds it (`src/self-improvement.ts:44-46`).

---

## 4. benchmark

`benchmark` is a parent with no action (`src/index.ts:1004-1006`). Its `run`, `plan` and `report` subcommands are also steps of the default `teamai-benchmark` workflow.

**benchmark run <suite>**
- Purpose: plan the suite once without a run, then start `teamai-benchmark` with the suite and the chosen inputs (`src/workflow-commands.ts:2026-2033`).
- Output: the workflow's `outputs.text` on stderr (`src/workflow-commands.ts:2130`). Estimate lines are logged before the start (`src/workflow-commands.ts:2109-2115`). The `done` envelope is printed by the driver.
- Exit: 0 when the run `succeeded` and no `finally` step failed. 1 when a `finally` step failed or was cancelled (`src/workflow-commands.ts:2132-2133`). The JSDoc lists a checks gate and a results gate (`src/workflow-commands.ts:2028-2032`), and `--fail-on-regression` (`src/index.ts:1016`). `benchmarkRun` does not compute them; they are `finally` steps of the workflow (`workflows/teamai-benchmark.yaml:51-78`: `checks` when `unchecked` is set, `results` when `unmeasured` is set, `regression` when it is `dropped`, each exiting 1). The report step sets `unmeasured` from `unmeasuredTrials` (`src/benchmark/report.ts:96`), `regression` from `regressionAgainstPublished` only when `COMPARE` is `true` (`:93`, otherwise `off`), and `unchecked` from `uncheckedChecks` (`:104`).
- Refusals:
  - Config: `refuse(loaded)` (`src/workflow-commands.ts:2038-2042`).
  - Preflight plan refused: the envelope from `planBenchmark` (`src/workflow-commands.ts:2049-2055`, `src/benchmark/start.ts:80`).
  - Team workflow missing input `suite` (`src/workflow-commands.ts:2086-2091`). Missing input for a flag: `--member-aliases` (`:2069-2070`), `--task` (`:2074`), `--arm` (`:2078`), `--fail-on-regression` (`:2082`), checked at `:2093-2099`.
  - Workflow not found or namespace conflict (`src/workflow-commands.ts:2057-2064`).
  - `shortcutDriver` refusals (`src/workflow-commands.ts:2198-2210`).
- Writes: the run, via `startWorkflow` (`src/workflow-commands.ts:2124`). The plan step freezes the team revision and fills the commit cache (`src/index.ts:1032`; cache path `src/workflow/place/clone.ts:131-132`, filled at `src/benchmark/start.ts:632`; the frozen plan is returned as `planned` (`src/benchmark/start.ts:92`), and the run stores its definition). The record is written by the report step.
- Inputs given: `suite`, plus `aliases`, `tasks`, `arms`, `fail_on_regression` only where the team file takes them (`src/workflow-commands.ts:2067-2105`). Timeout is the suite's (`:2121`).
- Options: `--driver` (`src/index.ts:1011`), `--sandbox` (`:1012`, `src/workflow-commands.ts:2123`), `--member-aliases` (`:1013`, sets `aliases` to `member`, `src/workflow-commands.ts:2046`), `--task` (`:1014`), `--arm` (`:1015`), `--fail-on-regression` (`:1016`).
- Dry run: refused (`src/dry-run-guard.ts:184`).

**benchmark try <task-file>**
- Purpose: check whether a task's check tells its solution from no change. Creates no run and needs no init (`src/workflow-commands.ts:2136`, `src/index.ts:1024`).
- Output: the envelope from `tryBenchmarkTask` (`src/benchmark/start.ts:664`), as JSON (`src/workflow-commands.ts:2139`). Progress lines on stderr.
- Exit: 0 on data, 1 on error envelope. A failed task: `Task "<id>" could not be tried at <commit>: ...` (`src/benchmark/start.ts:765`).
- Writes: a temporary commit cache under `os.tmpdir()` (`src/benchmark/start.ts:689`), removed after (`:708`). The task's commits are read from the checkout or that cache (`:706`, `:716`).
- Dry run: refused (`src/dry-run-guard.ts:185`).

**benchmark plan <suite>** (step of a run)
- Output: `{ definition, plan }` JSON (`src/workflow-commands.ts:2000`, `writeStepOutput` at `:1969`).
- Exit: 0 on success. On failure, `writeStepOutput` logs `<code>: <message>` to stderr, exits 1, and prints nothing on stdout (`src/workflow-commands.ts:1961-1966`).
- Refusals: `--aliases` not `team` or `member` (`src/workflow-commands.ts:1977-1981`). `--tasks` or `--arms` not a JSON array of strings (`src/workflow-commands.ts:1985-1997`, parse at `:2004-2010`). Plan refusals (`src/benchmark/start.ts:130-145`; `:211-213` unpublishable arm; `:523-530` unpublishable judge; `:143` timeout bound).
- Writes: commit cache `src/workflow/place/clone.ts:131-132` (filled at `src/benchmark/start.ts:632`); frozen plan is returned as `planned` (`src/benchmark/start.ts:92`), and the run stores its definition.
- Options: `--aliases`, `--tasks`, `--arms` (`src/index.ts:1033-1035`).
- Dry run: refused (`src/dry-run-guard.ts:186`).

**benchmark report** (finally step of a run)
- Output: `{ text, table, regression, unchecked, unmeasured }` per the help (`src/index.ts:1043`). The code's text lines are at `src/benchmark/report.ts:98-100`; `record: pending` appears while the publish is pending (`src/benchmark/report.ts:100`).
- Exit: 0 on output. On failure, `<code>: <message>` on stderr and exit 1 (`src/workflow-commands.ts:1961-1966`).
- Refusals: not a `finally` step: `invalid_arguments`, `... runs before the run's steps ended...` (`src/benchmark/report.ts:62-64`). `COMPARE` not `true` or `false` (`src/benchmark/report.ts:54-58`). Not inside a benchmark attempt (`src/benchmark/report.ts:50-52`). A plan of a schemaVersion this teamai does not read: `benchmark_plan_outdated` from `planOfRun` (`src/benchmark/run-plan.ts:65-71`); `report` returns it as its failure.
- Writes: `<runs dir>/<run id>/benchmark.json`, via a `.tmp` file and rename (`src/benchmark/report.ts:84-87`; path from `src/benchmark/result.ts:158-160`). Runs dir is `src/workflow/store.ts:49-51`. Then a queued publish to teamai-reports (`src/benchmark/report.ts:88-89`).
- Dry run: refused (`src/dry-run-guard.ts:187`).

**benchmark check (not registered)**
- The reference lists `benchmark check` with `--baseline` and `--trial`. No `.command('check')` exists in `src/index.ts`, `src/benchmark/`, or elsewhere in `src/`. A task's check runs as a step of the default workflow.
- Correction for the reference: remove the line or restore the command.

---

## 5. score

`score` labels a workflow pass or a session with team scorers, `scorers/<name>.md` or `scorers/<name>/SCORER.md` (`src/index.ts:1051`). Registration `src/index.ts:1049`. Verbs are registered at `src/index.ts:1073-1160`.

**score (main)**
- Output:
  - Labelled: `{ data: { run, label } }` or `{ data: { run, labels } }` (`src/scorers/score-answer.ts:188`, built in `envelopeOf`, `:197-206`).
  - Some scorer failed: `{ error: { code, message, labels } }` (`src/scorers/score-answer.ts:193`).
  - Scorer file tried: text lines on stdout info, warnings on stderr (`src/score-commands.ts:362-364`), then the answer (`:366`).
  - `--push`: `{ data: { ...answered, ...delivery } }` (`src/score-commands.ts:387-391`).
  - No answer from the run: the driver's own answer (`src/scorers/score-answer.ts:216`, `src/score-commands.ts:265-266`).
- Exit: 1 on error envelope (`src/score-commands.ts:36-40`).
- Refusals (`src/score-commands.ts`):
  - `--drain` with other flags: `--drain goes alone: teamai score --drain` (`:154`).
  - `--label` beside a pass and no session (`:143`, `:149`, a workflow start line for the person to run).
  - `--run` with a session flag: `Pass --run to judge a workflow pass, or --session, --team-session or --label to score a session, not both` (`:159`).
  - `--push` with a scorer file: `--push publishes stored labels, and the label of the scorer file <file> is never stored...` (`:162`).
  - Neither pass, session nor push: `Pass --run <id> --scorer <name> ...` (`:232`), or `--driver ... Pass one of them.` (`:233`).
  - `invalid_pass` (`:51`). `--run` without `--scorer`: `invalid_arguments` (`:61`, returned by `passOf`, `src/score-commands.ts:57`). Session without `--scorer` (`:82-83`). `--author` without `--team-session`, or the reverse (`:70`). `--team-session` with `--session` or `--source` is refused as `invalid_arguments` (`src/score-commands.ts:73`, `score()` validation at `src/score-commands.ts:69-73`). Scorer file mixed with a stored scorer, or with `--label` (`:189`, `:191`). No config: `not_initialized` (`:100`).
- Writes: through the started run (`src/score-commands.ts:319-330`). Labels: `scores/labels.jsonl`, `scores/pending/`, `scores/reasoning/<labelVersion>.md` (`src/scorers/label-store.ts:17-27`, written at `:139-142`). Marks: `scores/marks.jsonl` (`src/scorers/marks.ts:122-124`, appended at `:240`).
- Options: `--run` (`src/index.ts:1052`), `--step` (`:1053`), `--pass` (`:1054`), `--session` (`:1055`), `--source` (`:1056`), `--team-session` (`:1057`), `--author` (`:1058`), `--label` (`:1059`), `--scorer` (`:1060`), `--driver` (`:1061`), `--batch` (`:1062`), `--push` (`:1063`), `--drain` (`:1064`). The driver is `--driver`, else `workflows.driver`, else local (`src/score-commands.ts:306-309`).
- Dry run: refused (`src/dry-run-guard.ts:134`).

**score --drain**
- Output: lines from `Drain.print` (`src/score-commands.ts:246`, `src/score-drain.ts:543-551`).
- Exit: 1 when `Drain.hasFailed` is true: failed, broke, unpublished, dataPending, or unreported usage (`src/score-drain.ts:473-475`, `src/score-commands.ts:248`). Otherwise 0.

**Verbs (steps of a teamai-score run).** Each verb is called by a workflow step. On success it prints JSON on stdout and exits 0. On failure it prints `{"error":{"code","message"}}` on stdout, `<code>: <message>` on stderr, and exits 1 (`src/score-verbs.ts:292-306`). A verb outside a leased teamai-score step is refused with `score_attempt_required` (`src/scorers/score-attempt.ts:53-56`, read at `:114-121`).

- **plan** `--subject --scorers --batch --demand` (`src/index.ts:1075-1078`). Output `{ groups: [{ subject, hand, scorers, model, ci, protected }] }` (`src/score-verbs.ts:105`). Refusals: bad `--demand` (`src/score-verbs.ts:99`), bad `--batch` (`:102`), bad `--scorers` (`:81`), bad subject `subject_invalid` (`src/scorers/subject.ts:48-55`). Writes planned pins (`src/scorers/score-plan.ts:113`).
- **evidence** `--subject --scorers` (`src/index.ts:1087-1088`). Output `{ dir, rubric, schema, ... }` (`src/score-verbs.ts:114`). Writes `group.json`, `confined.json`, reply and answer schemas (`src/scorers/evidence-dir.ts:137-138`, `:155-162`), transcript and diff (`src/scorers/scoring-evidence.ts:209`, `:272`, `:290`, `:310`, `:315`, `:326`).
- **stage** `<check|ci|protected> --evidence --wait` (`src/index.ts:1098-1099`). Output `{"decided":true|false}`, plus `pending` for `ci` (`src/score-verbs.ts:148-150`). Refusals: unknown stage (`src/score-verbs.ts:142-144`), bad `--wait` (`:145-147`), bad evidence dir `evidence_unreadable` (`:126`). Writes stage record (`src/scorers/score-stage.ts:57`, `:67`, `:138`).
- **label** `--evidence --answer --judge` (`src/index.ts:1108-1110`). Output `{ labels: [...] }` (`src/score-verbs.ts:165`). Writes `<dir>/labels.json` (`src/scorers/score-labels.ts:349`). Refusal codes: `busy` (`src/scorers/score-labels.ts:290`, `:389`), `evidence_unreadable` (`:318`, `:363`), `hand_label_refused` (`:320`, `:365`), `stage_record_missing` (`:327`), `label_invalid` (`:336`, `:368`).
- **write** `--evidence` (`src/index.ts:1119`, help at `:1118`). Output `{ written, labels }` (`src/score-verbs.ts:178`). Writes nothing when a label fails its check. Writes `scores/labels.jsonl` (`src/scorers/label-store.ts:142`), `scores/reasoning/<id>.md` (`:139`), `scores/pending/<id>.json` (`:141`). A private or isolated run's label stays out of the outbox (`src/index.ts:1118`).
- **publish** (`src/index.ts:1126`). Isolated run: logs `Run <id> is isolated, so it publishes no label; pending labels wait for teamai score --push.` and outputs `staged: 0` (`src/score-verbs.ts:191-195`). Not a reports checkout: logs, `staged: 0` (`src/score-verbs.ts:197-204`). Otherwise stages `scores/<user>/<YYYY-MM>.jsonl` in the checkout (`src/scorers/label-store.ts:243`, `:300`) and runs `git add` (`src/score-verbs.ts:206-212`).
- **settle** `--subject --scorers` (`src/index.ts:1136-1137`). Output `{ settled }` (`src/score-verbs.ts:221`). Closes the group's marks as failed (`src/score-verbs.ts:219`).
- **report** `--labels --control` (`src/index.ts:1146-1147`). Only for a teamai-try-scorer step; a non-leased call is refused (`src/score-verbs.ts:263-265`). Output `{ answer, text }`, stores nothing (`src/index.ts:1145`).
- **subjects** `--run --step --calibration --lapsed` (`src/index.ts:1156-1159`). `--calibration` with `--lapsed` is `invalid_arguments` (`src/score-verbs.ts:232-233`). Output `{ list: [...] }` (`src/index.ts:1155`). Reads marks; the first read carries judge attempts over (`src/dry-run-guard.ts:143`).

---

## 6. session

Registered from `src/session-flow/` when argv names `session` (`src/index.ts:1391`, `src/index.ts:1404-1420`). `save` is on the root command (`src/index.ts:1396-1402`). Every subcommand runs `preAction` to load the scope config (`src/session-flow/session-cmd.ts:340-345`). Refusals print `Error: <message>` on stderr and exit 1 (`src/session-flow/session-cmd.ts:187-192`). With `--json`, the same refusal is also written as `{"error":{"code","message"}}` on stdout.

**session save**
- Purpose: record a privacy-scrubbed summary of a session to a local monthly log. With `--push`, also write it to teamai-reports (`src/index.ts:1398-1402`).
- Output: `Recorded session to <path>` (`src/save-session.ts:95`), or `Session <id> already recorded this month.` (`:97`). Push: `Pushed: <path>` (`:186`), or `Session already present in the team log — nothing to push.` (`:190`).
- Exit and refusals (`src/save-session.ts`):
  - No events: `No local session data yet — nothing to save.`, exit 0 (`:58-61`).
  - No session id: `Could not determine a session id. Pass --session-id <id>.`, exit 1 (`:67-69`).
  - Session with no events: `No events found for session <id>.`, exit 1 (`:77-78`).
  - `--push` without a valuable session: `Session not flagged as valuable ... Use --force to override.`, exit 0 (`:106-109`).
  - `--scope project` with no workspace config, exit 1 (`:123-127`).
  - Config error: `Cannot push: <message>`, `The local log was still saved.`, exit 1 (`:137-142`). Read-only config (`:145-153`).
  - Push busy or failed: `Team push failed: ...`, `Retry later with: teamai session save --push`, exit 1 (`:193-209`).
- Writes: `<teamai home>/session-logs/<YYYY-MM>.md` (`src/save-session.ts:92`; path `src/types.ts:2102-2104`), pruned after (`:100`). With `--push`: `sessions/<username>/<YYYY-MM>.md` on teamai-reports, via an isolated worktree (`src/save-session.ts:171-179`, commit message `:156`).
- Options: `--session-id`, `--push`, `--force`, `--include-prompt` (`:175`), `--scope`.
- Dry run: honoured (`src/save-session.ts:84-89`, `:158-161`).

**session platforms**
- Output: `Available platforms:` then `  <platform>: ✓ installed` or `✗ not installed` (`src/session-flow/session-cmd.ts:354-358`).
- Exit 0. Writes nothing.

**session push**
- `--source` is required: prints usage and `process.exit(1)` (`src/session-flow/session-cmd.ts:380-384`).
- Refusals and exits:
  - `--session` with `--all` or `--repo-root`, no config: exit 1 (`:389-391`).
  - Busy or failed single push: exit 1 (`:412-420`).
  - No sessions: `No sessions found to push.`, exit 0 (`:445-448`).
  - `--all` with more than 5 sessions, no `-y`, not interactive: `Refusing to push <n> session(s) without confirmation.`, exit 1 (`:465-469`).
  - Declined prompt: `Cancelled.`, exit 0 (`:481-486`).
  - Unredacted, not interactive, no `--scrub` or `-y`: `Refusing to archive <n> unredacted session(s) without confirmation.`, exit 1 (`:495-500`; rule at `src/session-flow/session-cmd-shared.ts:143-150`).
  - Declined at prompt: `Cancelled. Re-run with --scrub to archive a redacted copy.`, exit 0 (`:503-506`).
- Output: `✓ Pushed <source> session <id> to teamai-reports (redacted)` (`:409`). Batch: `✓ Pushed <n> session(s) from <source>` (`:616`), `· No changes to push` (`:620`, `:665`).
- Dry run: `Dry-run: would archive <n> session(s) from <source>:` and `Repo root:` (`:452-461`); also for `--session` (`:396-399`).
- Writes: redacted if `--scrub` (`:511`); commit `sync: push <n> session(s) from <source>[ (all workspaces)]` (`:512`); pushed to the archive remote (`:651-655`). Archive layout: `sessions/repos/<encoded repo identity>/<author>/` (the encoding rule is in document 39), with `_index.json` per repo, or `sessions/_unattributed/` without an identity (`src/session-flow/sync.ts:810-817`, header `:7-22`).
- Options: `--source`, `--session`, `--repo-root`, `--cwd`, `--limit` (default 5), `--all`, `-y, --yes`, `--scrub` (`src/session-flow/session-cmd.ts:370-375`).

**session pull**
- Output: `✓ Merged remote sessions and rebuilt <n> conflicted session index(es)` (`:703`), then `✓ Pulled and indexed <n> session(s) across <r> repo(s)` with `--all` (`:717`) or `✓ Pulled and indexed <n> session(s)` (`:728`).
- Exit and refusals:
  - Pull failed: `Error: <reason>`, exit 1 (`:697-700`, exit at `:773`).
  - Reports checkout busy: `Another teamai command is writing teamai-reports, so nothing was pulled...`, exit 1 (`:746-748`).
  - Reports update failed: exit 1 (`:753-756`). Legacy archive failed: exit 1 (`:764-766`).
- Dry run: `Dry-run: would pull from the team repo remote and rebuild indexes ...` (`:687`).
- Writes: the reports checkout merge (`:740-741`), session indexes (`:708` `rebuildAllIndexes`, `:720` `rebuildIndex`).
- Options: `--repo-root`, `--cwd`, `--all` (`:679-681`).

**session list**
- Output: with `--finished --json`, `{"list":[...]}`; with `--finished`, `printFinished` (`src/session-flow/session-cmd.ts:181-184`). Empty finished list: `No finished sessions to archive or judge here.` (`:252`) or `No finished sessions to share learnings from here.` (`:196`). Team sessions: `No team sessions found.` (`:817`), a table (`:828-853`), `<n> session(s)` (`:857`).
- Exit 0. Refusal through `refuseCommand`, exit 1 (`:181-182`).
- Writes: none.
- Options: `--repo-root`, `--cwd`, `--author`, `--all`, `--finished`, `--idle` (default from `workflows/teamai-finished-sessions/params.yaml:1`, `idle: 6h`, read by `SessionCaptures.finishedAfter`, `src/session-flow/captures.ts:57-58`), `--within`, `--publish`, `--scorers`, `--suite`, `--sizes`, `--json` (`:780-791`).

**session show <sessionId>**
- Output: the transcript as text, or `{"session","source","transcript"}` with `--json` (`src/session-flow/session-cmd.ts:307-310`).
- Refusal: `session_not_found`, `No <source> session <id> on this machine has anything to show. Run teamai session list --finished --all ...`, exit 1 (`:300`).
- Options: `--source`, `--team-session`, `--author`, `--suite`, `--cwd`, `--json` (`:865-870`).
- Writes: none.

**session resume <sessionName>**
- Refusals and exits:
  - No adapter for the platform: `Error: <message>`, exit 1 (`:887-893`).
  - Session cannot load: hints, then `process.exit(1)` (`:910-917`).
  - Write failed: `Error: <message>`, exit 1 (`:935-939`).
- Output: `✓ Session already restored as <id>, nothing written.` when a copy exists (`:943`). Otherwise `✓ Session restored to <platform>`, `Session ID`, `Messages`, `CWD`, `To continue: ...` (`:953-959`).
- Dry run: `Dry-run: would restore "<title>" (<n> msgs) into <platform> at <cwd>.` (`:924-929`).
- Writes: one new session in the target platform, never overwriting (`:932-933`, `writeCopyOnce`).
- Options: `--platform` (required), `--repo-root`, `--cwd`, `--author` (`:877-885`).

**session search <query>**
- Output: `No results found.` (`:1002`), or a numbered list with `Score:` and a snippet, then `<n> result(s) found` (`:1014-1021`). Exit 0. Writes none.
- Options: `--repo-root`, `--cwd`, `--limit` (default 10), `--all` (`:967-970`).

**session rollback <sessionId>**
- Refusals and exits:
  - Id not a single path segment: exit 1 (`:1032-1036`).
  - Adapter error: `Rollback failed: <message>`, exit 1 (`:1053-1059`).
- Output: `✓ Rolled back: <platform>/<id>` (`:1070`). Not found: `Session not found: ..., no changes (may have already been deleted)`, exit 0 (`:1065`).
- Dry run: `--dry-run: would delete <platform>/<id>` (`:1040-1046`).
- Writes: deletes the platform's session file and IDE entry through its adapter (`:1049-1053`).
- Options: `--platform` (required), `--cwd` (`:1029-1030`).

**session migrate [sessionId]**
- Registration: `src/session-flow/session-migrate-cmd.ts:696-709`, attached at `src/session-flow/session-cmd.ts:362`.
- Refusals and exits (partial; the remaining lines of `src/session-flow/session-migrate-cmd.ts` are outside this note):
  - Ambiguous id: lists matches, exit 1 (`src/session-flow/session-migrate-cmd.ts:282-289`).
  - Confirmation needed without a terminal: `Refusing to migrate <n> session(s) without confirmation.`, exit 1 (`:248-250`).
  - `Migration failed: <message>` (`:377`, `:437`). Exit 1 at `:98`, `:480`, `:591`, `:617`, `:644`, `:660`.
  - Migrated locally but not archived: `<n> session(s) migrated locally, not archived.`, exit 1 (`:491-495`).
- Output: `Migration Preview` block (`:384-406`), `--dry-run: preview only, not migrated: <id>` (`:415`), `Session already migrated as <id>, nothing written.` (`:444`).
- Writes: target session file, with `--push` the archive (`:547`, `:616`). The adapter write is `target.writeSession` (`src/session-flow/agent-session.ts:367`). `session-migrate-cmd.ts` has a capability check (`:159`) and a `saveSession` archive call (`:573`); `src/session-flow/migrate.ts:176` mentions `writeSession` only in a comment.
- Options: `-s`, `-t`, `--cwd`, `--target-cwd`, `--push`, `--repo-root`, `--scrub`, `--all`, `--limit`, `-y`, `--json` (`:699-709`). `--json` prints one envelope and never prompts (`:709`).

---

## 7. digest

**digest**
- Output: the digest text, starting with the `Team AI Weekly Digest` header (`src/digest.ts:529-533`) and ending with `Generated by teamai digest` (`src/digest.ts:708-709`).
- Empty: `No team usage data available yet.` and `Usage data is collected automatically and reported during \`teamai pull\`.`, exit 0 (`src/digest.ts:516-520`).
- Exit: 1 on failure, with `Failed to generate digest: <message>` (`src/digest.ts:710-712`).
- Refusal: `--scorer` or `--proposal` without `--json`: `invalid_arguments: --scorer and --proposal print with --json. Add --json.`, exit 1 (`src/index.ts:1437-1441`).
- Writes: none of its own. It reads the reports checkout without the dry-run flag, which may refresh it (`src/digest.ts:508-512`, `src/utils/reports-branch.ts:105-122`).
- Dry run: refused (`src/dry-run-guard.ts:113`).

**digest --json** (`src/index.ts:1429-1436`)
- Output: `{"data": <view>}` (`src/digest-failures.ts:54-56`). With `--scorer`: `{"data": {..., "improvement": <plan>}}` (`src/digest-failures.ts:72`).
- Window: 30 days (`src/digest-failures.ts:23`).
- Exit: 0 on data. With `--scorer` and an unplannable improvement: `{"error": ...}` on stdout, message on stderr, exit 1 (`src/digest-failures.ts:63-68`).
- Writes: refreshes the reports checkout from origin before reading (`src/digest-failures.ts:29-30`, `src/dashboard/scorers.ts:377-381`, `src/utils/reports-branch.ts:116`). Nothing else.
- Options: `--scorer` (`src/index.ts:1426`), `--suite` default `benchmarks/regressions` (`:1427`), `--proposal` (`:1428`).

---

## Not verified

- The `--driver skill` paths of `start`, `next`, `report`, `respond`, `resume`, `retry`, `cancel`, and `self-improvement run`. `src/workflow/drivers/skill/skill-driver.ts` was not traced.
- The local driver's output (`src/workflow/drivers/local/local-driver.ts:491`).
- `workflow retry` and `respond` success envelope keys beyond the lines cited.
- `workflow resume --next` and `--pool` fleet paths (`takeFleetNext`, `src/workflow-commands.ts:1712`), and the claim internals (`src/workflow/handoff.ts:989`).
- Workflow files `teamai-benchmark`, `teamai-self-improvement`, `teamai-score`: their steps, the gates of `benchmark run`, and what `self-improvement run` pushes.
- `benchmark plan` and `try` cache and scratch paths, and `benchmark report` keys beyond `text` (`src/index.ts:1043` is help text, not checked against the return value).
- `models switch` per-agent file paths (adapters under `src/models/`), and legacy-key adoption (`src/models-cmd.ts:72-126`).
- Score verbs `subjects` and `report` output keys, `label` error texts (`src/scorers/score-labels.ts`), and `score --drain` output internals (`src/score-drain.ts`).
- `session push` archive layout (`src/session-flow/sync.ts`), `session list` table layout, `session search` ranking, and `session migrate` adapter writes.
- Exit codes of `session migrate` branches not listed above.
- Windows behaviour. None of these paths was checked on Windows.
- No test was run. Every statement comes from reading code.
