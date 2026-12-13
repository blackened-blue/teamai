# 52. Deep Branches, Round 8
<!-- search-anchor: Deep Branches, Round 8, src/hooks.ts, src/push.ts, src/codebase-freshness.ts, WORKFLOW.yaml, src/session-flow/finished-sessions.ts, packages/shared/src/exec.ts, src/hook-dispatch-cli.ts, src/workflow/engine.ts, src/hooks-cmd.ts, oxlint-plugin-teamai/rules/spawn-command.js, cross-spawn, copilotGlobal, resolveNamespaceForNew, copilotBuiltinDisabled, copilotBuiltinInstalled, reconcileHooks, shared-root, removeCopilotGlobalBuiltins, reconcileCopilotFormat, removeAll, readHookFile, gitUntracked -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: Copilot hook reconcile helpers, process-starter lint rule scope, finished-sessions workflow inputs, codebase manifest names, push with no flags or manifest |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code read at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f. Paths are relative to the teamai-cli repository root. Every `file:line` below was read in this pass (by Read, `awk` line print, or `grep -n` showing the line text). Items that were not traced name what was searched and what was not traced.

---

## 1. Copilot-specific hook reconcile helpers (src/hooks.ts)

**Rule.** Copilot CLI loads hook files from JSON files on disk instead of one settings file. The file holds `version` and a `hooks` object keyed by event. teamai keeps its built-in hooks and team hooks in that file and reconciles it on each install. A file it marks with `--copilot-global <sha256 of the file path>` (hooks.ts:2167-2168) is the user-scope file that every project's Copilot session loads.

**Constants and types.**
- `CLAUDE_TO_COPILOT_EVENTS` maps teamai events to Copilot event names: `src/hooks.ts:106`.
- `CopilotHookEntry` (`type`, `bash`, `powershell`, `command`): `src/hooks.ts:172`.
- `CopilotHooksJson` (`version`, `hooks`): `src/hooks.ts:181-185`.
- `COPILOT_HOOK_SCHEMA_VERSION = 1`: `src/hooks.ts:186`.
- `toCopilotEntry` builds an entry and adds the `--copilot-global` marker only for built-ins when a global source is given: `src/hooks.ts:2171-2177`.
- `copilotGlobalSource` returns the SHA-256 of the resolved file path: `src/hooks.ts:2167-2169`.

**Functions, in file order.**

| Function | Lines | What it does | Who calls it |
|---|---|---|---|
| `copilotEntryCommands` | 2514-2516 | Flattens an entry's `bash`, `powershell` and `command` strings into a list. | Used by the reconcile and mark helpers. |
| `unmarkCopilotGlobal` | 2518-2520 | Strips a ` --copilot-global <path>` suffix from a command. | Used by the mark, reconcile and install-check helpers. |
| `copilotBuiltinDef` | 2522-2530 | Finds the built-in `HookDef` whose command contains `teamai hook-dispatch <event> --tool copilot ` with the same matcher. | `copilotBuiltinDisabled`, `copilotBuiltinInstalled`. |
| `copilotBuiltinDisabled` | 2532-2539 | Returns true when the local config's `builtin.disabled` list holds that built-in's key. | `src/hook-dispatch-cli.ts:614`. |
| `copilotBuiltinInstalled` | 2549-2572 | Returns true while any `*.json` file in the user hooks directory (`toolHome(copilot)/hooks`, `src/hooks.ts:2554`) or in the project's `.github/hooks` (`src/hooks.ts:2556-2559`) still holds that built-in entry. | `src/hook-dispatch-cli.ts:612`. |
| `removeCopilotGlobalBuiltins` | 2578-2590 | For every `*.json` in the user hooks directory with `version` 1 and a `hooks` key, runs `reconcileHooks` with `removeAll: true` and `copilotGlobal` set to that file. | `src/hooks-cmd.ts:454-455`, only when `teamConfig.toolPaths[copilot]` is set. |
| `markCopilotGlobalBuiltins` | 2593-2619 | Adds `--copilot-global <sha256>` to built-in commands already in the file. It adds and removes no entries. It writes only when a marker changed. | `src/hooks.ts:5450`, when the built-ins are installed and the hook scope is `user`. |
| `reconcileCopilotFormat` | 2621-2716 | Reconciles one Copilot hook file to the desired set. Details below. | `src/hooks.ts:3577-3578`, inside `reconcileHooks` (defined at `src/hooks.ts:3501`) when `hookFormatOf(tool) === 'copilot'`. |

**`reconcileCopilotFormat`, step by step.**
1. If `removeAll` is set and the file does not exist, it logs and returns: `src/hooks.ts:2632-2636`.
2. It reads the file with `readHookFile`, falling back to `{ version: 1, hooks: {} }`: `src/hooks.ts:2638-2641`. `readHookFile` throws when the file does not parse, so the reconcile stops and leaves the file alone: `src/hooks.ts:3473-3490`.
3. It sets `version` to 1 and creates `hooks` if absent: `src/hooks.ts:2643-2646`.
4. It builds the built-in command set from `builtinHookDefs(tool)` and an `isManaged` test: `src/hooks.ts:2648-2660`. An entry is managed when one of its commands is a prior team command, or a built-in command (with the marker removed) when `teamOnly` or `copilotGlobal` is set, or contains a `TEAMAI_COMMAND_MARKERS` string otherwise: `src/hooks.ts:2652-2658`.
5. It builds the desired entries per event from `desiredDefs`: `src/hooks.ts:2662-2670`. The entry carries the `copilotGlobal` marker when one is given: `src/hooks.ts:2669`.
6. For each event already in the file, it keeps the entries that are held or unmanaged and appends the desired ones: `src/hooks.ts:2672-2676`. An event left empty is deleted: `src/hooks.ts:2678-2682`. A changed event list is replaced: `src/hooks.ts:2684-2687`.
7. It adds desired events the file does not yet hold: `src/hooks.ts:2690-2694`.
8. Write rules:
   - A file that would hold nothing, and did not exist, is not created: `src/hooks.ts:2700-2706`.
   - A file that would hold nothing, is not a removal, and is untracked by git is deleted: `src/hooks.ts:2707-2709`. The `gitUntracked` check is imported from `./git-exclude.js` at `src/hooks.ts:2703`.
   - Otherwise it writes when something changed or the file did not exist: `src/hooks.ts:2710-2712`. `writeHookFile` keeps the member's comments: `src/hooks.ts:3493-3495`.

**Which file.** The reconcile target is `copilotHooksPath`, which is `locate(COPILOT, 'hooks')` through `hookToolPaths` (`src/hooks.ts:5438-5439`). The block that calls `reconcileHooks` for it is at `src/hooks.ts:5441-5461`. It passes `copilotGlobal` only for user scope (`src/hooks.ts:5459`). The file name is not fixed by this code. The marker records the file's path hash, so each file is identified by its path.

**When.**
- Install and pull: the block at `src/hooks.ts:5441-5461` runs when Copilot is enabled, the hooks path is known, and the built-ins are not yet installed (`src/hooks.ts:5452`). It reconciles, then marks: `src/hooks.ts:5450`.
- Uninstall or a `removeAll` pass: `src/hooks-cmd.ts:454-455` calls `removeCopilotGlobalBuiltins`.
- Each hook event: `src/hook-dispatch-cli.ts:608-616` runs `copilotBuiltinInstalled` (line 612) and `copilotBuiltinDisabled` (line 614) before dispatching. A built-in that no file holds, or one the project disabled, does not run.

**Not verified.**
- The block at `src/hooks.ts:5438-5461` is in `reconcileTeamHooksForConfig` (`src/hooks.ts:5275`), which `pull` calls at `src/pull.ts:4813`, along with `src/hooks-cmd.ts:154`, `src/init.ts:1205`, `src/uninstall.ts:4335` and `src/bootstrap.ts:315`.
- `gitUntracked` (`src/git-exclude.ts:384-390`) answers from `gitTracks`: a file git lists as untracked is untracked, and a file it cannot judge is untracked only when it is outside a repository.
- The file name that Copilot scans is not confirmed here. Only `*.json` filtering is visible in `src/hooks.ts:2562-2563` and `src/hooks.ts:2582`.

---

## 2. The rule for starting processes (lint and imports)

**Rule.** The process-starting rule is `teamai/spawn-command`. It restricts `cross-spawn` only. It does not restrict `node:child_process`. The only module allowed to import `cross-spawn` is `packages/shared/src/exec.ts`, which is the owner.

**Rule scope, exact.**
- Enabled as an error: `.oxlintrc.json:100`.
- Applies only to production source. The check is `inProductionSource(context)` and not the owner: `oxlint-plugin-teamai/rules/spawn-command.js:50`.
- Production source means the path with any `packages/<name>/` prefix removed starts with `src/`, is not under `src/__tests__/`, and is not a `.test.*` file: `oxlint-plugin-teamai/utils.js:197-201`, used through `oxlint-plugin-teamai/utils.js:218-220`.
- The owner is `packages/shared/src/exec.ts`: `oxlint-plugin-teamai/rules/spawn-command.js:7-8`. The rule's own test confirms the owner is exempt: `oxlint-plugin-teamai/rules/spawn-command.test.ts:5-8`.
- It reports four forms that name `cross-spawn` as the module: a static import (`spawn-command.js:53-54`), a re-export (`spawn-command.js:56-61`), a dynamic `import()` (`spawn-command.js:62-64`), and a `require` or `createRequire` load (`spawn-command.js:65-67`, helper at `spawn-command.js:12-42`).
- Message, quoted from `oxlint-plugin-teamai/rules/spawn-command.js:10`: "Start a process with spawnCommand or spawnCommandSync from @teamai/shared/exec, not cross-spawn: on Windows they run an npm .cmd shim under the system cmd.exe ...".

**Who imports what (as found by grep, production code only).**
- `cross-spawn`: only `packages/shared/src/exec.ts:1`. No file under `src/` (excluding tests) mentions `cross-spawn`.
- `child_process` or `node:child_process` as a static import under `src/` (excluding tests): 44 import lines. The importing modules are: `src/hook-command.ts:8`, `src/clone.ts:1`, `src/mr-hint.ts:1`, `src/hook-fast-path.ts:17`, `src/pid-monitor.ts:1`, `src/hook-dispatch-cli.ts:17`, `src/post-pull.ts:22`, `src/machine-id.ts:23`, `src/push-file.ts:18`, `src/contribute-check.ts:3`, `src/pi-hooks.ts:55`, `src/env-exec.ts:17`, `src/bundled-runtime.ts:10`, `src/local-agent.ts:4`, `src/codebase.ts:1`, `src/team-scripts.ts:14`, `src/self-improvement.ts:13`, `src/update.ts:1`, `src/doctor-delivery.ts:4`, `src/codex-trust.ts:1`, `src/openclaw-hooks.ts:126,281,428`, `src/providers/gitcode/gitcode-api.ts:1`, `src/providers/gitlab/gitlab-api.ts:1`, `src/providers/tgit/gf-cli.ts:1`, `src/providers/cnb/cnb-cli.ts:1`, `src/resources/env-loader.ts:14`, `src/providers/github/gh-cli.ts:1`, `src/providers/git/index.ts:2`, `src/utils/git.ts:1`, `src/wiki-engine/code-knowledge/code-collector.ts:2`, `src/workflow/shell-command.ts:1`, `src/workflow/conformance-interpreter.ts:2`, `src/workflow/runtimes/host.ts:1`, `src/workflow/fleet/fence.ts:1`, `src/workflow/place/setup.ts:7`, `src/session-flow/sync.ts:35`, `src/utils/team-history.ts:2`, `src/scorers/scoring-evidence.ts:1`, `src/workflow/worktree.ts:7`, `src/workflow/drivers/skill/skill-runner.ts:7`, `src/workflow/runtimes/stdio.ts:1` (type import only).
- A `require` of `node:child_process`: `src/workflow/fleet/fence.ts:124`.
- Under `packages/*/src` (production, non-test): `packages/shared/src/exec.ts:2`, `packages/shared/src/process-group.ts:11`, `packages/runtime-sandbox/src/wrapper.ts:1`, `packages/runtime-sandbox/src/providers/{seatbelt,bwrap,cli,native,vercel}.ts:1`, `packages/runtime-t3/src/{place,t3-command,auth}.ts:1`, `packages/runtime-paseo/src/daemon/sign-in.ts:1`, `packages/runtime-tools/src/step.ts:1` (type only).

**Other rules that touch process starts (not the same rule).**
- `teamai/package-boundaries`: in the `tool-launch` package, importing any name in `PROCESS_STARTERS` is an error. That set includes `child_process`, `node:child_process` and `cross-spawn`: `oxlint-plugin-teamai/utils.js:16-19`, enforced at `oxlint-plugin-teamai/rules/package-boundaries.js:138-140`.
- `teamai/launch-through-workflows`: a call to a spawner (`spawn`, `execFile`, `exec`, `execa`, `execCommand`, `probeBinary`, `execute` and others, `oxlint-plugin-teamai/rules/launch-through-workflows.js:47`) whose first argument is a literal AI tool executable is an error outside `src/workflow/`, `packages/runtime-tools/` and `packages/runtime-sandbox/`: `oxlint-plugin-teamai/rules/launch-through-workflows.js:6-7`, `:73`, `:86-96`. The rule also rejects importing the launcher modules (`:76-84`). `--version` and listed no-model subcommands are allowed (`:95`). The rule is enabled at `.oxlintrc.json:124`.

**Not verified.**
- The non-batch path of `spawnCommand` (`packages/shared/src/exec.ts:287-293`) uses `cross-spawn` (`:1`). The Windows batch path uses Node's own spawn. The other callers are outside this note.
- The 44-line count is from a `grep` for static `from '…child_process'` and `from 'cross-spawn'` forms. Dynamic `import()` forms under `src/` were not counted separately.

---

## 3. Input contract of the shipped teamai-finished-sessions workflow

**Rule.** The workflow declares two inputs, `publish` and `scorers`, and no `defaults` block. Every declared input is required when a run starts or a `workflow:` step starts it. The values a run actually gets come from the CLI start, not from the file.

**Inputs (`workflows/teamai-finished-sessions/WORKFLOW.yaml`).**

| Name | Type | Default in file | Value the CLI start gives | What the workflow does with it |
|---|---|---|---|---|
| `publish` | enum `policy \| always \| never` (`WORKFLOW.yaml:10`) | none. There is no `defaults:` key in the file (`WORKFLOW.yaml:1-43`). The comment says `policy` means `sessions.publish` decides (`WORKFLOW.yaml:9`). | `'policy'`, `src/session-flow/finished-sessions.ts:495` | Step `sessions` passes it as the env var `PUBLISH` (`WORKFLOW.yaml:18`) and then as `--publish "$PUBLISH"` (`WORKFLOW.yaml:17`). |
| `scorers` | array of strings, `[string]` (`WORKFLOW.yaml:12`) | none. The comment says `[]` means `scoring.sessions` decides (`WORKFLOW.yaml:11`). | `[]`, `src/session-flow/finished-sessions.ts:495` | Step `sessions` passes it as the env var `SCORERS` (`WORKFLOW.yaml:18`) and then as `--scorers "$SCORERS"` (`WORKFLOW.yaml:17`). |

**How the types are read.**
- `policy | always | never` is parsed as an enum: the shorthand is split on `|`, and two or more tokens that are not type names become an enum: `src/workflow/parse.ts:137-159`.
- `[string]` is a YAML sequence with exactly one item type: `src/workflow/parse.ts:167-172`.
- The CLI's own check for `--publish` is a zod enum over `PUBLISH = ['policy', 'always', 'never']`: `src/session-flow/finished-sessions.ts:51`, `:123-125`.

**Required, and where it is enforced.**
- Comment in the engine: every declared input is required, and defaults must be filled first: `src/workflow/engine.ts:1445-1446`.
- A `workflow:` step that starts this workflow checks its `with` values against the declared inputs: `src/workflow/engine.ts:992-995`. The defaults are merged first at `src/workflow/engine.ts:1437-1443`.
- The top-level start check is at `src/workflow/engine.ts:1499`.

**Defaults that do exist, but are not workflow inputs.**
- `teamai session list --finished` takes `--publish` with default `policy` and `--scorers` with default `'[]'`: `src/session-flow/finished-sessions.ts:119`.
- `--publish policy` with `--scorers '[]'` is the only allowed listing when the run was not started from a person's terminal: `src/session-flow/finished-sessions.ts:147-155`. Other values from a non-person run are refused with `policy_override_refused`.

**Other step inputs that come from params.yaml, not from `inputs`.**
- The `sessions` step does not pass `--idle`. The listing then uses `request.idleMs ?? finishedAfter`: `src/session-flow/finished-sessions.ts:223` and `:358`.
- `finishedAfter` reads `params.idle` of the workflow's `params.yaml`: `src/session-flow/captures.ts:53-58`.
- `workflows/teamai-finished-sessions/params.yaml:1` sets `idle: 6h`.
- The schema for `idle` is `duration('10m', '7d')`: `src/default-folders.ts:89`.

**Who starts it.**
- Hook path: `src/hook-handlers.ts:440-449` calls `FinishedSessions.start`.
- That start calls `startAsCli` with `inputs: { publish: 'policy', scorers: [] }`: `src/session-flow/finished-sessions.ts:486-495`.

**Template rendering of list values.** A list or object is rendered as JSON text: `src/workflow/template.ts:233-237`. That is how `[]` becomes the text `[]` for `--scorers`.

**Not verified.**
- A list input in the environment is rendered by `textOf` (`src/workflow/template.ts:233-238`), which the template reader applies to each read part (`:242`). The env-render call site is outside this note.
- The `invoke: deny` and `private: true` header keys (`WORKFLOW.yaml:4-5`) were read but their effect was not traced.

---

## 4. Per-codebase source manifest and root fallback (src/codebase-freshness.ts)

**Rule.** For each codebase page, the freshness code reads `source-manifest.json` inside that codebase's own folder first. The root `source-manifest.json` is used only in the legacy case described below.

**Path pattern.**
- Slug: `codebaseSlug(page)` takes the page's path and requires segments `evidence`, `code`, `<slug>` and at least four segments in all. It returns segment 2 (the slug): `src/codebase-freshness.ts:90-99`.
- Per-codebase manifest: `<wikiRoot>/evidence/code/<slug>/source-manifest.json`, built at `src/codebase-freshness.ts:161` and read at `src/codebase-freshness.ts:172`.
- Root manifest: `<wikiRoot>/source-manifest.json`, read at `src/codebase-freshness.ts:190`.
- The wiki root is the realpath of the wiki directory, checked to be a directory: `src/codebase-freshness.ts:360-371`. Each visible result's slug comes from its filename and then `baselineForPage(realWikiRoot, slug)`: `src/codebase-freshness.ts:375-377`.

**Reading a manifest.** `readManifest` (`src/codebase-freshness.ts:101-130`):
- Resolves the real path and requires it to be inside the boundary and a file: `:106-110`.
- Parses the JSON against `SourceManifestSchema` and requires a `files` list. Without `files` it is `invalid`: `:112-117`.
- A missing file is `missing`: `:121-127`. The manifest path itself being a dangling link is `invalid` (`lstat` succeeds there, `:123-125`). A dangling link in a parent directory also reads as `missing`, since `lstat` fails with `ENOENT` too. Any other failure is `invalid`.

**Per-codebase logic in `baselineForPage` (`src/codebase-freshness.ts:157-197`).**
1. The project directory must resolve inside the wiki root and be a directory. Otherwise `null`: `:161-170`.
2. Read the per-codebase manifest: `:172`.
3. If it is `ok` and its `project` field, when set, equals the slug, return it. A `project` field that names another slug returns `null`: `:174-177`.
4. If it is `invalid` (corrupt, unreadable, or escaping), return `null`. The root is not used to mask it: `:180-182`.

**Root fallback condition.** It runs only when the per-codebase manifest is `missing` (`src/codebase-freshness.ts:182`). Then all of these must hold:
- The wiki has exactly one codebase folder under `evidence/code`, counted as directories: `src/codebase-freshness.ts:138-155` and `:187`.
- That one folder's name is the page's slug: `src/codebase-freshness.ts:189`.
- The root manifest reads `ok` with a `files` list: `:190-192`.
- The root manifest's `project`, when set, equals the slug: `:194`.

When all hold, the root manifest is returned (`:196`). Otherwise `null`. A `null` baseline makes every source `freshness: 'unknown'`: `src/codebase-freshness.ts:378-379`.

**Discrepancy to note.** The comment at `src/codebase-freshness.ts:184-186` says the root manifest is safe to use "only when it has explicit subdirectory provenance". The code at `:187-196` does not check `sourceSubdir` or any other provenance field. Its only checks are the folder count, the slug, the `files` list and the `project` field.

**Not verified.**
- The `SourceManifestSchema` fields were not read; only the `files`, `project`, `lastScan`, `repoIdentity`, `repoUrl` and `sourceSubdir` uses seen in `src/codebase-freshness.ts:52-58`, `:175`, `:246-260` and `:289` are known.

---

## 5. Push path with no flags and no manifest (src/push.ts)

**Interpretation.** "No flags" means none of `--role`, `--project`, `--shared` is given (`src/index.ts:240-245`). "No manifest" means neither `manifest/roles.yaml` nor `manifest/projects.yaml` exists in the team repo. Other flags (`--file`, `--path`, `--skill`, `--all`) take other paths and are not covered here.

**Rule.** New root-level resources of a type get their namespace from `resolveNamespaceForNew` (`src/push.ts:294-320`). With no flag, it calls `namespaceCandidates` (`src/push.ts:109-195`). With no manifest, the candidates come only from the primary role (if any), the active projects (if any), and, for skills only, the namespace directories already in the repo.

**Absence checks.**
- `loadRolesManifest` throws `RolesManifestNotFoundError` when the file is absent: `src/roles.ts:145-153`, `src/roles.ts:138-143`. The file read returns `null` on `ENOENT`: `src/manifest-schema.ts:244-247`.
- `loadProjectsManifest` returns `null` when the file is absent: `src/projects.ts:146-154`.

**Sub-branches.**

**5a. No role, no active project, no manifest (the common case).**
- The roles block is skipped because `primaryRole` is unset: `src/push.ts:129`.
- `fromProjects` is empty because there are no active projects: `src/push.ts:212-215` returns `namespaces: null`, and `src/push.ts:127` sets it to `[]`.
- For a non-skills type: `src/push.ts:184` returns no candidates. `src/push.ts:320` then returns `shared-root`.
- For skills: `src/push.ts:186-187` scans the namespace directories of the repo through `scanTeamRepoNamespaces` (`src/resources/skills.ts:491-493`). Zero candidates gives `shared-root`. One gives that namespace (`src/push.ts:322`). More than one goes to `resolveNamespaceForNew`, which returns the first (or the role id) when `silent` is set (`src/push.ts:324-338`). Otherwise, with no terminal, it returns an error: "Several skills namespaces could take new skills (...), and there is no terminal to ask on. Pass --role <ns> to name one, or --shared for the shared root." (`src/push.ts:342-347`). With a terminal, it prompts (`src/push.ts:350-374`).

**5b. Role set, roles manifest absent.**
- `loadRolesManifest` throws `RolesManifestNotFoundError`, which is caught and not treated as an error: `src/push.ts:156-157`.
- If there are active project namespaces, they are used: `src/push.ts:167`.
- For a non-skills type, `src/push.ts:172` returns no candidates, so the result is `shared-root`.
- For skills, `src/push.ts:173-175` uses the primary role id as the namespace, after `fallbackNamespaceError` checks it.

**5c. Active projects set, projects manifest absent.** This fails.
- `src/push.ts:220-226` returns: "Cannot tell which namespaces are yours: active projects (…) are configured, but the team repo has no manifest/projects.yaml to say where they keep their resources. Nothing was pushed. Restore manifest/projects.yaml, or pass --role <ns> to name the namespace for this push."
- `namespaceCandidates` returns that failure (`src/push.ts:126`). `resolveNamespaceForNew` returns `unresolvable` (`src/push.ts:317`). The caller logs it, sets `process.exitCode = 2`, and stops: `src/push.ts:908-912`.

**Shared-root result (5a and 5b).** Each new item stays at the shared root and gets a warning: `src/push.ts:917-937`. The warning text, from `src/push.ts:934`, is `[<type>] <name> → <path> (shared with everyone: no namespace resolved)`. The exit code is not changed. The loop then continues (`src/push.ts:937`).

**Stale-clone gate before all of this.** If the team repo could not be refreshed and no `--role` is given, placement stops with exit code 1 and the message at `src/push.ts:894-903`. That gate runs before `resolveNamespaceForNew` is called at `src/push.ts:905`.

**Doc comment that matches the behaviour.** `src/push.ts:101-107` says an absent manifest keeps the legacy fallback "and the loud warning that goes with it". The shared-root warning at `src/push.ts:934` is that warning.

**Not verified.**
- `readTeamSkills` (`src/resources/skills.ts:428-438`) surveys the `skills` layout, keeps the described file sources, and groups them by place. The rest of its body is outside this note.
- The behaviour when `localConfig.roleUnresolved` is set (`src/push.ts:115-122`) is out of scope: it needs a roles manifest that exists but cannot be loaded.

---

## Summary counts

- Items: 5.
- Citations (`file:line` references): 188.
- Open items are listed in the sections above.
