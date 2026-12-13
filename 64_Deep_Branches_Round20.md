# 64. Deep Branches, Round 20
<!-- search-anchor: Deep Branches, Round 20, src/roles.ts, src/local-agent.ts, src/source.ts, src/hooks.ts, src/resources/docs.ts, src/dashboard.ts, src/hooks-cmd.ts, src/resources/repo-resource.ts, src/benchmark/start.ts, src/workflow/cache.ts, keepRecordsFor, finishAgentHookTeardown, RolesManifestNotFoundError, uninstallResource, removeAllAgentHooks, keepRecords, loadRenders, repoPath, loadRolesManifestIfPresent, loadRolesManifest, parseManifestOnce, roleDeclaration -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: roleDeclaration and callers, remove-http handler, hooks remove retired-location loop, push team docs directory, dashboard 404 response |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code: `/Users/blackened-blue/Desktop/codespaces/teamai-cli` at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read-only. Paths are relative to that repository root. Each `file:line` below was opened with Read. Each note says what was read or searched.

## 1. roleDeclaration (src/roles.ts)

**Rule.** `roleDeclaration(repoPath, role?)` reads `manifest/roles.yaml` of the team repo at `repoPath` and returns one of four kinds (`src/roles.ts:193-197`): `declared` (with the role ids), `undeclared` (with the ids), `unreadable` (with the first line of the error), or `missing`.

**Result.**
- Signature: `src/roles.ts:200`.
- A throw from the loader becomes `unreadable`, carrying the first line of the message (`src/roles.ts:203-210`).
- A null manifest (no file) returns `missing` (`src/roles.ts:212`).
- Otherwise `ids` is the list of role ids (`src/roles.ts:213`). With `role` undefined, or with `role` among `ids`, the result is `declared`. Otherwise it is `undeclared` (`src/roles.ts:215`).
- The loader `loadRolesManifestIfPresent` returns null only for `RolesManifestNotFoundError`; any other error is rethrown (`src/roles.ts:177-185`).

**Callers** (grep of `roleDeclaration(` in `src/`: five hits, one of them the definition at `src/roles.ts:200`, so four callers; no caller in tests or outside `src/`):
1. `src/benchmark/start.ts:571`: called with no role, inside `withTeamRevision(...)` as a fallback when `declared.get(revision)` is empty. Lines 568-571 read.
2. `src/workflow/cache.ts:1075`: `declaredRoleIds(knowledgeRoot)` calls it with no role (function starts at `:1074`).
3. `src/workflow/place/role-copy.ts:347`: called with `role`, after `if (!project) return refused(...)` at `:346`.
4. `src/workflow/place/clone.ts:659`: called with `role`, only inside `if (role !== undefined)` at `:658`.

Imports of the function (not calls): `src/benchmark/start.ts:18`, `src/workflow/cache.ts:11`, `src/workflow/place/role-copy.ts:15`, `src/workflow/place/clone.ts:31`.

**Not verified.**
- `loadRolesManifest` (`src/roles.ts:145`) reads `manifest/roles.yaml`. A missing file throws `RolesManifestNotFoundError` (`:153`); an unreadable or empty file throws a plain error, so the pull or push fails (`:147-150`). The content is parsed once through `parseManifestOnce` (`:177`).
- `roleDeclaration` (`src/roles.ts:200`) returns `missing`, `unreadable`, `undeclared` or `declared`. Its callers: `src/benchmark/start.ts:573` awaits it per revision and handles a failed read; `src/workflow/cache.ts:1075` takes the ids for `declared` and `undeclared`, an empty set for `missing`, and undefined for `unreadable`; `src/workflow/place/clone.ts:661` and `src/workflow/place/role-copy.ts:349` refuse a role that is not `declared`.

## 2. remove-http (sourceRemoveHttp, src/source.ts)

**Entry.** The CLI command `teamai source remove-http` is wired at `src/index.ts:713` with description "Remove the HTTP source and clean up its resources" (`src/index.ts:714`). Its action imports `sourceRemoveHttp` and calls it with the global options (`src/index.ts:715-718`).

**Handler steps** (`src/source.ts:808-817`):
1. `src/source.ts:809-813`: with `options.dryRun`, log `[dry-run] Would remove the HTTP source` and return. Nothing is removed.
2. `src/source.ts:815`: dynamic import of `./local-agent.js`.
3. `src/source.ts:816`: `await removeLocalAgentHttp()`.

**Delegated steps.**
4. `src/local-agent.ts:7364-7368`: `removeLocalAgentHttp` calls `shutdownLocalAgentHttp('teamai source remove-http')`. If the result is `'none'`, it logs "No HTTP source configured — nothing to remove."
5. `src/local-agent.ts:7384`: `shutdownLocalAgentHttp` returns `'none'` when there is no local-agent config (dry load) and no disabled-source leftovers.
6. `src/local-agent.ts:7386-7398`: takes the lock. It inherits a parent lock (`:7386`), or acquires it (`:7388`), waiting up to 30 seconds (`:7391`). On failure it logs an error, sets `process.exitCode = 1`, and returns `'locked'` with nothing removed (`:7392-7396`).
7. `src/local-agent.ts:7400-7404`: runs `removeLocalAgentHttpLocked(retry)` and releases the lock in `finally` unless the lock was inherited (`:7403`).

**What `removeLocalAgentHttpLocked` removes** (`src/local-agent.ts:7452-7476`, `:7478-7531`):
- `:7453`: config is `loadLocalAgentConfig()`, or else `interruptedRemovalConfig()` (`:7412-7416`), which reads the disabled marker's `removing` config for a retry.
- No config and no leftovers: return `'none'` (`:7457`). With leftovers, it removes the OpenClaw A2A hooks (`:7459`), the Hermes startup hook (`:7460`), the caches of emptied project workspaces (`:7464-7470`), the git-exclude blocks (`:7472`), and the workspace models (`:7473`), then calls `finishAgentHookTeardown` (`:7475`).
- With config:
  - `:7479-7482`: reads the checkouts and remembers the OpenClaw A2A control.
  - `:7486`: writes the marker `{ disabled: true, removing: config }`, which keeps the config until every entry is uninstalled.
  - `:7488-7489`: removes the OpenClaw and Hermes hooks.
  - `:7492-7494`: `teardownLocalAgentPluginState(config)`; a failure is logged.
  - `:7496-7511`: for every manifest scope and each kind in `skill`, `rule`, `claudemd` (`:7496`), `uninstallResource` runs. A failure is logged and skipped (`:7507-7508`).
  - `:7515-7517`: caches of emptied project workspaces are removed.
  - `:7520-7521`: `entriesLeft` lists what remains.
  - `:7524-7525`: git-exclude blocks and workspace models are removed.
  - `:7527-7531`: `finishAgentHookTeardown`.

**`finishAgentHookTeardown`** (`src/local-agent.ts:7614-7669`):
- `:7628`: `removeAllAgentHooks()` returns the hooks left.
- `:7630-7653`: builds the set of files to keep. The config marker is always kept (`:7630`). Also kept: the agent hook manifest when hooks are left (`:7633`), the Hermes owner (`:7635`), the OpenClaw record (`:7637-7641`), the plugin state (`:7643`), the model manifest (`:7645`), the manifest when caches or entries are left (`:7647`), and `git-exclude.json` when it is non-empty or unreadable (`:7648-7653`).
- `:7654-7655`: the config becomes `{ disabled: true }`, or `{ disabled: true, removing }` when a plugin or entry is left.
- `:7657-7659`: every other entry in the local-agent home is removed.
- `:7661-7669`: builds the list of what is still held, for the message.

**Not verified.**
- Helper bodies. `removeAllAgentHooks` (`src/local-agent.ts:7339`) removes each recorded agent hook, keeps the record of a hook whose removal throws, saves what is left, and returns it. `teardownLocalAgentPluginState` (`:7270`) tears down the selected plugin state, and sends a device token only to the endpoint's own A2A plugin. `uninstallResource` (`:4008`) removes each tool copy that is still what teamai writes, then the cached source last (`:4023-4060`). `removeLocalAgentGitExclude` (`:4348`) removes the exclude blocks that no tracked file is hidden by, and keeps a block it cannot remove in its result. `removeWorkspaceModels` (`:5042`) takes nothing when the model record cannot be read, and otherwise returns the buddy model files it could not clean. `removeWorkspaceCache` (`:7546`) removes the workspace `.teamai` cache when the repo lives inside it, and returns false when it keeps the `.gitignore`.
- `finishAgentHookTeardown` (`src/local-agent.ts:7614`) writes the config as disabled, keeps the files that still hold a record, and removes the rest of the local agent home. If anything is held, it warns, sets exit code 1 and returns `'incomplete'` (`:7677`). Otherwise it logs success and returns `'removed'` (`:7682`).

## 3. hooks remove: the retired-location loop (src/hooks-cmd.ts)

**Loop** (`src/hooks-cmd.ts:391-411`):
1. `:391`: `history = teamHookHistory(localConfig)`. It is a memoized function (`src/hooks.ts:477-483`); it returns `[]` for an HTTP repo (`:481`).
2. `:392`: `keepRecordsFor` is a new set.
3. `:394`: for each tool in `scopedToolPaths(...)`, `:395` sets `where = await locate(tool, 'hooks', install)`.
4. `:397`: for each `place` of `where.retired`. The `Retired` type is `src/locate.ts:218-225`, with `was` set to `default`, `builtin`, or `configured`.
5. `:398`: a path that does not exist is skipped.
6. `:401-402`: when `place.kind === 'entry'`, `reconcileHooks(place.path, tool, [], { manifestPath, removeAll: true, keepRecords: true, teamHookHistory: history, teamHookProjectRoot })`.
7. `:403-405`: otherwise, when `where.channel === 'files'` and `where` has an `adapter`, `removeAdapterHooks(where.adapter, place.path)`.

**Failure effect** (`src/hooks-cmd.ts:406-409`):
- A throw in step 6 or 7 is caught. `:407` adds the tool to `keepRecordsFor`, and `:408` logs `Failed to remove hooks from <path>: <message>`.
- `:386-389` (comment): the records describe the moved copy, so they go first and stay for the next pass, and a copy that fails keeps them for the retry.
- `:418-429`: `keepRecordsFor` is passed in the options of the `reconcileHooksToAllTools` call (`keepRecordsFor` at `:429`). At `src/hooks.ts:4249` and `:4534`, `keepRecords` is set to `opts.keepRecordsFor?.has(tool)`.
- `src/hooks.ts:3593`: with `keepRecords` true, the manifest's team-hook index for that tool is not updated. The ownership records therefore stay for the retry.
- `:479-485`: `left` is `keepRecordsFor` plus `unwritten`. When it is non-empty, the command warns "Hooks remove incomplete ... run `teamai hooks remove` again" (`:482`), sets `process.exitCode = 1` (`:483`), and returns (`:485`).
- The `catch` at `:406` covers only this loop. The call at `:418` is outside it.

**The hook history under failure.** The history is an input, not something a failure changes. `src/hooks.ts:645-646` returns early when `opts.teamHookHistory` is absent, and ownership is judged against it.

**Not verified.**
- `reconcileHooks` reads `teamHookHistory` only when it needs a team hook render: `loadRenders` calls it (`src/hooks.ts:671`, inside `loadRenders` at `:669`). The function returns early without it (`:646`).
- The loop is in `hooksRemove` (`src/hooks-cmd.ts:374`), at `:397`.

## 4. Where `teamai push` reads team docs

**Push loop.** `src/push.ts:2144` builds `pushableTypes` from `PLACEABLE_TYPES`. For each type, `src/push.ts:2188-2199` calls `getHandler(type).scanLocalForPush(scanTeamConfig, localConfig, ...)`. The docs handler is `src/resources/docs.ts`.

**Docs handler.** `src/resources/docs.ts:743-744`: `scanRepoResourceForPush('docs', 'docs', teamConfig, localConfig)`.

**The primary path (the team clone).** `src/resources/repo-resource.ts:116-122` is the function signature.
- Self mode with a project root (`src/resources/repo-resource.ts:123`): active root `<projectRoot>/.teamai/docs` (`:124`), baseline `<repo.localPath>/docs` (`:125`). If the active root does not exist, return `[]` (`:127`).
- Otherwise (`src/resources/repo-resource.ts:171-174`): `targetDir = <localConfig.repo.localPath>/docs`. If it does not exist, return `[]`.

**The secondary path (the member's docs mirror).** `src/resources/docs.ts:748-779`:
- `:748`: if `teamConfig.sharing.docs.localDir` is absent, nothing more is read.
- `:750`: `mirror = resolveDocsDestination(...)`. The directory is defined at `src/resources/docs.ts:24-34`: a `~/` path in project scope is relative to the project root (`:27-28`); otherwise it is expanded, and a relative result resolves against the base directory (`:31-33`).
- `:754`: skipped in self mode, or when `mirror` equals `<repo.localPath>/docs`.
- `:756-760`: skipped when `isLinkedDocsRoot(mirror)` is true.
- `:768-772`: `tracked` is `git ls-files docs` in the repo.
- `:774-779`: only a mirror file whose `docs/<rel>` is tracked in the team repo (`:777`) is read as an edit.

**Default.** `src/types.ts:134-135`: `sharing.docs.localDir` defaults to `~/.teamai/docs`.

**Not verified.**
- `isLinkedDocsRoot` (`src/resources/docs.ts:250-252`) is true only when `lstat` reports a symbolic link. A missing path gives false.
- `listRepoFilesRecursive` (`src/resources/repo-resource.ts:14-35`) lists the files under a directory recursively, skipping names that start with a dot, and returns paths relative to the base with `/` separators. A read error returns an empty list. `docs.ts:774` uses it on the docs mirror.

## 5. Dashboard 404 for an unknown route (src/dashboard.ts)

**Dispatch.** `handleRequest` starts at `src/dashboard.ts:495`. It sets `Access-Control-Allow-Origin: *` on every response (`:499`).
- `:505-507`: a request that is not GET or HEAD and is not a local write gets `403` with `{"error":"Write requests must come from the local dashboard."}`. This runs before routing.
- `:512-1002`: each route is a `url.pathname` test (for example `:512`, `:531`, `:538`, `:731`), and each matching branch returns.

**The fallthrough** (`src/dashboard.ts:1004-1006`):
- Status `404`, `Content-Type: text/plain` (no charset), body `Not Found` (exact, no trailing newline).
- Reached for any path that matches no branch, with GET or HEAD, and for a local write (the `:505` check passes).
- A non-local write to an unknown path gets the `403` at `:506-507`, not this 404.

**Sub-route 404s** are not this fallthrough. They are JSON `{"error":"Not supported."}`: `src/dashboard.ts:221` (distribution, unknown sub-route), `:318` (workflows, unknown sub-route).

**Not verified.**
- The 22 `if (url.pathname …)` branches in `:512-1002`, the `/api/distribution` branch included, each end with a return. The scope check at `:524-530` returns 400 for an unknown workspace. So a request that matches no branch reaches the 404 at `:1004`.
- A handler that throws is caught at `src/dashboard.ts:1013-1019`. That catch logs the error at debug level and sends `500` with `Internal error` unless headers were already sent. A branch that catches its own error sends the message instead (`:996-999`).

## Citation and verification summary

- `file:line` citations in this file: 60 (58 distinct). Each was opened with Read, except where a note says a definition was located by grep.
- Each note above names what was read or searched.
