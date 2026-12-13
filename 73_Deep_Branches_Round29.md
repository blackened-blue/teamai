# 73. Deep Branches, Round 29
<!-- search-anchor: Deep Branches, Round 29, src/plugin-lifecycle.ts, src/contribute.ts, src/dry-run-guard.ts, src/projects.ts, src/index.ts, src/local-agent.ts, src/utils/learnings-publish.ts, src/hooks-cmd.ts, src/workspace-children.ts, src/global-options.ts, lastAttemptAt, lastError, resolveActiveLearningsNamespaces, resolveRoleResourceNamespaces, resolveLearningsSubdir, deliveredLearningsNamespaces, preAction, memberRoles, primaryRole, stepRole, withStepRoleKnowledge, fromProjects -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: contribute namespace resolver, hooks remove dry-run refusal, plugin cooldown failure fields |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code state: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (read-only; no commands that write to ~/.teamai, the team repo, or run contribute, hooks, or plugin commands).

Citation form: `path:line`. Every cited line was opened with a Read call unless the section says it came from grep.

---

## 1. Namespace resolver for contribute

### Rule

`contribute` routes a contribution into one learnings subdirectory. The namespace list comes from `resolveActiveLearningsNamespaces`, which reads the team manifests (roles first, then active projects), not the raw project id.

### Source of the namespace list

- Entry point: `resolveActiveLearningsNamespaces(config)` at `src/projects.ts:271-273`. Its doc comment says it uses the same sources as `pull`, and that `contribute` must route through it (`src/projects.ts:255-270`).
- Member roles (`memberRoles`): if there is no `primaryRole`, the result is empty (`src/projects.ts:283`). Otherwise the roles manifest is loaded and `resolveRoleResourceNamespaces` is called (`src/projects.ts:285-288`). Any error here returns empty and does not throw (`src/projects.ts:289-290`).
- Step role: when `stepRole` is set, the learnings come from `withStepRoleKnowledge` on the roles manifest (`src/projects.ts:297-301`). This branch has no `try`, so an error propagates.
- Active projects (`fromProjects`): with no active projects, the result is empty (`src/projects.ts:305`). If there is no projects manifest, the result is empty (`src/projects.ts:306-308`). A resolution error returns empty (`src/projects.ts:310-314`).
- Final list: the roles list and the projects list are concatenated and de-duplicated with a `Set` (`src/projects.ts:317`).

### Single-namespace rule

- `resolveLearningsSubdir` takes `resolveActiveLearningsNamespaces(localConfig)` (`src/contribute.ts:45-46`).
- Exactly one namespace gives that namespace as the subdirectory. Zero or several give `''`, the shared root (`src/contribute.ts:47`; doc at `src/contribute.ts:38-43`).
- A namespace that is not a safe single path segment throws (`src/contribute.ts:52-54`).

### Caller inside `contribute`

- `contribute` reads workspace children first (`src/contribute.ts:398`).
- `ownNamespaces` is `resolveActiveLearningsNamespaces(localConfig)` for the scope itself (`src/contribute.ts:403`).
- `namespaces` is `deliveredLearningsNamespaces(localConfig)` (`src/contribute.ts:404`). That function is a union over every delivered member, each resolved with `resolveActiveLearningsNamespaces` (`src/workspace-children.ts:188-198`).
- An explicit `--namespace` must be a safe segment and in the delivered list, or the command logs an error and sets `process.exitCode = 1` (`src/contribute.ts:408-414`).
- The default is `ownNamespaces[0]` when there is exactly one own namespace, else `''` (`src/contribute.ts:416`). When the shared root is used with several namespaces, an info line names them (`src/contribute.ts:418-420`).
- The path is `learningsSubdir/filename` (`src/contribute.ts:423`). A dry run logs and returns before any write (`src/contribute.ts:429-433`).
- Index rebuild after the write calls `rebuildIndexAfterContribute` (`src/contribute.ts:473`). That function indexes `deliveredLearningsNamespaces`, not the single routing choice (`src/contribute.ts:74`, `src/contribute.ts:89`).

### Other caller

- Queue retry in `learnings-publish` calls `resolveLearningsSubdir` (`src/utils/learnings-publish.ts:282-283`).

### Result

- Routing (where a file lands) uses the one-namespace rule.
- Index rebuild uses the full delivered learnings namespaces (`deliveredLearningsNamespaces`, `src/contribute.ts:74`). This is not git-exclude's `deliveredUnion`.
- `--namespace` validation uses the delivered learnings namespaces too (`src/contribute.ts:404`).

### Observation (code reading, not run)

- The default at `src/contribute.ts:416` repeats the single-namespace rule but does not repeat the safe-segment check at `src/contribute.ts:52-54`. The comment at `src/contribute.ts:49-50` says the manifest boundary validates the value. The manifest schema check was not traced.

### Not verified

- Whether the manifest schema rejects an unsafe namespace segment. Not traced: the schema file was not opened.
- `loadRolesManifest` and `resolveRoleResourceNamespaces` internals were not read.

---

## 2. Hooks remove and dry-run

### Rule

Running any command with `--dry-run` goes through a `preAction` check. If the command's full path is not in the preview allowlist, the run stops with an error and exit code 1 before the action runs.

### Refusal mechanism

- The check runs in a root `preAction` hook when `opts.dryRun` is set (`src/index.ts:133`, `src/index.ts:149-159`). It calls `dryRunRefusal(actionCommand)` and calls `thisCommand.error(refusal, { exitCode: 1 })` when a refusal string comes back (`src/index.ts:155-158`).
- `--dry-run` is a root global option. `GLOBAL_OPTIONS` lists it and `program` registers them (`src/global-options.ts:7`, `src/index.ts:130`).
- `dryRunRefusal` builds the command path by walking the parents, skipping the root (`src/dry-run-guard.ts:197-201`). It returns `undefined` only when `DRY_RUN_PREVIEW.has(path)` (`src/dry-run-guard.ts:219`). Otherwise it returns `noDryRunPreview(path)` (`src/dry-run-guard.ts:219`).
- The message is `teamai ${command} has no --dry-run preview, nothing was run` (`src/dry-run-guard.ts:192-193`).

### Status of `hooks remove`

- Listed in `NO_DRY_RUN_PREVIEW` with the reason `edits every AI tool settings file` (`src/dry-run-guard.ts:120`).
- Not in `DRY_RUN_PREVIEW`. A grep of `src/dry-run-guard.ts` for `hooks` returns only lines 70, 71, 114, 120, 123 (grep). Line 70 is `'hooks list'` and line 71 is `'hooks inject'`, both in the preview set (`src/dry-run-guard.ts:70-71`, read). So `hooks remove` is refused.
- The bare `'remove'` entry at `src/dry-run-guard.ts:15` does not cover `hooks remove`, because the lookup uses the full path (`src/dry-run-guard.ts:200-201`, `src/dry-run-guard.ts:219`).

### Registration

- `hooksCmd` is created at `src/index.ts:1167-1169`.
- `remove` is registered at `src/index.ts:1192-1199`. It declares no `--dry-run` option and calls `hooksRemove(globalOpts)`.
- The handler at `src/hooks-cmd.ts:374-376` has no dry-run branch. Its comment at `src/hooks-cmd.ts:375` says the CLI refuses dry-run before the handler runs.

### Result

- `teamai hooks remove --dry-run` fails with `teamai hooks remove has no --dry-run preview, nothing was run`, exit code 1, and no settings file is changed by this path.
- `hooks list` and `hooks inject` are preview-safe (`src/dry-run-guard.ts:70-71`).

### Not verified

- That the root `--dry-run` option is parsed when written after the subcommand name. The comment at `src/index.ts:2297-2299` says the root takes `--dry-run` wherever it is written, but that comment is for another command. The commander version and its option parsing were not inspected. Tested with the commander bundled in the local VS Code install: a program-level option written after the subcommand name is read. The declared commander version was not run.
- The test that fails on a command listed in neither set (`src/dry-run-guard.ts:108-111`) was not opened.
- The CLI was not run, by rule.

---

## 3. Plugin cooldown failure fields

### Fields on `PluginState`

Declared at `src/plugin-lifecycle.ts:24-42`.

- `ready: boolean`. True means installed and setup completed. False means partial or failed (`src/plugin-lifecycle.ts:27-28`).
- `lastAttemptAt?: string`. ISO timestamp of the last failed attempt. The comment says it is used for failure cooldown (`src/plugin-lifecycle.ts:40-41`).
- `lastError?: string`. The failure message (`src/plugin-lifecycle.ts:42`).
- `uninstallCmd: string` is required, so uninstall works after a failure (`src/plugin-lifecycle.ts:30-31`).

### Write on failure

In the Phase A `catch` (`src/plugin-lifecycle.ts:182-204`):

- The message is logged as a warning (`src/plugin-lifecycle.ts:183-184`).
- `base` is the previous state, or a new object with `ready: false` (`src/plugin-lifecycle.ts:188-193`).
- `ready` is kept as `true` when the previous state was ready (`src/plugin-lifecycle.ts:196-198`). It is set to `false` only when there was no previous state or it was not ready.
- `lastAttemptAt` is set to the current time as ISO (`src/plugin-lifecycle.ts:200`).
- `lastError` is set to the message (`src/plugin-lifecycle.ts:201`).

### Cooldown constant

- `FAILURE_COOLDOWN_MS = 10 * 60 * 1000`, that is 10 minutes (`src/plugin-lifecycle.ts:79`).

### Cooldown check

- Located at `src/plugin-lifecycle.ts:138-143`, inside the branch for `!e || !e.ready`.
- Rule: if `lastAttemptAt` is set and `now - Date.parse(lastAttemptAt) < 10 minutes`, log a debug line and skip the plugin (`src/plugin-lifecycle.ts:140-142`).
- The `else` branch for ready plugins (`src/plugin-lifecycle.ts:152-180`) has no cooldown check. An update for a ready plugin that fails is retried on the next reconcile.

### Clearing on success

- `makeReadyState` sets `ready: true` and clears `lastAttemptAt` and `lastError` to `undefined` (`src/plugin-lifecycle.ts:102-113`, specifically `:106`, `:110-111`).
- Install success writes it at `src/plugin-lifecycle.ts:148-150`. Update success writes it at `src/plugin-lifecycle.ts:167-169`.

### Phase B (uninstall) failures

- A failed uninstall logs a warning only and writes no cooldown field (`src/plugin-lifecycle.ts:212-221`).

### A2A plugins

- `scopedDeps.readPlugins` strips `lastAttemptAt` on every read (`src/local-agent.ts:1879-1884`, the comment at `:1882`).
- `scopedDeps` is passed to `reconcilePlugins` (`src/local-agent.ts:1877`, `src/local-agent.ts:1941`).
- Result: for A2A plugin slugs, the check at `src/plugin-lifecycle.ts:140` never sees a stamp, so the 10-minute cooldown never applies. The retry is controlled by a separate instance pull stamp, per the comment at `src/local-agent.ts:1882`. That stamp's mechanism is open: searched `src/local-agent.ts` for `a2aPullStatePath`, which appears at `:1804`, `:1809`, `:1873`, `:7307`, and did not read those.

### Readers of `lastError`

- A grep for `lastAttemptAt` and `lastError` in `src` (excluding tests) finds no reader outside `src/plugin-lifecycle.ts` for the plugin fields. The other `lastError` hits are for other types (`src/contribute.ts:516`, `src/pull.ts:2011`, `src/import-from-mr.ts:274`, `src/utils/learnings-publish.ts`) (grep).

### Inference (code reading, not run)

- If `lastAttemptAt` is not a valid date, `Date.parse` returns `NaN`, the comparison at `src/plugin-lifecycle.ts:140` is false, and no cooldown applies. This follows from the code; no input was tested.

### Not verified

- Whether a failed update for a ready plugin leaves the plugin ready in the real CLI. The reading comes from `src/plugin-lifecycle.ts:196-198` and `src/plugin-lifecycle.ts:152`. The CLI was not run, by rule.
