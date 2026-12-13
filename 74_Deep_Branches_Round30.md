# Deep Branches Round 30
<!-- search-anchor: Deep Branches Round 30, src/hooks.ts, src/dashboard.ts, src/role-assignments.ts, src/dashboard/workflow-runs.ts, src/opencode-hooks.ts, src/locate.ts, src/workflow/store.ts, manifest/members.yaml, src/init.ts, src/config.ts, removeAll, HttpError, resolveAssignedRoles, workflowRunDetail, isRunId, loadRoleAssignmentsIfPresent, hookAdapterDir, baseDir, opencode-plugin, readRun, ROLE_ASSIGNMENTS_FILE, validateAssignments -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: default role key, OpenCode hook scope write and delete, dashboard no-config response |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code base: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (read-only, no commands run against HOME, the team repo, hooks, roles or the dashboard).

Citation form: `path:line`, with the path relative to the repository root. Every cited line was read in this round.

## 1. Default key for unlisted members

**Rule.** `manifest/members.yaml` (the constant `ROLE_ASSIGNMENTS_FILE`, `src/role-assignments.ts:13`) carries a top-level key `default`. Its meaning is the list of roles a member gets when the file does not list that member. The key is spelled `default` in YAML and in the schema.

**Where it is declared.**
- Schema field: `src/role-assignments.ts:41` reads `default: z.array(z.string().min(1)).default([]),`. The Zod default is an empty array, so an absent key means no roles.
- Comment on the same schema: `src/role-assignments.ts:38-40` says a file that exists but lists nobody still governs, an unlisted member gets `default`, and an absent `default` means the same empty list, never "every namespace" (the fail-closed half of #1096).
- Documented example: `src/role-assignments.ts:30` shows `default: []   # roles of a member who is not listed`.

**Resolution for one member.** `resolveAssignedRoles` (`src/role-assignments.ts:223-234`):
- `src/role-assignments.ts:227-229` looks the username up with `Object.prototype.hasOwnProperty.call(manifest.members, username)`. The lookup is exact, not case-folded. The comment at `src/role-assignments.ts:220-221` gives the reason: `validateAssignments` rejects keys that differ only by case when the file loads (`src/role-assignments.ts:72-86`).
- `src/role-assignments.ts:231` is `const roles = listed ?? manifest.default;`. A listed member gets its own list. Any other member gets `manifest.default`.
- `src/role-assignments.ts:233` returns `source: listed ? 'assigned' : 'default'`. A member with an explicitly empty list in `members` still reports `assigned` because `[]` is truthy in `??` and in the conditional.
- `src/role-assignments.ts:233` also de-duplicates roles with `new Set(roles)`.

**Result.** Unlisted member: `{ roles: manifest.default (de-duplicated), source: 'default' }`. Listed member: `{ roles: members[username] (de-duplicated), source: 'assigned' }`.

**Where the file is missing.** `loadRoleAssignmentsIfPresent` (`src/role-assignments.ts:201-208`) returns `null` when the loader throws `RoleAssignmentsNotFoundError` (`src/role-assignments.ts:182`, class at `src/role-assignments.ts:55-60`). So an absent file produces no `default` at all: the caller gets `null`, and `resolveAssignedRoles` is never reached. The `default` key only applies to a file that exists and parses.

**Not verified.**
- The callers of `resolveAssignedRoles` and `loadRoleAssignmentsIfPresent` are `src/init.ts:493-503`, `src/config.ts:158-169` and `src/review-branch.ts:1617`. What a `null` assignment means for the local selection (`teamai roles set`) is stated in `src/role-assignments.ts:49-54`.
- `src/role-assignments.ts:221` says the match is exact because of the case check. That the case check runs on every load path was not traced beyond `loadRoleAssignments` (`src/role-assignments.ts:184-194`).

## 2. Hooks inject scope cleanup (OpenCode plugin)

**Context.** The function is `reconcileOpencodePlugin(baseDir, removeAll = false, installedBaseDir?)` (`src/hooks.ts:3853`). It keeps exactly one teamai OpenCode plugin file, in the user plugin directory. Its own comment (`src/hooks.ts:3840-3852`) gives the reason: OpenCode auto-loads plugins from both the user and the project plugin directories, so a copy in each loads the plugin twice. The comment also says that a project-scope copy from an earlier layout, and the copy earlier releases left in the default home after the home moved, are deleted on the way through (`src/hooks.ts:3848-3851`).

**Scopes.**
- Scope directory resolution: `resolveOpencodePluginDir(baseDir, scope)` (`src/opencode-hooks.ts:65-67`) returns `<baseDir>/.opencode/<OPENCODE_PLUGIN_DIR>` for `project`, and `hookAdapterDir('opencode-plugin')` for `user`.
- The user scope is the home-based adapter directory. `hookAdapterDir` is at `src/locate.ts:1498-1500`.

**Step by step.**
1. `src/hooks.ts:3854` sets `home = getUserHome()`.
2. `src/hooks.ts:3857-3859`: when `path.resolve(baseDir) !== path.resolve(home)`, it calls `removeOpencodeHooks(baseDir, 'project')`. This deletes the project-scope copy. The condition is that the workspace base directory is not the home directory. When `baseDir` equals `home`, the project copy is not touched at this point.
3. `src/hooks.ts:3861-3865`: when `removeAll` is true, it calls `removeOpencodeHooks(home, 'user')` (`src/hooks.ts:3862`) and returns (`src/hooks.ts:3864`). The user-scope copy is deleted. The earlier-home copy at `src/hooks.ts:3869-3871` is not reached on this path.
4. `src/hooks.ts:3867`: when `removeAll` is false, the function returns early unless `isBridgedToolInstalled('opencode', baseDir, installedBaseDir)` is true. The gate function is at `src/hooks.ts:3875-3884`; its OpenCode case (`src/hooks.ts:3882`) is true when the OpenCode home exists or `installedBaseDir/.opencode` exists.
5. `src/hooks.ts:3868` is the user-scope write: `injectOpencodeHooks(home, 'user')`. It writes the plugin file into the user plugin directory under `home`. The write itself (`src/opencode-hooks.ts:480-496`) uses `writeIfChanged`, so it writes only when the content differs (`src/opencode-hooks.ts:476-478`).
6. `src/hooks.ts:3869-3871`: `earlierHookAdapterDir('opencode-plugin')` finds the copy earlier releases wrote under the default home, if the home has moved. If one exists, `removeOpencodePlugin(earlier)` deletes it (`removeOpencodePlugin` at `src/opencode-hooks.ts:533-540`, which removes only the file `OPENCODE_HOOK_FILE` (`src/opencode-hooks.ts:42`) in that directory when it exists).

**Summary.**
- Written: the user-scope plugin file under `home` (`src/hooks.ts:3868`), only when not `removeAll` and the OpenCode gate passes.
- Deleted, project scope: `<baseDir>/.opencode/...` copy (`src/hooks.ts:3858`), only when `baseDir` differs from `home` (`src/hooks.ts:3857`). It is deleted on every call that reaches line 3857, including the `removeAll` call.
- Deleted, user scope: the user-scope copy under `home` (`src/hooks.ts:3862`), only when `removeAll` is true.
- Deleted, earlier default home copy: `src/hooks.ts:3871`, only on the non-`removeAll` path after the gate and the write.

**Call sites.**
- `src/hooks.ts:4120` calls `reconcileOpencodePlugin(resolvedBaseDir)` without `removeAll`. The enclosing function is `injectHooksToAllTools` (`src/hooks.ts:4059`).
- `src/hooks.ts:4346` calls `reconcileOpencodePlugin(baseDir, opts.removeAll, opts.installedBaseDir)`, after `reconcileBridged(tool)`, and is skipped when `opts.settingsOnly` is set (`src/hooks.ts:4341-4342`).
- `src/hooks.ts:5161-5162` is a separate legacy cleanup: `removeOpencodeHooks(legacy.baseDir, 'project')`. It does not call `reconcileOpencodePlugin`.

**Not verified.**
- The concrete user-scope directory. `hookAdapterDir` (`src/locate.ts:1498-1500`) delegates to `adapterDirIn` (`src/locate.ts:1520`) returns the user-scope directory per adapter. For `opencode-plugin` that is `<opencode home>/plugin` (`:1524-1525`).
- `earlierHookAdapterDir` (`src/locate.ts:1511-1518`) returns the adapter directory under the tool's default home, or null when it is the same as the current directory (compared by real path). It is called at `src/hooks.ts:3869`, and the removal runs only when it returns a directory (`:3871`).
- The gate (`src/hooks.ts:3875-3896`) returns true when the adapter's tool home or its install marker exists, per adapter: `opencode-plugin` checks the OpenCode home, `omp-extension` the `.omp` folder, `pi-extension` `isPiInstalled`, `kiro-hooks` the `.kiro` folder, `hermes-plugin` the Hermes home, `openclaw-hook` the OpenClaw workspace, `agy-hooks` the agy home, and `dsh-hooks` is always false.

## 3. Dashboard no-config response (`/api/workflows`)

**Route entry.** `handleWorkflows` is called for `/api/workflows` and `/api/workflows/*` at `src/dashboard.ts:737-738`, with the `workspace` object found from the `workspace` query parameter.
- `src/dashboard.ts:520` reads `scopeId = url.searchParams.get('workspace')`.
- `src/dashboard.ts:522` finds `workspace = workspaces.find(w => w.id === scopeId)`.
- `src/dashboard.ts:524-527`: when `scopeId` is set and no workspace matches, the server returns 400 `Unknown workspace` before any route is handled. This is a different 400 from the one in item 3's question.

**Config binding.** `src/dashboard.ts:307` sets `const config = workspace?.config ?? null;`. The config is therefore `null` when no `workspace` parameter is given, or when the matched workspace has no config.

**Route dispatch.**
- `src/dashboard.ts:317-318`: a route other than `''`, `/run` or `/respond` returns 404 `Not supported.` (`src/dashboard.ts:318`).
- `src/dashboard.ts:323-324`: a method mismatch returns 405 (`src/dashboard.ts:324`).
- `src/dashboard.ts:332-345`: the route `''` (list) does not require a config. With no config it returns `{ configured: false }` (`src/dashboard.ts:342`) with status 200 (`src/dashboard.ts:335`).

**The 400 at line 347.** `src/dashboard.ts:347`: `if (!config) throw new HttpError(400, 'Select a workspace with a teamai config.');`
- Condition: `config` is null. That is, the request has no `workspace` query parameter, or the workspace it names has no `config`.
- It applies to every route after the list route, which means `/run` (`src/dashboard.ts:349`) and `/respond` (`src/dashboard.ts:359-363`).
- It is a request-level check on the selected workspace. It does not look at any run. The HttpError is turned into a JSON response in the catch at `src/dashboard.ts:364-366`, which writes `json(e.status, { error: e.message })`.

**The 404 at line 354.** `src/dashboard.ts:349-354`: for `/run`, it calls `runs.workflowRunDetail(config, source, id)` where `source` is `reported` only when the query says so (`src/dashboard.ts:350`), otherwise `local`. When the detail is falsy, `src/dashboard.ts:354` returns 404 `This run is not in the selected workspace.`
- Condition for the local source, `workflowRunDetail` returns undefined when:
  - the run id fails `isRunId` (`src/dashboard/workflow-runs.ts:561-562`). `isRunId` tests `RUN_ID`, `^r[0-9a-f]{8}(?:[0-9a-f]{8})?$` (`src/workflow/store.ts:25`, `src/workflow/store.ts:27-29`);
  - `localRunDetail` gets `missing` or `corrupt` from `readRun` (`src/dashboard/workflow-runs.ts:498-501`). `readRun` returns `missing` when the run file cannot be read (`src/workflow/store.ts:504-507`) and `corrupt` when the parsed value fails `isRunState` (`src/workflow/store.ts:512`).
- Condition for the reported source (`source=reported`), `workflowRunDetail` returns undefined when:
  - the run id fails `isRunId` (`src/dashboard/workflow-runs.ts:561-562`, which runs before the source test at `src/dashboard/workflow-runs.ts:564`);
  - the record file under the reports directory is absent (`src/dashboard/workflow-runs.ts:572-574`).
- An invalid run id and a missing run return the same 404 text. A corrupt local run also returns it, even though the message says the run is not in the workspace.

**Ordering note.** On the reported source, `workflowRunDetail` first calls `readableReportsWorktree` when the config uses a branch worktree (`src/dashboard/workflow-runs.ts:566-570`). That call can throw, and such a throw goes to the catch at `src/dashboard.ts:364`, which only maps `HttpError`. The non-`HttpError` branch (after `src/dashboard.ts:368`) was not read, so the resulting status is not stated here.

**Not verified.**
- A thrown non-`HttpError` in the catch (`src/dashboard.ts:364-372`) is logged at debug level and answered with `500` and `Failed to load workflow runs.`.
- `DashboardWorkspace.id` is a `string` (`src/dashboard/workspaces.ts:14`), so a missing `workspace` parameter (`null`) matches no workspace.
- The `answerFromDashboard` path (`src/dashboard.ts:362-363`) requires an `origin` header, and otherwise throws a 403 `HttpError`. With an origin it answers with the result of `runs.answerFromDashboard` as `200`.
