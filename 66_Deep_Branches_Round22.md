# 66 Deep Branches, Round 22
<!-- search-anchor: Deep Branches, Round 22, src/hooks.ts, src/hooks-cmd.ts, src/pull.ts, src/init.ts, src/types.ts, src/utils/fs.ts, src/resources/hooks.ts, src/utils/search-index.ts, src/utils/git.ts, src/kiro-hooks.ts, projectRoot, resolveTeamHooks, heldBuiltins, reconcileTeamHooksForConfig, writeJson, replacedFile, dataHome, hasKiroHooks, hasAgyHooks, hasPiHooks, hookEventsOf, reconcileHooksToAllTools -->
## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: no-entry hook status, autoApply chain, self-mode rewrite guard, keep-settings fields, index paths per scope, pull removal log |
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

Items not traced say what was searched, or that nothing was searched.

## 1. Hook status for a tool with no teamai entry (hooks list)

**Rule.** `hooksList` gives each tool one of three statuses. The `installed` and `missing` values come from a settings file or an adapter artifact. `not configured` appears only when the tool has neither a settings path nor an adapter artifact.

**Conditions, in the order the code checks them.**
- Tools excluded by `isAgentExcluded` are skipped (src/hooks-cmd.ts:223-224).
- `kiro` and `agy` are skipped entirely when their home or adapter directory is absent (src/hooks-cmd.ts:226-227, 232-233). Otherwise they are `installed` or `missing` from `hasKiroHooks` (src/hooks-cmd.ts:228) or `hasAgyHooks` (src/hooks-cmd.ts:235).
- `pi` is always listed. Its status is `installed` or `missing` from `hasPiHooks` (src/hooks-cmd.ts:239-247, status at 243).
- The hook path is resolved at src/hooks-cmd.ts:250-254. A tool with a `hooks` path uses `locate(...)?.path` (251). A tool with a `settings` path uses `hookSettingsFile` (253). Otherwise the path is `undefined` (254).
- A second row for an already-listed settings file is skipped (src/hooks-cmd.ts:256-259).
- Adapter-driven tools (`adapterHookArtifacts`) are `installed` only when every artifact exists, and `missing` otherwise (src/hooks-cmd.ts:264, 266-275).
- `not configured` is set only when there is no hook path and no adapter artifact (src/hooks-cmd.ts:277-285). Its settings text is `no settings configured` (src/hooks-cmd.ts:281).
- A settings-file tool gets `getHookStatus(hookPath, ...)` (src/hooks-cmd.ts:287-289). That function returns only `installed` or `missing` (`HookStatus`, src/hooks.ts:233).

**getHookStatus (the source of `missing` for a settings-file tool).**
- If `heldBuiltins` returns null, the status is `missing` (src/hooks.ts:3779-3781).
- Otherwise the status is `installed` only when every built-in definition for the tool is held (src/hooks.ts:3782-3784). If any definition is not held, the status is `missing`.

**When heldBuiltins returns null.**
- The settings file does not exist. `readFileSafe` returns null on a read error, and `readJson` returns null when the content is null (src/utils/fs.ts:198-204, 303-306). A blank file (empty or whitespace only) fails `JSON.parse`, which logs a warning and also returns null (src/utils/fs.ts:308-316).
- `hookEventsOf` returns null when the `hooks` block is not an object. For zcode the events are read from `hooks.events` (src/hooks.ts:583-590).
- `heldBuiltins` returns null when `hookEventsOf` gives null (src/hooks.ts:3695-3697).
- For a Copilot file without the expected `version`, `heldBuiltins` returns null (src/hooks.ts:3697).
- On Windows, a zcode file with no launcher script returns null (src/hooks.ts:3748).

**Result.**
- A tool with a settings file that has no teamai entry is `missing`, not `not configured`. It has a hook path, so the code reaches src/hooks-cmd.ts:287-289.
- Only a tool with no hook path and no adapter artifact is `not configured` (src/hooks-cmd.ts:277-285).
- In the Team hooks section, rows whose status is not `not configured` are the "tools with a hook surface" (src/hooks-cmd.ts:348).

**Not verified.**
- `builtinHookDefs` and `builtinHookFormOf` are imported into `src/hooks.ts:42`. This note does not read their bodies.
- `hasKiroHooks` compares the Kiro hook file with the built file byte for byte (`src/kiro-hooks.ts:103-105`). `hasAgyHooks` checks that the agy hook file holds the teamai hook name (`src/agy-hooks.ts:80-84`). `hasPiHooks` checks the file's teamai marker (`src/pi-hooks.ts:338-342`).

## 2. The autoApply call chain in hooks remove and hooks inject

**Rule.** The `autoApply` gate fires only inside `resolveTeamHooks`, and only when the caller passes `auto: true`. `hooks inject` passes `auto: false`, so it bypasses the gate. `hooks remove` never reaches `resolveTeamHooks`, so it bypasses the gate too.

**Hops for hooks inject.**
1. Handler: `hooksInject` at src/hooks-cmd.ts:147. The comment at src/hooks-cmd.ts:150 says the explicit action is not gated by `sharing.hooks.autoApply`.
2. The call at src/hooks-cmd.ts:154 is `reconcileTeamHooksForConfig(teamConfig, localConfig, { auto: false, ... })` (src/hooks-cmd.ts:155).
3. `reconcileTeamHooksForConfig` at src/hooks.ts:5275 passes `auto: opts.auto` to `resolveTeamHooks` (src/hooks.ts:5286-5288).
4. `resolveTeamHooks` at src/resources/hooks.ts:468. Its gate is at src/resources/hooks.ts:508: `if (opts.auto && !(sharing.autoApply ?? true) && hooks.length > 0)`. The gate logs a pending hint (src/resources/hooks.ts:509-511) and returns `defs: []` (src/resources/hooks.ts:513). Because `auto` is false here, the gate does not fire.
5. The flag is read by `getHooksSharing` at src/types.ts:249-253. It defaults to `true` when unset (src/types.ts:253). The schema default is also `true` (src/types.ts:146).
6. Writes start at src/hooks.ts:5416: `reconcileHooksToAllTools(hookToolPaths, baseDir, teamDefs, manifestPath, reconcileOptions)`. `reconcileOptions` carries `removeAll` (src/hooks.ts:5385-5386).

**Hops for hooks remove.**
1. Handler: `hooksRemove` at src/hooks-cmd.ts:374, which loads config at src/hooks-cmd.ts:376.
2. It calls `reconcileHooksToAllTools` directly with `removeAll: true` (src/hooks-cmd.ts:418-419). It does not call `reconcileTeamHooksForConfig` or `resolveTeamHooks`.

**Shared writer path (both commands).**
1. `reconcileHooksToAllTools` at src/hooks.ts:4177. Its loop over tool paths starts at src/hooks.ts:4258.
2. For a settings-file tool, `settingsPath` is computed at src/hooks.ts:4468, and the reconcile call is at src/hooks.ts:4541, in the `else` branch that starts at src/hooks.ts:4518.
3. `reconcileHooks` at src/hooks.ts:3501 dispatches on format. The default (claude) branch is at src/hooks.ts:3583-3589.
4. `reconcileClaudeFormat` at src/hooks.ts:2325 builds the new array per event (src/hooks.ts:2414-2424). It writes only when `changed` (src/hooks.ts:2426-2427).
5. `writeHookFile` at src/hooks.ts:3493-3494 calls `writeJsonKeepingComments` (src/utils/fs.ts:353-361). For a plain JSON file or a missing file, that calls `writeJson` (src/utils/fs.ts:361-362).
6. `writeJson` at src/utils/fs.ts:373-374 calls `writeFile` at src/utils/fs.ts:224-228, which uses `fse.writeFile`.
7. Manifest writes go through `writeJson` at src/hooks.ts:3620-3624.

**Result.** A hook inject over an installed team hook does not apply the autoApply hold, because `auto` is false. The hold applies to pull only. `pull` passes `auto: true` at src/pull.ts:4813-4814.

**Not verified.**
- The other callers of `reconcileTeamHooksForConfig` are `src/init.ts:1205`, `src/uninstall.ts:4335` and `src/bootstrap.ts:315`, and `src/hooks-cmd.ts:154` and `src/pull.ts:4813` also call it. `init.ts:1205` and `bootstrap.ts:315` pass no `auto`. `uninstall.ts:4335` passes `filterAgents` and `silent`. The options of the other two are not read in full here.
- For a file that is not plain JSON, `writeJsonKeepingComments` edits the existing text with `editJsonText`, so its comments survive (`src/utils/fs.ts:361-367`).

## 3. Self-mode rewrite rule (projectRoot requirement and write only on change)

**Search made.** `grep -n projectRoot src/hooks.ts` and `grep -n changed src/hooks.ts`, plus a grep for self-mode files. Self-mode guards are in `src/types.ts`, `src/hooks.ts` and `src/init.ts`.

**Rule A: tool settings files are rewritten only when content changed.**
- `reconcileClaudeFormat` starts with `changed = false` (src/hooks.ts:2400). It sets `changed` when a stale `hooks` key is removed (src/hooks.ts:2403-2408) and when an event array differs. The comparison is `JSON.stringify(existing) !== JSON.stringify(newArr)` (src/hooks.ts:2420-2423).
- The file is written only `if (changed)` (src/hooks.ts:2426-2427). Otherwise it logs "already up-to-date" at debug level (src/hooks.ts:2429-2430).
- The cursor writer follows the same pattern: `if (changed)` (src/hooks.ts:2504-2505).

**Rule B: the self-mode local settings file requires a project scope with a projectRoot.**
- `selfLocalTeamHookFile` returns null unless the scope is `project`, `projectRoot` is set, and the mode is self (src/hooks.ts:1845).
- The local path is `<baseDir>/<dirname(settings)>/settings.local.json` (src/hooks.ts:1835-1836).
- The reconcile options set `selfLocalTeamHooks` only when self mode, project scope and `projectRoot` all hold (src/hooks.ts:5408-5410).
- In the per-tool loop, the local branch runs only when `localFile` is set and `builtinsOnly` is false (src/hooks.ts:4458, 4509).
- `reconcileSelfLocalTeamHooks` removes the local file only when it is empty and untracked (src/hooks.ts:1883, 1892-1905). The tracked file is then reconciled by `reconcileHooks`, which writes only on change (src/hooks.ts:1886-1888, then Rule A).

**Rule C: the self-mode `.teamai/.gitignore` rewrite (the only self-mode rewrite with its own projectRoot guard).**
- `selfModeGitignorePath` returns a path only when the mode is self and `projectRoot` is set (src/types.ts:3767-3768).
- `migrateSelfModeGitignore` returns early when that path is undefined (src/init.ts:1427), when the file is missing (src/init.ts:1432), and when the content is unchanged (src/init.ts:1433-1435).
- It writes atomically (src/init.ts:1437). It logs a hint to commit the file (src/init.ts:1438-1441), and never commits it.

**Result.** Settings-file rewrites are gated on a content comparison, not on mode alone. Self-mode-specific writes are gated on `projectRoot`: the local settings file (src/hooks.ts:1845, 5408) and the gitignore (src/types.ts:3767-3768).

**Not verified.**
- The request says "settings file". Rule C is a `.gitignore`, not a tool settings file. It is listed because it is the only self-mode rewrite with an explicit `projectRoot` guard in one function.
- `migrateSelfModeGitignore` is called from `push` (`src/push.ts:1383`) and `contribute` (`src/contribute.ts:442`). Pull is not among its callers in these greps.

## 4. Keep-settings field list and the remote-mismatch exception

**Rule.** A re-init keeps the settings of the config file it replaces, except the fields init decides on each run. Two team-specific settings are kept only when the re-init stays on the same team repo.

**Function.** `settingsReinitKeeps(file, remote)` at src/init.ts:198-211. It returns `{}` when there is no replaced file (src/init.ts:199).

**Fields removed by destructuring (not kept).** src/init.ts:201-206:
- `repo`
- `username`
- `provider`
- `scope`
- `projectRoot`
- `primaryRole`
- `additionalRoles`
- `projects`
- `resourceProfileVersion`
- `inheritUserScope`
- `enabledAgents`
- `disabledAgents`
- `toolRoots`

**Remaining fields.** Every other key stays in `settings`, which is the kept set (src/init.ts:205).

**Remote-mismatch exception.** src/init.ts:208 removes `subscribedTags` and `excludedSkills` into `anyTeamSettings`. src/init.ts:210 returns `settings` when `remotesMatch(repo.remote, remote)` is true, and `anyTeamSettings` otherwise. So on a remote mismatch, the two team-specific lists are dropped and the rest is kept.

**Comparison.**
- `remotesMatch` is `normalizeRepoUrlForCompare(a) === normalizeRepoUrlForCompare(b)` (src/utils/git.ts:665-667).
- `normalizeRepoUrlForCompare` trims, converts scp form to `host/path`, strips the scheme and userinfo, drops an explicit port, trailing slashes and `.git`, and lowercases (src/utils/git.ts:641-659).

**Callers.** Each passes the replaced file and the target remote.
- `initHttp`: `replacedFile` at src/init.ts:1020, used at src/init.ts:1062 with `url`.
- `initSelfMode`: `replacedFile` at src/init.ts:1640, used at src/init.ts:1785 with `repoInfo.httpsUrl`.
- `init`: `replacedFile` at src/init.ts:2153, used at src/init.ts:2866 with `repoInfo.httpsUrl`.

**Result.** The exception is decided by normalized remote equality, so the same repository under a different URL form still matches. A different repository drops `subscribedTags` and `excludedSkills` and keeps the rest.

**Not verified.**
- Whether `repo.remote` can be empty for an old config is outside this note.
- The `remotesMatch` uses at `src/init.ts:2260` and `:2324` are outside this note.

## 5. The index path per scope (search index)

**Rule.** The user-scope index and the project-scope index are two different files. The project index path depends on the data home and on two overrides: a workflow step role, and self mode.

**User scope.**
- `getUserSearchIndexPath()` returns `<getTeamaiHomeDir()>/search-index.json` (src/types.ts:2904-2905).
- `getTeamaiHomeDir()` is `<getUserHome()>/.teamai` (src/types.ts:1975-1976).
- Result: `<userHome>/.teamai/search-index.json`.
- A private fallback, `getSearchIndexPath()`, gives the same value: `<getUserHome()>/.teamai/search-index.json` (src/utils/search-index.ts:109-110). It is used when `loadIndex` or the writer gets no path (src/utils/search-index.ts:1065, 1295).

**Project scope.** `getProjectSearchIndexPath(localConfig)` (src/types.ts:3894-3906). Its data home comes from `getDataHome`. An attached `dataHome` wins (src/types.ts:3881). Otherwise the data home is `getTeamaiHome(scope, projectRoot)`, which is `<projectRoot>/.teamai` (src/types.ts:3962-3971). The function throws when the scope is project and `projectRoot` is missing (src/types.ts:3964-3968).

The three patterns, in order:
1. Workflow step role with a `projectRoot`: `<dataHome>/workspaces/<id>/search-index.json`. The id is `managedMcpWorkspaceId(projectRoot)`, the first 12 hex characters of the SHA-1 of the path (src/types.ts:3897-3898, 1833-1834).
2. Self mode: `<dataHome>/workspaces/<id>/search-index.json`. The id is `managedMcpWorkspaceId(getBusinessRoot(localConfig))` (src/types.ts:3901-3902). `getBusinessRoot` is `businessRepoRoot`, or the parent of `repo.localPath` (src/types.ts:3953-3954).
3. Otherwise: `<dataHome>/search-index.json` (src/types.ts:3905).

**Shared index and per-checkout indexes.** `dropIndexesAfterSourceUpdate` removes the shared `<dataHome>/search-index.json` when the own path differs from it (src/utils/search-index.ts:66-69). `dropCheckoutIndexes` removes `<dataHome>/workspaces/<id>/search-index.json` for each checkout directory (src/utils/search-index.ts:77-96).

**Callers.**
- The dashboard chooses the project path only when the scope is project and `projectRoot` is set (src/viz.ts:230-236).
- Recall does the same check (src/recall.ts:947-949).
- Pull uses `getProjectSearchIndexPath` directly (src/pull.ts:2220).

**Result.**
- User scope: `~/.teamai/search-index.json`.
- Project scope, ordinary: `<projectRoot>/.teamai/search-index.json`, or the same under an attached `dataHome`.
- Project scope in self mode, or a step role: a per-checkout directory under `workspaces/`.

**Not verified.**
- The user-scope path of `getProjectSearchIndexPath` with an attached `dataHome` is outside this note.

## 6. The pull removal log line and the tags-subscribe hint

**Rule.** Pull prints one info line per scope when it removes skills that are no longer delivered. A second sentence is appended only when a root skill was removed while roles or projects are in use.

**Message.** src/pull.ts:3059, logged at info level:
`[<scopeLabel>] Removed <N> skill(s) no longer delivered here: <names>.<hint>`

**Condition for the line.** `undeliveredSkills.size > 0` (src/pull.ts:3054). Names are added at these points:
- The inactive-namespace cleanup, which runs only with a role context and when skills are not held (src/pull.ts:2912-2931).
- The shared Codex skill sweep, which skips excluded skills (src/pull.ts:2963-2972).
- Local skills that are neither desired nor known from the repo, and whose copy is unchanged (src/pull.ts:2985-2992). Each is removed through `removeUndeliveredSkillCopy`.
- Deleted local skills that are not excluded (src/pull.ts:3010-3016).

Step 3b runs only when `!dryRun`, `desiredSkillNames` and `knownRepoSkillNames` are all set (src/pull.ts:2948).

**Tags-subscribe hint.** src/pull.ts:3055-3057:
- Shown only when `roleContext` is non-null and `rootSkillUndelivered` is true.
- `roleContext` is built by `buildRolePullContext` (src/pull.ts:2033-2036). That returns null when `resolveResourceNamespaces` returns null (src/resources/desired.ts:47-50).
- `rootSkillUndelivered` is set when a removed name is a root skill (src/pull.ts:2930, 2971, 3015).
- Root skill names come from `rootRepoSkillNames`, which starts as null (src/pull.ts:2587). It is set in the skills branch at src/pull.ts:2785 to the names of desired items with no namespace. The skills branch begins at src/pull.ts:2753-2754.
- Hint text: ` While the team uses roles or projects, root skills arrive only through a tag: \`teamai tags subscribe <tag>\`.` It is appended to the same line. Otherwise the hint is an empty string.

**Other removal lines.**
- `Removed the teamai-recall agent and rule: recall is off.` at info level, when `removed > 0` (src/pull.ts:1033).
- Instruction removals print as `Removed ...: no installed tool loads them from this file` at info level (src/pull.ts:3571).
- Per-skill removal lines are debug level: src/pull.ts:2993, 3011, 3016, 3047.

**Result.** A removal shows the tags hint only when the removed skill is a root skill, roles or projects are in use, and the root-name set was built in the same run.

**Not verified.**
- `log.debug` lines go only to the debug file unless `--verbose` is set (`packages/shared/src/log.ts:90-94`).
- The skills branch condition beyond `src/pull.ts:2753-2754` is outside this note. The conflict branch is at `src/pull.ts:2756`.
