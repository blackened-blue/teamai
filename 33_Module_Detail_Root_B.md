# Module Detail: top-level src files, f to p (group B)
<!-- search-anchor: Module Detail: top-level src files, f to p (group B), src/init.ts, src/local-agent.ts, src/pull.ts, src/update.ts, src/migrate.ts, src/git-hook.ts, src/push.ts, src/index.ts, src/instruction-targets.ts, src/namespaced-entries.ts, acquireLock, dryRun, updateFileLocked, ImportInputError, TEAMAI_MODE, inspectLock, createDeliveryRecorder, noticeGitExclude, other-hook, writeIfChanged, fetchMR, initHttp -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Internal detail for src files f to p. |
| **Architecture layer** | As in the module index for the same files |
| **Upstream components** | Callers are listed per file where the code shows them |
| **Downstream components** | See each file's I/O notes |
| **Code entry** | Exports cited per file |
| **Core mechanisms** | Not applicable as a summary; see each file section |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per file |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Detail reference for the files in [22_Module_Index_Root_B.md](./22_Module_Index_Root_B.md). The index gives each file's role; this document gives the internal detail the index lacks.

- **Scope:** the 73 top-level files of `src/` whose names start with f through p, excluding `*.test.ts`. Subfolders are out of scope.
- **Commit:** `56fabd9e8e7493efc140133ed095131e6ef26f8f` (checked against `git rev-parse HEAD`; the working tree was clean at the start).
- **Method:** read-only. Discovery by `grep -n`, then each cited line range checked with Read. Callers found by `grep -rn -w <export name>` under `src/`, excluding `*.test.ts` and the export line itself.
- **Citations:** `src/<file>.ts:<line>`. Every item the code does not show is skipped. Each file section ends with a bullet that names the ranges it did not read; no fact is stated for those ranges. The ranges a completion pass read are cited in the sections, and the remaining unread ranges are listed in `_review/completion-log-32-36.md`, and the final pass for this file is in `_review/completion-log-final-33-35.md`.
- **Line numbers** refer to the commit above.

## Table of contents

- [folder-markers.ts](#folder-markersts)
- [git-exclude-delivered.ts](#git-exclude-deliveredts)
- [git-exclude-notices.ts](#git-exclude-noticests)
- [git-exclude.ts](#git-excludets)
- [git-hook.ts](#git-hookts)
- [global-options.ts](#global-optionsts)
- [graph-aggregate.ts](#graph-aggregatets)
- [hermes-config.ts](#hermes-configts)
- [hermes-hooks.ts](#hermes-hooksts)
- [hook-command.ts](#hook-commandts)
- [hook-dispatch.ts](#hook-dispatchts)
- [hook-dispatch-cli.ts](#hook-dispatch-clits)
- [hook-fast-path.ts](#hook-fast-pathts)
- [hook-handlers.ts](#hook-handlersts)
- [hooks-cmd.ts](#hooks-cmdts)
- [hooks.ts](#hooksts)
- [import.ts](#importts)
- [import-codebase.ts](#import-codebasets)
- [import-from-mr.ts](#import-from-mrts)
- [import-from-repo.ts](#import-from-repots)
- [import-iwiki.ts](#import-iwikits)
- [import-local.ts](#import-localts)
- [import-mr.ts](#import-mrts)
- [import-org.ts](#import-orgts)
- [import-repo-list.ts](#import-repo-listts)
- [import-repo.ts](#import-repots)
- [index.ts](#indexts)
- [init.ts](#initts)
- [install-prefix.ts](#install-prefixts)
- [installations.ts](#installationsts)
- [instruction-targets.ts](#instruction-targetsts)
- [iwiki-dual.ts](#iwiki-dualts)
- [kiro-hooks.ts](#kiro-hooksts)
- [known-agents.ts](#known-agentsts)
- [launch-context.ts](#launch-contextts)
- [launch-registry.ts](#launch-registryts)
- [lint-resource-graph.ts](#lint-resource-graphts)
- [local-agent.ts](#local-agentts)
- [locate.ts](#locatets)
- [machine-id.ts](#machine-idts)
- [manifest-edit.ts](#manifest-editts)
- [manifest-schema.ts](#manifest-schemats)
- [mcp-cmd.ts](#mcp-cmdts)
- [mcp-git-exclude.ts](#mcp-git-excludets)
- [mcp-reconcile.ts](#mcp-reconcilets)
- [mcp-resolved-files.ts](#mcp-resolved-filests)
- [member-env.ts](#member-envts)
- [member-settings-report.ts](#member-settings-reportts)
- [members.ts](#membersts)
- [migrate.ts](#migratets)
- [models-cmd.ts](#models-cmdts)
- [mr-hint.ts](#mr-hintts)
- [namespace-resolver.ts](#namespace-resolverts)
- [namespaced-entries.ts](#namespaced-entriests)
- [omp-hooks.ts](#omp-hooksts)
- [openclaw-home.ts](#openclaw-homets)
- [openclaw-hooks.ts](#openclaw-hooksts)
- [opencode-hooks.ts](#opencode-hooksts)
- [opencode-version.ts](#opencode-versionts)
- [outcomes.ts](#outcomests)
- [package-info.ts](#package-infots)
- [packaged-skill-digests.ts](#packaged-skill-digeststs)
- [pi-hooks.ts](#pi-hooksts)
- [pid-monitor.ts](#pid-monitorts)
- [plugin-lifecycle.ts](#plugin-lifecyclets)
- [post-pull.ts](#post-pullts)
- [project-agent-root.ts](#project-agent-rootts)
- [projects-cmd.ts](#projects-cmdts)
- [projects.ts](#projectsts)
- [pull.ts](#pullts)
- [push-file.ts](#push-filets)
- [push-namespaces.ts](#push-namespacests)
- [push.ts](#pushts)

## folder-markers.ts

- Marker table: `FOLDER_MARKERS` maps each folder resource type to its marker file name, for example `rules` to `RULE.md` and `workflows` to `WORKFLOW.yaml` (src/folder-markers.ts:19-31). Twelve entries. Scorers, drivers, runtimes and sandboxes are in it too (`SCORER.md`, `DRIVER.yaml`, `RUNTIME.yaml`, `SANDBOX.yaml`); their shipped defaults are plain files, not folders (02_Default_Resources_Design.md:49-52).
- `holdsMarker(dir, marker)` returns false for a `null` marker (src/folder-markers.ts:39). Otherwise it reads the directory listing and tests whether the marker name is in it, by exact string match (src/folder-markers.ts:42).
- Failure: any read error returns `false` (src/folder-markers.ts:50). `ENOENT` and `ENOTDIR` are silent. Other errors are logged at debug level (src/folder-markers.ts:46-48).
- It writes no files and keeps no cache or state.
- Callers:
  - `FOLDER_MARKERS` is read in `namespaced-entries.ts` to find a folder marker for a type (src/namespaced-entries.ts:135).
  - `holdsMarker` is called in the folder-root scan of `push.ts` (src/push.ts:2292).
- **All importers (grep of `src`, not tests):** `push.ts`, `namespaced-entries.ts`, `review-branch.ts`, `resources/agents.ts`, `resources/resolver.ts`, `resources/workflows.ts`, `resources/repo-resource.ts`, `scorers/cache.ts` and `scorers/settings.ts`.

## git-exclude-delivered.ts

- Names not described above: `WRITER_IDS` and `WriterId`, the writers of a pull as `gitExcludePaths` keys them (`src/git-exclude-delivered.ts:35-40`: `skills`, `rules`, `agents`, `docs`, `builtin`, `sources`, `instructions`, `hooks`, `coauthor`, `teamai-only`, `workflow-skills`); `GitExcludePaths`, a checkout's delivered paths by writer, absolute as they landed (`:43`); `ListedCheckout`, a live checkout's root and its paths, null when it has no list yet (`:193-196`); `ForeignPath`, a delivered path left without a line in the checkout at `checkout`, with `unlisted` when that checkout has no list yet (`:199-208`); `DeliveredUnion`, with `paths` (the listed paths that are not foreign in any other live checkout, sorted and without duplicates; `:258`, `:262`) and `foreign` (`:210-214`); `deliveredUnion(checkouts)`, the read-only union over the live checkouts (`:232`); `describeForeign(foreign)`, one pull line naming each foreign path once (`:318`); `describeUnreadableGitExcludeSetting(localConfig)`, the failure when `sharing.gitExclude` cannot be resolved, which leaves the blocks as they are (`:335`); `DeliveredGitExcludeOutcome`, with `failures` (a block left wrong) and `notices` (paths left visible on purpose) (`:346-351`).

- **`DeliveryRecorder`** (src/git-exclude-delivered.ts:59-67) is the interface that `createDeliveryRecorder()` returns: `report(writer, file)` records a file teamai wrote or confirmed; `succeeded(writer)` marks a writer that finished with nothing undelivered; `failed(writer)` marks one that left something undelivered, which wins over `succeeded`; `fullSync()` marks a pull that is not the `Already synced` fast path.
- **`createDeliveryRecorder()`** (src/git-exclude-delivered.ts:78-110) returns a recorder with `report(writer, file)`, `succeeded(writer)`, `failed(writer)`, `fullSync()`, `judgedAll(writer)`, and an async `merge(previous)`. Each writer's files and status are kept in memory for the run.

- Owner ids: the root `delivered` block is `DELIVERED_OWNER = 'delivered'` (src/git-exclude-delivered.ts:45). The self-mode folder block is `DELIVERED_FOLDERS_OWNER = 'delivered-folders'` (src/git-exclude-delivered.ts:167).
- `deliveredOwner(localConfig)` returns the partition owner named `delivered` (src/git-exclude-delivered.ts:122-124). `deliveredOwnerElsewhere` names its block `delivered/<partition id>`, so projects that share a tool home each keep their own lines (src/git-exclude-delivered.ts:129-134).
- The exclude file is not hard-coded. It is resolved per repository by `gitExcludeFile`, and the module header says the target is `.git/info/exclude` (src/git-exclude-delivered.ts:31).
- `applyDeliveredGitExclude` returns an empty outcome when the project has no root (src/git-exclude-delivered.ts:369). A write that fails becomes a failure message with the text `Could not <update|remove> teamai's delivered git exclude block in <file>: <why>. Fix the cause, then run teamai pull again.` (src/git-exclude-delivered.ts:377-383). The `why` values come from the write kinds `locked`, `notWritable`, `notReadable` and `writeFailed` (src/git-exclude-delivered.ts:378-380).
- `excludeDeliveredFolders` does nothing when no exclude file can be located (src/git-exclude-delivered.ts:178). It writes one line per folder, `/<prefix><basename>/` with `\ * ? [ ] ! #` escaped (src/git-exclude-delivered.ts:179), under `updateFileLocked` (src/git-exclude-delivered.ts:182). On error it logs a warning and the folders stay delivered (src/git-exclude-delivered.ts:185-186).
- `reportDeliveredGitExclude` is read-only: it returns `[]` with no project root (src/git-exclude-delivered.ts:444), and its own comment says it writes nothing and creates no lock (src/git-exclude-delivered.ts:437).
- `foreignIn` builds each other checkout's candidate path with `path.join(root, rel)` (src/git-exclude-delivered.ts:271).
- `createDeliveryRecorder` starts four sets, `reports`, `succeeded`, `failed` and `judged`, and a `full` flag (src/git-exclude-delivered.ts:79-83).
- Callers:
  - `applyDeliveredGitExclude` is called from the pull's git-exclude sync (src/pull.ts:4502) and from its dry run (src/pull.ts:4616).
  - `deliveredUnion` is called by the pull's git-exclude sync for the write and for the dry run (src/pull.ts:4499, src/pull.ts:4615), and by doctor's git-exclude report (src/doctor-git-exclude.ts:73).
  - `reportDeliveredGitExclude` is called by doctor's git-exclude report (src/doctor-git-exclude.ts:85).
  - `excludeDeliveredFolders` is called for a self-mode worktree's delivered folders (src/resources/delivered-folders.ts:633).
  - `deliveredOwner` is used by uninstall (src/uninstall.ts:2494).
  - `createDeliveryRecorder` is called from init (src/init.ts:1943).

## git-exclude-notices.ts

- `localAgentGitExcludeNotices()` has three callers: `doctor-git-exclude.ts`, `local-agent.ts` and `pull.ts`.
- `isBackgroundPull(options)` is true when `silent` or `gitHook` is set (src/git-exclude-notices.ts:61-63).
- Notices are kept in `git-exclude-notices.json` (`NOTICES_FILE`, src/git-exclude-notices.ts:38) in the state home for a local agent, and in `getDataHome` for a project (`src/git-exclude-notices.ts:56-57`). A project's file sits in the same home as `git-hook-failure.json` (`src/git-hook.ts:466`) and is a separate file.
- Types: `GitExcludeNotice` (src/git-exclude-notices.ts:27) is one `{at, message}` entry. `GitExcludeNotices` (:32) is what a read returns: `lastFailure` (with `said`) and `notices`. `GitExcludeNoticesHome` (:47) is where a record is kept: a project's config, or a `{stateHome, owner, label}` for one owner's key.

- Record file: `NOTICES_FILE = 'git-exclude-notices.json'` (src/git-exclude-notices.ts:38).
- Record entries are parsed with `z.looseObject({ at, message })`, so extra keys are kept on rewrite (src/git-exclude-notices.ts:41).
- Where the record lives, from `locate` (src/git-exclude-notices.ts:54-58):
  - Local agent: `~/.teamai/local-agent/git-exclude-notices.json`, under the key `local-agent` (src/git-exclude-notices.ts:50-51, :56).
  - A project: `getDataHome(home)/git-exclude-notices.json`, with no owner key (src/git-exclude-notices.ts:57).
- `isBackgroundPull` is true when the run is `silent` or a git hook (src/git-exclude-notices.ts:61-63).
- `readGitExcludeNotices` reads without a lock and returns the owner's slice (src/git-exclude-notices.ts:98-102). A project (no owner key) gets the whole file's record instead: `lastFailure` and `notices` at its top level (src/git-exclude-notices.ts:102). Content that is not valid JSON, or not a JSON object, reads as empty: `parseFile` catches the parse error (src/git-exclude-notices.ts:65-76), so the result is `{ lastFailure: null, notices: [] }` and nothing throws.
- `updateNotices` edits under `updateFileLocked` and rewrites the file as two-space JSON with a trailing newline (src/git-exclude-notices.ts:110-120). A `locked` result is logged as a wait for the next run (src/git-exclude-notices.ts:123). Any thrown error is logged and the update is dropped (src/git-exclude-notices.ts:124-125). The comment at src/git-exclude-notices.ts:106-108 says a record that cannot be written goes to debug.log instead.
- `noticeGitExclude`: a foreground run calls `warnOnce` and keeps nothing (src/git-exclude-notices.ts:135-138). A background run logs to `log.persist` and appends the message to `notices` unless the same message is already there (src/git-exclude-notices.ts:141-144).
- `recordGitExcludeFailure` replaces `lastFailure` (src/git-exclude-notices.ts:148-150). `clearGitExcludeFailure` does nothing when the file is missing (src/git-exclude-notices.ts:155), and otherwise sets `lastFailure` to `null` (src/git-exclude-notices.ts:156).
- `sayGitExcludeNotices` prints an unsaid failure with `log.warn` (src/git-exclude-notices.ts:166-168), then each notice through `warnOnce` (src/git-exclude-notices.ts:170). When it had something to print, it marks the failure `said` and drops the notices it printed (src/git-exclude-notices.ts:172-178). It returns whether a failure is on record, said or not (src/git-exclude-notices.ts:180).
- Callers:
  - `noticeGitExclude` is called by the local agent sync with `silent: true` (src/local-agent.ts:4256).
  - `noticeGitExclude` is also called from pull (src/pull.ts:4508).
  - `readGitExcludeNotices` is called by doctor (src/doctor-git-exclude.ts:86).
  - `isBackgroundPull` is called by pull (src/pull.ts:4316, :4325, :4584).
  - `sayGitExcludeNotices` is called by pull (src/pull.ts:4316, :4325).

## git-exclude.ts

- **Callers of `withOwnerLines`:** `git-exclude-delivered.ts:182`, and `git-exclude.ts:945` and `:965` in the same module.
- **MCP exclude marker:** owner `mcp-exclude`. The block starts with `# [teamai:mcp-exclude:start] project MCP configs holding resolved ${VAR} values` and ends with `# [teamai:mcp-exclude:end]` (src/git-exclude.ts:45-47).

- Owner shape: `GitExcludeOwner` is `{ name, record? }` (src/git-exclude.ts:32-35). `record` is a `GitExcludeFileRecord` with `files()` and `update({ add, drop })` (src/git-exclude.ts:38-42).
- Owner names must match `^[a-z0-9/_%-]+$` (src/git-exclude.ts:48). `markersOf` throws a `TypeError` for any other name (src/git-exclude.ts:73). The block markers are `# [teamai:<owner>:start]` and `# [teamai:<owner>:end]` (src/git-exclude.ts:49).
- `sync` calls `markersOf(owner.name)` first (src/git-exclude.ts:861), so a name outside the pattern throws the `TypeError` before anything is read or written. With no paths and no record it writes nothing and returns empty `files`, `refused`, `outsideRepo` and `gitFailed` lists (src/git-exclude.ts:863, :875-902).
- `mcp-exclude` keeps fixed start and end marker lines (src/git-exclude.ts:44-46).
- Git calls go through `runGit`, which has a 10 second timeout (src/git-exclude.ts:215). A thrown error becomes exit code `-1` with the message as stderr (src/git-exclude.ts:216). `sync` has no overall time limit. A tracked-paths listing that fails, including one that returns exit `-1`, is recorded in `checkFailed` (`trackedPaths`, src/git-exclude.ts:985-988). Each exclude-file write goes through `updateFileLocked`, which makes up to 25 lock attempts 100 ms apart (src/git-exclude.ts:533, :565-571), then returns `locked` and writes nothing (src/git-exclude.ts:571).
- `gitExcludeFile(dir, context?)` returns `{ excludeFile, root, prefix }`, or `null` when git cannot say (src/git-exclude.ts:242).
- Writes go through `updateFileLocked` (src/git-exclude.ts:551):
  - The lock is `<file>.teamai-lock` (src/git-exclude.ts:557).
  - It tries up to 25 times, waiting `lockRetryMs` between tries (src/git-exclude.ts:565-568). `lockRetryMs` is 100 ms by default and is not increased between tries (src/git-exclude.ts:533, :568). The loop also waits after the 25th failed try, so a held lock costs 25 waits, about 2.5 s, before `locked` returns (src/git-exclude.ts:565-571). Each `acquireLock` call (src/update.ts:729) adds its own time, which that wait does not include.
  - If the lock is still held, it returns `locked` and writes nothing (src/git-exclude.ts:571).
  - A failure to create the parent directory throws `NotWritableError` (src/git-exclude.ts:559-562).
  - The write is `writeFileAtomic` (src/git-exclude.ts:577), and the lock is released in `finally` (src/git-exclude.ts:580-581).
- `readExisting` returns `null` for `ENOTDIR` (src/git-exclude.ts:528). Any other read failure throws `NotReadableError` (src/git-exclude.ts:529), and the comment says an unreadable file is never taken as empty (src/git-exclude.ts:507-509).
- `_setExcludeLockRetryMs` shortens the retry wait and is marked for testing only (src/git-exclude.ts:535-537).
- `GitContext` is a per-run cache of git answers: locations, ancestors, holders, and tracked and offered listings (src/git-exclude.ts:669-682). Its doc says one run shares it and it is never reused across runs (src/git-exclude.ts:670-672).
- The four owner operations are `sync` (src/git-exclude.ts:858), `ensure` (src/git-exclude.ts:1089), `remove` (src/git-exclude.ts:1289) and `report` (src/git-exclude.ts:1424).
- `ensure` for a path git tracks returns `{ kind: 'tracked', reason, fix }` (src/git-exclude.ts:1131-1142), with the fix `git rm --cached <path>`. It returns before any write, and `ensure` adds to the record only a file that got a line (src/git-exclude.ts:1103-1106).
- `stateHomeRecord(stateHome, owner)` keeps the owner's file list in `<stateHome>/git-exclude.json` (src/git-exclude.ts:1512-1514).
  - Invalid JSON throws a message that asks the member to fix or delete the file (src/git-exclude.ts:1523).
  - A file that holds a non-object throws the same kind of message (src/git-exclude.ts:1527).
  - Its update uses `updateFileLocked`, and a lock still held throws `Another teamai command held <file> past the wait` (src/git-exclude.ts:1561).
- Callers:
  - `gitExcludeFile` is called by the delivered-exclude module (src/git-exclude-delivered.ts:176, :373).
  - `updateFileLocked` is called by the delivered-folder writer (src/git-exclude-delivered.ts:182). It is also re-exported for MCP (src/mcp-git-exclude.ts:27).
  - `stateHomeRecord` is called by uninstall to list the local-agent and credentials exclude files (src/uninstall.ts:2501).

## git-hook.ts
- `GIT_HOOK_TOOL` is `'git'`, the `--tool` value in the shell line (src/git-hook.ts:40).
- `guardedGitHookLine(event)` is the line a team may commit into its own hook manager when teamai cannot install its hook: a no-op that exits 0 where teamai is absent (src/git-hook.ts:61-65). Its only caller is in `git-hook.ts`.

- Events: `GIT_HOOK_EVENTS = ['post-checkout', 'post-merge', 'post-rewrite']` (src/git-hook.ts:35). The minimum git version for config hooks is `MIN_GIT = [2, 54]` (src/git-hook.ts:43).
- Shell line for an event: `gitHookCommand(event)` returns a shell line that prepends `$HOME/<TEAMAI_BIN_DIR>` to PATH and runs `teamai hook-dispatch <event> --tool git`, discarding output and ignoring the exit status (src/git-hook.ts:52-53).
- Config-hook install (git 2.54 and later) writes `hook.teamai-<event>.command` and `hook.teamai-<event>.event` with `git config --local` (src/git-hook.ts:247-249). A failed `git config` throws `git config <key> failed: <stderr or exit code>` (src/git-hook.ts:392).
- Script-hook install (older git) writes into the hooks directory from `git rev-parse --git-path hooks` (src/git-hook.ts:262). Each event file is `path.join(dir, event)` (src/git-hook.ts:266).
- For Git older than 2.54, `installGitHook` writes script hooks through `installHookScripts` (`src/git-hook.ts:236`). `scriptsToWrite` refuses to write (returns `blocked`) in these cases:
  - `core.hooksPath` is set (src/git-hook.ts:260, reason `hooks-path`).
  - The hook is a symlink (src/git-hook.ts:269, reason `other-hook`).
  - An existing hook file is not executable on a non-Windows platform (src/git-hook.ts:272-273, reason `other-hook`).
  - An existing file is not a shell script (src/git-hook.ts:278, reason `other-hook`).
- For Git 2.54 and later, `installGitHook` writes config hooks with `git config --local` and does not check `core.hooksPath`. Config hooks run beside a hook manager's files, so the `hooks-path` refusal above does not apply to them (`src/git-hook.ts:236-249`; module header `:8-21`).
- `installHookScripts` returns early on a dry run (src/git-hook.ts:291). Otherwise it calls `ensureTeamaiWrapper()` (src/git-hook.ts:292), creates the parent directory (src/git-hook.ts:295), and writes each stale file with mode `0o755` (src/git-hook.ts:297). The mode applies only to new files, so existing owner modes stay (src/git-hook.ts:296).
- `readGitVersion` caches the `git --version` promise in a `Map` keyed by `process.env.PATH` (src/git-hook.ts:127-133). The call goes through `gitIn`, which times out after 10 s (src/git-hook.ts:104, :130-136).
- `gitHookStatus` returns `not-a-repository` when `git rev-parse --git-dir` fails (src/git-hook.ts:143). It throws `Could not inspect the <event> hook: ...` when `git hook list` exits non-zero (src/git-hook.ts:158). It reports `disabled` with `disabledBy` `event` or `hook` (src/git-hook.ts:161-169). On Git older than 2.54 it returns the refusal `scriptsToWrite` gives: `hooks-path` when `core.hooksPath` is set (src/git-hook.ts:260), or `other-hook` for a symlink, a non-executable hook or a hook that is not a shell script (src/git-hook.ts:269, :272-273, :278). Otherwise it returns `{ installed: true }` when no script is stale and `not-configured` when one is (src/git-hook.ts:150). On Git 2.54 and later, the last return is `{ installed: true }` (src/git-hook.ts:173).
- Unconfigured hook: `gitHookStatus` returns `not-configured` when the config-based hook events or their script blocks are missing or stale (`src/git-hook.ts:150`, `:153`). `describeMissingGitHook` gives the fix text for that reason (`src/git-hook.ts:218`).
- `removeHookScriptBlocks` skips symlinks (src/git-hook.ts:333). It deletes a hook file that holds only a shebang after the block is removed (src/git-hook.ts:344). Otherwise it rewrites the file (src/git-hook.ts:345).
- Failure record: `failureFile(config)` is `getDataHome(config)/git-hook-failure.json` (src/git-hook.ts:465-466).
  - `recordGitHookFailure` writes it and logs a write error instead of throwing (src/git-hook.ts:474-477).
  - `readGitHookFailure` returns `null` when the file is missing or unparsable, or when its event is not a known git hook event (src/git-hook.ts:480-483).
  - `clearGitHookFailure` removes the file and ignores errors (src/git-hook.ts:486-487).
- `isNewCheckout(args)` (src/git-hook.ts:409) reads a `post-checkout` call's arguments: Git passes an all-zero old ref for a new worktree, and a branch switch passes the previous HEAD. Its caller is `src/hook-handlers.ts:294`, which returns null unless the scope is `project` and the checkout is new. `isNewCheckout` returns `true` only when the first argument is all zeros (`ZERO_OID`, `src/git-hook.ts:45`) and the third is `1` (`src/git-hook.ts:409-413`); any other call returns `false`.
- `GitHookEvent` (src/git-hook.ts:37) is the union of the `GIT_HOOK_EVENTS` names.
- `GitHookInstall` (src/git-hook.ts:92) is the result of `installGitHook`: `{ installed: true, changed }`, or `{ installed: false, reason }` with `hooks-path`, `other-hook` or `not-a-repository`.
- `GitHookStatus` (src/git-hook.ts:96) is the status type that `gitHookStatus` returns.
- `isRebaseFastForward` (src/git-hook.ts:425) decides whether a rewrite was a rebase fast-forward, which `post-rewrite` syncs.
- `clearGitHookRepositoryEnv` (src/git-hook.ts:442) drops the repository Git exported for the hook, before teamai runs any git.
- `GitHookFailure` (src/git-hook.ts:453) is a recorded hook failure for a later pull to report. Its kinds include `fetch-timeout` and `hook-error`, each with its event and time.
- `GitHookFailureReport` (src/git-hook.ts:460) is a failure as the member reads it: what happened, why, and the next step.
- `isGitHookEvent(value)` (src/git-hook.ts:469) is a type guard for `GitHookEvent`.
- `describeGitHookFailure(failure)` (src/git-hook.ts:490) turns a `GitHookFailure` into a `GitHookFailureReport`.
- Callers:
  - `installGitHook` is called from `installProjectGitHook` (`src/hooks.ts:5688`, its call is at `:5694`; `:5690` is the dynamic import), which `reconcileTeamHooksForConfig` calls (`src/hooks.ts:5327`, `:5495`). That function is reached from `teamai hooks inject` (`src/hooks-cmd.ts:147-154`), `init` (`src/init.ts:1205`) and `pull` (`src/pull.ts:4813`).
  - `gitHookCommand` is used inside `git-hook.ts` itself, for the config write and for the stale check (src/git-hook.ts:123, :248).

## global-options.ts

- `GLOBAL_OPTIONS` lists two root options, `--dry-run` (src/global-options.ts:7) and `-v, --verbose` (src/global-options.ts:8), each with its help text.
- It is a constant only. It has no I/O and no failure path.
- Callers:
  - `index.ts` registers each entry on the root program (src/index.ts:130).
  - `recall-adoption.ts` turns each entry into a commander `Option` (src/recall-adoption.ts:59).

## graph-aggregate.ts

- `scopeGlobalGraph(teamwikiRoot, withheldProjects)` (src/graph-aggregate.ts:194) returns the global graph with the withheld codebases' nodes and edges removed, matching slugs case-insensitively. It returns null when there is no global graph, or when it cannot confirm which codebase owns a withheld node. Its caller is `code-knowledge-recall.ts:625`.

- A repo whose `graph-index.json` is missing is skipped (src/graph-aggregate.ts:35-40). A file that fails to parse is skipped in the same way, through the `try` at :41-43.

- `buildAggregatedGraph(teamwikiRoot)` reads one graph per repository from `<root>/evidence/code/<dir>/.indices/graph-index.json` (src/graph-aggregate.ts:22, :37). It returns `null` when `evidence/code` does not exist (src/graph-aggregate.ts:24). Each repo's nodes and edges are stamped with its directory name as `origin` (src/graph-aggregate.ts:55-57). The first repo becomes the global graph; each later one is merged with `mergeGraphs`, and its cross-repo edges come from `detectCrossRepoEdges` (src/graph-aggregate.ts:59-88). The function returns that graph, or `null` when no repo graph loads, including when every file fails (src/graph-aggregate.ts:32, :94).
- A per-repo file that fails to parse, or has no `nodes` or `edges` arrays, throws inside a `try` and that repository is skipped (src/graph-aggregate.ts:41-43).
- `scopeGlobalGraph` does not throw for either case. A per-repo graph that fails validation (src/graph-aggregate.ts:302-304), and a withheld codebase whose graph has zero nodes and zero edges, because the file is treated as stale or truncated (src/graph-aggregate.ts:316-317), both raise inside the per-repo `try` (src/graph-aggregate.ts:285-344), which skips that codebase's graph. A codebase that origin tags do not cover is then unaccounted for, so the function returns `null` (src/graph-aggregate.ts:352-354).
- `aggregateGlobalGraph` writes the merged graph to `<teamwikiRoot>/.indices/graph-index.json` after creating the directory (src/graph-aggregate.ts:453-455). It returns the node and edge counts (src/graph-aggregate.ts:458), or `null` when nothing was built (src/graph-aggregate.ts:461).
- Lines 442-445 hold Chinese doc comments. AGENTS.md requires English in production code, so these are a rule breach to fix.
- Callers:
  - `aggregateGlobalGraph` is imported and called by the codebase import (src/import-codebase.ts:684-685).
  - `buildAggregatedGraph` is called from `aggregateGlobalGraph` (src/graph-aggregate.ts:450).

## hermes-config.ts

- Config path: `getHermesConfigPath(home)` is `<home>/config.yaml`, where `home` defaults to `toolHome('hermes')` (src/hermes-config.ts:15-16). The allowlist is `<home>/shell-hooks-allowlist.json` (src/hermes-config.ts:186-187).
- `hermesContextFileBudget` reads config.yaml and takes `context_file_max_chars` when it is a positive number (src/hermes-config.ts:20, :24-28). It returns that value with `explicit: true` (src/hermes-config.ts:31). Otherwise it returns the default `20_000` with `explicit: false` (src/hermes-config.ts:34). A parse failure returns the same default and sets `error` (src/hermes-config.ts:35-36).
- The config document is read with comments kept (src/hermes-config.ts:44-56). A missing or empty file, or one whose top level is not a map, starts from an empty document (src/hermes-config.ts:47, :51-52).
- The document is written after `ensureDir(home)` (src/hermes-config.ts:63-64). The comment says comments and key order are kept (src/hermes-config.ts:59-61).
- `upsertSoulRules(soulPath, rulesText)` strips any teamai rule-block marker lines from the body (src/hermes-config.ts:140-143). It removes the file when the merged text is empty (src/hermes-config.ts:148-150). Otherwise it writes the merged text with a trailing newline (src/hermes-config.ts:154-155).
- `readSoulRules(soulPath)` returns the trimmed text between the teamai rule-block markers in SOUL.md, or `null` when the file or either marker is missing, or the end marker comes before the start (src/hermes-config.ts:164-175). It is read-only, so `doctor` can compare without writing.
- `removeSoulRules(soulPath)` calls `upsertSoulRules` with empty rules text, which removes the teamai block and keeps user content (src/hermes-config.ts:181-183).
- `addHermesAllowlist(event, command)` returns `false` when an equal approval already exists (src/hermes-config.ts:338). It appends to the file's own `approvals` list when one is present (src/hermes-config.ts:340-343). Otherwise it writes `{ approvals: [{ event, command }] }` (src/hermes-config.ts:345).
- `isHermesPluginDisabled(name)` returns `true` when `name` is in `plugins.disabled` of config.yaml (src/hermes-config.ts:431-435).
- `enableHermesPlugin(name)` returns `false` and writes nothing when `name` is in `plugins.disabled` (src/hermes-config.ts:400) or already in `plugins.enabled` (:404). Otherwise it appends `name` to `plugins.enabled`, writes config.yaml and returns `true` (:405-408).
- Callers:
  - `getHermesConfigPath` and `isHermesPluginEnabled` are imported by instruction targets (src/instruction-targets.ts:237).
  - `hermesContextFileBudget` is called by doctor delivery (src/doctor-delivery.ts:3057).
  - `upsertSoulRules` is called by the rules resource writer (src/resources/rules.ts:1239).
  - `getHermesAllowlistPath` is imported by uninstall (src/uninstall.ts:1111).

## hermes-hooks.ts

- **Config calls:** `hermes-hooks.ts` imports `upsertHermesHook`, `removeHermesHookByCommand`, `hasHermesHookCommands`, `addHermesAllowlist`, `removeHermesAllowlist`, `enableHermesPlugin` and `disableHermesPlugin` from `hermes-config.ts` (`src/hermes-hooks.ts:20-28`).
- Constants: `HERMES_INSTRUCTIONS_PLUGIN = 'teamai-instructions'` (src/hermes-hooks.ts:34). `HERMES_SECTION_LIMIT = 4000` is the character cap of one prompt section, and a larger section is skipped and reported, not truncated (src/hermes-hooks.ts:36-40). `HERMES_INSTRUCTIONS_SECTION = 'teamai.instructions'` (src/hermes-hooks.ts:43). `HERMES_MAX_TIMEOUT = 300` seconds (src/hermes-hooks.ts:369-370).
- `lastInstructionsSection` (exported at src/hermes-hooks.ts:61) reads `<home>/logs/agent.log` and scans its lines newest first (src/hermes-hooks.ts:62-68). It returns `rendered` for the rendered section line (`:71`). It returns `crowded-out` when Hermes logged that the aggregate or section-count budget was exceeded, which is the shared budget that other plugins take first, 8,000 characters or 32 sections (`:49`, `:76`). It returns `too-long` when teamai's own section ran over `HERMES_SECTION_LIMIT`, and `skipped` for any other skip line (`:78`). It returns `unseen` when no line matches, including when the log cannot be read (`:81`).
- The instructions plugin directory is `<home>/plugins/teamai-instructions` (src/hermes-hooks.ts:85-86).
- The A2A control hook is a directory `<home>/hooks/teamai-a2a-control` with `HOOK.yaml` and `handler.py` (src/hermes-hooks.ts:93-96). A file is teamai's only when its first line is `# [teamai] Hermes A2A control` (src/hermes-hooks.ts:91, :114). A non-file at that path counts as `foreign` (src/hermes-hooks.ts:110).
- `writeA2aHookFile` does nothing when the content is unchanged (src/hermes-hooks.ts:118) and otherwise writes atomically (src/hermes-hooks.ts:119).
- The generated Python handler waits up to 600 seconds for its child (src/hermes-hooks.ts:163), then sleeps a random 30 to 45 seconds before the next round (src/hermes-hooks.ts:174).
- `buildInstructionsPlugin` throws when the teamai CLI entry cannot be resolved (src/hermes-hooks.ts:269).
- The generated plugin registers its prompt section with `max_chars` set to `HERMES_SECTION_LIMIT` (src/hermes-hooks.ts:309).
- `reconcileHermesTeamHooks` gives each Hermes event a timeout that is the sum of its team-hook timeouts, defaulting to 60 seconds, and capped at `HERMES_MAX_TIMEOUT` (src/hermes-hooks.ts:387, :395). It then registers the hook and adds it to the allowlist (src/hermes-hooks.ts:396-397).
- `injectHermesHooks` (src/hermes-hooks.ts:451):
  - Without a resolvable CLI entry it logs a warning and returns (src/hermes-hooks.ts:454-457).
  - The report script path is `getReportScriptPath()` (`src/hermes-hooks.ts:318-320`): `teamai-status-report.sh` under `hookAdapterDirIn('hermes-plugin', toolHome('hermes'))`, so it sits under the Hermes home (`~/.hermes` by default, moved by `HERMES_HOME`).
  - It writes the report script with `writeIfChanged` and makes it executable with mode `0o755` (src/hermes-hooks.ts:462, :465).
  - It removes the old unquoted command and its approval first (src/hermes-hooks.ts:471-472).
  - It registers the report hook with a 60 second timeout (src/hermes-hooks.ts:473).
  - It writes the instructions plugin only when `ownsInstructionsPlugin()` is true (src/hermes-hooks.ts:477-481), then enables it in config.yaml (src/hermes-hooks.ts:482).
  - `ownsInstructionsPlugin()` (src/hermes-hooks.ts:241) returns true when `<home>/plugins/teamai-instructions` does not exist. When it exists, it is true only if the directory's `plugin.yaml` carries teamai's marker, so a missing or unmarked `plugin.yaml` makes teamai neither write nor delete the directory (`generatedFileState`, src/utils/fs.ts:722).
- Callers: `injectHermesHooks` is called from hook injection (src/hooks.ts:4113-4114).

## hook-command.ts

- `runHookCommand(command, { cwd, timeout, stdin })` runs the command through a shell in `cwd` and writes `stdin` to it, then ends the input (src/hook-command.ts:21, :97).
- On non-Windows the child is started detached, in its own process group, so that a timeout stops the shell and its children (src/hook-command.ts:50-51).
- The timeout is `opts.timeout * 1000` milliseconds (src/hook-command.ts:90). When it fires, the run is marked timed out (src/hook-command.ts:63) and finishes with `code: null` and `timedOut: true` (src/hook-command.ts:88).
- On Windows, a timeout runs `taskkill.exe /pid <pid> /T /F` and waits for it before the run returns (src/hook-command.ts:65-69).
- A spawn `error` is stored as stderr and the run finishes with `timedOut` set to whatever the timer state is (src/hook-command.ts:94).
- Callers: `runHookCommand` is called for each bridged team hook in `bridged-team-hooks.ts` (src/bridged-team-hooks.ts:352), for each Codex team hook in `codex-team-hooks.ts` (src/codex-team-hooks.ts:323), and for a CodeBuddy team hook in `codebuddy-team-hooks.ts` (src/codebuddy-team-hooks.ts:181).

## hook-dispatch.ts
- `stdinString(stdin, field)` returns the field's value when it is a string, otherwise undefined (src/hook-dispatch.ts:32-36).

- `HookStdinSchema` round-trips the payload through JSON, so a number too large for a double becomes `null` and the rest of the payload is kept (src/hook-dispatch.ts:24-27).
- Each handler registration may set `timeoutMs` (src/hook-dispatch.ts:56-57). The default is `DEFAULT_TIMEOUT_MS = 60_000` (src/hook-dispatch.ts:125), applied at dispatch (src/hook-dispatch.ts:233).
- A handler that runs past its timeout is rejected with `Handler "<name>" exceeded timeout of <ms>ms` (src/hook-dispatch.ts:185-188). The outcome records it as `timeout` (src/hook-dispatch.ts:250). In the foreground the process is force-exited at 7 s first (src/index.ts:1550), so only the detached child reaches this rejection (src/index.ts:1549).
- `mergeHookOutputs` parses each handler's reply against the hook reply schema. When a reply is not a valid object, the parse error is thrown inside the try block and caught, and the function returns the first handler output unchanged (`src/hook-dispatch.ts:145-154`), which keeps the historical first-output behaviour for unknown or plain schemas.
- `CURSOR_HOOK_CONTEXT_LIMIT = 10_000` is the most characters Cursor accepts as `additional_context`, and a larger reply is dropped whole (src/hook-dispatch.ts:73-74). `doctor` measures the Cursor user-rules text against this limit in `buildCursorUserRulesHookChecks` (src/doctor-delivery.ts:1037-1065).
- Caller: `createDispatcher` is called once, in `hook-dispatch-cli.ts` (src/hook-dispatch-cli.ts:628).
- `createDispatcher`'s branches (the event and matcher match, the mode filter, the per-handler timeout, outputs and errors) are traced in `62_Deep_Branches_Round18.md`. The Cursor yield rule is in `75_Deep_Branches_Round31.md`.
- Types: `DispatchMode` is `'all' | 'foreground' | 'background'` (src/hook-dispatch.ts:90). `DispatchError` holds the `handlerName` and the `error` of a handler that failed (:92). `DispatcherConfig` holds the registered `handlers` and the scope's `localConfig` (:104).

## hook-dispatch-cli.ts

- `salvageStdinFields(raw)` (src/hook-dispatch-cli.ts:128-132) extracts the intact identity fields from an unparsable stdin body, on a best-effort basis. `parseStdin` (src/hook-dispatch-cli.ts:370) uses it when `JSON.parse` throws (:395); its debug line records the event and the length, never the body (:391-394). A field cut off before its closing quote is not salvaged.

- `hookDispatchCli` is the entry of `teamai hook-dispatch` (src/hook-dispatch-cli.ts:461). It is loaded by dynamic import from the CLI entry (src/index.ts:1554). Its `finally` removes `options.stdinFile` with `removeStdinFile` on every exit, not only when the read path has already removed it (src/hook-dispatch-cli.ts:467-474).
- Payload hand-off file: on Windows the WMI launch writes the payload to `os.tmpdir()/teamai-hook-<pid>-<timestamp>.json` (src/hook-dispatch-cli.ts:160, :206, :209). The file is removed after the spawn (src/hook-dispatch-cli.ts:267). `trySpawnDetachedViaWmi` (src/hook-dispatch-cli.ts:191) returns true once a PowerShell attempt exits 0 (:258), and false after its fallback log (:270, :272), which sends the caller to the plain detached spawn. Its doc comment puts the cost at about 0.3 s, PowerShell startup plus the provider round trip (src/hook-dispatch-cli.ts:173), and the fast attempt is also described as about 0.3 s (:229). The code does not measure the time on a host. A child created through WMI sits outside the host's job object, so it survives when the host terminates that job, while a plain detached child does not (src/hook-dispatch-cli.ts:168-172).
- The sweep: `sweepStalePayloads` returns 0 unless the platform is Windows (src/hook-dispatch-cli.ts:343). It deletes `teamai-hook-*.json` files older than `STALE_PAYLOAD_AGE_MS`, 10 minutes (src/hook-dispatch-cli.ts:163, :349-357). It runs only for a background-only dispatch (src/hook-dispatch-cli.ts:492). An unreadable temp directory also returns 0: the failure is caught and logged at debug, and `removed` is still 0 (src/hook-dispatch-cli.ts:362-366).
- The plain detached spawn is detached on every platform except Windows (src/hook-dispatch-cli.ts:75). A `cwd` that no longer exists is replaced with `os.tmpdir()` (src/hook-dispatch-cli.ts:81).
- Windows stderr: the plain spawn gives the child `stdio: ['pipe', 'ignore', 'ignore']` (src/hook-dispatch-cli.ts:77), and the WMI child runs under `conhost --headless` (src/hook-dispatch-cli.ts:220-221), a console no terminal shows. On either path, a warning the child writes to stderr does not reach the user's terminal.
- Claude hooks are skipped when another host owns them (src/hook-dispatch-cli.ts:494).

## hook-fast-path.ts

- Environment names shared with the launcher: `TEAMAI_LAUNCHED_BY` (src/hook-fast-path.ts:28), `TEAMAI_WORKFLOW_ATTEMPT` (src/hook-fast-path.ts:32), and `TEAMAI_HOOK_LOGIN`, which marks a hook started through the wrapper (src/hook-fast-path.ts:50).
- `HTTP_ENDPOINT_ENVS` lists `TEAMAI_HTTP_ENDPOINT`, `TEAMAI_ENDPOINT` and `TEAMAI_API_BASE_URL` (src/hook-fast-path.ts:43).
- `FOREGROUND_PAYLOAD_KEYS` are `teamai_run` and `teamai_launch`, which only the foreground dispatcher may set (src/hook-fast-path.ts:40).
- `FULL_DISPATCH_TOOLS` is `copilot`, `agy` and `git`, which always take the full dispatch (src/hook-fast-path.ts:66). `FAST_EVENTS` is `post-tool-use` and `prompt-submit` (src/hook-fast-path.ts:72).
- `argvVerdict` accepts only the exact installed commands for the fast path. Any other flag, such as `--bg-only` or `--stdin-file`, goes to the full dispatch (src/hook-fast-path.ts:84-89).
- A payload over 16 KB (`PIPED_PAYLOAD_MAX_BYTES = 16 * 1024`) is written to a file for the background child (src/hook-fast-path.ts:59, :280).
- `runHookFastPath` returns `done` or `full` (src/hook-fast-path.ts:237). A skipped hook (a session teamai launched for itself) returns `done` without running anything. A `prompt-submit` that has a foreground answer waiting, or a payload that is not a JSON object, is handed to the full dispatch (src/hook-fast-path.ts:242-246). Otherwise it starts the background child with the payload (src/hook-fast-path.ts:248). The child is exempt from the 7 s hard exit (src/index.ts:1549), so its handlers keep their own budgets (60 s by default, src/hook-dispatch.ts:233) and it exits once they settle (src/index.ts:1566).
- **Other exports:** `FastHook` (`src/hook-fast-path.ts:75`) is the parsed hook, `ArgvVerdict` (`:82`) and `FastPathOutcome` (`:224`) are the verdict and outcome types, and `recordLoginEnrolment` (`:308`) records HTTP enrolment for a session and cwd from a dispatch pass inside the login environment (`:302-307`).
- `isHttpEnrolled` reads `~/.teamai/local-agent/config.json` and honours its `disabled` flag (src/hook-fast-path.ts:166-168). Without that file it looks for `kind: http` in `~/.teamai/config.yaml` and for one of the endpoint variables (src/hook-fast-path.ts:169-171).
- `promptAnswersInForeground` checks three state files: `~/.teamai/package-hints/<id>.pending.json`, the session MR-hint file, and the session state file for `pendingHint` (src/hook-fast-path.ts:188-190). It also returns true for an HTTP-enrolled machine (src/hook-fast-path.ts:191).
- Callers: `runHookFastPath` is imported by the bin entry (src/bin.ts:3).

## hook-handlers.ts

- `buildAdoptedSummary(ids)` returns `[teamai] Adopted team knowledge this session: <ids>` (src/hook-handlers.ts:668).
- `eligibleUpvotes` (src/hook-handlers.ts:683) returns a copy of all adopted ids unless `activeScope` is `project`. With `project`, it removes the ids whose recall scope is `user` (src/hook-handlers.ts:688-690), so an `unknown` scope, or no entry, stays credited.

- Handler budgets are constants (src/hook-handlers.ts:74-109, :345):
  - `FOREGROUND_HOOK_TIMEOUT_MS = 4_500`, the shared cap for inline handlers (src/hook-handlers.ts:74).
  - `TODOWRITE_HINT_TIMEOUT_MS = 2_500` (src/hook-handlers.ts:81).
  - `LOCAL_AGENT_TIMEOUT_MS = 15_000`, for detached local-agent runs (src/hook-handlers.ts:88).
  - `VOTES_PUSH_TIMEOUT_MS = 30_000`, for the detached vote push (src/hook-handlers.ts:96).
  - `PULL_TIMEOUT_MS = 120_000`, exported, for the detached session-start pull (src/hook-handlers.ts:109). The comment says cold pulls measured 10-25 s, and the earlier shared 15 s budget cut them short (src/hook-handlers.ts:99-107).
  - `GIT_PULL_FETCH_CAP_MS = 5_000`, the cap on the fetch that a git hook's pull waits for (src/hook-handlers.ts:345).
- `HandlerRegistration.timeoutMs` is required, and the registry's `background` flag marks fire-and-forget handlers (src/hook-handlers.ts:33-35).
- The vote ledger file is `<votesDir>/<username>.yaml` (src/hook-handlers.ts:798-800).
- A git-hook pull is started detached on non-Windows platforms, with `TEAMAI_GIT_HOOK` set to the event (src/hook-handlers.ts:422).
- Callers: `buildHandlerRegistry()` is called once per dispatch, in `hook-dispatch-cli.ts` (src/hook-dispatch-cli.ts:627).
- `WEBHOOK_EVENT_BY_HOOK` (src/hook-handlers.ts:1274-1278) maps lowercased hook names to webhook events: `sessionstart` to `session-start`, and `stop` and `sessionend` to `session-stop`. `webhookHandler`, registered as `webhook-dispatch`, looks up the lowercased `hook_event_name` (src/hook-handlers.ts:1331, :1338) and forwards only events the map knows (src/hook-handlers.ts:1340).

## hooks-cmd.ts

- **Which tools `hooksInject` writes:** the tool set is the explicit selection or the config's `enabledAgents`, minus `disabledAgents`. With no whitelist it is every tool in the team's `toolPaths` (src/hooks.ts:5197-5211, :5308-5310). The tool set is taken from config; the selection step does not test whether a tool is installed.

- The member's home is `getUserHome()` (src/hooks-cmd.ts:36).
- `hooksInject` runs `autoDetectInit` with the dry-run flag (src/hooks-cmd.ts:147-148). Its CLI entry is `index.ts` (src/index.ts:1188-1189).
- `hooksList` lists each tool's hook files. Some of them are fixed paths: the oh-my-pi extension (src/hooks-cmd.ts:76), the OpenCode plugin (src/hooks-cmd.ts:84), the OpenClaw `hooks/<OPENCLAW_HOOK_DIR>/HOOK.md` and `handler.ts` (src/hooks-cmd.ts:108-110), and the Pi extension (src/hooks-cmd.ts:240). Each tool's built-in hooks become lines of event, matcher and command, with the tool id written as `<tool>`; tools whose lines are identical share one block (src/hooks-cmd.ts:311-328). Its CLI entry is `index.ts` (src/index.ts:1176-1177).
- `hooksRemove` removes the retired copies of each hook entry with `reconcileHooks(..., { removeAll: true, keepRecords: true })` (src/hooks-cmd.ts:400-402). Current entries go through `reconcileHooksToAllTools` with `removeAll` (src/hooks-cmd.ts:418), and Copilot (src/hooks-cmd.ts:439-449), Pi (:469), Kiro (:472) and Agy (:476) have their own removals. When some hooks are left it warns with the names of the tools (src/hooks-cmd.ts:482). Its CLI entry is `index.ts` (src/index.ts:1197-1198).
- Callers: `hooksInject`, `hooksList` and `hooksRemove` are each dynamically imported from the CLI entry (src/index.ts:1188, :1176, :1197).

## hooks.ts

- `TEAMAI_COMMAND_MARKERS` (src/hooks.ts:346-349) lists nine command substrings, from `teamai pull` to `teamai hook-dispatch`. `isMarkedTeamaiHookCommand` (src/hooks.ts:358-360) is true when a hook command contains any of them. That is how teamai recognises its built-in and legacy hook entries in every hook format except Claude's, which matches a description prefix. A command that only invokes teamai (for example `teamai recall`) is not one.
- Constants: `OPENCLAW_TOOLS` is `openclaw`, `qclaw`, `easyclaw` and `autoclaw` (src/hooks.ts:80). `TEAMAI_HOOK_SUBCOMMANDS` is `hook-dispatch` (src/hooks.ts:83). `TEAMAI_LEGACY_HOOK_SUBCOMMANDS` lists the old subcommands that migration removes (src/hooks.ts:86).
- `codexTrustPolicy` returns `disabled` when `codexTrustEnabled` is `false`. Otherwise it returns `enabled` with the Codex home, resolved from the tool roots (src/hooks.ts:283-286).
- `readHookFile` throws when a hook file does not parse (src/hooks.ts:3476-3478), or when its events do not have the expected shape (src/hooks.ts:3483-3485). The error text says teamai left the file as it is. It returns the fallback when the read is not `ok` (src/hooks.ts:3480).
- `writeHookFile` keeps the member's comments when it writes back (src/hooks.ts:3493-3494).
- `unregisterCheckoutFromSharedManifest` removes one checkout from each listed tool in the shared manifest (src/hooks.ts:862, :870-874). It writes the manifest only when something changed (src/hooks.ts:878).
- `migrateLegacyManagedHooks` removes the legacy manifest with `rm` only when git reports it untracked (src/hooks.ts:918-919). Otherwise it writes the legacy file back when entries moved (src/hooks.ts:925).
- ZCode hook timeouts come from `ZCODE_TIMEOUT_MS`: `SessionStart` 180 000 ms, `Stop` 60 000, `PostToolUse` 30 000 and `UserPromptSubmit` 60 000 (src/hooks.ts:2190-2195). A team timeout in seconds wins over that table (src/hooks.ts:2208-2213), and the default is 60 000 ms (src/hooks.ts:2213).
- Copilot's project directory can come from the `COPILOT_PROJECT_DIR` environment variable (src/hooks.ts:2556).
- `getHookStatus` reports a tool's hook file as installed or missing (src/hooks.ts:3775).
- Callers:
  - `injectHooksToAllTools` is called from the local agent (src/local-agent.ts:7023) and from pull (src/pull.ts:3717).
  - `getHookStatus` is imported by instruction targets (src/instruction-targets.ts:331-333).
  - `reconcileHooks` is called by the hooks command (src/hooks-cmd.ts:402).
- The file is 5,727 lines. Only the sections above were traced for this document.

## import.ts

- `importCmd(opts)` is the entry of `teamai import` (src/import.ts:96). The CLI entry dispatches to it (src/index.ts:1717-1718).
- `importCmd` picks one source by precedence: `--from-org`, `--from-repo`, `--from-repo-list`, `--from-iwiki`, `--from-mr`, `--dir`, then `--from-tools` or `--from-claude` (src/import.ts:103-288).
- `parseMaxFiles` accepts only a positive integer and throws `--max-files must be a positive integer` otherwise (src/import.ts:72-73). It returns `undefined` when the option is absent and the parsed number otherwise (src/import.ts:69-70, 76). `parsePositiveInt` returns its `fallback` argument when the value is undefined or empty (src/import.ts:81). Otherwise it applies the same integer check, with the option name in the message (src/import.ts:84-85), and returns the parsed number (src/import.ts:88).
- `--from-repo-list` runs with a concurrency of `opts.concurrency`, or 3 when unset (src/import.ts:193).
- A missing `--from-repo-list` target directory throws `Directory not found: <dir>` (src/import.ts:248).
- A repository import that did not finish throws `ImportRunFailed` (src/import.ts:171).
- `importFromRepoList` is called from this file (src/import.ts:191), and `importFromOrg` is imported here (src/import.ts:5).

## import-codebase.ts

- Manifest publish: the file is copied to `<target>.tmp-<pid>-<seq>` and renamed over the target (src/import-codebase.ts:42-46). The temporary file is removed on failure, and the error is rethrown (src/import-codebase.ts:47-49).
- `readJsonIfPresent` returns `null` for a missing file, an unparsable file, or one that fails the schema (src/import-codebase.ts:84-89).
- `localCheckoutSlug` throws when the evidence for the slug came from a checkout without an origin remote, so it is not replaced (src/import-codebase.ts:298-300). It also throws when the slug and its suffixed forms hold evidence of other sources (src/import-codebase.ts:325).
- `publishStaging`:
  - A `different` published source throws `differentSourceError` (src/import-codebase.ts:525-527).
  - An unhandled published-source kind throws `Unhandled published source` (src/import-codebase.ts:499-501).
  - Components present in the published manifest but absent from the staged one are marked for removal (src/import-codebase.ts:511-513).
- `publishRootManifest` (src/import-codebase.ts:36-46, not exported) copies the staged root manifest to a `.tmp-<pid>-<seq>` file beside `source-manifest.json` and renames it over the target. A failed copy removes the temporary file and keeps the previous manifest (:47-50). Publishes run one at a time, and a failed one does not block the next (:53-55). The code does not check the filesystem, so the no-half-written-manifest guarantee holds only where `rename` replaces the target in one step.
- Callers:
  - `extractToStaging` is called by the repo import's stage step (src/import-from-repo.ts:195).
  - `publishStaging` is called by the repo import's publish step (src/import-from-repo.ts:314, :326).
  - `localCheckoutSlug` is called by the repo import (src/import-from-repo.ts:246).
- `reconcileTeamwiki(wikiRoot)` (src/import-codebase.ts:644-655) runs the wiki engine's `reconcileKnowledge` with `dryRun: false`. It logs the mapping and gap counts when either is non-zero. A failure is logged at debug level only, so the function never throws.

## import-from-mr.ts

- **Fetch failure in `fetch`:** the spinner is marked `MR data fetch failed` and the error is rethrown unchanged (src/import-from-mr.ts:114-117).

- **Missing merge request:** `fetchMR` does not catch it. Each provider fetcher throws instead: GitHub when `gh pr view` fails (`src/providers/github/mr-fetch.ts:314`), GitLab on a failed API call (`src/providers/gitlab/mr-fetch.ts:235`), TGit with `TGit MR !<iid> does not exist` (`src/providers/tgit/mr-fetch.ts:160`), and GitCode on a failed API call (`src/providers/gitcode/mr-fetch.ts:92`). The draft step catches the error at `src/import-from-mr.ts:114`, marks the spinner `MR data fetch failed`, and rethrows it.

- `draft` requires the workflow run directory from the environment, and throws `ImportInputError` when it is not set (src/import-from-mr.ts:149-151).
- An empty `--reply` throws `ImportInputError` (src/import-from-mr.ts:153). The learning is written to `learning.md` in a fresh `mr-*` directory under the run directory (src/import-from-mr.ts:157-158).
- `--drafts` writes each accepted item as `learning.md` or `learning-<n>.md` under `--target`, creating the directory first (src/import-from-mr.ts:224-226).
- Without `--drafts`, `--target` must be the team repo of the current config, or the run throws `ImportInputError` (src/import-from-mr.ts:237-238).
- **Time limits:** `fetch` sets no overall time limit. GitLab's requests each time out after 30 s (`src/providers/gitlab/mr-fetch.ts:9`). Commit paging throws past 100 pages (`:269`), and discussion paging reads at most 20 pages (`:150`, `:180`). On GitHub, `fetchGitHubPR` tries `gh` first (`src/providers/github/mr-fetch.ts:303`, `:319`), and those `gh` calls, like `ghApiGet` (`:111`), set no timeout, so they have no teamai deadline. The 30 s timeout (`src/providers/github/mr-fetch.ts:101`) applies only to the REST fallback (`githubApiGet`), which runs when a `gh` call fails. GitHub list reads stop silently after 10 pages of 100 (`:146`, `:152`).
- Callers: the CLI entry calls `ImportFromMr.fetch` (src/index.ts:1802-1803). The draft step calls `fetchMR` (src/import-from-mr.ts:99).

## import-from-repo.ts

- **Exports:** types `ImportMode` (`src/import-from-repo.ts:22`), `ImportItem` (`:42`), `StagedItem` (`:158`), `ImportedItem` (`:406`) and `ImportEnd` (`:414`).

- The JSON flag parser throws `ImportInputError` when a flag is not JSON (src/import-from-repo.ts:96) or does not match its schema (src/import-from-repo.ts:101).
- `start` takes the teamwiki import lock and throws `ImportLockHeldError` when another import holds it (src/import-from-repo.ts:113-116). Its `concurrency` defaults to 1 (src/import-from-repo.ts:118).
- The `stage` step runs `extractToStaging` with a staging root (src/import-from-repo.ts:185, :195). A stage that is not updated removes its root (src/import-from-repo.ts:197).
- The stage directory is removed before the teamwiki is reconciled (src/import-from-repo.ts:337-338).
- Callers: `ImportFromRepo.start` is called by the CI MR extractor (src/ci/extract-mr.ts:241). `fetchRepo` and `repoSourceOf` are imported at the item fetch step (src/import-from-repo.ts:204-209).

## import-iwiki.ts

- The iWiki token comes from the `TAI_PAT_TOKEN` environment variable (src/import-iwiki.ts:98). When it is missing the step throws `TOKEN_MISSING`, a fixed message (src/import-iwiki.ts:24-25, :100). The same check runs again at src/import-iwiki.ts:220.
- `fetch` needs the workflow run directory, and throws when it is not set (src/import-iwiki.ts:101-103).
- `parseIWikiInput` (src/import-iwiki.ts:34-51) returns `{ type: 'space', id }` for input that is only digits after trimming, and `{ type: 'page', id }` for a URL holding `/p/<id>` or `/pages/<id>`, where the id stops at the next `/`, `?` or `#`. Any other input throws `Unrecognized iWiki input format` (src/import-iwiki.ts:47-50).
- Documents are written to `<runDir>/iwiki/<docid>.md`, with characters outside `\w . -` replaced by `_` (src/import-iwiki.ts:147-153). The document list is written to `<runDir>/iwiki/documents.json` (src/import-iwiki.ts:157-158).
- When the page tree holds no pages, `fetch` logs `no pages found, import aborted` and returns an empty result: source `iwiki://<id>`, with empty `documents`, `candidates` and `dual_context` (src/import-iwiki.ts:107, :124-128). It returns before it creates the `iwiki` directory or writes any file (src/import-iwiki.ts:147-148).
- `reconcileIwikiWithCodebase` (src/import-iwiki.ts:253) links each document to the code graph. A key term that equals a code node's label, compared in lowercase (with PascalCase words separated by spaces), makes a `MAPS_TO` edge to that node at confidence 0.8 (src/import-iwiki.ts:309-317). Otherwise a term longer than three characters that appears in an `evidence/code` page makes an edge to that page at confidence 0.6, at most one page per term (src/import-iwiki.ts:323-332). The new edges are appended to `graph-index.json`, skipping from/to/relation triples already there, and the file is written only when at least one edge was found (src/import-iwiki.ts:339-354). The caller runs it only when `.indices/graph-index.json` exists (src/import-iwiki.ts:183-185).
- Line 391 holds a Chinese comment, the same English-only breach noted in `graph-aggregate.ts`.
- Callers: the CLI entry calls `ImportFromIwiki.fetch` (src/index.ts:1845-1846). `reconcileIwikiWithCodebase` is called in the same module (src/import-iwiki.ts:185).
- `downloadDocuments` (src/import-iwiki.ts:57, not exported) fetches the page list in batches of 5 (`DOWNLOAD_BATCH_SIZE`, src/import-iwiki.ts:54). Each batch runs its `getDocument` calls through `Promise.allSettled`, so a page that fails is said and skipped. The code gives no total time for a fetch: the iWiki client's per-request timeout is 30 s (src/utils/iwiki-client.ts:20), and `fetchAllPages` defaults to 200 pages and 5 concurrent page-tree requests (src/utils/iwiki-client.ts:23, :26).

## import-local.ts

- `parseFlag` parses a JSON flag and throws `ImportInputError` when it is not JSON (src/import-local.ts:117) or does not match its schema (src/import-local.ts:122).
- `parseBoolean` accepts only the exact strings `true` and `false`, with no trimming or case folding. It returns `raw === 'true'` for those, and throws an `ImportInputError` that names the flag for any other input (src/import-local.ts:127-130).
- `readCandidate` throws `Cannot read <file>` when the file cannot be read (src/import-local.ts:200-202).
- `classifyReply` (src/import-local.ts:211-229), behind the `teamai import classify-reply` verb (src/index.ts:1767), strips a code fence and parses the AI tool's JSON reply into `type`, `title`, `summary`, `tags` and `personal`. A reply that is not the JSON asked for logs a warning and returns `type: 'learning'`, `title` set to the file's basename, an empty summary, no tags and `personal: true`, so the file is left out (src/import-local.ts:225-228).
- The learning is written with `ensureDir` and `writeFile` (src/import-local.ts:267-268). A second item with the same title and day gets a numbered file name instead of overwriting (src/import-local.ts:263-264).
- Callers: the CI MR extractor calls `ImportLearnings.parseFlag` and `ImportLearnings.parseBoolean` (src/ci/extract-mr.ts:44, :276).

## import-mr.ts

- `formatMrThreads` returns an empty string when the MR has no threads (src/import-mr.ts:87-147, the final join).
- `extractRepoUrlFromMrUrl` maps a GitHub pull-request URL to its repository URL (`https://github.com/<owner>/<repo>`, with `.git` appended) (src/import-mr.ts:178-181).
- **`fetchMR` returns `MRData`** (src/types.ts:4231): `title`, `description` (Markdown), `commits` (hash and message), `diff` (cut at 50 KB), optional `mergedAt` and `author`, and `url`.

- `fetchMR` routes by the exact URL host: `github.com` (src/import-mr.ts:33-34), `git.woa.com` (src/import-mr.ts:37-38), and `gitcode.com` (src/import-mr.ts:41-44). Any other host with a `/-/merge_requests/<n>` path goes to GitLab (src/import-mr.ts:51-52). Anything else throws `Unsupported MR URL` (src/import-mr.ts:55).
- Callers: `fetchMR` is called by the MR import draft (src/import-from-mr.ts:99). `parseLearningDraft` is called there too (src/import-from-mr.ts:154).

## import-org.ts

- `importFromOrg` throws when the provider has no `listOrgRepos` (src/import-org.ts:166-169). A failure from `listOrgRepos` is rethrown as `listOrgRepos failed: ...` (src/import-org.ts:178-179).
- Unless it is a dry run, the function writes a repository whitelist draft under the working directory (src/import-org.ts:214-224). Each repository gets `auth: token` and `priority: normal` (src/import-org.ts:220-221).
- The imported repositories run at concurrency 3 (src/import-org.ts:234).
- Caller: `importFromOrg` is imported by `import.ts` (src/import.ts:5).

## import-repo-list.ts

- `importFromRepoList` with `dryRun` previews each entry and starts no run; it returns `{ kind: 'preview', summary, failed }`, otherwise `{ kind: 'run', end }` (src/import-repo-list.ts:83-111).
- `importFromRepoList` defaults `concurrency` to 3 (src/import-repo-list.ts:62). It throws `--concurrency must be a positive safe integer` when the value is not a safe integer of at least 1 (src/import-repo-list.ts:64-65).
- Caller: `teamai import --from-repo-list` calls it (src/import.ts:191).

## import-repo.ts

- `repoSlugForUrl(url)` returns `<provider>__<owner>__<repo>`, with `/` in the owner replaced by `-` (src/import-repo.ts:210-217; src/utils/repo-cache.ts:66-70).
- `previewRepoImport(source, opts)` (src/import-repo.ts:266) is the dry run of a repo import. It reads the cache state and the remote head, and logs one line saying what a real run would import. It does not write the evidence folder.
- `recordRepoSync(source, sha)` (src/import-repo.ts:371-377) writes the last sync SHA into the cache directory and touches the cache index entry. Callers: src/import-repo.ts:361 and src/import-from-repo.ts:389.
- `publishedHead(evidenceDest)` (src/import-repo.ts:256-260, not exported) returns the `headSha` of the evidence folder's `source-manifest.json`. It returns `undefined` when there is no evidence folder, or when the file is missing, unreadable, not JSON, or does not match the schema (src/import-repo.ts:257-259).

- `repoSlugForUrl` and `repoSourceOf` throw `Unsupported repo URL: <url>` when no provider matches (src/import-repo.ts:213, :237).
- `fetchRepo` makes a shallow clone with depth 1 by default (src/import-repo.ts:312). It reads the last sync record and runs incrementally only when the caller passes `incremental` and the cache holds `.git` and a last sync exists (src/import-repo.ts:315-317). A clone failure is rethrown as `Clone failed (<url>): ...` (src/import-repo.ts:330). The clone command has a wall-clock cap of 180 s by default (`src/clone.ts:280`, `:305`); a clone that runs longer is killed and fails with `Command timed out after 180000ms` (`src/clone.ts:114-117`).
- Types: `RepoSource` (src/import-repo.ts:220) is a parsed repository: `url`, `providerName`, `owner`, `repo`, `cacheDir` and `slug`, made by `repoSourceOf` (src/import-repo.ts:234). `RepoFetchOptions` (src/import-repo.ts:244) holds the fetch flags; `depth` defaults to 1 and `incremental` (:252) is set by the caller. `RepoFetched` (src/import-repo.ts:302) is `{ kind: 'fetched', sha, branch }`, or `{ kind: 'unchanged', sha }` when the teamwiki already holds the commit.
- `writeExplicitDomain` writes `_domains.json` in the evidence directory (src/import-repo.ts:420-431). An existing file that cannot be parsed keeps its content (src/import-repo.ts:427).
- Callers: `fetchRepo` and `repoSourceOf` are imported by the repo import (src/import-from-repo.ts:204-209). `detectCrossRepoEdges(overlay, existing)` (`src/import-repo.ts:51`) matches node labels, case-insensitively, between two graphs: a node of one repository whose label names a node of the other gives a `DEPENDS_ON` edge that keeps both origins as a `crossOriginPairs` entry (`src/import-repo.ts:71-88`). It is called from the graph aggregator (`src/graph-aggregate.ts:65`).

## index.ts

- `reportCommandError(cause)` (src/index.ts:91-97) is the rejection handler of the whole command (src/index.ts:2728). It logs the error message, or the error name, or the cause as a string. It prints the stack at debug level and sets the exit code to 1.

- The file has 164 `.command(` registrations by grep count, and `export { program }` makes the command table available to tests and docs checks (src/index.ts:2709). The header says a module loaded with `TEAMAI_COMMAND_TABLE_ONLY` yields `program` without running the CLI (src/index.ts:2706-2707).
- `reportCommandError` logs the error message, falling back to the error name, then to the raw value (src/index.ts:91-93). It logs the stack at debug level (src/index.ts:95) and sets `process.exitCode = 1` (src/index.ts:96).
- `GLOBAL_OPTIONS` are registered on the root program (src/index.ts:130).
- The `preAction` hook (src/index.ts:133-165):
  - With `--json`, stdout is switched to stderr first (src/index.ts:138).
  - When a step's attempt marker is set, the install home moves to the attempt's clone (src/index.ts:142-146).
  - `--dry-run` on a command with no preview is refused with exit code 1 (src/index.ts:155-158).
  - Only write commands trigger the legacy `<repo>/.teamai/` migration (src/index.ts:161-165).

## init.ts
- `resolveInitProvider(raw)` throws `Invalid --provider` for a value outside the provider list, and returns undefined when no value is given (src/init.ts:815-826).

- `init(options)` is the `teamai init` command (src/init.ts:2073). `resolveActiveProjects(repoPath, projectFlag)` resolves the projects for the `--project` flag (src/init.ts:595). `resolveInitScope` is at src/init.ts:727.
  - `resolveActiveProjects` splits the flag on commas and returns no projects for an empty flag (src/init.ts:599-605). With a flag, it reads the team repo's projects manifest, and throws when none exists (src/init.ts:608-614). `all` must stand alone, and a list that mixes it with other ids throws (src/init.ts:618-626).
  - `resolveInitScope` compares the real paths of the cwd and home (src/init.ts:732-734). An explicit `project` scope at home throws, and any other explicit scope is used as given (src/init.ts:736-750). Without a scope, home falls back to user scope with a reason, and any other directory is project scope at the cwd (src/init.ts:753-766).
  - `resolveInheritUserScope(scope, requested, existing)` (src/init.ts:777-789) throws `--inherit-user-scope can only be used with workspace scope.` when `requested` is true and `scope` is not `project` (src/init.ts:782-784). For any other non-project scope it returns `undefined` (src/init.ts:786). For `project` it returns `requested ?? existing` (src/init.ts:788), so an omitted flag keeps the saved setting.
  - `init(options)` rejects `--replace-token` without `--http`, and `--provider` combined with `--http`, logging the error and exiting 1 (src/init.ts:2093-2107). `--http` goes to `initHttp`, and `--self` or a `.` repo argument goes to `initSelfMode` (src/init.ts:2109-2120). Otherwise it resolves the scope context (`resolveInitContext`) as Step 0 (src/init.ts:2125-2139). Steps 0.5 to 7.5 are at the next bullets; `initHttp` and `initSelfMode` are at the bullet after those.
  - Step 0.5 (`src/init.ts:2180`) asks before it rewrites an existing config (`mayRewriteConfig`, `--force`). Step 1 (`src/init.ts:2202`) asks for the repo when none is given. Step 2 (`src/init.ts:2254`) exits 1 when authentication fails.
  - Step 3 (`src/init.ts:2276`) clones into `<teamai home>/team-repo`. An existing clone is refreshed with `pullRepoFastForward` (`src/init.ts:2423`); a refresh failure exits 1 and leaves the clone as it was. A clone with a side checkout that holds uncommitted work is renamed aside to `<path>.previous.N` and kept (`src/init.ts:2382-2383`). When the repo has no `teamai.yaml`, Step 3 writes a default one (`src/init.ts:2617`, `src/init.ts:2631`) and `.gitkeep` files in `members`, `skills`, `rules`, `docs` and `env` (`src/init.ts:2635-2636`).
  - Step 5 writes the member file on the reports branch (`src/init.ts:2752`). Step 5.5 writes its config file (`src/init.ts:2811`).
  - Step 6 saves the local config, through `saveLocalConfigForScope` for project scope and `saveLocalConfig` otherwise (`src/init.ts:2951`). Project scope also writes a `.gitignore` (`src/init.ts:2960`). Step 6.5 invalidates the pull cache, Step 6.6 creates the project tool roots (`src/init.ts:2985`), and Step 7 reconciles hooks (`src/init.ts:3017`), with the delivered hook files recorded at `src/init.ts:3052`.
  - `initHttp` (`src/init.ts:936`) imports the local-agent replacement check (`src/init.ts:960`). It writes a stub `teamai.yaml` into the clone (`src/init.ts:1047-1050`) and exits 1 when that write fails (`src/init.ts:1056-1057`). It saves the local config (`src/init.ts:1130`, `src/init.ts:1133`) and reconciles hooks (`src/init.ts:1162`).
  - `initSelfMode` (`src/init.ts:1565`) is project scope rooted at the business repo (`src/init.ts:1604`). It writes the default `teamai.yaml` (`src/init.ts:1758`) and a self-mode `.gitignore` (`src/init.ts:1861`). It commits the `.teamai/` skeleton without pushing it (`src/init.ts:1918`, message at `src/init.ts:1920`). It registers the member on the reports branch (`src/init.ts:1954`, `src/init.ts:1959`, file write at `src/init.ts:1980`), and a failed member push is a warning (`src/init.ts:1990-1994`).
- Self-member lookup: `readMemberConfig` runs over `memberReadRoots` for the worktree (src/init.ts:1963-1964).
- Callers that this file makes into other modules:
  - `createDeliveryRecorder` (src/init.ts:1943).
  - `reconcileMcpForConfig` is imported dynamically (src/init.ts:397).
  - `createProjectToolRoots` runs after the config is saved (src/init.ts:2984-2985).
- Config-file helpers, read (`src/init.ts:27-200`): `adoptAgentTool` (27-47) sets `ai.tool` from `--agent` in the install's own config, only when neither that config nor the machine's member settings already set one. `settleModeSwitch` (49-70) sets the learnings queue aside and drops search indexes when the queue owner changes, then saves; a busy queue lock exits 1. `mayRewriteConfig` (72-89) returns true for `--force`, returns false with a warning when no one is at a terminal, and otherwise asks. `moveConfigAside` (102-116) renames the config to `config.yaml.previous`, or to the next free `.previous.N`. `loadConfigSetAside` (118-125) reads the latest set-aside file. `readConfigFile` (127-151) returns null when schema parsing fails. `salvageConfigFile` (153-196) validates key by key, returns null for a non-mapping or a file without `repo.remote`, and lists each dropped key (`src/init.ts:178`).
- Helpers read between `src/init.ts:260` and `src/init.ts:1560`: `validAgentIds` (260-266); `validateGitInitAgentIds` (275-292), which logs unknown `--agent` ids and returns false; `warnAboutUncheckedHttpAgentIds` (294-313). `recordToolRoots` (315-366): a blank relocation variable clears the recorded root; a root outside the home directory keeps the recorded one when that is still valid, else it is recorded with a sessions-only warning; other rejections are warned and not recorded. `releasePreviousToolRoots` (368-425): when the settings path moves, it removes teamai hooks from the old settings file (`src/init.ts:391`); for user scope it removes teamai MCP servers from the previous root (`reconcileMcpForConfig` with `removeAll`) and releases Claude model config; leftover files are warned about, not removed. `releasePreviousInstanceHomes` (427-445) removes hooks from the previous home and each earlier one, keeping the records (`src/init.ts:436`). `parseRoleSelection` (457-474) accepts comma-separated numbers and throws when one is out of range. `promptForRoleProfile` (485-573): when the team assigns roles in the assignments file, `--role` throws and the member gets shared resources only; an unknown `--role` id throws; one role is auto-selected; several roles with no terminal throw and ask for `--role`; a blank primary answer raises `NoRoleSelectedError`. `dedupeIds` (575-580) keeps first occurrences. `resolveProjectsForInit` (672-725): `--project` goes to `resolveActiveProjects`; otherwise it prompts, a blank answer returns no projects with a `teamai projects set` hint, and an invalid selection throws. `resolveInitRepo` (795-813) throws when the positional and `--repo` values differ. `resolveInitProvider` (815-831) throws on an unknown name. `selectInitProvider` (833-856) throws for `--provider gitlab` on an unconfigured host (`src/init.ts:841-846`). `newTeamConfigProvider` (858-872) throws for `--provider git` when the host is an unconfigured self-hosted GitLab. `resolveInitContext` (874-899): the workspace root comes from `resolveAnchors` unless `--scope user`; an existing config is loaded in dry-run when the directory is inside a repository, and a plain folder inside a repository that has its own config throws. `isInsideGitRepo` (918-931) walks up looking for a `.git` entry.
- Self-mode gitignore: `migrateSelfModeGitignoreContent` (1369-1422) drops a bare `env` line and inserts ignore entries that older files lack (`env.local`, `teamai.lock`, `learnings-wt/`, `usage.jsonl.*`, `config.yaml.*.tmp`, `managed-hooks.json`, among others). `migrateSelfModeGitignore` (1424-1456) rewrites `.teamai/.gitignore` atomically and never commits it; it is called from `refreshTeamRepo` (`src/pull.ts:207`) and from the push path (`src/push.ts:1383`). `resolveSelfModeSelection` (1458-1488) expands Auto to the detected tools, or to `claude` when none is detected. `promptForSelfModeAgents` (1490-1563): an explicit `--agent` wins; `--silent`, `--force` or no TTY mirrors the tools installed under HOME; otherwise it asks.
- `reconcileHooksForInit` (1196-1240): a reconcile throw logs an error, sets exit code 1 and skips the rule and instruction checks; its `finally` always runs `trustCodexForScope` with force. Unapplied hooks are a warning, instruction-channel problems are warnings, and rule-channel notes are info lines. `runInitScript` (1242-1257): skipped on a dry run; runs `runTeamScript` for `preInit` or `postInit`; calls `syncMcpAfterPostInit` only when `syncMcp` is set and the script status is `ran`. How a failing script is judged is decided in `team-scripts.ts`, which was not read.
- Step 3 clone internals (`src/init.ts:2276-2587`, read through the existing-clone branch and the clone path): an existing clone whose remote differs needs `--force` or a confirmation, and a refusal exits 1. A replaced clone with a dirty owned checkout is renamed to `<path>.previous[.N]` and `git worktree repair` runs there; a failed repair throws. Otherwise the owned worktrees are retired and the clone removed. Reuse runs `pullRepoFastForward`; a failure exits 1 and leaves the clone unchanged. A non-git path is removed and cloned again. When the repo is missing, the organisation is checked, then a confirmation creates it (`[Y/n]`); `OrganizationNotFoundError` and `RepoCreatePermissionError` print web-UI guidance and exit 1; "already exists" retries the clone; an empty remote is initialised with `initRepo`. A self-mode team repo is removed when this run cloned it, and the run exits 1.
- The file is 3,072 lines. Read: the entries above, `init(options)` through Step 7.5 (`src/init.ts:2073-3072`), `initHttp`, `initSelfMode` by its writes and exits, and the helpers listed in the bullets above. Not read: the body of `initSelfMode` beyond its writes (`src/init.ts:1565-2047`), `guideWebCreation` (2048), `isSelfModeTeam` (2065), the body of `initHttp` beyond its opening and cited writes, the `readWorkspaceChildren` and `trustCodexForScope` bodies (other modules), and the Step 3 `provider` internals (other modules).

## install-prefix.ts

- `prefixFromEntryPath(entry, posix)` looks for the last `node_modules` segment of the entry path (src/install-prefix.ts:18-19). It returns `null` when there is none, or when the segment is at the very start (src/install-prefix.ts:21).
- On POSIX, a `lib` parent counts as a global layout. The prefix is accepted only when `<prefix>/lib/node_modules/<package>` exists (src/install-prefix.ts:27-32); the result is `global: true` with `prefix` the slice above `lib`. A `lib` parent that fails this check returns `null`, and the flat layout is not tried.
- For any other root, the flat layout `<root>/node_modules/<package>` is checked (src/install-prefix.ts:37-39); the result is `prefix: <root>` with `global: !posix`. The package name comes from `getCurrentPackageName()` (src/install-prefix.ts:23).
- `isVoltaPackageImage(filePath, voltaHome)` defaults `voltaHome` to `VOLTA_HOME` (src/install-prefix.ts:50). It compares the resolved path against `<voltaHome>/tools/image/packages` (src/install-prefix.ts:52-53). The home comparison folds case on Windows only (src/install-prefix.ts:54). The default regex `VOLTA_PACKAGE_IMAGE` (src/install-prefix.ts:43, case-insensitive on every platform) is tested after the home check whether or not a Volta home is set (src/install-prefix.ts:61), so a path under `~/.volta/tools/image/packages` counts as a Volta image even when `VOLTA_HOME` points elsewhere.
- Callers: `installations.ts` calls both functions in `describeInstallation` (src/installations.ts:89-90).

## installations.ts

- The inventory file is `<teamai home>/installations.json` (src/installations.ts:44-45). `RESEEN_EVERY_MS` is one hour (src/installations.ts:42).
- `readInstallations` returns `[]` on any read or parse error (src/installations.ts:58, :65-66). Records that fail the schema are dropped one by one (src/installations.ts:60-64).
- `writeInstallations` creates the home directory (src/installations.ts:78). It writes `<target>.<pid>.tmp` with mode `0o600` (src/installations.ts:81, :83), then renames it over the target (src/installations.ts:84). The payload is `{ version: 1, installations }` (src/installations.ts:83).
- `registersRunningInstallation` returns `false` for no arguments or `--dry-run` (src/installations.ts:123). It returns `false` for `--help`, `-h`, `--version` or `-V` (src/installations.ts:125). It returns `false` when the first non-flag argument is `uninstall` (src/installations.ts:127).
- `describeInstallation` sets `managedByVolta` from the entry path or from the prefix (src/installations.ts:89-90).
- The record is refreshed from `getCurrentVersion()` and the current entry path, and the inventory is read and then rewritten (src/installations.ts:146-148).
- Callers: the CLI entry checks `registersRunningInstallation(args)` and then calls `registerRunningInstallation()` (src/index.ts:2722-2724).

## instruction-targets.ts

- `deliversInstructionsByHook(tool, scope)` is true when the tool has run-time blocks (src/instruction-targets.ts:140-142). Its callers are `hook-handlers.ts`, `local-agent.ts`, `cursor-user-rules.ts`, `doctor-delivery.ts` and `pull.ts`.
- `instructionHookText(blocks, recall)` joins the culture, CLAUDE.md and the recall block into the hook text: `recall` picks `blocks.recall` when true and `blocks.directRecall` when false, a null or empty block is dropped, and the rest are joined with a blank line (src/instruction-targets.ts:155-160).
- `HEADERS` (`src/instruction-targets.ts:48-53`) holds the frontmatter that opens a rule file for each block kind: `always-apply` (`alwaysApply: true`), `apply-to-all` (`applyTo: "**"`), `trigger-always-on` (`trigger: always_on`) and `inclusion-always` (`inclusion: always`). A place's `header` key selects one (src/instruction-targets.ts:414), and `KNOWN_HEADERS` (src/instruction-targets.ts:774) lists all four for cleanup.
- `hookLimitProblem(hook, text)` (src/instruction-targets.ts:193-200) returns null when the hook has no `limit` or the text fits it. Otherwise it returns the message that the tool skips the team instructions, with their length and the limit. It advises shortening `culture.md` or the `claudemd/` files, or running `teamai recall disable`. It also says teamai neither cuts the text nor writes it to AGENTS.md.

- `InstructionTarget` holds an absolute `path`, the `tools` that read it, and `recall`, which is true when every reading tool has the `teamai-recall` subagent (src/instruction-targets.ts:91-96).
- `resolveInstructionTargets(teamConfig, localConfig)` (defined at src/instruction-targets.ts:418) builds the install from the two configs (src/instruction-targets.ts:422) and fills a `Map` of targets (src/instruction-targets.ts:423). For each tool in the known list and the install's tool paths, it asks `locate(tool, 'blocks', install)` (src/instruction-targets.ts:431-433). A tool the team maps is skipped when `toolPaths` has no entry, and an excluded agent keeps its file in use without writing it (src/instruction-targets.ts:438-448). A tool whose gates are not all met is skipped (src/instruction-targets.ts:450). A `run-time` channel adds a hook entry, and a `files` channel adds the file as a target with `recall` set only when every reading tool has the subagent (src/instruction-targets.ts:452-465). The retired files not current and not in use are returned as stale (src/instruction-targets.ts:478). For user scope with an OpenCode target, `opencodeFallback` names Claude's `CLAUDE.md` when Claude's blocks are there and OpenCode's `AGENTS.md` does not exist (src/instruction-targets.ts:479-493).
- `holdsOnlyInstructionBlocks(file)` is true when the file holds a teamai block and, after the known stale blocks are removed, nothing else. It is false when the file has no teamai block or a block is malformed (src/instruction-targets.ts:679-690).
- `instructionHookChannelInstallable` maps `omp` and `pi` to their generated hook files, `teamai-hooks.ts` under the OMP or Pi adapter directory (src/instruction-targets.ts:343-346). The file must be absent or have its hooks installed (src/instruction-targets.ts:348). `hermes` is installable when it owns the instructions plugin and that plugin is not disabled (src/instruction-targets.ts:351-355). Every other tool is installable (src/instruction-targets.ts:358).
- `unreadableRulesFileMessage(tool, gate)` reads the gate's file as JSON5 (src/instruction-targets.ts:404). When the file does not parse, the message includes the parse error (src/instruction-targets.ts:405).
- Direct callers of `resolveInstructionTargets` (non-test): `recall-toggle.ts` (src/recall-toggle.ts:104), `teamai-only-files.ts` (src/teamai-only-files.ts:81), `local-agent.ts` (src/local-agent.ts:4564 and :4635), `doctor-delivery.ts` (src/doctor-delivery.ts:2997), `uninstall.ts` (src/uninstall.ts:1560) and `pull.ts` (src/pull.ts:3553 and :4847). Inside this file it is called at :367 and :502.
- `instructionChannelProblems` (src/instruction-targets.ts:366) calls it at :367. `init.ts` (src/init.ts:1222-1224) and `pull.ts` (src/pull.ts:4888-4890) reach it only through `instructionChannelProblems`.
- `InstructionTargets` (src/instruction-targets.ts:111-124) is what `resolveInstructionTargets` returns: `targets`, the installed `hooks`, the `stale` files to retire, and the OpenCode `opencodeFallback` with its `opencodeFallbackStale` flag.
- `InstructionHook` (src/instruction-targets.ts:102-109) is an installed, non-excluded tool that gets its blocks from a session hook: its `probe`, `recall`, and `limit` when the channel has one.
- `InstructionBlocks` (src/instruction-targets.ts:130-137) holds the block text per field; `null` removes a block, and an absent field leaves it as it is.
- `nativeProjectInstructions(tool, projectRoot)` (src/instruction-targets.ts:163-169) reads `AGENTS.override.md` for Codex or `.omp/AGENTS.md` for omp when that file exists, then `AGENTS.md`; it returns `''` when none exists.
- `instructionHookTextFor(teamConfig, localConfig, tool)` (src/instruction-targets.ts:172) is the text a session hook adds for `tool`, resolved for the member, project and scope in `localConfig`.
- `channelReadiness(tool, probe, context?)` (src/instruction-targets.ts:208) returns `{ ready, fix }`: whether the tool runs the blocks as this build writes them and, if not, what to do.
- `instructionTargetOf(place, recall)` (src/instruction-targets.ts:413) builds the `InstructionTarget` for a file place; `recall` defaults to false.
- `retiredFilesOfReached(teamConfig, localConfig, reached)` (src/instruction-targets.ts:497-523) returns the stale files whose every writer is in `reached`, so a file is retired only after each tool that wrote it has its replacement.
- `registerOpencodeContext(teamConfig, localConfig, resolved, dryRun, files)` (src/instruction-targets.ts:533-539) lists teamai's OpenCode instruction file in OpenCode's `instructions` while it holds teamai's blocks, and drops that entry once the file is gone. With `dryRun` it returns what it would do.
- `InstructionFileChange` (src/instruction-targets.ts:614-619) is one file a plan changes: `content: null` deletes it, and `kind` is `write` or `cleanup`.
- `InstructionPlan` (src/instruction-targets.ts:621-625) holds the `changes`, the `warnings`, and each file's `status` (`current`, `planned` or `blocked`).
- `InstructionFileResult` (src/instruction-targets.ts:627-630) is one file's outcome: `current`, `written`, `removed`, `would-write`, `would-remove`, `blocked` or `failed`.
- `holdsInstructionBlocks(file)` (src/instruction-targets.ts:672-676) is true when the file holds teamai's blocks; a same-named file teamai did not write does not count.
- `clearInstructionFile(file, starts?, owned?)` (src/instruction-targets.ts:783-788) removes teamai's blocks and returns `{ changed, warnings }`. A file teamai owns goes once its blocks are gone; another file goes only when nothing else was in it and git does not track it.
- `applyInstructionPlan(plan, { dryRun })` (src/instruction-targets.ts:873-876) writes the plan, or with `dryRun` only describes it. A file that fails is left as it was, and the others go on.
- `editBlock(content, [start, end], block)` (private, src/instruction-targets.ts:639-656) sets or removes one marker-delimited block. It returns `{ malformed: true }` and leaves the content unedited unless each marker appears exactly once, with the start before the end (:653). `planFile` (src/instruction-targets.ts:716, :743-747) turns that into a warning and returns null, so the file stays unchanged.
- The file is 906 lines. Only the lines above were traced.

## iwiki-dual.ts

- `MAX_CONTENT_PER_PAGE = 5000` is how much of each page the AI tool is shown (src/iwiki-dual.ts:18-19).
- `buildDualContext(docs)` joins each page as `=== <docid> ===` followed by its content cut to 5000 characters (src/iwiki-dual.ts:38-40).
- The three sections are `business-api`, `external-knowledge` and `glossary` (src/iwiki-dual.ts:28). The AI reply is parsed with a schema that treats a non-text section as absent (src/iwiki-dual.ts:31-35).
- `writeSections(flags)` returns early with a warning when the upstream step reported a failure (src/iwiki-dual.ts:159-163). It skips all sections when the reply is not the expected JSON (src/iwiki-dual.ts:168-173).
- With `review` set, each non-empty section is appended to the pending-review queue as a `codebase-section` target (src/iwiki-dual.ts:177-190). Without it, the function creates the sections directory (src/iwiki-dual.ts:199) and reads or builds `external-knowledge.md` (src/iwiki-dual.ts:200-201). It writes the file when at least one section was updated (src/iwiki-dual.ts:215-216).
- Lines 21-25 hold Chinese section titles, the same English-only breach noted in `graph-aggregate.ts`.
- Callers: `import-iwiki.ts` calls `buildDualContext` for the dual context (src/import-iwiki.ts:160).

## kiro-hooks.ts
- `buildKiroHooks()` returns the built-in Kiro hooks JSON, including the `teamai-session-start` hook, whatever the team declares (src/kiro-hooks.ts:78-82).

- `reconcileKiroTeamHooks` removes the team file when the team declares no hooks for Kiro, which is a no-op when the file is missing (src/kiro-hooks.ts:65-75).
- **Callers of `ownsKiroHooks`:** `src/uninstall.ts:631`. Inside the module it is called by `injectKiroHooks` (src/kiro-hooks.ts:150) and by `removeKiroHooks` (src/kiro-hooks.ts:189).

- `ownsKiroHooks()` (src/kiro-hooks.ts:85-98) is true when the Kiro hook file holds a hook whose command includes `hook-dispatch session-start --tool kiro`. It is false when the file is missing or cannot be parsed.

- Two files, both under `hookAdapterDir('kiro-hooks')`: `teamai.json` is teamai's own hook file (src/kiro-hooks.ts:26-27), and `teamai-team.json` is the team-hook bridge (src/kiro-hooks.ts:34-35).
- `reconcileKiroTeamHooks` throws when the team-hook file exists and is not owned by teamai, and asks the member to move it aside (src/kiro-hooks.ts:68-69). It removes the file when the team declares no hooks for Kiro (src/kiro-hooks.ts:72-74). Otherwise it writes the built entries with `writeIfChanged` (src/kiro-hooks.ts:75).
- `injectKiroHooks` does nothing when `~/.kiro` does not exist (src/kiro-hooks.ts:147-148). It throws when `teamai.json` exists and is not owned by teamai (src/kiro-hooks.ts:150-151).
- The session-start entry has a 30-second timeout (src/kiro-hooks.ts:81).
- Callers: the hook reconcile switch calls `reconcileKiroTeamHooks` for the `kiro-hooks` case (src/hooks.ts:3400-3401), and `injectKiroHooks` calls it after it writes the hook file (src/kiro-hooks.ts:185).

## known-agents.ts

- `SELF_MODE_AGENT_CHOICES` is the ordered list the self-mode picker offers (src/known-agents.ts:27). Its lint suppression comment says it is the display order (src/known-agents.ts:26).
- `normalizeAgentList` takes a string or a string array, splits each entry on commas, trims it, and drops blank and repeated ids, keeping the first-seen order (src/known-agents.ts:38-56). An undefined value gives `[]` (src/known-agents.ts:39), and so does an empty one. It refuses no input: each element is converted with `String()` before the split (src/known-agents.ts:45).
- `KNOWN_AGENTS` is the registry array (src/known-agents.ts:87). Each entry is a `KnownAgent` with `id`, `displayName`, `category` and a `skillsPath` relative to HOME. The first entry is `claude` with `.claude/skills` (src/known-agents.ts:89), and the last is the central `agents` entry with `.agents/skills` (src/known-agents.ts:138). `category` is an `AgentCategory` (src/known-agents.ts:69), one of `coding`, `lobster` or `central`.
- Callers: `init.ts` uses `SELF_MODE_AGENT_CHOICES` to map a picked index to a tool (src/init.ts:1472), and `KNOWN_AGENTS` to list known agent ids (src/init.ts:263) and to look up metadata (src/init.ts:1511).
- `seedSelfModeToolDirs(localConfig, teamConfig)` (src/known-agents.ts:187) seeds the tool folders of enabled agents. Outside self mode it skips built-in tools and seeds only custom agents (src/known-agents.ts:217). Non-self project scope also seeds the HOME hook root when it differs from the base dir, so a custom agent's session-start hook is not skipped (src/known-agents.ts:191-206). An explicitly disabled agent is never seeded (src/known-agents.ts:209-210). It returns the ids it ensured (src/known-agents.ts:232).
- `detectHomeInstalledAgents(candidateIds)` reports an agent as installed when its tool root exists under the home directory, or when its relocated root (`CLAUDE_CONFIG_DIR`, `CODEX_HOME` and similar) exists at the path that variable gives, wherever it points. Only the default root is looked up under the home directory. Copilot is checked through `toolHome` (src/known-agents.ts:328-358).
- `getEffectiveAgents(teamConfig, localConfig)` starts from `KNOWN_AGENTS` and merges the team's skills paths. A team-declared id that is known keeps its entry, and an unknown one is added with its id as the name and category `coding` (src/known-agents.ts:360-386).
- `detectInstalledAgents(localConfig, teamConfig, host)` (src/known-agents.ts:400) returns every effective agent as a `ResolvedAgent`. An id that is a registered tool gets its skills directory from `locate`, and `installed` from `isInstalledFor`, when `locate` gives an own directory. Otherwise, and for any id that is not a registered tool, it uses the base (HOME for user scope, the project root otherwise) joined to its `skillsPath`, and counts as installed when its gate root exists (src/known-agents.ts:415-428). Callers: `status.ts:646`, `agent-skills.ts:222`, `skill-cmd.ts:104`.
- `ResolvedAgent` (src/known-agents.ts:141) extends `KnownAgent` with `absoluteSkillsPath`, `installed`, and `fromTeamConfig`, which is true when the team's toolPaths sets a skills path for the id (src/known-agents.ts:404-408, :427).

## launch-context.ts

- **`RunModeSchema`** (`src/launch-context.ts:24`): the zod enum of `RUN_MODES`.
- **`RunModeSource`** (`src/launch-context.ts:32`): where a run mode came from: `TEAMAI_MODE` naming it, `CI` being set, or neither (`default`).
- **`ExplainedRunMode`** (`src/launch-context.ts:35`): a run mode with its source. When `TEAMAI_MODE` named no mode, it also carries the value that was ignored.
- **`LAUNCHED_BY_ENV`** (`src/launch-context.ts:109`): the variable `TEAMAI_LAUNCHED_BY` that names who launched a tool's session.
- **`SessionRunSchema`** (`src/launch-context.ts:125`): the zod object `{ runMode, launchedBy? }` for the mode a session runs in and who launched it, when teamai did. Records written before this carry neither.
- **`readSessionRun`** (`src/launch-context.ts:150`): the parser for the `SessionRun` that the foreground dispatcher forwards in a payload. Returns `undefined` when it forwarded none.
- **`LaunchedBy`** (`src/launch-context.ts:156`): who launched a tool's session, as `TEAMAI_LAUNCHED_BY` carries it: `workflow` for a step, `confined` for a run confined to a directory, or `answer` for the module whose AI call started it.
- **`readLaunch`** (`src/launch-context.ts:193`): the parser for the launch variables, from the environment or a forwarded payload. Returns `undefined` when one of its variables is missing.
- **`workflowLaunch(config, tool)`** (`src/launch-context.ts:196`): the launch of `tool` for a workflow step, in the checkout that `config`'s pulls deliver into. Returns `undefined` when the scope has none.
- **`launchHoldsCheckout(config, launch)`** (`src/launch-context.ts:210`): returns `true` when the checkout the tool was launched in holds one complete team delivery for that tool, so the tool's pull cannot move the step's files (`:204-208`). Its caller is `src/hook-handlers.ts:341`, which imports it at `:338`.

- `RUN_MODE_ENV` is `TEAMAI_MODE` (src/launch-context.ts:27). `RUN_MODES` is `attended` and `unattended` (src/launch-context.ts:20), and `RunMode` (`:22`) is the type of those two values.
- `explainRunMode(env)` takes a valid `TEAMAI_MODE` first (src/launch-context.ts:44-46). Otherwise it picks `unattended` when `CI` is set, and `attended` when it is not (src/launch-context.ts:48-50). An invalid non-empty `TEAMAI_MODE` is kept as `ignored` (src/launch-context.ts:47, :52).
- `resolveRunMode` writes one warning to stderr the first time an invalid `TEAMAI_MODE` is ignored (src/launch-context.ts:69-71). A module-level flag stops a second warning (src/launch-context.ts:70).
- `agreedRunMode` returns the mode only when all the given modes are the same and defined (src/launch-context.ts:58-62).
- Callers: `doctor.ts` calls `explainRunMode(process.env)` (src/doctor.ts:1192), and `dashboard/session-sharing.ts` passes its `env` (src/dashboard/session-sharing.ts:157).
- `resolveRunMode` is often called with `process.env` (e.g. src/workflow-drive.ts:22). `src/workflow/conformance-interpreter.ts:299` passes `{ ...process.env, ...env }`.

## launch-registry.ts

- `toolCommandEnv(name, { kind: 'delivered', ... })` returns `{ kind: 'home_gone', message }` instead of an env when the home a record names (`at.recorded`) no longer exists. The message says teamai did not start the tool there, and tells the member to point the variable at the tool's home and re-run `teamai init`, or to clear the record (`src/launch-registry.ts:189-194`). A home no record names is not blocked: the env is returned with that directory even when it is missing (`src/launch-registry.ts:197`).
- Names not described above: `LaunchAdapterId`, the keys of `LAUNCH_ADAPTERS` (`src/launch-registry.ts:30`); `ToolWith<P>`, the tools whose adapter builds profile `P` (`:81`); `LAUNCH_TOOLS`, the tools a workflow step runs, in `LAUNCH_ORDER` (`:88`); `LaunchTool`, which is `ToolWith<'step'>` (`:90`); `isLaunchTool(value)`, its type guard (`:92`); `LaunchTarget`, a tool name's launch: the shipped `tool`, the `name` its report is credited to, and an optional `instance` (`:101-105`); `launchTargetOf(name)`, the launch a name names, or undefined when it names no tool or one that runs no workflow step (`:108`); `deliveredHomeVariableOf(tool)`, the home variable of a delivered tool, or undefined when its command keeps the shell's variables (`:135`); `ToolCommandEnv`, the home variables set on a command, by name (`:142`); `ToolCommandHome`, the home a command starts in: `delivered` or `at` (`:149-151`); `DeliveredToolCommandEnv`, `ready` with the env or `home_gone` with a message (`:209-211`); `launchExecutableOf(target)`, where the command that starts the target is installed, or null: an instance's command is resolved on PATH only, as a bare name (`resolvePathCommand`, `packages/shared/src/cli-path.ts:152-156`), and a target without one resolves its tool's executable through `resolveCliPath` (`src/launch-registry.ts:244-247`; `packages/shared/src/cli-path.ts:132-137`); `CONFINED_TOOLS`, the tools that run confined to one directory, in `LAUNCH_ORDER` (`:251`); `ConfinedTool`, which is `ToolWith<'confined'>` (`:253`).

- `LAUNCH_ORDER` is the priority list of launchable tools, the order in which an AI call takes the first one on PATH (src/launch-registry.ts:39-45). The comment at src/launch-registry.ts:40-42 explains where OpenCode sits.
- `launchAdapterOf(tool)` reads the tool's `launch` facet and returns the matching entry of `LAUNCH_ADAPTERS` (src/launch-registry.ts:54-56).
- `executableOf(tool)` returns the adapter's `executable`, or the tool id when none is set (src/launch-registry.ts:59-62).
- `executablesOf(tool)` returns `[tool]` for a tool outside `LAUNCH_ORDER` (src/launch-registry.ts:70-72). Otherwise it returns the candidates from its adapter (src/launch-registry.ts:73).
- The `LAUNCH_ADAPTERS` table, the tool facets and the `toolsWith` filter are declared in this file (src/launch-registry.ts:13, :84).
- Callers: `executablesOf` is called by `codex-trust.ts` (src/codex-trust.ts:115, :117). `executableOf` is called by `workflow/runtimes/tool-caller.ts` (src/workflow/runtimes/tool-caller.ts:134, :155). `session-flow/adapters/index.ts` imports `executablesOf` (src/session-flow/adapters/index.ts:15). Its adapter puts the accepted command of an instance that extends a tool in front of `executablesOf(tool)` (src/session-flow/adapters/index.ts:120-123).

## lint-resource-graph.ts

- **Callers of `memberScopeGraphs`:** `viz.ts:506` (in `computeRelationStats`), and `lintResourceGraph` in the same module (src/lint-resource-graph.ts:296). The `codebase --lint` command reaches it through `lintResourceGraph`, not directly: `lintResourceGraphForMember` (`src/codebase-cmd.ts:349-353`) calls it, from the lint paths at `:303` and `:323`.

- `computeLintResourceGraph(scopes)` builds its relation maps in memory: `ordered` keyed by the ordered triple, and `unresolved` (src/lint-resource-graph.ts:60-65). It does no file I/O itself. A declared target is unresolved when the `targetExists` callback does not find it (src/lint-resource-graph.ts:82-89); each scope's callback is `scopeTargetExists`, which checks the team clone and the learning roots on disk (src/lint-resource-graph.ts:167-174). The result has `resourceCount`, `relationCount`, `withoutRelation` and `unresolved` (src/lint-resource-graph.ts:158-164).
- `memberScopeGraphs` loads each member's scope with `dryRun` defaulting to `true` (src/lint-resource-graph.ts:211-212).
- Callers: `viz.ts` calls `computeLintResourceGraph` with the member graphs (src/viz.ts:509) and with a single scope (src/viz.ts:527).

## local-agent.ts

- `resolveRoute(config, name)` (src/local-agent.ts:613-618) uses the `config.routes` override for that name when it is not blank, and `DEFAULT_ROUTES[name]` otherwise.

- The config file is `config.json` under the local-agent home (src/local-agent.ts:152, :541-542).
- `loadLocalAgentConfig(options)` reads that file (src/local-agent.ts:1035). A file with `disabled: true` returns `null`, so a removed source does not reconnect through legacy config or environment (src/local-agent.ts:1037-1038). Stored legacy group bindings are cleared on load (src/local-agent.ts:1043).
- Fetch timeouts: 15 seconds by default (src/local-agent.ts:164), and 3 seconds inside a foreground hook (src/local-agent.ts:175). The comment at src/local-agent.ts:166-174 gives the reason.
- A command run by the local agent that exceeds its time limit fails with `command timed out after <ms>ms` (src/local-agent.ts:1699).
- `tokenForAgent(config, tool)` uses the per-agent token for the tool, and falls back to the shared token (src/local-agent.ts:1451-1452).
- `runPluginReconcileWorker` does nothing unless the config loads (src/local-agent.ts:1985). It takes the local-agent lifecycle lock with a 30 second wait (src/local-agent.ts:1988).
- Callers from this file: `reconcilePlugins` (src/local-agent.ts:1941) and `noticeGitExclude` (src/local-agent.ts:4256). The file is 9,361 lines. The sections above and the bullets below were read; the rest was not.
- `writeTokenFile` (`src/local-agent.ts:6854`) writes the token file with mode `0600` and sets that mode again (`src/local-agent.ts:6855-6856`).
- `teardownLocalAgentPlugins` (`src/local-agent.ts:7320-7327`) loads the config and tears down its plugin state. A failure is logged as a warning and does not throw.
- `removeAllAgentHooks` (`src/local-agent.ts:7339`) removes each HTTP-source hook recorded in the agent-hook manifest. A hook that cannot be removed keeps its record, and the call returns the slug and tool of each one left (`src/local-agent.ts:7339-7356`).
- `removeLocalAgentHttp` (`src/local-agent.ts:7364-7367`) calls `shutdownLocalAgentHttp` with `teamai source remove-http` and logs when nothing was configured.
- `shutdownLocalAgentHttp` (`src/local-agent.ts:7383-7396`) returns `none` when there is no config and no disabled-source leftovers (`src/local-agent.ts:7384`). It takes the local-agent lifecycle lock, waiting 30 seconds (`src/local-agent.ts:7388-7391`). When the lock is still held it sets exit code 1 and returns `locked`, with the retry command in its message (`src/local-agent.ts:7392-7396`).
- `reportAndSyncLocalAgent` (`src/local-agent.ts:6479-6493`) returns false when no config loads or the HTTP source lock is not acquired, and releases the lock in `finally`. `syncLocalAgent` (`src/local-agent.ts:6495`): a workspace without an enrollment entry gets only the unenrolled notice; a `session_start` or `prompt_submit` event runs the bind-prompt step. The report POST (`src/local-agent.ts:6575`) is skipped in the CloudStudio sandbox unless `TEAMAI_ALLOW_SANDBOX_REPORT=1`; the sync POST (`src/local-agent.ts:6594`) always runs. Plugin reconcile, binding prune and tool stamp run only when the report is not skipped. Commands prefer `cmds` and fall back to `commands` when `cmds` is absent or empty.
- `pullLocalAgentForCwd` (`src/local-agent.ts:7198-7206`) wraps `reportAndSyncLocalAgent` with the defaults tool `workbuddy` and status `running`.
- `bindCurrentProject` (`src/local-agent.ts:7685-7721`): `--skip` writes a `__skipped__` binding for the whole project; without a config it throws `Local agent not initialized. Run \`teamai init --http\` first.`; otherwise a workspace with no binding and no inherited worktree binding is recorded as pending (`PENDING_BINDING_NAME`), then `bindWorkspaceToProject` runs, and no binding logs `No project bound.`.
- `reconcileOpenclawModels` (`src/local-agent.ts:9092-9137`), `reconcileHermesModels` (`src/local-agent.ts:9139-9184`) and `reconcileDshModels` (`src/local-agent.ts:9186`) share one shape. `checkModels` (`src/local-agent.ts:7782-7798`) rejects the reserved ids `__proto__`, `prototype` and `constructor`, and requires one proxy URL and API key across a delivery. An empty delivery without a full snapshot returns the previous record. The targets are the files the previous record names for this agent, plus the current config path: `resolveOpenclawConfigPath` for OpenClaw, `<root>/config.yaml` for Hermes, and `dshHomeOverride` (`src/local-agent.ts:8545`) for DSH. Each plan is applied through `commitWrites` (`src/local-agent.ts:7880-7902`): writes are atomic and private files get mode 0600; a null `next` removes the file; on failure the applied writes are restored, and the error names any file that could not be restored.
- Not read: the other exports, such as `reportAndSyncFromHook` (6813), `describeLocalAgent` (7219), `initLocalAgentHttp` (7006), `prepareLocalAgentHttpEndpointReplacement` (7034), `syncLocalAgentGitExclude` (4196), `scanDeliveredModels` (9261), and the rest of the 9,361-line file.

- `LocalAgentConfig` (src/local-agent.ts:217): the local-agent config interface that the functions below take.
- `RouteName` (src/local-agent.ts:260): the union of the keys of `DEFAULT_ROUTES`.
- `ModelDeliveryCommit` (src/local-agent.ts:346): the type of a callback that commits one `ModelDeliveryRecord`.
- `ModelDeliveryRecordSchema` (src/local-agent.ts:390): the zod schema of teamai's record of the model files it wrote; it stores no secret.
- `ModelDeliveryRecord` (src/local-agent.ts:396): the type inferred from `ModelDeliveryRecordSchema`.
- `DeliveredModel` (src/local-agent.ts:398): one delivered model, with `provider`, `model_id`, `name`, `base_url` and `api_key`, and optional `max_tokens`, `context_window` and `input_types`.
- `canRunOpenClawA2aControl` (src/local-agent.ts:1481): true when `canRunA2aControl` allows OpenClaw A2A control for the config.
- `withOpenClawA2aControlLock` (src/local-agent.ts:1486): runs `install` under the local-agent lock. It returns without running `install` when `acquireLocalAgentLock(5_000)` fails, and releases the lock after `install`.
- `canRunHermesA2aControl` (src/local-agent.ts:1496): false when `HERMES_SAFE_MODE` is `1`; otherwise true when `canRunA2aControl` allows Hermes A2A control for the config.
- `claimHermesA2aProfile` (src/local-agent.ts:1501): the first qualifying Gateway hook pins the Hermes profile without rotating its device identity. It returns false when there is no config, when Hermes control cannot run, or when the profile or the lock is not obtained.
- `execPluginCommand` (src/local-agent.ts:1649): runs a plugin command with a timeout, optionally with an A2A device token or a Hermes runtime. It rejects on a non-zero exit, a signal or a timeout.
- `pruneDeadWorkspaceBindings` (src/local-agent.ts:2935): removes the workspace bindings whose path is a user's home directory, or whose directory is confirmed gone (ENOENT), and returns true when it removed any. A transient stat error keeps the binding.
- `stampWorkspaceTool` (src/local-agent.ts:2973): sets the `ideType` of the binding for `currentPath` to the normalized tool. It returns true only when that changes the binding.
- `AgentIdentityPayload` (src/local-agent.ts:3016): the identity fields of a report or sync body: `agent_type`, `local_agent_id` and `machine_id`.
- `ReportPayload` (src/local-agent.ts:3033): the body of a local-agent report.
- `SyncPayload` (src/local-agent.ts:3047): the body of a local-agent sync: the identity fields, `status` and optional `workspaces`.
- `buildAgentIdentityPayload` (src/local-agent.ts:3053): builds the identity fields. `agent_type` comes from the tool argument, the context's tool, or `workbuddy`, and `local_agent_id` from the context.
- `runOpenClawA2aControl` (src/local-agent.ts:3288): runs A2A control for OpenClaw, passing `refreshReport` to `runA2aControl`.
- `runHermesA2aControl` (src/local-agent.ts:3292): the Hermes counterpart of `runOpenClawA2aControl`.
- `buildReportPayload` (src/local-agent.ts:3329): builds a `ReportPayload` from the config and context, reading the manifest first.
- `buildSyncPayload` (src/local-agent.ts:3475): builds a `SyncPayload` from the identity fields and sets `status`, which defaults to `running`.
- `rebuildLocalAgentGitExcludeWithout` (src/local-agent.ts:4283): rebuilds the local-agent git exclude files without the given workspaces. It returns what each file dropped (what it would drop with `dryRun`), or `null` when no local agent is set up on this machine.
- `localAgentInstructionText` (src/local-agent.ts:4418): the local-agent instruction text for a directory and tool. It is empty when the directory has no workspace path or there is no config.
- `localAgentCheckouts` (src/local-agent.ts:4939): the checkout roots of the local agent, from the config's workspace bindings, the model manifest's workspace models and the installed scopes. A checkout adds itself and its worktrees; a workspace that is not a checkout adds itself only when it is outside any git repository.
- `modelFilesBehind` (src/local-agent.ts:4970): the model files that a line of an exclude file names in the checkouts (and `roots`) whose exclude file is `excludeFile`, or `null` when none of those checkouts reads that exclude file. With `withKey`, a file counts when it may hold a key.
- `releaseClaudeModelConfig` (src/local-agent.ts:5237): removes the delivered Claude model config from `claudeRoot`. It does nothing when the manifest has no `claudeEnv`.
- `parseTeamaiCmd` (src/local-agent.ts:5474): tokenizes a `teamai` command string into argv, honouring quotes and without expansion. It throws on an empty string, an unterminated quote, or a first token that is not exactly `teamai`.
- `validateLocalAgentTokenReplacement` (src/local-agent.ts:6984): throws `--replace-token requires --token <key>.` when `replaceToken` is set without a non-blank `token`.
- `LocalAgentSummary` (src/local-agent.ts:7208): the summary of the configured HTTP local-agent bypass that `teamai source list` shows.
- `ModelDeliveryEntry` (src/local-agent.ts:7731): an enterprise model-delivery entry: `provider`, `model_id`, optional `name`, and `source` fixed to `enterprise`.

## locate.ts

- `installOf(team, local)` builds the `Install` from the team's tool paths and the member's local config (src/locate.ts:65). The shared part is the same for every scope. The scope part is `user`, or `project` with a `projectRoot` from `resolveBaseDir`.

- `deliveryPlaceOf(team, local)` returns the scope, the team's tool paths, and the member's tool roots, with `toolRoots` defaulting to `{}` (src/locate.ts:60-61).
- `locate(tool, resource, install, host?)` returns where a tool takes a resource (src/locate.ts:357-358). Outside a walk, it computes the answer on the host (src/locate.ts:358-361). Inside a walk, the answer is memoised per resource, tool and install key (src/locate.ts:362-368). `locateOn` dispatches to the resource's locator (src/locate.ts:371-372). For a project-scope install that keeps knowledge inside, a knowledge resource's place is resolved to its real path and kept only if it stays inside the project (src/locate.ts:374-376, 382-389).
- Callers: `recall-toggle.ts` calls `locate` for the rules and agents directories (src/recall-toggle.ts:36, :54). `doctor-agent-models.ts` calls `deliveryPlaceOf` (src/doctor-agent-models.ts:78, :81).
- `SHARED_AGENT_SKILLS_PATH` is `.agents/skills` (src/locate.ts:312-313): the project directory that Codex reads and Muse writes. A Codex build's shared skills place joins it onto the roots' base (src/locate.ts:1034-1036).

## machine-id.ts

- `deriveInstanceId(agentType, localAgentId)` returns `local-<agentType>-<last six characters of localAgentId>` (src/machine-id.ts:125-127).
- **Callers of `detectMachineId`:** none outside this module. `getMachineId` is its only caller, at src/machine-id.ts:39.

- `getMachineId()` caches its result for the process (src/machine-id.ts:27, :37-41).
- `detectMachineId(platform)` never throws. It tries the platform reader and falls back to `os.hostname()`, then to an empty string (src/machine-id.ts:60-64). A timeout is an error thrown by `execFileSync`, so it takes the same fallback as any other failure (src/machine-id.ts:48-62, 67-75).
- On macOS it runs `ioreg -rd1 -c IOPlatformExpertDevice` with a 3000 ms timeout (src/machine-id.ts:68-71) and reads `IOPlatformUUID` (src/machine-id.ts:73).
- On Windows it runs `reg query HKLM\SOFTWARE\Microsoft\Cryptography /v MachineGuid` with a 3000 ms timeout (src/machine-id.ts:80-84), and reads `MachineGuid` (src/machine-id.ts:86).
- Any other platform, Linux included, reads `/etc/machine-id`, then `/var/lib/dbus/machine-id`, and takes the first non-empty one it can read (src/machine-id.ts:91-103).
- Callers: `local-agent.ts` imports `getMachineId`, `deriveInstanceId` and `deriveLocalAgentId` (src/local-agent.ts:38). It calls `deriveLocalAgentId` at src/local-agent.ts:658, and `deriveInstanceId` at src/local-agent.ts:1797, :1825 and :3208.

## manifest-edit.ts

- `pullLatest(repoPath)` runs `pullRepo` under a spinner (src/manifest-edit.ts:9-14). A `DetachedTeamRepoError` is rethrown (src/manifest-edit.ts:16). Any other pull failure is a warning, and the edit goes on (src/manifest-edit.ts:17).
- `runManifestEdit` (src/manifest-edit.ts:30-66):
  - A dry run, or a self-mode repo, does not pull the team repo. It works in a knowledge worktree or a default-branch preview (src/manifest-edit.ts:43-52).
  - A real edit on a team repo pulls first unless `skipPull` is set (src/manifest-edit.ts:36-38), then runs `fn` on the team repo path.
  - `DirtyPreviewError`, `DetachedTeamRepoError` and `EmptyRepoError` are logged with their message (src/manifest-edit.ts:56-59). Any other error is logged with the label (src/manifest-edit.ts:61). Every failure sets `process.exitCode = 1` (src/manifest-edit.ts:64).
- `pushManifestChange` commits and opens the pull request (src/manifest-edit.ts:68).
- Callers: `projects-cmd.ts` calls `runManifestEdit` (src/projects-cmd.ts:296) and `pushManifestChange` (src/projects-cmd.ts:332).

## manifest-schema.ts

- `isSafeNamespaceSegment` rejects an empty segment (src/manifest-schema.ts:56), an unsafe character (src/manifest-schema.ts:57), a trailing dot or space (src/manifest-schema.ts:58), and a Windows device name (src/manifest-schema.ts:59). It returns a boolean: `true` for a segment that no rule refuses, such as `frontend` (src/manifest-schema.ts:55-60).
- `NAMESPACE_RULE` is the message text (src/manifest-schema.ts:62). `NamespaceSegmentSchema` attaches it to the value that failed, as `<rule>; got <JSON value>` (src/manifest-schema.ts:69-71).
- `readManifestFile(manifestPath, kind)` returns `null` when the file is absent and no link on its path is dangling (src/manifest-schema.ts:247). A dangling link on the path throws, and the message names that link (src/manifest-schema.ts:248).
- `HAND_DECLARED_RESOURCE_TYPES` lists the `resources:` types an admin writes by hand: `env`, `hooks`, `mcp`, `models`, `docs`, `wiki`, `workflows`, `prompts`, `scorers` and `benchmarks` (src/manifest-schema.ts:82-93). The comment says they stay optional because a 0.25.0 or 0.26.0-beta CLI rejects a `resources:` key it does not know (src/manifest-schema.ts:73-81).
- `RESERVED_DOCS_DIR` is `team-codebase` (src/manifest-schema.ts:105).
- `warnUnknownResourceKeys` warns once for each key the owner declares that is not allowed, and lists the known types. It never throws (src/manifest-schema.ts:136-149).
- Callers: `isSafeNamespaceSegment` is called by `push.ts` (src/push.ts:145), `contribute.ts` (src/contribute.ts:52, :409), `namespaced-entries.ts` (src/namespaced-entries.ts:842), the schema itself (src/manifest-schema.ts:69, :172), and also `push-namespaces.ts`, `review-branch.ts`, `resources/resolver.ts`, `resources/agents.ts`, `utils/learnings-roots.ts`, `scorers/cache.ts` and `workflow/cache.ts`. `projects.ts` calls `warnUnknownResourceKeys` with the project resource types (src/projects.ts:110).

## mcp-cmd.ts

- `mcpList` runs `autoDetectInit` with `dryRun: true`, and says the load never persists a migration (src/mcp-cmd.ts:38-39).
- `mcpInject` takes `dryRun` and `force` options (src/mcp-cmd.ts:159-160). `mcpRemove` is at src/mcp-cmd.ts:190.
- Callers: the CLI entry calls `mcpList` (src/index.ts:1212), `mcpInject` (src/index.ts:1223-1224) and `mcpRemove` (src/index.ts:1232-1233).
- `mcpRemove(options)` runs `autoDetectInit`, then reconciles MCP with `removeAll` in the given dry-run mode (src/mcp-cmd.ts:190-196). Outside dry run it releases the git excludes that no longer protect anything (src/mcp-cmd.ts:198-199). If any tool config could not be read or parsed, it logs an error and sets exit code 1 (src/mcp-cmd.ts:204-209). Otherwise it reports success, or `Nothing to remove.` (src/mcp-cmd.ts:211-212).

## mcp-git-exclude.ts

- **Exports not described above:** `GitExclusion` (`src/mcp-git-exclude.ts:127`), the result of excluding a file from git: `excluded` with `added`, `pending`, or `failed` with a `reason` and a `fix`; `mcpExcludePatternPath` (`:213`), which turns one of teamai's patterns into a path from the checkout root by dropping a leading `/` and removing backslash escapes; `removeMcpGitExclude` (`:221`), which removes the given patterns from teamai's block in the exclude file, and the block itself when its last pattern goes.

- `carriesResolvedValue` is true only for a project-scope target without a project key (src/mcp-git-exclude.ts:42). It is true when a team definition named in `names` references a `${VAR}` that the tool does not expand itself (src/mcp-git-exclude.ts:45-47). Caller: `mcp-reconcile.ts` (src/mcp-reconcile.ts:1894).
- `carriesLocalAgentCredential` treats every header, env value, argument, URL, or command line with arguments as a possible credential. Only a bare stdio command is not (src/mcp-git-exclude.ts:50-58).
- `ensureExcludedFromGit(file, options)` calls `ensure` for the MCP owner (src/mcp-git-exclude.ts:147). An `outsideRepo` result is reported as excluded with `added: false` (src/mcp-git-exclude.ts:153-154). An `excluded` or `pending` result is returned unchanged (src/mcp-git-exclude.ts:149-152); `pending` is a dry run that found nothing in the way (src/git-exclude.ts:1063-1065). Any other failure is returned with its reason and fix (src/mcp-git-exclude.ts:155-156), so a path git tracks comes back as `failed`.
- `excludeFromGit(file)` does nothing when the file is missing (src/mcp-git-exclude.ts:165). On failure it logs a warning and does not throw, so the sync that wrote the file goes on (src/mcp-git-exclude.ts:168-172).
- `findMcpGitExcludes(dirs)` groups the exclude files of the repositories that `dirs` are in, with each pattern and the files it protects (src/mcp-git-exclude.ts:176-181).
- The module re-exports `MCP_EXCLUDE_START`, `MCP_EXCLUDE_END` and `updateFileLocked` from `git-exclude.ts` (src/mcp-git-exclude.ts:27).

## mcp-reconcile.ts

- `readDshPatchDoc(file)` (src/mcp-reconcile.ts:963-999, not exported) reads a DSH patch list as the same `servers` view, keyed by each mcp-client instance's `config.serverName`. A missing file gives an empty view. A file that cannot be read, does not parse, or whose top level is not a list gives `null`. A second instance whose `serverName` is already taken makes the whole read return `null`, the same as an unreadable file, rather than keeping one of the two (src/mcp-reconcile.ts:991).

- **`teamMcpRefusal(localConfig, teamConfig, resolved)`** (src/mcp-reconcile.ts:309-311) applies `policyViolation` to the team's MCP sharing settings. A stdio server is refused when its command is not in `sharing.mcp.allowedCommands`; a URL server is refused when its host is not in `sharing.mcp.allowedHosts` (src/mcp-reconcile.ts:294-303). An empty list refuses nothing (src/mcp-reconcile.ts:277, 298). It returns the reason text for a refused server and `null` for a server it lets through (src/mcp-reconcile.ts:305, 308).

- Ownership is recorded in `~/.teamai/managed-mcp.json`, not in a marker inside each entry (src/mcp-reconcile.ts:119). Only keys the manifest claims are rewritten or removed (src/mcp-reconcile.ts:120-121).
- `readManifest` reads that manifest with `readJson` after `expandHome` (src/mcp-reconcile.ts:192-193).
- Placeholder values are resolved from the member's environment. `process.env` is scanned key by key (src/mcp-reconcile.ts:253-256), and a scope-less environment is the fallback (src/mcp-reconcile.ts:253).
- `writeJsonDoc` writes YAML or DSH server entries into the document, then writes the file atomically (src/mcp-reconcile.ts:1016-1019).
- `writeCodexAtomic(file, content)` (src/mcp-reconcile.ts:5035-5048) writes a Codex `config.toml` through a temp file created with mode `0o600`, chmods it to `0o600`, and renames it over the target. A symlink at `file` is resolved first (`symlinkTarget`), so the link stays and its target is written. The code has no platform branch: whether Windows keeps those modes is a question about Node and the OS, which the repository does not answer. Also used at src/local-agent.ts:5969 and :6248.
- `reconcileMcpForConfig(teamConfig, localConfig, options)` is the entry (src/mcp-reconcile.ts:2955-2959). `McpReconcileOptions` is declared at src/mcp-reconcile.ts:124.
- Callers: `env-commands.ts` calls it (src/env-commands.ts:345). `init.ts` imports it dynamically (src/init.ts:397).
- `saveMcpManifest` (`src/mcp-reconcile.ts:1771`) writes the local-MCP ownership file `managed-local-mcp.json` under the data home (`src/mcp-reconcile.ts:1745`, `src/mcp-reconcile.ts:1777`, `src/mcp-reconcile.ts:1793`). It holds `${file}.lock` with 50 attempts 100 ms apart (`src/mcp-reconcile.ts:1784`), and throws `Timed out waiting to update MCP ownership records` when the lock is not taken (`src/mcp-reconcile.ts:1812`).
- `noteManagedMcpHome` (`src/mcp-reconcile.ts:2800`) lists the data home in `managed-mcp-homes.json` under the teamai home (`src/mcp-reconcile.ts:2782`, written at `src/mcp-reconcile.ts:2809`).
- `writeMcpJson` (`src/mcp-reconcile.ts:1202-1203`) writes through `writeJsonKeepingComments`, to the link target when the file is a symlink. `restoreMcpDoc` (`src/mcp-reconcile.ts:1155-1162`) writes the document's raw text back atomically.
- Callers: `env-commands.ts` calls it (src/env-commands.ts:345). `init.ts` imports it dynamically (src/init.ts:397).
- `buildDesiredMcpContext` (`src/mcp-reconcile.ts:1353-1366`): the team env is resolved only for a team that has one (`resolvesTeamEnv`); the context holds the sharing mode, the excluded skill set, the variable table, the declared secrets and `lookPath`.
- `desiredMcpForTarget` (`src/mcp-reconcile.ts:1392-1420`, read through its skip reasons): a server is skipped as `excluded by user`, or when the target format does not support its transport. Each skip entry carries its reason. Declarations that failed keep every installed entry.
- `claimedByOtherTools` (`src/mcp-reconcile.ts:1524-1535`): the server names recorded by other targets that share the file by real path and the same server-key format.
- `judgeUnrecordedMcpEntry` (`src/mcp-reconcile.ts:1551`): only its opening is read, through `renders`, the once-only read of the team MCP history. The verdict order (another tool's, teamai's, else the member's) is taken from the doc comment above it.
- `judgeTeamaiOnlyMcpConfigs` (`src/mcp-reconcile.ts:1953-2000`): project scope only. A Codex file is teamai-only when at least one of its servers is claimed by a record and nothing else remains in the file. The OpenCode V2 file that teamai's plugin feeds is teamai-only when it is mapped to a different file. A JSON file must parse as an object; the handling after line 2000 was not read.
- `protectLocalAgentMcpConfigs` (`src/mcp-reconcile.ts:3121-3138`): each file that may hold a local-agent credential is listed in `.git/info/exclude` (`holds: 'a credential'`) and recorded through `trackResolvedMcpFiles`. A failed record is debug-logged and does not undo the exclusion.
- `localAgentCredentialFiles` (`src/mcp-reconcile.ts:3073-3110`): project scope only, otherwise `[]`. A file with no local-agent records is held when the ledger lists it and it holds entries or does not parse. With records, a file is held when a record marks a server `resolved`, or its entry carries a local-agent credential. Read-only.
- `removeLocalScopeMcpServers` (`src/mcp-reconcile.ts:4613-4615`) runs `removeLocalScopeMcpServersLocked` (`src/mcp-reconcile.ts:4617`) under the MCP lock. It reads `managed-local-mcp.json` under the data home; for each key (`<tool>:local:<project key>`) it calls `leaveLocalScope` without `removeAll`. A file that cannot be cleaned is kept, warned about, and reported in the returned list. The manifest is rewritten only when it held records.
- Not read: the body of `desiredMcpForTarget` beyond its skip reasons, `judgeUnrecordedMcpEntry` beyond its opening (`src/mcp-reconcile.ts:1560` onward), `judgeTeamaiOnlyMcpConfigs` from line 2000, `protectProjectMcpConfigs` beyond its opening (read to 3175), `leaveLocalScope` (`src/mcp-reconcile.ts:4579`), `buildVarTable`, and the rest of the 5,048-line file.

## mcp-resolved-files.ts

- `ResolvedMcpFile` (`src/mcp-resolved-files.ts:24`): one file's entry in the record, with the `tools` that hold its resolved value, an optional `unverified` list of servers teamai may have written, and an optional `tracked` flag, set when git tracked the file under an earlier mapping (`:24-31`).

- **`readResolvedMcpFiles(cfg)`** (`src/mcp-resolved-files.ts:94`): reads the sidecar record and never throws. It returns `{ version: 1, files: {} }` when there is no sidecar, when the file is not JSON or has another shape, or outside project scope (`:95-98`). It keeps `earlierMappingsRead` only when the sidecar sets it (`:103`).
- **`updateResolvedMcpFiles(cfg, edit)`** (`src/mcp-resolved-files.ts:113`): applies `edit` to the record under its lock. It re-reads the record, writes it atomically with mode 0600, and leaves it unchanged when `edit` returns `false`. A file that does not parse is rewritten from empty.
- **`untrackResolvedMcpFiles(cfg, targets)`** (`src/mcp-resolved-files.ts:147`): takes back what `trackResolvedMcpFiles` recorded for a file that the tool was not in fact written to. Its one production caller is `mcp-reconcile.ts:3887`, which turns a thrown error into a message (`src/mcp-reconcile.ts:3882-3887`).
- **`recordUnverifiedMcpServers(cfg, found)`** (`src/mcp-resolved-files.ts:170`): records servers found in a file whose lost record teamai rebuilt, as possibly teamai's. Only for a file already recorded as holding a resolved value.
- **`McpFileObservation`** (`src/mcp-resolved-files.ts:42`): what a command found in a project MCP config, the input to `settleResolvedMcpFiles`.

- `resolvedMcpFilesPath(cfg)` returns `null` unless the scope is `project` and a project root is set; otherwise it returns `managed-mcp-files.json` beside the managed MCP manifest (src/mcp-resolved-files.ts:63-68).- `SidecarSchema` requires `version: 1` and a `files` record, and keeps unknown fields (src/mcp-resolved-files.ts:58). `FileSchema` requires a `tools` string array and allows an optional `unverified` list (src/mcp-resolved-files.ts:57).
- Caller: `local-agent.ts` includes this path in the list of MCP files it handles (src/local-agent.ts:4173-4176).
- `settleResolvedMcpFiles(cfg, observations, options)` (`src/mcp-resolved-files.ts:200`) updates the sidecar from what each tool's MCP file held. A file that every tool finds empty or missing is dropped from the record, unless the record marks it `tracked` (git tracks it) and no observation says git has stopped tracking it. A file that a tool holds gains that tool. For a file another tool now maps, a tool stays on its list while the file holds what teamai may have written for it, and is taken off otherwise. A noted server is dropped once it has left its file. A file that cannot be parsed is left unchanged (`:205-270`).

## member-env.ts
- `memberEnvironmentWithoutScope(dataHomes)` builds the lookup over the given data homes with an empty scope (src/member-env.ts:67-68). Its callers are `src/mcp-reconcile.ts:253`, and `src/env-exec.ts:157`, `:168` and `:177`.
- The lookup returns undefined for a key the member's environment does not define (src/member-env.ts:88-92).
- The lookup also returns undefined when the value's digest is marked as teamai's export (`markedAsExported`, defined at src/env-sh-exports.ts:76), when an `env.sh` file of the data homes exports the same value under the same name (src/member-env.ts:98), when a recorded export digest matches (:99-101), or when the key is a declared secret whose value equals the scope's `env.yaml` value (:103). Otherwise it returns the value (:105).

- The `env.sh` files that teamai may have loaded into the shell are: `<teamai home>/env.sh`, each data home's `env.sh`, and `<teamai home>/projects/<name>/env.sh` for each project partition (src/member-env.ts:31-42). A missing projects directory means no partitions (src/member-env.ts:36-40).
- `memberEnvironment(localConfig, scope, env)` passes the scope's data home to `memberEnvironmentAt`, which reads every `env.sh` listed above (src/member-env.ts:58, :79-84).
- `memberEnvironmentWithoutScope` uses an empty scope for a config that cannot be read (src/member-env.ts:67-68).
- `memberEnvironmentAt` reads each `env.sh` (src/member-env.ts:79-80) and records its exports (src/member-env.ts:83).
- Caller: `env-resolution.ts` calls `memberEnvironment` (src/env-resolution.ts:131).

## member-settings-report.ts

- Levels, in order: `environment`, `scope`, `machine`, `team`, `http-team` and `default` (src/member-settings-report.ts:32).
- `memberSettingsReport(ctx)` reads the machine config at `<teamai home>/config.yaml` (src/member-settings-report.ts:239-241). The scope config is `<data home>/config.yaml` (src/member-settings-report.ts:243). For user scope the machine file is reused (src/member-settings-report.ts:244).
- Two environment variables are reported as levels: `TEAMAI_AI_TOOL` sets `ai.tool` (src/member-settings-report.ts:349), and `TEAMAI_RECALL_DISABLED=1` sets `recallEnabled` to false (src/member-settings-report.ts:351).
- Callers: `doctor.ts` (src/doctor.ts:1303) and `src/dashboard/member-settings.ts:18`. The dashboard module also calls `memberSettingRows` (src/dashboard/member-settings.ts:25).
- `memberSettingLines(reports, scope)` builds doctor's `Member settings` lines (src/member-settings-report.ts:98-114). Each line is `  <key>: <value>, from <where>`, with a note in parentheses for the lower levels that set the key and for values set but not used. A string is shown as written and any other value as JSON (src/member-settings-report.ts:99-104).
- `memberSettingRows(reports)` (src/member-settings-report.ts:88-95) makes one row per report. It skips a report with no winning source, or whose winning source is `default` when no level's value is unused. A row's `below` is the levels after the winning one that are not `default` and whose value is used; its `unused` is the levels whose value is not used.
- `readYamlObject(file)` (src/member-settings-report.ts:218-224, not exported) returns `{}` when the file's YAML cannot be parsed or read (the `catch` at :221-222); otherwise it returns the parsed config object, or `{}` when there is none (:220).
- Types: `MemberSettingLevel` is the level union (src/member-settings-report.ts:32). `MemberSettingSource` holds one level's `level`, `value`, `file`, `variable` and `used` flag (src/member-settings-report.ts:34-41). `MemberSettingsReport` holds a `key`, its `effective` value, the winning `source` and all `levels` (src/member-settings-report.ts:43-48). `MemberSettingRow` is one shown setting, with `below` (the lower levels that set it) and `unused` (src/member-settings-report.ts:78-85).
- `MEMBER_SETTING_REPORT_KEYS` (src/member-settings-report.ts:116-136, not exported) is the fixed base list of 19 dotted setting keys. `memberSettingsReport` copies it into a `Set` (:255) and adds the workflow and model-alias keys found in the config files.

## members.ts
- `getMemberConfig(repoPath, username)` returns null when the member's YAML file is missing or empty (src/members.ts:13-17).

- **Callers of `memberReadRoots`:** `members.ts:142`, `projects-cmd.ts:215`, and `init.ts:1964` and `:2735`.

- `getMemberConfig` reads `<repo>/members/<username>.yaml` (src/members.ts:14-15). It returns `null` for an empty file (src/members.ts:17) or for a parse or schema failure (src/members.ts:23-25). The schema is `MemberConfigSchema` (`src/types.ts:872`).
- `memberReadRoots(primary, localConfig)` returns the primary root first, then the team repo path when it differs (src/members.ts:35-38). The comment says the second root is inherited (src/members.ts:28-33).
- `teamai members` (`listMembers`) does not use `readMemberConfig`. It reads each member file inline from the roots (`src/members.ts:163-165`), so the read-root rule above applies to the `readMemberConfig` callers (init and the self member), not to the listing.
- `readMemberConfig` returns the first root's config that it finds (src/members.ts:46-48).
- Callers: `init.ts` calls `readMemberConfig` with `memberReadRoots` for the self member (src/init.ts:1964, and again at src/init.ts:2735).

## migrate.ts

- `MigrationResult` is what a migration run reports: `migrated`, `skipped`, `busy` or `dry-run` (`src/migrate.ts:370`).

- `SELF_A1_ENTRIES` lists the legacy self-mode entries that move: `state.json`, `env.local`, `env.sh`, `managed-mcp.json`, `workspaces` and `config.yaml` (src/migrate.ts:125-132). `config.yaml` is moved last, because `planMigration` uses it as the sentinel. A crash part-way therefore leaves it in place, and the next run finishes the job (src/migrate.ts:120-123).
- `planMigration(cwd, { dryRun })` returns `null` when no anchors resolve (src/migrate.ts:202-204). The legacy directory is `<workspace root>/.teamai` (src/migrate.ts:206). A dry run adopts no partition (src/migrate.ts:212-213).
- `runMigration(plan, opts)` runs a plan (src/migrate.ts:391-394). A dry run logs what it would do and returns `dry-run` (src/migrate.ts:397-436). A real run takes the sync lock and the queue lock, and returns `busy` when either is held (src/migrate.ts:438-457).
- Modes: `self` relocates class-A1 entries and leaves the `.teamai/` directory in place (src/migrate.ts:467-469). `superseded` retires the previous install (src/migrate.ts:471-473). `retire-only` retires a leftover legacy directory once the queue is settled (src/migrate.ts:478-488).
- Normal move: under the lock it re-reads the partition. A built partition is retired instead of copied onto (src/migrate.ts:494-504), and an existing partition dir keeps the legacy dir (src/migrate.ts:506-510). It copies to `<partition>.staging`, skipping ignored entries (src/migrate.ts:516-527), verifies the staging copy (src/migrate.ts:530), rebases the config paths (src/migrate.ts:537), renames staging onto the partition (src/migrate.ts:543-544), writes the anchor file (src/migrate.ts:547), releases the lock, and retires the legacy dir (src/migrate.ts:551-559). A failure removes the staging dir and rethrows (src/migrate.ts:562-566).
- `planMigration` returns `null` for each of: a non-project scope (`src/migrate.ts:249`), no legacy entries (`src/migrate.ts:261`), no legacy config (`src/migrate.ts:282`), and the other cases at `src/migrate.ts:273` and `src/migrate.ts:309`. Otherwise its mode is `self` (`src/migrate.ts:276`), `superseded` (`src/migrate.ts:295`), `retire-only` (`src/migrate.ts:298`) or `full` (`src/migrate.ts:312`).
- `maybeMigrate` (`src/migrate.ts:578`) runs the plan when there is one. Without a plan and outside a dry run, it settles an orphan queue (`src/migrate.ts:578-592`, `settleOrphanQueue` at `src/migrate.ts:594`).
- `queueKeptInCheckout` (`src/migrate.ts:618`) returns a message, which keeps the queue in the checkout, when the migration was `busy` (`src/migrate.ts:626`), when the partition config is unreadable (`src/migrate.ts:654`) or absent (`src/migrate.ts:659`), when the partition is built and the queue sits inside this checkout (`src/migrate.ts:664`), or when the legacy queue still holds learnings (`src/migrate.ts:679`).
- `retireSupersededInstall` (`src/migrate.ts:837`) writes a `.gitignore` into the backup (`src/migrate.ts:853`) and moves each legacy entry except `config.yaml` there (`src/migrate.ts:856-858`). It returns `false` and stops when the queue is not settled (`src/migrate.ts:860-867`), and moves `config.yaml` last (`src/migrate.ts:870`).
- `migrateSelfA1` (`src/migrate.ts:926`) waits for the queue to settle (`src/migrate.ts:929`) and removes the stale entries (`src/migrate.ts:931`). Each other entry is copied to a temp sibling of its destination and renamed onto it (`src/migrate.ts:963-965`); the source is removed after the copy is verified (`src/migrate.ts:971`). A failed verify throws `self migration: failed to relocate` (`src/migrate.ts:968`).
- The file is 1,228 lines. Read: the entries above, `planMigration` (`src/migrate.ts:201-312`) by its returns, `runMigration`, `maybeMigrate`, `queueKeptInCheckout`, `retireSupersededInstall`, `migrateSelfA1`, and the paths `runMigration` calls for the normal move. Not read: `readPartitionState` (`src/migrate.ts:344`), `settleOrphanQueue` (`src/migrate.ts:594`) beyond its call, `rebasePath` (`src/migrate.ts:749`), `retireLegacy` (`src/migrate.ts:790`), `drainLegacyQueue` (`src/migrate.ts:1072`), `mergeDirIntoPartition` (`src/migrate.ts:1150`), `verifyStaging` (`src/migrate.ts:1184`), and the rest of the file.

## models-cmd.ts

- `modelsConfigure(reference, options)` (src/models-cmd.ts:501) returns when no profile matches (:502-504). A name, protocol, base URL or model change needs a local profile; for a team profile it throws `Team model profiles are read-only; only their API key can be configured locally.` (:509-511).
- `modelsRestore(options)` (src/models-cmd.ts:690) restores the TeamAI-managed model settings of the named agents, or of all agents. A name no shipped agent has may be a tool instance, so the team config is loaded for it (:691-692). Without an explicit agent it shows only the agents that changed, and it logs `No TeamAI-managed model settings to restore.` when there are none (:697-701).
- `modelsRemove(reference)` (src/models-cmd.ts:706) refuses a `team:` reference, since team profiles are removed in `models/models.yaml`. It removes the local profile with that id and its stored value, throws `Unknown local model profile` when none has the id, and leaves existing agent settings unchanged (:707-718).
- `syncTeamModelProfiles(localConfig, options)` (src/models-cmd.ts:741) re-applies the team's profiles to the agents the user already switched, so catalog updates arrive with `teamai pull`. Agents never switched are left alone, and it returns a hint when the team offers profiles no agent uses yet. When the profiles do not resolve, no agent is touched (:731-741).
- `readSecretStdin` throws `--api-key-stdin expects piped stdin` when stdin is a terminal (src/models-cmd.ts:253). It throws `No API key was provided on stdin` when the value is empty (src/models-cmd.ts:256).
- `modelAgentOf(value)` (src/models-cmd.ts:229-240) returns the agent when `ModelAgentSchema` accepts the name. A tool instance throws that `teamai models` does not switch or restore an instance's model yet (src/models-cmd.ts:235-237). Any other unknown name throws `Unknown agent <name>. Use <agents>.` (src/models-cmd.ts:239).
- `modelsAdd` throws `Local model profile already exists` when the id is in the local profiles (src/models-cmd.ts:463-465). It throws a team-conflict message when the team already has that id (src/models-cmd.ts:467-469).
- With no profiles, or in a non-interactive run that must choose a profile, it throws before prompting (src/models-cmd.ts:603, :605-607).
- The stored-key reader is documented in src/models-cmd.ts:97-103. It reads the hash-only key file, or the newest legacy `<slug>-<digest>.json` where it lies, and never renames it.
- Callers: the CLI entry calls `modelsList` (src/index.ts:1296). `modelsSwitch` is called from the CLI entry as well (src/index.ts:1329). `syncTeamModelProfiles` is called from `pull` through a dynamic import (src/pull.ts:2292), and its returned hint is stored in `modelCatalogHint` (src/pull.ts:2293).

## mr-hint.ts

- `computeMrHintOutput` is called by `src/hook-handlers.ts`.
- `stashMrHint(language, localConfig, session)` (src/mr-hint.ts:603-612) computes the hint for a session start and writes it to `<session state dir>/<sessionId>.mr-hint.pending.json`. With no hint it removes that file, so the last start's hint replaces any waiting one.
- `takePendingMrHint(sessionId, localConfig)` (src/mr-hint.ts:620) moves that file aside before reading it, so it is shown at most once. It returns a `UserPromptSubmit` hook output, or null when nothing waits, when the MRs were already shown, or when the hint is off. Its only caller is the `mr-hint-pending` prompt-submit handler, which imports it and calls it with the session id from stdin (src/hook-handlers.ts:1048-1056; the import is at :1053 and the call at :1055).

- `parseRemoteToRepo(remoteUrl)` returns `{ provider, owner, repo }` for the four URL forms it recognises: TGit HTTPS and SSH with `provider: 'tgit'` (src/mr-hint.ts:172, :179), and GitHub HTTPS and SSH with `provider: 'github'` (src/mr-hint.ts:186, :193). It returns null for any other remote, such as a GitLab URL (src/mr-hint.ts:196). The optional `.git` suffix is not part of `repo` in any of the four patterns (src/mr-hint.ts:169, :176, :183, :190).

- The hint cache lives at `<session state dir>/mr-hint-<slug>.json` (src/mr-hint.ts:96-97). `loadCache(owner, repo)` (src/mr-hint.ts:103) returns an empty cache, `{ hintedMrIds: [], updatedAt: <now> }`, when the file is missing, unreadable or malformed (src/mr-hint.ts:114-116: one `catch` covers any throw from reading or parsing, so a permissions error gives the same result), and when it is older than 30 days (src/mr-hint.ts:40, :109-111).
- `saveCache` creates the directory and writes the cache as JSON, and ignores errors as best-effort (src/mr-hint.ts:138-141).
- `listGitHubMergedMRsViaREST(owner, repo, { since, limit })` (src/mr-hint.ts:301) makes one GET to the GitHub pulls endpoint with `per_page=<limit>` and no page parameter (src/mr-hint.ts:310). It sends a bearer token only when one is set (src/mr-hint.ts:307-308). It keeps the PRs merged at or after `since` from that single page (src/mr-hint.ts:325). It returns `[]` on a non-OK response (src/mr-hint.ts:315-318) and on any error (src/mr-hint.ts:332-335). The `limit` is `max_mrs` (src/mr-hint.ts:530). GitHub's page-size cap and rate limits are not in the code.
- `listGitHubMergedMRs(owner, repo, merged)` (src/mr-hint.ts:350) tries the `gh pr list --repo <owner/repo> --state merged --limit <limit>` CLI first, with an 8-second timeout (src/mr-hint.ts:359-369). It uses the gh result only when the exit status is 0 and stdout is not empty (src/mr-hint.ts:371). Otherwise, or when spawning gh throws, it logs a debug line and calls `listGitHubMergedMRsViaREST` (src/mr-hint.ts:385-391). Whether gh is installed and authenticated on a member's machine is not in the source.
- `listTGitMergedMRs(owner, repo, merged)` (src/mr-hint.ts:226) returns `[]` when no TGit token is set (src/mr-hint.ts:231-237). Otherwise it makes one GET to the TGit merge-requests endpoint with `per_page=<limit>` and an 8-second `AbortSignal.timeout` (src/mr-hint.ts:241-248). It returns `[]` on a non-OK response (src/mr-hint.ts:250-254) and on any error (src/mr-hint.ts:267-271). The live latency is not in the source.
- Remote calls use an 8-second `AbortSignal.timeout` (src/mr-hint.ts:247) and the `gh` CLI has an 8-second `timeout` (src/mr-hint.ts:368).
- `mrHint(tool?)` is the entry (src/mr-hint.ts:710). Its header says it exits silently when `TEAMAI_MR_HINT_DISABLED=1` or when the `mrHint` setting is off (src/mr-hint.ts:434-435).

## namespace-resolver.ts
- `declaredDirectories` is called from `src/push-namespaces.ts`, `src/resources/desired.ts`, `src/resources/agents.ts` and `src/resources/skills.ts`.

- `activeNamespaceRank(active, namespace)` returns 0 for a root item (no namespace). Otherwise it returns the 1-based position of the namespace in `active`, matching exactly first and then case-folded. It returns 0 when the namespace is not active (src/namespace-resolver.ts:48-56).
- `resolveRootOverrides(candidates, active)` returns, for each namespaced item in an owned active namespace, the root item of the same name it replaces (src/namespace-resolver.ts:229-245). A folded sibling directory is not delivered, so it does not replace a root item.

- `isActiveNamespace(active, namespace)` is true when the namespace is in the active list by exact spelling, or else by case-folded spelling (src/namespace-resolver.ts:33-40). Its doc comment says a directory with the declared spelling wins when two differ only in case (src/namespace-resolver.ts:28-31).
- `resolveNamespacedItems(candidates, active)` drops a candidate whose namespace has no owned directory (src/namespace-resolver.ts:166-167). It orders the candidates by rank, then by source (src/namespace-resolver.ts:150-154, :178). A name with one candidate becomes a resolved item with `replaces: null` (src/namespace-resolver.ts:182-183). Two candidates with a namespace on the first, or none on the second, become a conflict (src/namespace-resolver.ts:184-185). Otherwise a root candidate and one namespace candidate resolve to the namespace item, with `replaces` set to the root item (src/namespace-resolver.ts:190-191). A root candidate with two namespace candidates is a conflict between the two namespace candidates (src/namespace-resolver.ts:186-189). The result is `{ kind: 'resolved', items }`, or the first conflict from `firstConflict` (src/namespace-resolver.ts:195-202, :209-213).
- Callers: `resolveNamespacedItems` is called by `namespaced-entries.ts` (src/namespaced-entries.ts:423), `resources/resolver.ts` (src/resources/resolver.ts:575), `benchmark/suite-cache.ts` (src/benchmark/suite-cache.ts:252), `resources/desired.ts` (src/resources/desired.ts:192, :260), `resources/agents.ts` (src/resources/agents.ts:198), `models/aliases.ts` (src/models/aliases.ts:381) and `scorers/cache.ts` (src/scorers/cache.ts:306). `isActiveNamespace` is also called by `push-namespaces.ts` (src/push-namespaces.ts:204) and `benchmark/team-without.ts` imports it (src/benchmark/team-without.ts:17).

- **All importers (checked by grep of `src`):** `namespaced-entries.ts` (`:28`), `push-namespaces.ts` (`:16`), `doctor-delivery.ts` (`:2862`, dynamic import), `benchmark/team-without.ts` (`:17`) and `benchmark/suite-cache.ts` (`:11`). `src/resources/resolver.ts` does not import it; the precedence rule is only cited there (`:528-545`).

## namespaced-entries.ts

- `entryLayout(type)` for a type outside `EntryType` returns a layout whose `file` and `noun` are `undefined`, since `ENTRY_FILE` and `ENTRY_NOUN` have no key for it (src/namespaced-entries.ts:74-83).
- `entryFilePath(where, namespace)` (src/namespaced-entries.ts:90-94) is `<dir>/<file>` for a root item and `<dir>/<namespace>/<file>` for a namespaced one. `entryFileAbsolutePath(repoPath, where, namespace)` (src/namespaced-entries.ts:97-99) joins that path onto the repo path. Callers: `env-commands.ts:841`, `resources/mcp.ts:427`, `namespaced-entries.ts:120` and `:262`.

- The entry files of the four types are `env.yaml`, `hooks.yaml`, `mcp.yaml` and `models.yaml` (src/namespaced-entries.ts:40-42). Each type has a noun for messages (`variable`, `hook`, `server`, `profile`) (src/namespaced-entries.ts:45).
- A type's own layout is `<type>/<type>.yaml`, active through `resources.<type>` (src/namespaced-entries.ts:73-79). A namespaced file is `<type>/<ns>/<type>.yaml`, read only where that namespace is active (src/namespaced-entries.ts:6-7).
- The failure policy is in `INSTALLED`: each type names what a failure leaves unchanged, such as `exported env variables` (src/namespaced-entries.ts:47-53).
- `holdsFolderMarker` asks `holdsMarker` whether a directory under a type's folder is a folder resource, so it is not read as a namespace (src/namespaced-entries.ts:133-137).
- Callers: `env-commands.ts` builds its target files from `entryLayout('env')` (src/env-commands.ts:519). `namespace-resolver.ts` supplies `resolveNamespacedItems` (src/namespaced-entries.ts:28).
- `describeEntryFailure(failure)` (src/namespaced-entries.ts:714) turns an entry failure into one line: what happened, what was left unchanged, and what to do. A `broken-file` keeps the reader's reason and adds a fix instruction; a `duplicate` names the file or files; a `two-namespaces` failure names both namespaces and asks the member to rename or remove one; a `namespaces-unresolved` failure gives the reason (src/namespaced-entries.ts:717-741).
- `keepScopedEntry` (src/namespaced-entries.ts:574) returns `false` when the entry carries keys the schema does not know, so the entry is not delivered. It pushes an `unknown-key` notice naming each key (src/namespaced-entries.ts:587-597). `resolveEntries` (src/namespaced-entries.ts:365) supplies those keys from the parsed file (src/namespaced-entries.ts:397).

- `EntryLayout` (src/namespaced-entries.ts:59) is where a reader's files are: the directory, file, activation key, label, noun and kept sentence. `entryLayout(type)` (:74) gives a type's own layout.
- `EntryFile` (src/namespaced-entries.ts:102) is one of a type's files that exists in a checkout: its `namespace` (null for the root), and its relative and absolute paths.
- `EntryFileRead<E>` (src/namespaced-entries.ts:141) is the result of parsing one file: `ok` with its entries, notes and unknown keys, or `ok: false` with a reason.
- `EntryScopeKeys` (src/namespaced-entries.ts:152) is an entry's per-entry scoping keys, `roles` and `projects`.
- `writtenList(document, listKey)` (src/namespaced-entries.ts:158) returns the list under `listKey` as written, before the schema drops any key, or undefined.
- `unknownEntryKeys(document, listKey, entries, schema)` (src/namespaced-entries.ts:168) returns, for the entries that have any, the keys the schema does not know. zod drops such keys silently, so a misspelled `roles:` would otherwise send the entry to every member (#822).
- `missingTopLevelKeyReason(document, schema)` (src/namespaced-entries.ts:199) says why a file with none of the schema's top-level keys cannot be read (for example `server:` for `servers:`), or returns null (#822).
- `readEntryFileText(absolutePath, relativePath)` (src/namespaced-entries.ts:217) returns one file's text, or null when the file does not exist. Any other read error fails the file, instead of counting as absent.
- `EntryReaderBase<E>` (src/namespaced-entries.ts:238) is a type's reader contract: `type`, an optional `layout`, `nameOf`, `scopeOf`, and optional `delivered`, the part of an entry that decides delivery.
- `EntryReader<E>` (src/namespaced-entries.ts:253) is `EntryReaderBase` plus `read`, which parses one file and returns null when it is absent.
- `ResolvedEntry<E>` (src/namespaced-entries.ts:271) is one resolved entry with its `name`, its `namespace` (null for the root), its `source` file, and the root entry it replaces.
- `EntryFailure` (src/namespaced-entries.ts:285) says why a type was not applied this run: `broken-file`, `duplicate`, `two-namespaces` or `namespaces-unresolved`, with the layout.
- `EntryNotice` (src/namespaced-entries.ts:303) is a warning about an entry that still resolves: `kind` (`unknown-key`, `removed-key`, `deprecated-roles` or `file-note`) and `message`.
- `EntryResolution<E>` (src/namespaced-entries.ts:308) is the outcome of resolving a type: `resolved` (entries, active namespaces, notices, repeated names, and held names in a workspace), or `failed` with a failure.
- `namespaceDir(dirs, namespace)` (src/namespaced-entries.ts:355) returns the directory under `<type>/` that holds a namespace. A declared namespace is matched case-folded, so `Checkout` and `checkout` name the same directory on every filesystem.
- `resolveWorkspaceEntries(reader, workspace, members, resolveMember)` (src/namespaced-entries.ts:472) unions each member's entries of one type by name. A name whose definitions differ between members is held back, and a notice names both files (#913).
- `resolveEntriesFor(reader, localConfig)` (src/namespaced-entries.ts:550) resolves one type for one member: its active namespaces first, then its files.
- `moveTo(files)` (src/namespaced-entries.ts:637) is the advice for an entry that carries a removed per-entry key: move it to the namespace file its ids declare, or remove the key.
- `TargetFiles` (src/namespaced-entries.ts:651) is a class that finds the namespace files an id's entries belong in, from its role or project manifest. Without a declaration it names the `<type>/<id>/` file to declare.
- `reportEntryResolution(resolution)` (src/namespaced-entries.ts:750) warns about a resolution's failure and notices once per run, and writes them to debug.log.
- `reportUndeliveredEntryNotices(resolution)` (src/namespaced-entries.ts:761) is for list and status: it reports only the `unknown-key` and `removed-key` notices, which leave an entry undelivered.
- `describeOrigin(entry)` (src/namespaced-entries.ts:772) says where an entry comes from: `root`, or its namespace, marked as overriding the root when it replaces one.
- `describeOrigins(entries)` (src/namespaced-entries.ts:779) counts the entries per place, root first, such as `2 root, 1 checkout`.
- `describeEntryNotes(where, resolution)` (src/namespaced-entries.ts:798) gives the `doctor` info lines: where entries come from when a namespace contributes, each override, and in legacy mode each name the root file repeats.
- `entryNamespaceFromFlags(repoPath, where, flags)` (src/namespaced-entries.ts:829) returns the namespace that `--role` or `--project` points a write at, or null for the root file when neither is given. Its errors are phrased for the CLI user.

## omp-hooks.ts

- The extension file is `teamai-hooks.ts` (src/omp-hooks.ts:50), written under `hookAdapterDir('omp-extension')` (src/omp-hooks.ts:315).
- `injectOmpHooks` skips and warns when a file exists without the teamai marker (src/omp-hooks.ts:317-320). Otherwise it writes the source with `writeIfChanged` (src/omp-hooks.ts:323).
- The generated extension forwards events to `teamai hook-dispatch <event> --tool omp` (src/omp-hooks.ts:187). It forwards the team-hook pass with `--team-hooks` (src/omp-hooks.ts:231).
- `buildOmpExtensionSource()` (src/omp-hooks.ts:87) returns the text of that file. It embeds the launcher (`process.execPath` and `resolveCliEntry()`) and the team-hooks file (`bridgedTeamHookFile('omp')`), and sets `TEAM_HOOKS_TIMEOUT_MS` to 25000, below OMP's 30 s handler limit (src/omp-hooks.ts:110-113). `instruction-targets.ts:222` builds the same text as the expected content.
- Callers: the hook injection calls `injectOmpHooks` when the OMP tool is installed (src/hooks.ts:3976). Instruction targets name the file from `OMP_HOOK_FILE` (src/instruction-targets.ts:218).

## openclaw-home.ts

- `resolveOpenclawStateDir()` returns `toolHome('openclaw')` (src/openclaw-home.ts:33-34). The doc comment above it (src/openclaw-home.ts:27-31) describes the `OPENCLAW_STATE_DIR`, `OPENCLAW_PROFILE` and `OPENCLAW_HOME` chain. This file does not read those variables. `toolHome` returns the recorded home or the environment's home (`movedToolHome`), else `$HOME` joined with the descriptor's home root (`defaultToolHome`) (src/tool-home.ts:282-284, 342-350, 430-432). The variable names for the `openclaw-state` home kind are `OPENCLAW_STATE_DIR`, `OPENCLAW_HOME` and `OPENCLAW_PROFILE` (`src/tool-registry.ts:142-143`). The packaged descriptor was not read; its comment at `packages/tool-openclaw/src/definitions.ts:11` names the same variables.
- `OPENCLAW_TEAM_HOOK_PLUGIN` is `teamai-team-hooks` (src/openclaw-home.ts:38). `openclawTeamHookPluginIn(stateDir)` returns `<stateDir>/teamai/teamai-team-hooks.mjs` (src/openclaw-home.ts:44-45).
- `resolveOpenclawWorkspace(workspacePath?, ...)` (src/openclaw-home.ts:81) returns `{ kind: 'found', dir }` for an existing `workspacePath`. Otherwise the candidate is the agent defaults' `workspace`, else `OPENCLAW_WORKSPACE_DIR`, else `<stateDir>/workspace`. When `openclaw.json` does not parse it returns `{ kind: 'unreadable-config', file, error, fallback }`, where `fallback` is the candidate when that exists and null otherwise. When it parses, it returns `{ kind: 'found', dir: candidate }` if the candidate exists, else `{ kind: 'none', tried, candidate }`.
- `openclawBootstrapBudget()` (src/openclaw-home.ts:108) returns `{ limit, config, error? }`, the character cap for the bootstrap files of OpenClaw's default workspace. An invalid config gives `limit` 0 with the error. Otherwise `limit` is the smaller of the per-file and total caps (defaults 20,000 and 60,000, never below 1), or 0 when the total cap is under 64 characters. Its only caller is `doctor-delivery.ts:3005`.
- `withOpenClawPlugin` (src/openclaw-hooks.ts:627) adds the team hooks file to `plugins.load.paths` and its entry to `plugins.entries` in the same config object.
- `resolveOpenclawConfigPath` uses `OPENCLAW_CONFIG_PATH`, trimmed and made absolute, when it is set (src/openclaw-home.ts:51-53). Otherwise it returns `<stateDir>/openclaw.json` (src/openclaw-home.ts:55).
- `agentDefaultsOf` returns `undefined` when the file was not read as `ok` (src/openclaw-home.ts:21), or when its shape does not match (src/openclaw-home.ts:22-24).
- Callers: `openclaw-hooks.ts` imports the three functions (src/openclaw-hooks.ts:40) and calls `resolveOpenclawConfigPath` to find the config file (src/openclaw-hooks.ts:240).

## openclaw-hooks.ts

- Names not described above: `OPENCLAW_HOOK_KEY`, the key the workspace hook is selected under (`src/openclaw-hooks.ts:79`); `EVENT_MAP` (`src/openclaw-hooks.ts:86`), which maps the OpenClaw event keys `command:new`, `command:reset`, `session:auto-reset` and `gateway:startup` to `session-start`, and `message:received` to `prompt-submit` (`src/openclaw-hooks.ts:86-92`), a different constant from the `EVENT_MAP` in `src/hook-dispatch-cli.ts:403`; `refreshOpenClawTeamHooks()`, which reconciles only the team-hooks plugin (`:211`); `rememberExistingOpenClawA2aControl()`, which records an older install before its source or files change (`:252`); `hasRecordedOpenClawA2aControl()`, whether an A2A control service is recorded (`:275`); `refreshOpenClawA2aControl(entry)`, which refreshes the gateway-scoped HTTP control service, also before a workspace is bound (`:342`); `removeOpenClawA2aControl()` (`:383`); `removeRecordedOpenClawA2aControls()`, which unregisters every recorded service before its files are deleted (`:391`); `removeOpenClawTeamHooks()`, which removes the plugin and its openclaw.json entries (`:542`); `pluginsOf(config)`, the `plugins` object of an openclaw.json, empty when it has none (`:596`); `teamHookPluginBlocker(plugins, id)`, why the plugin does not load under this config and the fix, or null when it loads (`:608`), checking in order `plugins.enabled: false` (`:613`), `plugins.deny` listing the id (`:615`), a non-empty `plugins.allow` that does not list it (`:618`) and `plugins.entries.<id>.enabled: false` (`:621`); `openclawHookEnabledIn(config)`, true when the config loads the workspace hook (`:776`); `removeOpenClawHookEntry(hookKey)`, which takes one of teamai's entries out of openclaw.json (`:880`), and when the config is invalid logs a warning and keeps the entry (`:886-889`); A2A control hooks go through `removeOpenClawA2aControlHooks` (`src/local-agent.ts:7488`) instead; `removeOpenClawHooks(hooksDir)`, which removes teamai's OpenClaw hook from `hooksDir` if present (`:920`); `removeOpenClawAgentHook(opts)`, which removes the agent hook of an OpenClaw-family tool (`:946`).

- `OPENCLAW_A2A_CONTROL_RECORD` is `openclaw-a2a-control.json` (src/openclaw-hooks.ts:64), kept under `<user home>/.teamai/local-agent/` (src/openclaw-hooks.ts:229-231). The file is a JSON array of `{ configPath, pluginFile }` records: `rememberOpenClawA2aTarget` appends one when it is not there yet (src/openclaw-hooks.ts:243-249), and `readOpenClawA2aTargets` reads the array back (src/openclaw-hooks.ts:233-237).
- The generated team-hooks plugin gives its `before_tool_call` handler (which runs the `PreToolUse` hooks, src/openclaw-hooks.ts:510) `timeoutMs: 600000` (`OPENCLAW_MAX_HANDLER_MS`, src/openclaw-hooks.ts:416). It ends its own team-hooks run 10 s earlier (`TEAM_HOOKS_TIMEOUT_MS`, src/openclaw-hooks.ts:438). The code comments say that a `before_tool_call` handler running past the limit fails closed, so OpenClaw blocks the call (`src/openclaw-hooks.ts:415`, `:425-426`).
- `resolveOpenClawHooksDir(tool)` returns `<OpenClaw state dir>/hooks` for `openclaw`, and `~/.<tool>/hooks` for other tools (src/openclaw-hooks.ts:51-55).
- The hook directory is `teamai-status-report` (src/openclaw-hooks.ts:58). The A2A control plugin is `teamai-a2a-control` and its record file is `openclaw-a2a-control.json` (src/openclaw-hooks.ts:62, :64).
- `injectOpenClawHooks(tool)` warns and returns when the CLI entry is missing (src/openclaw-hooks.ts:178-181). For `openclaw` it refreshes the A2A control first (src/openclaw-hooks.ts:184). It logs at debug and returns when the workspace directory is not found (src/openclaw-hooks.ts:187-190). Otherwise it writes `HOOK.md` and `handler.ts` under `<workspace>/hooks/teamai-status-report` with `writeIfChanged` (src/openclaw-hooks.ts:193-195).
- Caller: the hook injection calls `injectOpenClawHooks(tool)` (src/hooks.ts:4107).

## opencode-hooks.ts

- The plugin file is `teamai-hooks.ts` (src/opencode-hooks.ts:42). The MCP file is `teamai-mcp.json` (src/opencode-hooks.ts:48). `opencodeMcpFile(projectRoot)` returns `<project>/.opencode/teamai-mcp.json` (src/opencode-hooks.ts:51-52).
- `resolveOpencodePluginDir` returns `<baseDir>/.opencode/plugin` for project scope (src/opencode-hooks.ts:66). For user scope it returns `hookAdapterDir('opencode-plugin')` (src/opencode-hooks.ts:66). The comment says earlier releases wrote a project copy (src/opencode-hooks.ts:61).
- `buildPluginSource(userConfigDir, entry)` returns the source text of the generated OpenCode plugin (src/opencode-hooks.ts:92-95). It throws `Cannot resolve the teamai CLI entry` when there is no entry (src/opencode-hooks.ts:93), and it embeds the Node exec path, the CLI entry and the team hooks file as JSON literals (src/opencode-hooks.ts:110-112).
- `injectOpencodeHooks` warns and returns when the CLI entry cannot be resolved (src/opencode-hooks.ts:481-484). It writes only when the content changes (src/opencode-hooks.ts:478).
- The generated plugin runs `hook-dispatch <event> --tool opencode`, and the team-hook pass adds `--team-hooks` (src/opencode-hooks.ts:124, :159).
- Caller: the hook injection calls `injectOpencodeHooks(home, 'user')` (src/hooks.ts:3868).
- `removeOpencodePlugin(pluginDir)` (src/opencode-hooks.ts:533-540) removes the teamai plugin file from one directory. It has three production callers: `reconcileOpencodePlugin` in src/hooks.ts:3871 (an earlier home's copy), `src/uninstall.ts:3041` and `src/hooks-cmd.ts:122`.
- `OPENCODE_MCP_FILE` (src/opencode-hooks.ts:48) is the name `teamai-mcp.json`, the file the bullet above gives the path of.
- `opencodeDeliversThroughPlugin(teamConfig, localConfig)` (src/opencode-hooks.ts:519-525) is true only for a project-scope install that is not HTTP, with git exclude enabled and the OpenCode context plugin ready, and only when `opencodeMajorVersion()` is 2 or more. A major version of 2 alone does not make it true.
- `opencodeContextPlugin()` (src/opencode-hooks.ts:502-507) returns the plugin file in the home and `ready`. `ready` is true when a CLI entry resolves and the file's content matches what `buildPluginSource` would write now.
- `removeOpencodeAgentHook(opts)` (src/opencode-hooks.ts:555) removes the agent-hook plugin file an earlier release installed for OpenCode. It calls `assertSafeSlug` first, and it also removes the copy under the default home (#1221).
- `assertSafeSlug(slug)` (src/opencode-hooks.ts:548-552, not exported) throws `Invalid agent-hook slug: <slug>` for an empty slug, one containing `/`, `\` or `..`, or an absolute path. An allowed slug returns nothing.

## opencode-version.ts

- `opencodeMajorVersion(binary)` caches its promise per binary name in the module-level `majorVersions` Map for the process (src/opencode-version.ts:8, :17-22), so `--version` is asked once per run for each binary. The probe is `probeVersion(binary)`, parsed by `opencodeMajorOf` (src/opencode-version.ts:20).
- The doc comment names the fallback as V2 when the binary is absent, exits non-zero, prints nothing, or takes over 5 s (src/opencode-version.ts:11-14). A timeout ends `probeBinary` with `''` (`packages/shared/src/exec.ts:102-116`), and `opencodeMajorOf('')` returns the fallback (`packages/tool-core/src/launch.ts:35-39`), so the result is 2. The fallback is `ASSUMED_OPENCODE_MAJOR = 2`, defined in `packages/tool-core/src/launch.ts:29`. The probe's own time limit is in `packages/shared/src/exec.ts` (`probeVersion` at line 122 runs `probeBinary`, which passes `timeoutMs: 5_000` at `packages/shared/src/exec.ts:108`), and the file's doc comment states 5 s (src/opencode-version.ts:13).
- Direct callers: `doctor-delivery.ts` (`src/doctor-delivery.ts:905`, a `< 2` check) and `opencode-hooks.ts` (`src/opencode-hooks.ts:524`, a `>= 2` check). Modules that take it as a value rather than calling it on that line: `workflow/confined-launch.ts` (`src/workflow/confined-launch.ts:170`), `workflow/runtimes/sources.ts` (`src/workflow/runtimes/sources.ts:41`), and `workflow/runtimes/tool-caller.ts`, which imports it and passes it as the host (`src/workflow/runtimes/tool-caller.ts:14`, `:198`).

## outcomes.ts

- `WorkOutcomeSchema` is a union on `kind`: `commit` with a `sha`, `pr` with a `url`, and `learning` with an `id` (src/outcomes.ts:12-16).
- `OUTCOME_MODES` is the run modes plus `notRecorded` (src/outcomes.ts:23). `OUTCOME_ROWS` is `pr`, `commit`, `learning` and `none` (src/outcomes.ts:26).
- `addOutcomeStats` copies `existing` with `structuredClone` and adds each delta row (src/outcomes.ts:38-50). It writes nothing.
- `uniqueOutcomes` keeps each outcome once, in its first order (src/outcomes.ts:52-53).
- Callers: `team-push.ts` calls `addOutcomeStats` (src/team-push.ts:1227). `dashboard-collector.ts` calls `uniqueOutcomes` (src/dashboard-collector.ts:1897).

## package-info.ts

- `loadPackageJson` reads `../package.json` through `createRequire` and parses it with `PackageJsonFieldsSchema` (src/package-info.ts:26-29). The relative path is kept literal on purpose, so it resolves in source and in the bundle (src/package-info.ts:21-23).
- `packageRoot()` resolves the module's real path, falling back to the module path if that fails (src/package-info.ts:39-46). It returns `<module dir>/..` (src/package-info.ts:48).
- `getCurrentVersion()` returns the `version` field (src/package-info.ts:54-55). `getCurrentPackageName()` is at src/package-info.ts:69.
- Callers: `packageRoot` is used by `skill-content.ts` (src/skill-content.ts:249), `default-workflows.ts` (src/default-workflows.ts:88), `default-scorers.ts` (src/default-scorers.ts:51), `builtin-rules.ts` (src/builtin-rules.ts:205), `default-folders.ts` (src/default-folders.ts:396) and `resources/resolver.ts` (src/resources/resolver.ts:439, :448). `installations.ts` uses `getCurrentVersion` (src/installations.ts:147).

## packaged-skill-digests.ts

- `PACKAGED_SKILL_DIGESTS` maps a skill name to a map from file path to a list of sha256 digests (src/packaged-skill-digests.ts:12-14). The header says it is generated from git history and must not be edited by hand (src/packaged-skill-digests.ts:1-11).
- Caller: `skill-owned-files.ts` imports it (src/skill-owned-files.ts:12).

## pi-hooks.ts

- The extension file is `teamai-hooks.ts` (src/pi-hooks.ts:33). The legacy project directory is `<baseDir>/.pi/extensions`, used only to clean up old copies (src/pi-hooks.ts:37-40).
- `buildPiExtensionSource` returns the TypeScript source of the generated Pi extension, which forwards Pi events to the shared hook-dispatch entry (src/pi-hooks.ts:43-48). It throws when the CLI entry cannot be resolved (src/pi-hooks.ts:43-44). It registers a `tool_call` handler that returns `{ block: true, reason }` when a team PreToolUse hook refuses (src/pi-hooks.ts:237-239). Its comments say Pi calls it before the tool runs and that a block stops the tool (src/pi-hooks.ts:236), and that Pi blocks a call whose handler throws (src/pi-hooks.ts:167). Whether Pi does this is Pi's runtime behaviour, which the code cannot show.
- `injectPiHooks` writes to `hookAdapterDir('pi-extension')` (src/pi-hooks.ts:269-270). If the file is `foreign` it warns and skips (src/pi-hooks.ts:272-275). Otherwise it writes with `writeIfChanged` (src/pi-hooks.ts:278).
- Callers: the hook injection calls `injectPiHooks` when Pi is installed (src/hooks.ts:4047). Instruction targets name the file from `PI_HOOK_FILE` (src/instruction-targets.ts:219).
- `removePiProjectHooks(baseDir)` (src/pi-hooks.ts:295) removes the TeamAI-marked project copy an earlier revision wrote. `hasPiAgentHook(slug, dir?)` (src/pi-hooks.ts:319) checks the per-slug marker of `teamai-agent-<slug>.ts`, and `removePiAgentHook(slug)` (src/pi-hooks.ts:326) removes the agent-hook extension an earlier release installed for Pi. It first throws `Invalid Pi agent-hook slug` for an empty slug, a slug with a slash, a backslash or `..`, or an absolute path (`assertSafeSlug`, src/pi-hooks.ts:303-307). It then deletes `teamai-agent-<slug>.ts` from the current Pi extension dir and from the earlier-release dir, each only when that file carries TeamAI's per-slug marker (src/pi-hooks.ts:326-335).

## pid-monitor.ts

- `parseProcessTable(text)` (src/pid-monitor.ts:40-51) parses the `<pid> <ppid> <name>` rows that PowerShell or `ps` print into a Map keyed by pid, with `ProcessEntry` (`{ ppid, comm }`, src/pid-monitor.ts:29-32) as the value. The name is the last column and may hold spaces. Lines that do not match are skipped. It is exported so a POSIX CI job can test the Windows parsing path.
- `walkToNonShell(hookPpid, commOf, ppidOf)` (src/pid-monitor.ts:191-215) returns the first ancestor, within five levels, whose command is not a shell. When none is found, it returns the last PID it reached, which is `hookPpid` when nothing can be read.
- `getProcessComm(pid)` has no caller outside `pid-monitor.ts`. It returns `undefined` when the process is absent or its name cannot be read (src/pid-monitor.ts:168-180).

- `dashboard.ts:168` calls `isProcessAlive(session.monitorPid)` to find sessions whose monitor has stopped.

- The process table comes from `ps` on non-Windows (`queryPsProcessTable`), run with a 2000 ms timeout and a 16 MiB `maxBuffer` (src/pid-monitor.ts:86-91). The code does not measure the output size.
- On Windows it runs `Get-CimInstance Win32_Process` through PowerShell with a 3000 ms timeout (src/pid-monitor.ts:116-124). The comment says the budget leaves the rest of the handler its share of `FOREGROUND_HOOK_TIMEOUT_MS` (src/pid-monitor.ts:108-112). The first call therefore returns or gives up within 3 s, inside the 4.5 s budget. The comment records an idle measurement of 1.27 s (src/pid-monitor.ts:107); the code records no measurement under load.
- `resolveMonitorPid(hookPpid)` walks up the parent chain from the hook's parent, to the first process that is not a shell, within five levels (src/pid-monitor.ts:226-227; the walk is `walkToNonShell`, `:191-215`). When none is found it returns the last PID the walk reached (`:215`), which is the hook's parent only when the first step up fails. Its doc comment (`:223-224`) says it falls back to the hook's parent, which the code does not do.
- `isProcessAlive(pid)` uses `kill(pid, 0)`, which sends no signal (src/pid-monitor.ts:231-237).
- `getParentPid(pid)` returns `undefined` when the parent cannot be read or is not a positive pid: on Linux from `/proc/{pid}/stat`, elsewhere from the process table (src/pid-monitor.ts:137-165). Off Linux, a pid missing from the table and a failed `ps` both return `undefined` (src/pid-monitor.ts:138-141, :86-98).
- Callers: `dashboard-collector.ts` calls `resolveMonitorPid` (src/dashboard-collector.ts:1138) and `isProcessAlive` (src/dashboard-collector.ts:2423). `dashboard.ts` calls `isProcessAlive` (src/dashboard.ts:168).

## plugin-lifecycle.ts

- `teardownAllPlugins(deps)` is called only from `src/local-agent.ts:7274` (src/plugin-lifecycle.ts:231). Each plugin's uninstall runs under the 300 s uninstall cap (`UNINSTALL_TIMEOUT_MS`, `:237`), the same cap the reconcile removal pass uses; a timeout is logged as a warning and the loop moves on (`:242-244`).
- `commandFingerprint` is the SHA-256 of `installCmd`, `updateCmd` (empty when unset) and `runCmd`, joined by NUL (src/plugin-lifecycle.ts:95-100).

- Cooldowns and timeouts are constants: install, update and uninstall each take 5 minutes (src/plugin-lifecycle.ts:73-75). A run command takes 1 minute (src/plugin-lifecycle.ts:78). A failed attempt is not retried for 10 minutes (src/plugin-lifecycle.ts:79). The install command runs under the install cap, and `execCommand` rejects on timeout (src/plugin-lifecycle.ts:146; the contract is at :59-62).
- `reconcilePlugins(desired, deps)` reads the local state first (src/plugin-lifecycle.ts:130). A plugin that is not ready is installed and run, unless its last attempt is inside the cooldown (src/plugin-lifecycle.ts:138-147). A ready plugin is updated when its version or command fingerprint has changed (src/plugin-lifecycle.ts:153-165). A failed install, update or run stores `lastAttemptAt` and `lastError` (src/plugin-lifecycle.ts:182-203); a plugin that was ready keeps its `ready` flag through that failure. A ready plugin with no stored command fingerprint gets one backfilled without a re-run (src/plugin-lifecycle.ts:171-179).
- Plugins no longer desired are removed in a second pass: each local plugin not in the desired list runs its `uninstallCmd` under the uninstall cap, and is deleted from the manifest. A failure is logged as a warning, and the pass goes on (src/plugin-lifecycle.ts:207-222).
- Callers: `local-agent.ts` calls `reconcilePlugins` with the desired list (src/local-agent.ts:1941), and with the subset that `legacy(slug)` selects (src/local-agent.ts:2049).
- `ReconcileDeps` (src/plugin-lifecycle.ts:50) gathers every external effect the reconciler uses, so it can be unit-tested in isolation.
- `PluginConfig` (src/plugin-lifecycle.ts:268) is one plugin's config. If two plugin sections share a field name, the later section wins.
- `parseGetConfig` (src/plugin-lifecycle.ts:324) parses a raw get-config response.
- `substituteVars(cmd, vars)` (src/plugin-lifecycle.ts:327) replaces each `${key}` in a command with `vars[key]`; unknown keys stay.
- `unresolvedPlaceholders(cmd)` (src/plugin-lifecycle.ts:334) lists the `${...}` names still in a command.

## post-pull.ts

- **Readers:** `POST_PULL_BUDGET_SEC` is the default wait of `runDeclaredPostPull` through `runPostPull` (`src/post-pull.ts:108`), and the default budget of the `postPull` script in `src/team-scripts.ts:150`. `COLD_PULL_WORST_CASE_MS` has no reader in `src`; only `src/__tests__/post-pull.test.ts:82` uses it, to check that the pull budget leaves room for a cold pull.
- `COLD_PULL_WORST_CASE_MS = 25_000` (src/post-pull.ts:40). `POST_PULL_BUDGET_SEC = 90` is the time the pull waits for the script, and must fit under the pull handler's budget minus a cold pull (src/post-pull.ts:42-48).
- `runDeclaredPostPull(repoPath, { interactive, localConfig })` does nothing when there is no team config (src/post-pull.ts:83), no declared script (src/post-pull.ts:86), or no file at the script path (src/post-pull.ts:90-93). Any error is logged as `postPull: skipped` and the pull goes on (src/post-pull.ts:109-110). When the script outlives the budget, `runPostPull` detaches the child, logs it as orphaned and still running, and returns without an error (src/post-pull.ts:190-204).
- The script path is checked to stay inside the clone, symlinks included (src/post-pull.ts:96-99).
- `runPostPull` runs the script with `process.execPath` in the repo as its working directory (src/post-pull.ts:128-129). It sets `TEAMAI_REPO` and `TEAMAI_POSTPULL_TIMEOUT_SEC` (src/post-pull.ts:134-136). A script that exits non-zero is logged as `postPull: exited <code>` with the output tail, not as `skipped` (src/post-pull.ts:205-216).
- Callers: `runDeclaredPostPull` is imported by `pull.ts` (src/pull.ts:97). `runPostPull` is called from `runDeclaredPostPull` (src/post-pull.ts:108).

## project-agent-root.ts

- `createProjectToolRoots(options)` returns early when the requested tool list is empty (src/project-agent-root.ts:63-65) or when no project config is found (src/project-agent-root.ts:69). It creates each tool root with `ensureDir` (src/project-agent-root.ts:99).
- `isSafeRelativeRoot(root)` (`src/project-agent-root.ts:16-28`): accepts only a relative, dotted root. It refuses an empty root, an absolute path (`:20`), `~` or `~/` (`:22`), and any empty, `.` or `..` segment (`:25`). Backslashes become slashes first (`:18`), and the first segment must start with a dot (`:27`), so `.config/opencode` is accepted: the check at `:27` returns `true`. `createProjectToolRoots` also keeps a tool's declared instance home even when this check refuses it (`:85`).
- `seedInheritedCheckoutRoots(cwd)` returns `not-needed` when the checkout is not its own main checkout (src/project-agent-root.ts:155), or when the original checkout is this one (src/project-agent-root.ts:158). It returns `source-missing` when the original checkout is gone (src/project-agent-root.ts:160). Otherwise it creates the roots and returns `seeded` (src/project-agent-root.ts:161-163).
- `seedProjectAgentRoot(tool, cwd)` creates the roots of one tool (src/project-agent-root.ts:170-171).
- Callers: `init.ts` calls `createProjectToolRoots` after the config is saved (src/init.ts:2985). `hook-handlers.ts` calls `seedProjectAgentRoot` on session start (src/hook-handlers.ts:143).

## projects-cmd.ts

- **Removal rule:** `projectsRemove` does not check whether members use a project. It removes the project from the manifest when it exists (src/projects-cmd.ts:442-458). After the write it warns that directories with the project active fall back to role-only filtering on their next pull, and that the namespace content stays in the team repo, so the next pull can reclaim the copies members deployed from it (src/projects-cmd.ts:459-462).

- `projectsList` runs `autoDetectInit` with `dryRun: true`, so it never persists a migration (src/projects-cmd.ts:46-47). It loads `manifest/projects.yaml` (src/projects-cmd.ts:50) and builds the contribution-target line from the active learnings namespaces (src/projects-cmd.ts:53-56).
- With no manifest it prints that the team repo defines no projects (src/projects-cmd.ts:58-59).
- Callers: the CLI entry calls `projectsList` (src/index.ts:522-523). The write commands in this module, such as `projectsAdd` and `projectsRemove`, go through the manifest-edit helper (src/projects-cmd.ts:296).
- `projectsMembers(projectId)` (`src/projects-cmd.ts:169`) lists a project's members. The members live on the teamai-reports branch and the manifest on the default branch, so the two roots are read separately. With a branch-worktree reports layout it reads the readable reports worktree and exits 1 when that checkout is refused (`src/projects-cmd.ts:179-199`). Otherwise it pulls the team repo, tolerating an offline pull, and reads the local copy. It loads with a dry-run init, so it never persists a migration.
- `projectsAdd` on an HTTP team repo is not refused by a teamai check. `projects-cmd.ts` does not call `assertNotReadOnly`, and `runManifestEdit` (`src/manifest-edit.ts:36-41`) writes the manifest into the local checkout after a pull. The change is then sent by `pushManifestChange`, which calls `pushRepoBranch` (`src/utils/git.ts`). Whether the HTTP source accepts that push was not traced.

## projects.ts

- `validateProjectsManifest(manifest)` (src/projects.ts:170-172) checks a manifest built in memory with the same checks a load applies, and returns it. `projects-cmd.ts:313` calls it before it saves a manifest. It has no other caller in `src`.

- `checkProjectsManifest` throws the first problem it finds, each with its own message: a non-object (src/projects.ts:86-88), a `projects` value that is not an array (src/projects.ts:92-94), a project that is not an object (src/projects.ts:97-99), and invalid `resources` (src/projects.ts:105-106). A duplicate project id also throws (src/projects.ts:119).
- `PROJECT_RESOURCE_TYPES` is `knowledge`, `skills`, `learnings` and `agents` (src/projects.ts:19). `ALL_PROJECT_RESOURCE_TYPES` adds the hand-declared types (src/projects.ts:24).
- `ProjectResourceType` (src/projects.ts:21) is one of `PROJECT_RESOURCE_TYPES`. `AllProjectResourceType` (src/projects.ts:26) is one of `ALL_PROJECT_RESOURCE_TYPES`. `TeamProject` (src/projects.ts:77) is the parsed project row: `id`, `name`, `description` and `resources`.
- `ProjectsManifest` (src/projects.ts:79) is the parsed `manifest/projects.yaml`: a `version` and a `projects` list. A repo may define zero projects, so `projects` defaults to an empty list (src/projects.ts:72-75).
- **Project id:** `isSafeProjectId` (src/projects.ts:45-47, not exported) passes an id that matches `^[A-Za-z0-9._-]+$` and is not exactly `.` or `..`. `ProjectSchema` applies it as a refine on `id` (src/projects.ts:62-64), so a manifest with another id fails to parse. `billing.v2` passes. `a..b` also passes, although the refine message says no `..` (src/projects.ts:63).
- `describeProjects(projects)` (src/projects.ts:195-201) gives one line per project: its name, or its id when it has none, then `: <description>` when there is one.
- `resolveProjectResourceNamespaces({ manifest, activeProjects })` (src/projects.ts:228-253) returns, for each resource type, the active projects' namespaces in order, with duplicates dropped. An id the manifest does not declare throws (`getProjectOrThrow`, src/projects.ts:208-216).
- `findProject(manifest, projectId)` (src/projects.ts:187-189) returns the project with that id, or `undefined`. `getProjectOrThrow` turns that `undefined` into an error that names the unknown project and lists the valid ones (`unknownProjectMessage`, src/projects.ts:204-206).
- `NamespaceMergeMode` (src/projects.ts:336) is `'union'` or `'intersect'`. `mergeNamespaces(roleNamespaces, projectNamespaces, mode)` (src/projects.ts:338-371) merges the role's and the project's namespace lists. In `intersect` mode, `knowledge`, `skills` and `agents` keep only the project names the role also names, when both sides name some. `learnings` is always a union (src/projects.ts:356-372).
- Callers: `push.ts` imports `loadProjectsManifest` and `projectNamespaceEntries` (src/push.ts:40).
- **Load (`loadProjectsManifest`, `src/projects.ts:146`):** an absent `manifest/projects.yaml` returns `null`, meaning the team has no projects. An unreadable or empty file throws. YAML that does not parse throws `Invalid projects manifest YAML` (`src/projects.ts:156-166`). Parsed content goes through `checkProjectsManifest`, which throws the first structural problem. Unknown resource keys do not throw: they only warn (`src/projects.ts:110`).
- **Save (`saveProjectsManifest`, `src/projects.ts:174`):** runs `checkProjectsManifest` first, then creates `<repo>/manifest/` and writes `manifest/projects.yaml` in the team repo path, replacing the file (`src/projects.ts:176-181`). It is called from `src/projects-cmd.ts:328`.

## pull.ts

- **Exports not described above:** `settleLateUsageReport` (`src/pull.ts:124`), which resolves once a usage report that `pull()` stopped waiting for has released its sync locks, so a process that exits right after `pull()` can await it (#1322); `CheckoutRecord` (`:1129`), the per-checkout pull record in `State.lastPullByWorkspace`; `checkoutBaseRevs` (`:1155`), the revisions an unedited copy in a checkout can be at: its push bases newest first, then its last pulled revision, deduplicated, without the forced-full-sync revision (empty with no record, or when a forced full sync left no push base); `addPushBaseRev` (`:1163`), which makes `rev` the newest push base of a record and caps the list at `MAX_PUSH_BASE_REVS`; `CheckoutBases` (`:1296`), either the checkout's own record and revisions (`source: 'checkout'`) or shared revisions with an `unrecorded` flag (`source: 'shared'`); `userScopeRecord` (`:1332`), the user scope's record, derived from the last pulls when an older install has none (#823); `DeliveryGap` (`:1373`), the seven reasons a record's delivery is incomplete, such as `awaiting_full_sync` and `mixed_revisions`; `TeamDelivery` (`:1376`), complete (with key, record and commit) or not (with the gap); `recordedAgentModels` (`:1443`), the agent models last written for a checkout, by stem and tool (#830), empty when nothing is recorded; `deliverySelection` (`:1583`), the selection `localConfig` makes a pull deliver, as the record keeps it; `PullDelivery` (`:1850`), a partition's result: `delivered`, `unchanged` (the fast path), `skipped` (another teamai held the sync lock past the wait) or `failed`; `compileCulture` (`:3385`), the text from a `culture.md`, or null when it cannot be parsed or is empty; `compileClaudemd` (`:3464`), the contents joined without frontmatter, or null when all are empty; `resolveInstructionBlocks` (`:3489`), the instruction blocks for a file write or a session hook, with an unreadable block left undefined so a write keeps what is there (#945); `compileDirectRecallRulesBlock` (`:3655`), the direct recall rules from `block-direct.md` of the recall folder (#1787), in English when the folder has no file for `language`; `compileRecallRulesBlock` (`:3673`), the recall rules from `block.<lang>.md`, where `language: en` drops the Chinese self-exemption (#1014); `liveDeliveredLists` (`:4637`), the delivered git-exclude paths of live checkouts, read-only, leaving out a checkout without `root` (from an older CLI).
- `pull(options)` is the `teamai pull` entry (src/pull.ts:3777). A `--team-ref` with a dry run is refused with exit code 1 (src/pull.ts:3789-3795). The step markers, in order, are: Step 1 refreshes the team repo (src/pull.ts:1905), Step 1b skips the sync when the repo version is unchanged (src/pull.ts:2320), Step 2 syncs each resource type (src/pull.ts:2561), Step 3 cleans tombstoned resources outside dry run (src/pull.ts:2908-2910), Step 3.5 syncs learnings and rebuilds the search index (src/pull.ts:3066), Step 4 deploys built-in skills (src/pull.ts:3077-3078), Step 4.6 deploys built-in agents (src/pull.ts:3113), Step 4b records where each tool took its resources (src/pull.ts:3140), and Step 5 is a no-op (src/pull.ts:3303-3305).
- `checkoutKey(projectRoot)` derives a checkout's key from its managed-MCP workspace id, plus the `.git` file's inode and birth time when `.git` is a file (a linked worktree), or the inode for a directory (src/pull.ts:1059-1071). `liveCheckoutRecords` drops a recorded checkout whose root is no longer live, or whose key no longer matches its root. A record without a root is kept, and so is every record when git cannot name the common directory (src/pull.ts:1085-1106).
- `pullForScope` (`src/pull.ts:1866`): Step 1 (`src/pull.ts:1905`) refreshes the team repo through `refreshTeamRepo` (`src/pull.ts:174`). It then settles placement records against `origin/<default>` for self-mode and pinned checkouts, and saves the state when they change (`src/pull.ts:1960-1977`). A person-started pull, a pinned ref or a recovery error sets exit code 1 (`src/pull.ts:1936`).
- Inherited checkout roots are seeded once per workspace, and the `rootsSeeded` flag is saved in the state (`src/pull.ts:2306-2316`).
- A failed docs sync clears that scope's revision field in the state and saves it, so the next pull syncs again (`src/pull.ts:2734-2742`).
- Step 3 (`src/pull.ts:2908`), outside a dry run, cleans tombstoned resources (`cleanupTombstonedResources`) and inactive namespace skills (`cleanupInactiveNamespaceSkills`).
- The final state save keeps the checkout record's kept push-base revisions (`src/pull.ts:3296-3300`). Step 5 is a no-op for usage, which is reported centrally (`src/pull.ts:3303-3305`); Step 6 shows skill recommendations (`src/pull.ts:3307`).
- Callers from this file: `applyDeliveredGitExclude` (src/pull.ts:4502), `noticeGitExclude` (src/pull.ts:4508), and `injectHooksToAllTools` (src/pull.ts:3717). The post-pull script is imported from `post-pull.ts` (src/pull.ts:97).
- Step 2 (`src/pull.ts:2561-2907`) loops over the resource types and returns at once when `checkoutRemoved()` reports the checkout gone. Rules (`src/pull.ts:2594-2613`): `pullAllRules` runs even for an empty set, to clean stale files; a failed write sets `membersFilesKept`. Env (`src/pull.ts:2642-2679`): `resolvePullEnv` and `deliverableEnvVariables` decide the set; an undeliverable env registers an unresolved scope (`src/pull.ts:2648`) and marks the delivery failed; otherwise `writeResolvedEnv` writes the data home's `env.sh` (`src/pull.ts:2669`), and a throw sets exit code 1. Docs (`src/pull.ts:2696-2750`): a linked docs root is never walked; a failed docs sync sets `docsSyncFailed` and clears the scope's revision field (`src/pull.ts:2741`), so the next pull syncs again. Skills and agents (`src/pull.ts:2754-2811`): a namespace collision (`desired.kind === 'conflict'`) holds the type (`skillsHeld` at `src/pull.ts:2759`, `agentsHeld` at `src/pull.ts:2793`), and the installed copies stay. Other types use `scanTeamForPull` (`src/pull.ts:2804`). Copies are written by `pullItem` under `locatingOnce` (`src/pull.ts:2865`); a failed copy sets `membersFilesKept`. A dry run reports what each type would do (`src/pull.ts:2815-2863`).
- Step 3.5 (`src/pull.ts:3066-3070`) calls `syncLearningsAndRebuildIndex` (defined at `src/pull.ts:2104`). It is skipped on a dry run or an inline run (`src/pull.ts:2106`). It refreshes the learnings branch with `pushIfCreated: false` (`src/pull.ts:2117`), so it never publishes the branch; a failed refresh is debug-logged and the index is built from what exists.
- Steps 3.6 to 4.7 (`src/pull.ts:3073-3137`): `syncManagedInstructions` runs for 3.6 to 3.8 and its result goes to `instructions?.set`. Step 4 runs `deployBuiltinSkills`, Step 4.5 `deployBuiltinRules`, and Step 4.6 `deployBuiltinAgents`; each failure marks `recorder.failed('builtin')`, and a skill failure also goes through `warnStubNotDeployed`. Recall files are removed when recall is off (`removeRecallFilesQuietly`). Step 4.7 (`src/pull.ts:3133-3137`) runs `removeNowFolderCopies` and `pruneAgentFolders` for the resolved agents, outside a dry run.
- Step 4b (`src/pull.ts:3140-3170`): `recordPlaces` receives the places this pull synced. Held skills or agents keep their previous session-tool homes, and each tool that was not reached is passed as `incomplete`. The revision save (`src/pull.ts:3176-3212`): `state[revisionField]` moves to the delivered revision only when there was no submodule failure, no held agent and no kept member file (`src/pull.ts:3212`); the targets are saved unless docs failed; the checkout record receives its selection, push bases, delivered hashes and places (`src/pull.ts:3224-3240`).
- Helpers read in `src/pull.ts:124-358`: `teamFetchedWithinTtl` (146-157) reads `last-fetch.json` beside the clone. `refreshTeamRepo` (174-358): HTTP throws without an API key; self mode runs the `.gitignore` migration (not on a dry run, `src/pull.ts:207`) and reads HEAD, with no `git pull`; the git path returns without fetching when `inline` and the clone was fetched within the TTL, or when `sessionStart` and the last fetch is within 60 seconds (both skipped with `force`, `teamRef` or `fetchTimeoutMs`). An abort at `fetchTimeoutMs` throws with the name `TeamFetchTimeout`. A pin transition saves `repo.ref`; an unpin deletes it. Submodule status is read before and after `submoduleUpdate`; an unreadable status counts as changed. A submodule failure sets `submodulesFailed` and writes no fetch stamp; otherwise the stamp is written.
- The file is 5,245 lines. Read: the sections above, the step markers, the lines cited in the bullets above, Step 2 (`src/pull.ts:2561-2907`), the learnings sync opening (`src/pull.ts:2104-2140`), Steps 3.5 to 4b (`src/pull.ts:3060-3240`), and `refreshTeamRepo` with its helpers (`src/pull.ts:124-358`). Not read: the Step 1 and Step 1b bodies (`src/pull.ts:1905-2320`) beyond the cited lines, the Step 3 and 3b bodies (`src/pull.ts:2908-3060`) beyond the cited lines, the helpers from `src/pull.ts:359` to `src/pull.ts:1865` beyond those cited (for example `cleanupTombstonedResources` at 737, `resolvePullEnv` at 922, `checkoutRecordEntry` at 1252, `editDeliveryRecord` at 1639, `redeployAgentsWithChangedModels` at 1718), and the rest of the file.

## push-file.ts

- `isFilePush(options)` is true when `--file` or `--path` is given (src/push-file.ts:47-48).
- `pushFile` removes a temporary index directory recursively (src/push-file.ts:282). Its open-request lookup has a 30 second timeout, the constant `LOOKUP_TIMEOUT_MS` (src/push-file.ts:337); a constant of the same name is 15 seconds in src/dashboard/self-improvement.ts:196. A lookup failure returns `undefined` (src/push-file.ts:345).
- A benchmark task path must match `benchmarks/<suite>/tasks/<task>.yaml`, with an optional namespace (src/push-file.ts:59-60). A suite whose `suite.yaml` is missing is refused (src/push-file.ts:329-330).
- `destinationOf` returns `{ teamPath }` for a path outside `benchmarks/`, and `{ teamPath, suiteDir }` for a benchmark task path, where `suiteDir` is the part before `/tasks/` (src/push-file.ts:76, :83). A path with a backslash, an absolute path, or an empty, `.` or `..` segment returns `{ refusal }` (src/push-file.ts:66-67), which `pushFile` prints and exits with code 2 (src/push-file.ts:116).
- Callers: `index.ts` imports `isFilePush` (src/index.ts:257) and calls it at :263 to choose `pushFile` or `push`.

## push-namespaces.ts
- `isPlaceableType(type)` is called from `src/push.ts`, `src/push-file.ts`, `src/resources/repo-resource.ts` and `src/workflow/place/team.ts`.

- `isAtSharedRoot(item)` is false for any item with a namespace. For an item without one, it is true unless its first directory under `docs/`, `wiki/` or `prompts/` is a declared namespace (src/push-namespaces.ts:114-118).

- `NAMESPACE_AXIS` maps each placeable type to its axis, such as `skills` to `skills` and `rules` to `knowledge` (src/push-namespaces.ts:69-71).
- `NESTED_PLACEABLE_TYPES` is `docs`, `wiki`, `prompts` and `benchmarks` (src/push-namespaces.ts:100).
- `isPlaceableType(type)` is true when the type is in `PLACEABLE_TYPES` (src/push-namespaces.ts:41, :59-61). `isNestedPlaceableType(type)` is true when the type is in `NESTED_PLACEABLE_TYPES` (src/push-namespaces.ts:103-105).
- `declaredNamespaceFor(item, declaredNamespaces)` returns the namespace only for a nested type, and only when the path segment at the root depth is a declared namespace (src/push-namespaces.ts:130-134).
- Callers: `push.ts` calls `declaredNamespaceFor` (src/push.ts:2256). `resources/desired.ts` calls `placedResourcePath` (src/resources/desired.ts:14).

## push.ts

- `push(options)` is the `teamai push` entry, and it accepts `all`, `role`, `project`, `shared`, `branch` and `carried` (src/push.ts:1266-1267). `explicitBranchRefusal(localPath, branch, selfMode)` is at src/push.ts:1230 (src/push.ts:1230-1234). It returns null for an allowed branch: not in self mode (`:1241`), the ref absent (`:1246`), or no commit that origin lacks (`:1263`). `collectUnsafeDirtyPaths` is at src/push.ts:652.
- Namespace checks: `isSafeNamespaceSegment` runs over the candidate namespaces (src/push.ts:145). `declaredNamespaceFor` fills in the namespace of a nested item (src/push.ts:2256).
- The folder-marker scan calls `holdsMarker` (src/push.ts:2292).
- The sync lock is `SYNC_LOCK_FILENAME` under the data home. Self mode takes it at `src/push.ts:1362-1364` and other modes at `src/push.ts:1431-1433`. Contention sets exit code 1 (`src/push.ts:1366`, `src/push.ts:1437`). The locks are released at `src/push.ts:1421` and `src/push.ts:1446`.
- Exit codes: 2 marks a partial or refused push (`src/push.ts:755`, `src/push.ts:876`, `src/push.ts:1278`), and 1 marks a failure (`src/push.ts:900`, `src/push.ts:1292`, `src/push.ts:1345`).
- Writes: a carried team config (`src/push.ts:1406`), a pending team config (`src/push.ts:1890`), and file content to a target path (`src/push.ts:1740`). State is saved for the records it changed (`src/push.ts:2025`, `src/push.ts:2089`).
- `push(options)` (`src/push.ts:1266`): `--shared` with `--role` or `--project` exits 2; a workspace pinned to a team ref exits 1 and pushes nothing; `--branch` goes through `explicitBranchRefusal` (exit 1 on refusal); `--role` with `--project` exits 2; an invalid package declaration in `teamai.yaml` exits 1. Self mode runs the body in `withKnowledgeWorktree` (`src/push.ts:1398`) under `SYNC_LOCK_FILENAME` in the data home (`src/push.ts:1362`); contention exits 1, and the lock is released in `finally` (`src/push.ts:1421`). Git mode takes the same lock (`src/push.ts:1433`), runs `validateWorkflows`, then `pushCore` (`src/push.ts:1444`), and releases the lock at `src/push.ts:1446`.
- `pushCore` (`src/push.ts:1704`): in git mode it refuses a dirty clone (exit 1, nothing reset). A failed pull sets `teamRepoStale` (`src/push.ts:1897`), and reads after it are treated as the previous pull's. Env edits captured before the reset are put back afterwards (`restorePendingEnvFiles`); a file that cannot be restored sets exit 1 and stops the push. The pending `teamai.yaml` is written back after the reset (`src/push.ts:1890`). With a fresh clone, placement records are reconciled (`reconcilePlacementRecords`, `src/push.ts:2024`); a failure exits 1 and nothing is pushed. Pushed state is saved at `src/push.ts:2544`, and a group that fails saves `pushState` and exits 1 (`src/push.ts:2971`). A config-only edit on an explicit `--branch` goes through `pushTeamConfigOnly` (`src/push.ts:3046`).
- Helpers read: `filterExistingTopLevelPaths` (`src/push.ts:66-87`) keeps the candidates that exist under the repo. `namespaceCandidates` (109) and `resolveActiveProjectNamespaces` (212) give the namespaces a new resource may go to. `warnKeptCopiesTheTeamChanged` (`src/push.ts:387-400`) reads the delivered hashes and judges each modified copy with `judgeCopy`. `createPrWithFallback` (`src/push.ts:436-470`) uses the member's `--provider` over the team's, parses the repo input and falls back to the local remote; `reuseExisting` looks up an open pull request with a 5-second timeout and reuses its URL when found.
- The file is 3,124 lines. Read: the entries above and the sections above, `push(options)` (`src/push.ts:1266-1456`), `pushCore` at the cited points (`src/push.ts:1704-1790`, `1850-1912`, `2012-2036`, `2080-2102`, `2538-2546`, `2940-3045`), and the helpers listed above. Not read: `resolveNamespaceForNew` (294), `placeNewResources` (856), `pushGroup` (996), `itemsChangedOnDefaultBranch` (1505), `defaultBranchGuard` (1623), the rest of `pushCore` (`src/push.ts:1790-1850`, `1912-2012`, `2036-2080`, `2102-2538`, `2546-2940`), and the rest of the file.


## Verified names (gap closure, 2026-12-04)

Facts checked against the source at `56fabd9e` while closing open gaps from the K4 runs. Each bullet is one verified name with its location.

- The overlay is refreshed by refreshRoleAssignment (src/config.ts:237, exported), which calls withLocalMemberSettings (src/config.ts:216) and resolveLegacyRole (src/config.ts:86); resolveLegacyRole returns the config unchanged when the assignment overlay (primaryRole or roleAssignment) is set.
- Every refusal of a tool instance is built by refused(file, reason) at src/tool-instances.ts:94, called from parseToolInstance (src/tool-instances.ts:165) and the other checks in that file; hookChannelsOf (src/tool-registry.ts:287) reads the hook channels of an instance refused for its home.
- declaredTable (src/tool-instances.ts:399) gives the member's own instance (`own`) precedence over the team's and a workspace's team instance over the user scope's of the same name (doc comment, src/tool-instances.ts:395-397); the file header comment near line 26 says a member's own instance replaces the team's.
- The handler is rolesAdd (src/roles-cmd.ts:346), imported and called from src/index.ts:489-490 with the global options and the command options.
- tagsList (src/tags.ts:55) prints the subscriptions with log.info (src/tags.ts:87-89) and the tag table with console.log, and is called from src/index.ts:594 and 602.
- The dry-run refusal is dryRunRefusal (src/dry-run-guard.ts:197), which reads the NO_DRY_RUN_PREVIEW map where 'hooks remove' is listed (src/dry-run-guard.ts:112-120); the command is registered at src/index.ts:1193 and the handler hooksRemove is at src/hooks-cmd.ts:374, which the comment at src/hooks-cmd.ts:375 says runs only after the CLI refuses dry-run (the call site of dryRunRefusal was not read).
- maskValueHeaders (src/mcp-reconcile.ts:1265, module-private) blanks table-header brackets inside multiline values while keeping source offsets, and it is used at src/mcp-reconcile.ts:1245, 1312 and 1321.
- The Pi removal callee is removePiHooks (src/pi-hooks.ts:286), which removes the generated extension when it carries the TeamAI marker; it is called from src/hooks-cmd.ts:126 and src/hooks-cmd.ts:469.
- resolveInitContext (src/init.ts:874) takes the root as cwd for user scope, else resolveAnchors(cwd).workspaceRoot or cwd, and resolveInitScope (src/init.ts:727) decides the scope; `inside` is true when projectRoot differs from cwd.
- promotionListing (src/index.ts:2594) builds the { paths, candidates } list of PromotionCandidate, and the promote command calls it at src/index.ts:2468.
- The git hook check is built in buildGitHookChecks (src/doctor.ts:1045) as hookCheck at src/doctor.ts:1056-1063.
- Corrected: the invalid-config message is logged, not thrown: log.error(`Invalid teamai.yaml: ...`) at src/config.ts:323, then null is returned; the thrown message with that wording is TeamConfigNotFoundError, 'Team config (teamai.yaml) not found. Check your repo path.' (src/config.ts:917).
- The `doctor --json` report is built as `const report: DoctorReport` at src/doctor.ts:1306 inside exported `doctor()` (src/doctor.ts:1187), printed by `emitReport` (src/doctor.ts:1158), with the not-initialized report built at src/doctor.ts:1203; `doctor()` is called from src/index.ts:438.
- `reconcileOpencodePlugin` at src/hooks.ts:3853 (rule documented at src/hooks.ts:3841-3852) keeps one teamai OpenCode plugin in the user plugin dir under HOME, removes a project-scope copy via `removeOpencodeHooks(baseDir, 'project')`, and deletes the copy from the earlier home via `removeOpencodePlugin`; its callers are src/hooks.ts:4120 (the `opencode` branch of `injectHooksToAllTools`) and src/hooks.ts:4346 (`reconcileHooksToAllTools`).
- Two GitLab init error messages exist in src/init.ts: `selectInitProvider` (src/init.ts:839-844) throws '--provider gitlab needs this GitLab instance configured. Set GITLAB_URL to its base URL ... and GITLAB_TOKEN, then run teamai init again...', and `newTeamConfigProvider` (src/init.ts:866-870) throws 'Creating teamai.yaml records the team's provider, and <baseUrl> is a self-hosted GitLab that is not configured...'.
- `assertHttpEndpoint` is exported at src/local-agent.ts:588, returns void, and throws `Endpoint must be an http(s) URL: <endpoint>` (it is not an exit); its callers are src/source.ts:768 (`sourceAddHttp`), src/init.ts:945 (which rethrows as 'HTTP endpoint is required.'), and src/local-agent.ts:7013.
- `sourceList` (src/source.ts:693) builds the output inline: git sources with `(synced)` or `(not yet synced)` status, and the HTTP source's endpoint, resource counts and bound projects via `describeLocalAgent` (lazy import of src/local-agent.ts).
- In `hooksInject` (src/hooks-cmd.ts:147) the dry run reconciles with `dryRun` (src/hooks-cmd.ts:157), skips the Codex trust step (src/hooks-cmd.ts:161), returns early when reconcile failed (src/hooks-cmd.ts:170-172), and stops at src/hooks-cmd.ts:175-178 after logging '[dry-run] Would inject hooks into configured AI tool settings.'
- The Codex checks come from `codexHookTrust` (src/doctor.ts:750), which asks `codex app-server` read-only for `hooks/list` (doc at src/doctor.ts:745) and adds the 'Codex builds agree' check (src/doctor.ts:757); its checks are merged into `doctor()` at src/doctor.ts:1250.
- The installation method is decided in `describeInstallation` (src/installations.ts:88), where `managedByVolta` (src/installations.ts:90) selects the 'volta' method (src/installations.ts:92-93) from the set in `InstallationMethodSchema` (src/installations.ts:18).
- The plain digest is `generateDigest` in src/digest.ts:495, called from the `digest` command at src/index.ts:1444-1445; the `digest --json` failure report is a separate module, src/digest-failures.ts.
- `describeInstallation` (src/installations.ts:88) sets `managedByVolta` at src/installations.ts:90 from `isVoltaPackageImage` (imported from src/install-prefix.ts:8) on the entry or its prefix, and the Volta upgrade hint is at src/installations.ts:252-253.
- projectsRemove(projectId, options) is defined at src/projects-cmd.ts:442 and called by the CLI action at src/index.ts:574-575.
- installedMcpEntries(target, options) at src/mcp-reconcile.ts:1653 reads the installed entries of an MCP target, and the private someMcpEntryInstalled at :2069 checks whether any of its targets has one.
- localMcpManifestPath(localConfig) at src/mcp-reconcile.ts:1744 returns <data home>/managed-local-mcp.json and is used at :1719, :1782, :2734 and :3532.
- skillShow(name, options) at src/skill-cmd.ts:52 resolves through locateSkill (src/skill-cmd.ts:210): the team repo root's skill first, then each namespace's, in either form (lines 213-214); the CLI is src/index.ts:353.
- Ownership messages are at src/source.ts:1188 (Cannot change overlapping skill directory boundaries ... Ownership record) and src/source.ts:1715 (Kept ... because another source installation owns it), with the record path from getSourceManifestPath (src/source.ts:149).
- getSourceManifestPath(sourceName, localConfig) at src/source.ts:149 returns <getSourceDir(sourceName)>/installations/<sha256 of the base dir and repo localPath>.json; callers include src/source.ts:338, :352, :575, :580, :607, :677, :681 and :1009.
- rolesUpdate(id, options) is defined at src/roles-cmd.ts:482 and called by the CLI action at src/index.ts:510-511.
- The deep-enrich-plan command at src/index.ts:1986 takes --wiki-root, --codebase and --max-modules <n> (default '0'), and writes one line of JSON (JSON.stringify(planned)) to stdout.

## Update lock: directory case and failure reporting (gap closure, 2026-12-04)

- **Exports not described above:** `LOCK_BASENAMES` (`src/update.ts:914`), the shared named locks the acquire family writes, without a `.lock` suffix: `.update-lock`, `.sync-lock`, `.reports-lock`, `.learnings-lock`, `.bootstrap-lock`, `.local-agent-sync-lock` and `.source-lifecycle-lock`; `isCacheValid` (`src/update.ts:353`), true while the last update check is less than `ttlMs` old (default `CACHE_TTL_MS`), and false for a missing or unparseable time; `lockHolder` (`:390`), this process's identity as a lock holder (`pid`, `startedAt` on its own clock, and `startTicks` and `pidNamespace` where known); `LockHolderFields` (`:414`), the holder identity fields `startedAt`, `startTicks` and `pidNamespace`, each read as absent when mistyped; `LockHolder` (`:424`), the inferred type of a lock file's payload: `pid`, the optional `owner`, and the holder fields; `LockDirectoryGoneError` (`:697`), what `acquireLock` rejects with when the lock's directory is gone and it was asked not to create it (`createParent: false`, `:800`); `UpdateOptions` (`:1530`), the `check`, `dryRun`, `verbose` and `silent` options of `update()`.

### 1. Acquiring the lock, and a directory at the lock path

- The lock path is `~/.teamai/.update-lock`, from `getUpdateLockPath` (src/types.ts:2019-2020).
- `acquireLock(lockPath?, { dryRun, signal, createParent })` is the acquire function (src/update.ts:729-732). It resolves the path, then takes the fast path through `createOrInspect` (src/update.ts:757 reads `first`; `createOrInspect` is at src/update.ts:553-558).
- `createOrInspect` tries `exclusiveCreate` first (src/update.ts:554). `exclusiveCreate` writes a temp file and `fse.link`s it to the lock name (src/update.ts:575-580). On EEXIST it returns false (src/update.ts:581-582). Any other link error falls back to `exclusiveCreateInPlace`, which opens with flag `wx` (src/update.ts:592-600).
- `acquireLock` never calls `stat`, `isFile` or `mkdir` on the lock path itself. Its only `ensureDir` is on the parent directory (src/update.ts:754, guarded by `createParent`).
- The read that reveals a directory is in `inspectLock`, which calls `readRegularFile(resolved, 'utf-8')` (src/update.ts:476).
- `readRegularFile` (packages/shared/src/regular-file.ts:75) calls `openRegularFile` (packages/shared/src/regular-file.ts:52), which opens with the `NONBLOCKING_READ` flags, `O_RDONLY | O_NONBLOCK` on non-Windows (packages/shared/src/regular-file.ts:16, used at :52-53 and :57). It then checks `stats.isFile()` and throws `NotRegularFileError` when that is false (packages/shared/src/regular-file.ts:63).
- `NotRegularFileError` reports the kind as `a directory` (`kindOf` at packages/shared/src/regular-file.ts:24-37, class at packages/shared/src/regular-file.ts:39-50).
- `inspectLock` catches only ENOENT (missing), and EACCES or EPERM (treated as held). Any other error is rethrown (src/update.ts:480-483). So a directory error propagates out of `lockState` and `createOrInspect`.
- No EISDIR handling exists in src/update.ts or packages/shared/src/regular-file.ts. The directory case is caught by the `isFile()` check, not by an errno code.
- `acquireLock` converts the error into a thrown `Error`, not a `false` return. The catch branch for `NotRegularFileError` is at src/update.ts:796-798, with the message `Cannot acquire lock <lock>: <lock> is a directory, not a lock file. Remove it, then run the command again.` Other errors take the generic message path at src/update.ts:800-804.
- The dry-run path (src/update.ts:746) also goes through `lockState`, so a directory at the lock path makes `--dry-run` callers throw the same message.
- The directory is never reclaimed. `inspectLock` throws before any owner is parsed, so no stale verdict is reached (src/update.ts:476, 482). `removeDeadFile` uses the same `inspectLock` (src/update.ts:661).
- `teamai doctor --fix` does not list it. `walkLockCandidates` includes only `entry.isFile()` entries whose name is in `LOCK_BASENAMES` or ends in `.lock` (src/update.ts:950), and skips `.git` and `node_modules` directories (src/update.ts:948), and `listZombieLocks` swallows read errors (src/update.ts:982-988).
- An existing E2E test pins this message for `.sync-lock` through `push --dry-run`, not for `.update-lock` through `teamai update` (src/__tests__/e2e/lock-filesystem-errors.test.ts:42).
- Probe on Darwin (node, not the CLI): `fs.promises.open(dir, O_RDONLY|O_NONBLOCK)` succeeds, `stat().isDirectory()` is true, `fs.promises.link(file, dir)` fails EEXIST, and `writeFile(dir, {flag:'wx'})` fails EEXIST. This confirms the sequence above on this platform.

### 2. Reporting the busy lock, and who sets the exit status

- The busy-lock warning is `log.warn('Another update is in progress, skipping')`, at two sites:
  - The other-installation branch: src/update.ts:1265-1268 (`acquireLock` at 1265, the warn at 1268). It returns `'skipped'`.
  - The install branch: src/update.ts:1387-1390 (`acquireLock` at 1387, the warn at 1390). It returns `'skipped'`.
- A busy lock is a `'skipped'` outcome, not `'failed'`. Only `doUpdate` returns `UpdateOutcome` (src/update.ts:1229).
- `doUpdate` has two callers: `update()` (src/update.ts:1578) and the hook update handler (src/hook-handlers.ts:507-508).
- The test asserts the warn and that `log.persist` is not called (src/__tests__/update.test.ts:679-683).
- The `teamai update` action in src/index.ts:765-771 awaits `update(...)` with no local catch.
- `update()` (src/update.ts:1558) sets `process.exitCode = 1` only when `doUpdate` returns `'failed'` (src/update.ts:1578-1579). A busy lock therefore exits 0.
- A thrown `acquireLock` error (the directory case) is not caught in `doUpdate`, because both acquire calls are outside the try blocks (src/update.ts:1265, 1387). It propagates out of `update()` and the action.
- The top-level handler is `program.parseAsync().catch(reportCommandError)` (src/index.ts:2728). `reportCommandError` logs the message on one line and sets `process.exitCode = 1` (src/index.ts:91-96). So the directory case exits 1 with that message.
- Hook path: `updateHandler` (src/hook-handlers.ts:504-515) throws only on `'failed'` or `'unreachable'`, and returns `{ outcome }` on `'skipped'`. A busy lock is therefore a non-error hook result. A directory throw reaches the hook dispatcher as a thrown error.

### 3. Release, stale detection, and cleanup

- Ownership is recorded in `heldLockOwners` (src/update.ts:375). Entries are added on each successful acquire (src/update.ts:760, 777, 789). It is a `Map<string, string>` from the resolved lock path to this process's owner id (src/update.ts:375). `isHolderGone` treats a holder whose owner it still holds as live (src/update.ts:524), and `sweepHeldLocksOnExit` removes the locks it still holds when the process exits and clears the map (src/update.ts:888-902).
- `releaseLock` (src/update.ts:815-838) returns at once when this process holds no owner for the path (src/update.ts:817-818). It leaves the file when the on-disk owner differs from its own (src/update.ts:828). It removes the file otherwise (src/update.ts:831) and clears the map entry in `finally`.
- `doUpdate` releases in two `finally` blocks: src/update.ts:1281-1283 for the other-installation branch, and src/update.ts:1521-1522 for the install branch.
- `withFileLock` (src/update.ts:845-872) releases in `finally` for its callers. The update command does not use it.
- Stale detection: `inspectLock` (src/update.ts:472-506) reads the file, then:
  - A missing file is `missing`.
  - An unreadable file (EACCES or EPERM) is `live`.
  - An unparseable file or one with no owner is `live`, with a warning (src/update.ts:490-493).
  - A parsed holder is stale only if `isHolderGone` says so (src/update.ts:496).
  - Before returning stale, it re-reads the file and compares contents, to avoid removing a lock another process just replaced (src/update.ts:499-501).
- `isHolderGone` (src/update.ts:519-545): a holder with no process at its pid is gone (`'other'`, src/update.ts:528-529). A lock from another pid namespace is held for `FOREIGN_HOLD_MS` = 3,600,000 ms (src/update.ts:509, 533-540).
- The pid probe is `signalPid(pid, 0)` in packages/shared/src/process-group.ts:282. A `gone` result gives verdict `'other'` (packages/shared/src/process-group.ts:274-283).
- Reclaim: when the first attempt reports `stale`, `acquireLock` takes a reclaim sentinel (`<lock>.sentinel`, src/update.ts:767-770), re-checks at src/update.ts:774, then renames a new payload over the stale file (src/update.ts:786-788). So a stale lock from a dead process is replaced by the next `acquireLock` caller, whichever command it is. `teamai update` is one such caller when it reaches acquire.
- Exit sweep: `ensureExitSweep` registers `process.on('exit', sweepHeldLocksOnExit)` once, on the first real lock (src/update.ts:906-911). `sweepHeldLocksOnExit` removes each held lock whose on-disk owner still matches (src/update.ts:888-901; the read at :891, removal at :895). This covers only normal JavaScript exits. SIGKILL is not covered (src/update.ts:881-886 comment).
- Doctor cleanup: `teamai doctor --fix` calls `removeZombieLocks` (src/doctor.ts:1226-1228). Its roots are the teamai home, plus the business repo's `.teamai` when set (src/doctor.ts:845-851). A zombie is a file with a dead pid (src/update.ts:965-971, `isDeadPidLock`). Ownerless locks are never listed (src/update.ts:974-977 comment). Removal goes through `acquireLock` and `releaseLock` (src/update.ts:1000-1006).

## Verified names (gap closure, run 97)

- `lockState(resolved)` (`src/update.ts:465`) returns `'live'`, `'stale'` or `'missing'` by taking the state of `inspectLock`; the stale verdict carries the dead holder (`src/update.ts:467-475`).

## Verified names (gap closure, round 2)

- The plan step is the plan function at src/self-improvement.ts:217, and its output as steps.plan is what wouldImprove reads at src/self-improvement.ts:44-56.
- hooksList has no printed read-only message: the only read-only text in src/hooks-cmd.ts is the code comment at line 190, and a grep for read-only finds no string literal.
- The rejected handler promise is captured by Promise.allSettled (src/hook-dispatch.ts:231) and recorded as an error (src/hook-dispatch.ts:282-285), which runDispatch logs with log.debug (src/hook-dispatch-cli.ts:441-443), so the Error thrown at src/hook-handlers.ts:511 does not escape the dispatch.
- contribute.ts:460 reads the attempt through attemptMarker, defined at src/launch-context.ts:88, and no function with attempt in its name is defined in the src/contribute*.ts or src/import-*.ts files.
- The enrich manifest path is path.join(outputDir, '_manifest.json') at src/enrich-with-ai.ts:533, and src/dry-run-guard.ts:149 only lists the codebase enrich-write command as writing it, with no path logic of its own.
- Neither init nor uninstall removes .update-lock by name: init.ts:1284 and init.ts:1342 only list it in generated .gitignore text, and uninstall.ts names only the sync lock (uninstall.ts:2872) and the runs-removal lock taken at uninstall.ts:4012-4025, never .update-lock.
- No function named commit exists in the score code: the word appears only in comments at src/score-commands.ts:379 and src/score-drain.ts:369, and the function that publishes pending labels and pushes them is pushPending at src/score-commands.ts:375.
- mcp list prints no unset message of its own: the text "X reads V, which is not set" is in describeEnvAdvisory at src/env-advisories.ts:143-152, which mcpList reaches through reportMissingSecrets (src/env-advisories.ts:109-113) in the no-server branch of src/mcp-cmd.ts (its other branch was not traced).
- getRoleOrThrow (src/roles.ts:245-250) throws 'Unknown role "<id>". Valid roles: ...' for an unknown role, and its only callers are src/roles.ts:261-262.
- The plain-HTTP refusal is "plain HTTP is not supported; use HTTPS or SSH" at src/providers/git/repo-url.ts:56, reached through parseGenericGitRepoInput (repo-url.ts:116-117), which src/providers/git/index.ts:71 and :98 call; the init.ts call path was not traced.
- The progress callback reaches the drive only at src/workflow-commands.ts:747 (shortcut.progress for the local drive), while neither start call (startAsCli at :711 or client.start at :712) passes a progress field, so lines from those branches never reach say.
- Both guards are inside try blocks: the size guard at src/dashboard-collector.ts:769 sits in the try at :766 whose catch (:773) returns null (:776), and the guard at :866 sits in the try at :863 whose catch at :919 continues the loop.
- The only tests naming .update-lock are unit tests (src/__tests__/update.test.ts:77 mocks getUpdateLockPath; src/__tests__/lock-atomic.test.ts:691), and the E2E tests lock on .sync-lock (e.g., src/__tests__/e2e/autocompact-pull.test.ts:165), so no E2E run covers it.
