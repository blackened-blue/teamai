# Deep Branches, Round 27
<!-- search-anchor: Deep Branches, Round 27, src/resources/hooks.ts, src/workflow/runtimes/sources.ts, src/pull.ts, src/webhook.ts, src/local-agent.ts, src/session-flow/session-cmd.ts, src/init.ts, src/types.ts, src/session-flow/session-cmd-shared.ts, hooks/hooks.yaml, TeamHookSchema, openRuntime, runtime_failed, CANNOT_TELL, check_unsupported, sendToEndpoint, BUILTIN_HOOK_SPECS, applyBuiltinOverride, readBuiltinOverride, HooksYamlSchema, FolderHookSchema, readHookFolder -->
## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: hook definition sources, empty --repo-root meaning, runtime start refusal, retry warning text |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)

Source: `/Users/blackened-blue/Desktop/codespaces/teamai-cli` at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. All paths are relative to that repo root. Every citation was read in this round (Read tool, or a read-only `sed`/`grep` print of the same lines). Nothing was executed: these are code-reading traces, not runtime observations.

Tags: A claim that was not traced to the end says what was searched. "Not verified" notes list what the section does not establish.

---

## 1. Hook definition sources and precedence

**Rule.** A tool's hook file receives, in this order: (a) the built-in (A) hooks, which are code data, minus the keys the root `builtin.disabled` list names, with timeouts overridden per key; then (b) the team hooks (B), which come from `hooks/hooks.yaml` entries and `hooks/<name>/` folders across the team root and the active namespaces. Teamai's own default folders (`hooks/teamai-*`) are not hook entries; they are replacement folders that a team folder of the same name may replace at the root.

**(a) Built-in hooks (code, not files).**
- The base table `BUILTIN_HOOK_SPECS` holds four specs: SessionStart, Stop, PostToolUse wildcard, UserPromptSubmit. `src/builtin-hooks.ts:466-471`.
- `builtinHookDefs(tool, form)` adds per-tool extras: the Copilot SessionEnd spec when the tool is Copilot, the SubagentStop spec when `channelsOf(tool).hooks.subagentStop` is set, and the SubagentStart spec for Codex tools. `src/builtin-hooks.ts:527-533`.
- The team override `builtin.disabled` and per-key `timeout` are applied by `applyBuiltinOverride`: a key in `disabled` is dropped, and an override with `timeout` replaces the def's timeout. It returns the list unchanged when there is no override, and otherwise the filtered list; other override fields are not read. It has no error path, so it refuses no input. `src/builtin-hooks.ts:788-798`.
- The override is read only from the root `hooks/hooks.yaml`, not from namespace files: `readBuiltinOverride` reads `teamHooksYamlPath(...)` with `entryFilePath('hooks', null)`, and returns `known: false` when the root file does not parse. `src/resources/hooks.ts:249-254`. A `builtin:` block in a namespace file is ignored, and a note says so; the note's text is built by the `hooks.yaml` entries reader, which was not read in full (see "Not verified").

**(b) Team hooks (team repo).**
- The root file is `hooks/hooks.yaml`: `path.join(repoPath, 'hooks', 'hooks.yaml')`. `src/resources/hooks.ts:81-83`.
- Entry shape: `TeamHookSchema` (id, description, event, matcher, command, timeout, tools, plus the deprecated roles and projects). `src/resources/hooks.ts:29-48`. Root file shape: `HooksYamlSchema` (`hooks` array and `builtin` block). `src/resources/hooks.ts:58-61`.
- Folder shape: `FolderHookSchema` is `TeamHookSchema` minus `id`, `roles`, `projects`; the folder's name is the id. `src/resources/hooks.ts:66`. The folder is read by `readHookFolder`. `src/resources/hooks.ts:168-170`.
- Layer rules for a hook name in the team tree: a folder whose name is a teamai default is accepted only at the root; in a namespace it is refused, and teamai's default stays in force. A `teamai-` name that is not a default is skipped. `src/resources/hooks.ts:197-205`.
- Layer winner: the most specific place that has the name, as a whole, or a conflict. `src/resources/resolver.ts:559-560` (doc of `pick`), `src/resources/resolver.ts:564`.
- Resolution entry point used by delivery: `resolveTeamHookEntries` calls `LayeredEntries.resolve(TEAM_HOOK_ENTRIES, ...)`, and returns the root `builtin` override beside it. `src/resources/hooks.ts:240-244`. The entry type is declared at `src/resources/hooks.ts:193`.
- Conversion to the unified def: `teamHookToDef` sets `source: 'team'`, `key: h.id`, and a description prefixed with the team-hook prefix. `src/resources/hooks.ts:214-224`.
- Folder hooks: the command is rendered to the versioned folder path (`hookFolderPath`) and the folder is delivered with it. `src/resources/hooks.ts:396-397`, `src/resources/hooks.ts:412-417`.

**Precedence at assembly.** For each tool, `desiredDefs` returns the built-ins first, then the team defs: `[...builtins, ...teamDefsForTool(teamDefs, tool)]`. `src/hooks.ts:394-402`. Built-ins are omitted for a `teamOnly` file and for bridged team-hook tools (`src/hooks.ts:400`). `teamDefsForTool` is at `src/hooks.ts:374`.

**Teamai default folders (`hooks/teamai-*`).**
- The package ships them as folders; `shipped` reads `packageRoot()/<kind>/<name>` and throws if the folder is broken. `src/default-folders.ts:395-396`; `packageRoot` at `src/package-info.ts:38`.
- The repo ships five: `teamai-env-hint`, `teamai-friction-reminder`, `teamai-mr-hint`, `teamai-package-hint`, `teamai-todowrite-hint` (directory listing of `hooks/`).
- A team folder named like a default inherits the default's files it leaves out. `src/resources/resolver.ts:36-37`.
- Pull reads the root replacements with `readDefaultHookReplacements`, which marks a replacement `delivered` only when the folder reads as files and has no messages; otherwise `refused`. `src/resources/hooks.ts:351-356`.
- Hook dispatch loads a default folder at run time, for example the MR hint. `src/mr-hint.ts:529`.

**Result.** Built-ins are the code's fixed set, reduced by the root `builtin.disabled` list. Team hooks come from the root and the active namespaces, the most specific layer winning per id. Teamai's `teamai-*` folders are hint folders, not hook entries.

**Not verified.**
- The teamai default folders (`hooks/teamai-*`) do not enter `LayeredEntries.resolve` as hook entries. `src/resources/hooks.ts:200-206` marks a `teamai-` folder as refused or skipped, and the hint folders are read by `DefaultFolders.load` (`src/mr-hint.ts:529`) rather than as team hook definitions.
- The resolver reports two definitions of one name in one layer as a `duplicate` conflict (`src/resources/resolver.ts:81-84`). Whether a `hooks.yaml` entry and a hook folder with the same id are both candidates depends on the hooks reader (`src/resources/hooks.ts`), which this note does not settle. That part is an open question.
- The `builtin:` note is produced by `hooksFileEntries` through `declaresBuiltin` (`src/resources/hooks.ts:97`). It appears when the file is not `hooks/hooks.yaml` (`:142-143`).

---

## 2. Empty-string value of the root option (`--repo-root`)

**Meaning.** The session commands take `--repo-root <path>`, which names the team repo clone that holds the session archive. An empty string, or a value that is only whitespace, is not a root. `resolveRepoRoot` tests `repoRoot?.trim()`: a blank value is falsy, so the function does not return the explicit root and runs the install lookup, the same path taken when the option is omitted. A non-blank value is trimmed before use.

**Code.**
- Signature: `resolveRepoRoot(repoRoot, { dryRun, read })`. `src/session-flow/session-cmd-shared.ts:248-251`.
- The blank test and the explicit return: `if (repoRoot?.trim()) return { root: repoRoot.trim() };`. `src/session-flow/session-cmd-shared.ts:252`.
- Otherwise the install is found through `detectProjectConfig`, then `requireInit`. `src/session-flow/session-cmd-shared.ts:253-256`.
- If no install exists, the error says to pass `--repo-root`: `teamai is not set up for this directory ... Run \`teamai init\`, or pass --repo-root <path to the team repo clone>.` `src/session-flow/session-cmd-shared.ts:262`.
- If the install keeps no team repo clone, the error is `This teamai install keeps no team repo clone on this machine, so it has no session archive. Pass --repo-root <path to a team repo clone>.` `src/session-flow/session-cmd-shared.ts:271`.
- The option is declared on several session subcommands with the help text "Team repo clone that holds the session archive (default: the teamai install for this directory, else your user install)": `src/session-flow/session-cmd.ts:370`, `src/session-flow/session-cmd.ts:679`, `src/session-flow/session-cmd.ts:780`, and `src/session-flow/session-migrate-cmd.ts:704` (the migrate command, which says "Team repo clone to archive into with --push").
- Callers pass the raw option straight through: `src/session-flow/session-cmd.ts:237`, `src/session-flow/session-cmd.ts:684`, `src/session-flow/session-cmd.ts:806`, `src/session-flow/session-migrate-cmd.ts:510`.

**Result.** `--repo-root ""` and `--repo-root "   "` behave like no option: the member's install archive is used, and a read or write goes there without an error. A value with surrounding spaces is trimmed.

**Second meaning of an empty root (tool roots, not the team repo).** `teamai init` records relocated tool homes from environment variables. An environment variable set to exactly the empty string clears a previously recorded tool root. `src/init.ts:315`, `src/init.ts:317-323`: when `process.env[envVar] === ''` and `localConfig.toolRoots?.[tool]` exists, the entry is deleted and the log says `Cleared the recorded ... root (... is blank)`. An unset variable is "not this shell's business" (`src/init.ts:317`). A variable with only whitespace does not match `=== ''`, and `detectToolRoot` trims it to nothing and returns null (`src/types.ts:3246-3250`), so `recordToolRoots` continues at `src/init.ts:329` and keeps the recorded root. The per-instance home resolver treats a trimmed blank as "unmoved": `src/tool-home.ts:319`.

**Not verified.**
- Commander delivers `--repo-root ""` as an empty string, and a bare `--repo-root` with no value is an `optionMissingArgument` error. Tested with the commander package bundled in the local VS Code install, not the version in `package.json` (`^12.1.0`).
- `listFinished` refuses `--repo-root` for `--finished` (`src/session-flow/session-cmd.ts:160`). The refusal for `--session` with `--repo-root` was not traced; that part is an open question.
- The whitespace-only tool-root behaviour above is traced by reading, not executed.

---

## 3. Runtime start refusal

**Condition.** `openRuntime` (`src/workflow/runtimes/sources.ts:335`) opens one runtime of a driver. It runs `runtime.init` (`src/workflow/runtimes/sources.ts:451-453`). When the init result is not ok, and none of the earlier refusals (the sandbox and fleet branches, or the checks at `src/workflow/runtimes/sources.ts:459`, `:466`, `:475`, `:484`) has already returned, the start is refused at `src/workflow/runtimes/sources.ts:511-516`.

**Message (generic refusal).** Quoted from `src/workflow/runtimes/sources.ts:516`:

> `Runtime "<source.name>" of driver "<driver.name>" did not start (<failure.code>): <failure.message>`

- Code: `runtime_failed`, except that when `purpose === 'check'` and the failure is `CANNOT_TELL`, the code is `check_unsupported` (`src/workflow/runtimes/sources.ts:333`, `:516`).
- `bad_option` failures take a different path: `badOption` gives `Runtime "<use>" of driver definition <location> refused option "<key>": <message>. Fix the option and start again.` `src/workflow/runtimes/sources.ts:257-259`, used at `src/workflow/runtimes/sources.ts:513-514`.

**Recover suffix.** When the runtime was opened for `purpose === 'stop'`, teamai first tries a `recover` init (`src/workflow/runtimes/sources.ts:434-443`). If that also fails, `notRecovered` is set and the refusal text gains a suffix. `src/workflow/runtimes/sources.ts:518-520`:

> `<notStarted.message> It does not open in recover mode either, to stop what it ran (<code>): <message>`

**Other fixed refusals in the same function (for the same condition, each returning `runtime_failed` before the init result is used).**
- `src/workflow/runtimes/sources.ts:475`: "declares exec: false in <marker>, but its init does not offer can.exec: false, so it runs commands." Triggered when `source.exec === false` and `ready.can.exec !== false`.
- `src/workflow/runtimes/sources.ts:484`: "runs no command and takes no prompt (its init offers can.exec: false without prompt: true), so it can run no step." Triggered when `ready.launchesAgents` is false and `ready.can.exec === false`.

**Stdio runtime, spawn failure.** The stdio runtime's `init` returns a failure of its own before the generic refusal above is reached:
- A dead runtime refuses every init: `if (dead) return { ok: false, failure: dead };`. `src/workflow/runtimes/stdio.ts:374`.
- A synchronous spawn throw returns `runtime_exited` with `Step runtime "<name>" could not start: <error message>`. `src/workflow/runtimes/stdio.ts:377-379`.
- An asynchronous spawn `error` event calls `die(\`it could not start (<message>)\`)`. `src/workflow/runtimes/stdio.ts:387`. `die` sets `dead` to `Step runtime "<name>" stopped: <reason>.` with the last five stderr lines appended as `It wrote: ...`. `src/workflow/runtimes/stdio.ts:169-172`.
- Those failures then flow into `openRuntime` at `src/workflow/runtimes/sources.ts:511-516`, so the member sees `Runtime "<name>" of driver "<driver>" did not start (runtime_exited): Step runtime "<name>" could not start: ...`.

**Start-up order.** `admitStart` checks the workflow admission before any runtime is opened, so a refused start opens none of the driver's runtimes. `src/workflow/engine.ts:1478-1479`; the function is at `src/workflow/engine.ts:1481`.

**Not verified.**
- The generic refusal at `src/workflow/runtimes/sources.ts:516` is the one traced. Each runtime package carries its own wording (for example `packages/runtime-sandbox/src/runtime.ts:76`), and those texts were not compared one by one.
- `CANNOT_TELL` is `check_unsupported` (`src/workflow/runtimes/sources.ts:333`). The sandbox runtime produces that code (`packages/runtime-sandbox/src/runtime.ts:76`), and the uses are at `sources.ts:516` and `:693`.

---

## 4. Retry warnings and best-effort failure warnings

Several paths log a warning when a retry is scheduled or a best-effort step fails. Four groups were traced.

### 4a. Webhook delivery retries

**Rule.** `sendToEndpoint` loops `attempt` from 0 through `retries` inclusive (so `retries + 1` attempts). `src/webhook.ts:80`. The endpoint's `retries` defaults to 3: `src/types.ts:236` (endpoint schema), `src/types.ts:4308` (top-level), `src/types.ts:4361` (`retries: ep.retries ?? 3`). The timeout default is 5000 ms (`src/types.ts:234`, `src/types.ts:4360`).

**Messages.**
- A 4xx response other than 429 is not retried and logs a warning: `Webhook to ${url} failed with status ${status} (not retrying)`. Condition: `response.status >= 400 && < 500 && !== 429`. `src/webhook.ts:99-102`.
- A failure that will be retried logs at debug level, not warn: `Webhook to ${url} failed (${failure}), retrying in ${delay}ms...`, with `delay = 2^attempt * 1000`. `src/webhook.ts:115-116`, then waits at `src/webhook.ts:117`.
- The last attempt that fails logs a warning: `Webhook to ${url} failed after ${retries + 1} attempt(s): ${failure}`. Condition: `attempt >= retries`. `src/webhook.ts:118-119`.
- The `failure` text is `status <code>` (`src/webhook.ts:105`), `timed out after <timeout>ms` on `AbortError` (`src/webhook.ts:107-108`), or the error message.
- The success path logs debug only: `Webhook sent successfully to ${url}`. `src/webhook.ts:93-94`.

**Callers.** `sendWebhook` runs every matching endpoint with `Promise.allSettled`, so one endpoint's failure never stops another. `src/webhook.ts:11`, `src/webhook.ts:40-42`. The lifecycle caller `notifyWebhook` swallows any throw with an empty catch: `src/index.ts:104-112`, called at `src/index.ts:265` (push) and `src/index.ts:285` (pull).

**Not verified.** Whether a `log.warn` from `sendToEndpoint` reaches the member's terminal depends on silent mode. `log.warn` prints unless silent mode is on (`packages/shared/src/log.ts:74-77`), and a detached hook process is silent (`:78-82`). So a warning from a foreground push or pull is shown; one from a detached process is not.

### 4b. A2A plugin reconcile retry

**Rule.** `reconcileA2aPlugins` (`src/local-agent.ts:1855`) runs inside a `try` (`src/local-agent.ts:1895`). Any throw lands in the `catch`, which logs a warning and reschedules the next check.

**Messages.**
- `deps.log.warn('A2A plugin reconciliation failed and will retry');`. `src/local-agent.ts:1961`. The comment above it (`src/local-agent.ts:1960`) says responses and process errors may hold sensitive data, so the error text is not logged.
- The retry is scheduled at `Date.now() + A2A_PLUGIN_RETRY_MS`. `src/local-agent.ts:1963`. The constant is 60 seconds: `src/local-agent.ts:1749`.
- The success path schedules `Date.now() + (plugin ? A2A_PLUGIN_RETRY_MS : PLUGIN_PULL_INTERVAL_MS)`: a plugin that was present is checked again after 60 seconds, and a state with no plugin after `PLUGIN_PULL_INTERVAL_MS`. `src/local-agent.ts:1956`, `src/local-agent.ts:1723` (12 hours).

**Result.** A failing reconcile is retried after 60 seconds, not after the 12-hour interval. The warning names no cause.

**Not verified.** `scheduleA2aPlugins` (`src/local-agent.ts:1815-1838`) returns unless the agent type matches, the endpoint scheme and token are present, and the reported instance id matches. It builds the request, returns unless `a2aPullDue` allows it, and then spawns the plugin reconcile. Errors are logged at debug level.

### 4c. Pull best-effort steps

**Rule.** Several pull steps are wrapped in their own `try`. A failure logs a warning and the rest of pull continues. Every warning names the scope and the step, then the cause, then the retry command.

**Messages (quoted by their fixed text).**
- `The workspace's instructions were not excluded from Claude Code sessions here: <cause>. Run \`teamai pull\` to retry.` `src/pull.ts:1494`, in `excludeWorkspaceInstructions` (`src/pull.ts:1454`).
- `Claude Code may ask before it reads the files of team rule and agent folders: their directories were not added to its settings (<cause>). Run \`teamai pull\` to retry.` `src/pull.ts:1552`.
- `The agent folders the team no longer delivers were not removed: <cause>. Run \`teamai pull\` to retry.` `src/pull.ts:1570`.
- `The earlier copy of the team rule teamai-context was not reclaimed: <cause>. Run \`teamai pull --force\` to retry.` `src/pull.ts:2429`. This is the only one that names `--force`; the surrounding `try` is at `src/pull.ts:2424-2428`.
- `Could not resolve the team rules, so no OpenCode rules glob, older rule copy or, in user scope, tool's own rules file (such as ~/.codex/AGENTS.md) was updated: <cause>. Run \`teamai pull\` to retry.` `src/pull.ts:2453`.
- `No tool's own user rules file (such as ~/.codex/AGENTS.md or ~/.zcode/AGENTS.md) was updated: <cause>. Run \`teamai pull\` to retry.` `src/pull.ts:2461`.
- `OpenCode's rules globs were not updated: <cause>. Run \`teamai pull\` to retry.` `src/pull.ts:2469`.

**Retry semantics.** The code comment says a plain pull runs this path again, so the next pull is the retry for each step. `src/pull.ts:2447`. Each step in that block is its own `try`, so one failure does not skip the others: `src/pull.ts:2450-2453` (team rules resolution, which skips the rest when it fails), `src/pull.ts:2457-2461` (user rules files), `src/pull.ts:2466-2469` (OpenCode globs).

### 4d. Member registration on init

- `Member registration could not be pushed: <reason>. You are still set up locally. Fix the cause, then re-run the same \`teamai init\` command to retry.` `src/init.ts:1994` and the same text at `src/init.ts:2766`. The member stays set up locally; only the team registration is missing.

**Not verified.**
The messages name the next pull or init as the retry. The code path of that next run was not traced here; that part is an open question.
- `teamai/` best-effort silent catches (for example `src/push.ts:1384`, `src/hook-dispatch-cli.ts:92`) log nothing and were not covered.

---

## Summary of verification

- Items covered: 4 (hook sources, empty root, runtime start refusal, retry warnings).
- Every cited line was printed with `sed` or `grep -n` in this round before it was written, and the line numbers were rechecked for the corrections listed above.
Each open item is listed in the notes above, with its search. The remaining open questions are the duplicate-candidate question (section 1), the `--session` refusal (section 2), the runtime refusal texts (section 3), the next-run retry path (section 4d), and the webhook warning path (section 4a) when it is detached.
