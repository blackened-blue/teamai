# Module Detail: Packages Core (shared, provider-core, runtime-kit, runtime-paseo, runtime-protocol, runtime-sandbox)
<!-- search-anchor: Module Detail: Packages Core (shared, provider-core, runtime-kit, runtime-paseo, runtime-protocol, runtime-sandbox), log.ts, packages/runtime-paseo/src/runtime.ts, packages/runtime-sandbox/src/runtime.ts, packages/runtime-sandbox/src/main.ts, packages/runtime-paseo/src/conversation.ts, packages/runtime-sandbox/src/providers/container.ts, packages/runtime-sandbox/src/prompt.ts, runtime.ts, main.ts, local-driver.ts, CANCEL_FAILED, tool_unavailable, tool_failed, sandbox_failed, bad_option, stderrMode, NotRegularFileError, offerSignedIn, oneBuildPerKey, streamOfLine -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Internal detail for core packages (shared, provider-core, runtime-kit, runtime-paseo, runtime-protocol, runtime-sandbox). |
| **Architecture layer** | As in the module index for the same files |
| **Upstream components** | Callers are listed per file where the code shows them |
| **Downstream components** | See each file's I/O notes |
| **Code entry** | Exports cited per file |
| **Core mechanisms** | Not applicable as a summary; see each file section |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per file |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Detail reference for the files listed in [29_Module_Index_Packages_A.md](./29_Module_Index_Packages_A.md). The index gives each file's role. This page gives the internal detail the index lacks: data read and written, config and protocol shapes, failure conditions, state paths, and callers.

**Scope.** The 89 non-test `.ts` files under `src/` of six packages: `shared` (15), `provider-core` (2), `runtime-kit` (8), `runtime-paseo` (25), `runtime-protocol` (3), `runtime-sandbox` (36). Test files and `__tests__/` are excluded. The `testing/` helper folders are included because they are not test files. The file list was checked against the repository: the `find` count matches the index.

**Grouped sections.** Most files have their own section. Eighteen files share five headings, where the files are small helpers or test helpers that serve one role: `this-machine.ts` with `provider-commands.ts`, `providers/native.ts` with `seatbelt.ts` and `bwrap.ts`, `providers/vercel.ts` with `vercel-copy.ts`, and the `testing/` folders of runtime-sandbox (6 files) and runtime-paseo (5 files). Each grouped heading names every file it covers.

**Commit.** `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Every citation points at this commit. Paths are repo-relative from the `teamai-cli` checkout.

**How to read the citations.** `file:line` gives the line of the code shown. Citations for large files cover the exports and the states they handle, not every line. A note names what was not traced and what was searched. Notes used:

- `not read`: the line was located by grep, and the body was not opened.
- `body not read`: only the declaration was read.
- `located by grep, not read`: a declaration or constant seen only in grep output.

**Later revision (coverage pass 2).** These runtime-sandbox files were read in full, and their sections now state the facts with Read-verified lines: `judge.ts` (`:1-350`), `warm.ts` (`:1-240`), `providers/cli.ts` (`:1-146`), `providers/native.ts` (`:1-363`), `providers/vercel-copy.ts` (`:1-234`), together with `this-machine.ts`, `provider-commands.ts` and `host-commands.ts`. The paseo `daemon/client.ts` (`:1-185`) was read in full too. **Later revision (coverage pass 3).** These files were then read in full, and their sections state the facts with Read-verified lines: `providers/container.ts` (`:1-672`), `providers/sbx.ts` (`:1-547`), `sign-in.ts` (`:1-202`), `providers/seatbelt.ts` and `bwrap.ts` (full files), `attempt-socket.ts` (`askSocket`, `:280-319`), `runtime.ts` (`:370-591`), `exec.ts` (`:200-497`), `prompt.ts` (`:95-214`), `providers/vercel.ts` (`authOf`, `:30-200`), and the testing helpers `harness.ts`, `native-harness.ts`, `process-provider.ts`, `this-machine.ts`, `vercel-fake-sdk.ts` (the parts that define the fakes), and `leaks.ts` (`:1-100`). Still open: `leaks.ts` `:101-131` (`closeLeftovers` body), `vercel-fake-sdk.ts` `Command` and `Snapshot` bodies (`:69-128`), and `native-harness.ts` `:100-152` (`placeIn`, `openPlace`, `exec`, `startOn`). The `container.ts` JSDoc at `:332-336` duplicates a stale comment and is noted, not re-described.

**Shorthand.** Inside a section, a bare `(:NN)` or `:NN-MM` refers to the file named in that section heading, and the first mention in each bullet gives the full repo-relative path.

**Callers.** Found by `grep -rw` for each export name across `src/` and `packages/`, excluding test files, `__tests__/`, `testing/` and the defining file. Up to three are listed per export.

## Table of contents

1. Package: shared (15 files)
   - cli-path.ts · debug-log.ts · entries-under.ts · fs-failure.ts · home.ts · json.ts · log.ts · lookpath.ts · timer.ts · type-of-service.ts · yaml.ts · exec.ts · redact.ts · regular-file.ts · process-group.ts
2. Package: provider-core (2 files)
   - contract.ts · registry.ts
3. Package: runtime-kit (8 files)
   - answering.ts · journal.ts · ledger.ts · outer.ts · places.ts · repository.ts · serve.ts · wake.ts
4. Package: runtime-protocol (3 files)
   - protocol.ts · state-root.ts · step-runtime.ts
5. Package: runtime-paseo (25 files)
   - main.ts · options.ts · process-state.ts · usage.ts · offer.ts · providers.ts · wake.ts · journal.ts · sandbox.ts · workspace.ts · host-commands.ts · judge.ts · conversation.ts · runtime.ts · daemon/address.ts · daemon/host.ts · daemon/sign-in.ts · daemon/client.ts · daemon/app-client.ts · daemon/connect.ts · testing/ (asar.ts, attempt-socket.ts, fake-daemon.ts, harness.ts, suite.ts)
6. Package: runtime-sandbox (36 files)
   - main.ts · options.ts · provider.ts · journal.ts · journal-root.ts · sweep.ts · deadline.ts · bounded-tail.ts · attempt-socket.ts · outer.ts · wrapper.ts · runtime.ts · exec.ts · step.ts · prompt.ts · judge.ts · sign-in.ts · loopback.ts · warm.ts · this-machine.ts and provider-commands.ts · host-commands.ts · providers/cli.ts · providers/container.ts · providers/sbx.ts · providers/vercel.ts and vercel-copy.ts · providers/native.ts, seatbelt.ts, bwrap.ts · testing/

Naming note: some files share a name across packages (`journal.ts`, `wake.ts`, `outer.ts`, `main.ts`, `judge.ts`, `host-commands.ts`, `runtime.ts`). Each section sits under its package heading, so the anchors above are the ones in each package.

## Package: shared (`packages/shared/src/`)

Files: 15. Cited paths are repo-relative from `/Users/blackened-blue/Desktop/codespaces/teamai-cli`.

### cli-path.ts

- **Constant:** `CLI_DETECT_TIMEOUT_MS = 5_000` (`packages/shared/src/cli-path.ts:14`), used as the `timeout` of the `where` call (`:70`) and of the `which` and login-shell calls (`:91`, `:105`).
- **External commands run:** Windows runs `where $PATH:<cmd>` (`:66`), so only PATH entries are searched; POSIX runs `which <cmd>` (`:87`), then `bash` and `zsh` with `-lc 'command -v "$1"'` (`:99`, `:101`). Each result is kept only if `existsSync` is true (`:75`, `:94`, `:108`).
- **Invalid input:** on Windows a name containing `:`, `*` or `?` returns null without running `where` (`:63`). `isBareCommandName` accepts `^[^\s/\\:*?]+$` only (`:144`). `resolvePathCommand` returns null for a non-bare name (`:153`).
- **Failure:** a non-zero exit or a throw from `where`, `which` or a shell returns null (`:76-78`, `:95-97`, `:109-111`). Nothing throws.
- **`pickWindowsCommand(whereOutput)`:** returns the first line ending in `.exe`, `.cmd` or `.bat` (`:33`), then the best extension within that line's directory, in `WIN_EXEC_EXTENSIONS` order (`:38-44`). Returns null when no line has an executable suffix (`:35`, `:46`). The extensionless npm shim is never picked, since CreateProcess cannot start it (`:20-22`).
- **Platform injection:** `resolveCliPath(cmd, platform)` takes the platform as a parameter (`:134`) so the Windows branch runs on CI hosts that are not Windows (`:125-126`).
- **Callers:** `src/launch-registry.ts:247` (`resolveCliPath`, `resolvePathCommand`), `src/providers/cnb/cnb-cli.ts:61` (`resolveCliPath`), `src/codex-trust.ts:118` (`isBareCommandName`).

### debug-log.ts

- **File:** `<getUserHome()>/.teamai/debug.log` (`packages/shared/src/debug-log.ts:26-28`). The path is resolved on first use and cached in `_logFilePath` (`:36-42`).
- **Rotation:** `MAX_LOG_BYTES = 5 * 1024 * 1024` (`:18`). `maybeRotate` renames the file to `debug.log.1` when its size is at least that (`:74-77`), overwriting the previous backup. Total disk is at most twice the limit (`:15`).
- **Directory:** `ensureLogDir` runs `mkdir -p` once per process (`:59-60`). If the directory existed when the process started and is now gone, it is not recreated (`:52-57`). The comment gives the reason: an uninstall removed the home while the process ran.
- **Write:** `writeToFile(level, msg)` (`:89`) appends `<ISO timestamp> [LEVEL] msg\n` with `appendFileSync` (`:96-98`). Levels are `'DEBUG' | 'WARN' | 'ERROR'` (`:89`).
- **Re-entrancy:** the `_writing` flag returns early when already set (`:90`) and is cleared in `finally` (`:102`).
- **Failure:** every error is swallowed (`:99-100`). The function never throws.
- **Test helpers:** `_setLogFilePath` (`:109-113`) and `_resetState` (`:116-121`). No caller outside tests was found.
- **State cleared:** no code path deletes `debug.log`. Only rotation renames it.
- **Callers:** `src/hook-fast-path.ts:249` and `:291` (`writeToFile('DEBUG', ...)`). `log.ts` calls it at `packages/shared/src/log.ts:84`, `:88`, `:91`.

### entries-under.ts

- **Function:** `entriesUnder(dir)` (`packages/shared/src/entries-under.ts:10`) returns `{ relative, entry }` for every entry under `dir`, breadth first (`:12-23`).
- **Reads:** `fs.readdirSync(path.join(dir, folder), { withFileTypes: true })` (`:17`).
- **Links:** a folder is entered only when `entry.isDirectory()` is true (`:21`). A symbolic link is listed and not entered, so links out of `dir` are not followed.
- **Failure:** no try/catch (`:17`), so an unreadable or missing folder throws the fs error to the caller.
- **Caller:** `src/session-flow/sync.ts:960` (`entriesUnder(from).some(({ entry }) => entry.isFile())`).

### fs-failure.ts

- **Schema:** `FsFailureSchema` (`packages/shared/src/fs-failure.ts:8-12`) requires `code` (non-empty string), an optional `path`, and `message`. An error without a code does not parse.
- **`isMissing`:** `ENOENT` or `ENOTDIR` (`:18`).
- **`isPermissionDenied`:** `EACCES` or `EPERM` (`:23`).
- **`cannotReadBecause`:** returns the text `it has no permission to read it` for permission errors, else `reading it failed (<message>)` (`:27-29`).
- **`canList(folder)`:** runs `fs.accessSync(folder, R_OK | X_OK)` (`:37`) and returns true on success (`:39`). A failure that parses and is missing returns true (`:45`). Other parsed failures, such as a permission error, return false (`:45`). A non-parsing error is rethrown (`:43`).
- **Callers:** `packages/runtime-paseo/src/offer.ts:166` (`canList`), `packages/runtime-paseo/src/usage.ts:65` (`isPermissionDenied`), `packages/runtime-paseo/src/conversation.ts:166` (`cannotReadBecause`).

### home.ts

- **`normalizeHomePath(home)`** (`packages/shared/src/home.ts:16-24`): only on `win32` (`:17`). It rewrites `/c/...` and `/cygdrive/c/...` to `C:\...` (`:18-23`). Other paths are returned unchanged.
- **`getUserHome()`** (`:42-44`): returns `installHome ?? memberHome()`.
- **`useInstallHome(home)`** (`:52-54`) sets the module variable `installHome` (`:46`) for the rest of the process. `usesInstallHome()` reports whether it was set (`:57-59`).
- **`memberHome()`** (`:62-75`): takes `HOME`, then `USERPROFILE`, then `os.homedir()` (`:63-65`). When all three are empty it throws `Error('Unable to determine the user home directory: ...')` (`:67-72`). The result is passed through `normalizeHomePath` (`:74`).
- **`legacyUserHome()`** (`:86-107`): returns `os.homedir()` when it differs from `getUserHome()` (`:104-106`). Returns null when they agree or when either lookup throws (`:92`, `:101`). It exists so `~/.netrc` readers can fall back to the old location (`:81-84`).
- **`expandHome(p)`** (`:112-119`): expands `~/`, bare `~`, and on Windows `~\` (`:114`), joining onto `getUserHome()` (`:115`).
- **Callers:** `src/tool-home.ts:72` (`usesInstallHome`), `src/utils/import-lock.ts:53` (`memberHome`), `src/providers/gitcode/gitcode-api.ts:108` (`legacyUserHome`), `src/migrate.ts:755` (`expandHome`).

### json.ts

- **Schemas:** `JsonValueSchema = z.json()` (`packages/shared/src/json.ts:4`). `JsonObjectSchema = z.record(z.string(), JsonValueSchema)` (`:12`). Its copy drops `__proto__` keys (`:11`).
- **`isJsonObject(value)`** (`:22-27`): false for null, undefined and arrays (`:23`). True only when the prototype is `Object.prototype` or null (`:24-26`). Dates, Maps and class instances are false.
- **`parseJson(text)`** (`:33-35`): returns `JSON.parse(text)` with no copy (`:34`), so a `__proto__` key stays. Invalid JSON throws the `SyntaxError` from `JSON.parse`. Nothing catches it here.
- **`JsonSyntax`** (`:46`) is `'json' | 'jsonc' | 'json-comments' | 'json5'`. The comment at `:37-45` says how each is parsed and edited.
- **`mapStrings(value, rewrite)`** (`:49-56`): replaces each string at any depth. Object keys are kept (`:54`).
- **`lenientList(element)`** (`:59-61`): each element is `.nullable().catch(null)`, and nulls are dropped (`:60`). One bad entry does not fail the list.
- **Callers:** `src/mr-hint.ts:65` (`lenientList`), `src/uninstall.ts:2368` (`mapStrings`), `src/member-settings-report.ts:215` (`parseJson`).

### log.ts

- **Module state:** `verboseEnabled`, `silentMode`, `stderrMode`, all false at start (`packages/shared/src/log.ts:5-7`).
- **Setters:** `setVerbose` (`:11-13`), `setSilent` (`:15-17`), `isSilent` (`:19-21`). `setStderrOnly(s)` (`:28-33`) returns the previous value so a caller can restore it (`:29-32`).
- **Progress marker:** env `TEAMAI_PROGRESS_STREAMS` (`:40`). The mark is `\u001e` (`:42`). `streamOfLine` splits a line by that mark (`:45-47`). `withoutStreamMarks` removes it (`:50-52`).
- **`writeInfoLine(line)`** (`:55-63`): writes to stdout unless `stderrMode` (`:56-57`). In `stderrMode` with the env set to `'1'`, each line gets the mark and goes to stderr (`:58-59`). Otherwise it goes to stderr unmarked (`:61`).
- **`log.info`, `log.success`, `log.warn`, `log.dim`** return early when silent (`:67`, `:71`, `:75`, `:97`). They print through `writeInfoLine`.
- **`log.persist(msg)`** (`:83-85`): writes a `WARN` line to debug.log only, with no console output.
- **`log.error(msg)`** (`:86-89`): calls `console.error` with a red cross (`:87`) and writes an `ERROR` line (`:88`). It has no silent check and no `stderrMode` check.
- **`log.debug(msg)`** (`:90-95`): always writes a `DEBUG` line (`:91`). It prints to the console only when verbose and not silent (`:93-94`).
- **`spinner(text)`** (`:106-119`): loads `ora` with a dynamic import (`:107`). Silent mode gets a no-op spinner (`:109-111`). A stderr with zero columns disables it (`:116-118`).
- **Callers:** `src/skill-content.ts:108` and `:138` (`setStderrOnly`), `src/workflow/drivers/local/local-driver.ts:1545` (`streamOfLine`), `src/push.ts:446` (`spinner`), `src/index.ts:1727` (`writeInfoLine`).

### lookpath.ts

- **Constants:** `DEFAULT_WIN_PATHEXT = '.EXE;.CMD;.BAT;.COM'` (`packages/shared/src/lookpath.ts:22`). `WIN_EXEC_EXTENSIONS = ['.exe', '.cmd', '.bat']` (`:28`). `SAFE_BIN_RE = /^[A-Za-z0-9][A-Za-z0-9._-]*$/` (`:31`).
- **Options:** `LookPathOptions` (`:12-20`) takes `platform`, `pathEnv`, `pathExt` and `delimiter`, each defaulting to the process value.
- **`candidateNames(bin, platform, pathExt)`** (`:44-64`): returns `[bin]` off Windows (`:49`). On Windows it adds each PATHEXT extension in exact, lower and upper case (`:51-60`).
- **`isPresent(candidate, requireExecute)`** (`:66-78`): `statSync` must find a regular file (`:68-70`). `accessSync(X_OK)` runs only when `requireExecute` is set (`:72`). Any throw returns false (`:75-76`).
- **`pathDirs(options)`** (`:85-90`): reads `pathEnv` or `process.env.PATH ?? Path ?? ''` (`:87`). Strips quotes (`:89`) and drops empty entries (`:89`).
- **`findOnPath(bin, options)`** (`:103-118`): returns null for a name not matching `SAFE_BIN_RE` (`:104`). Otherwise it tries each directory and each name (`:109-115`) and returns the first hit (`:113`).
- **`isOnPath`** (`:98-100`) is `findOnPath(...) !== null`.
- **Callers:** `src/codex-trust.ts:119` (`findOnPath`), `src/mcp-reconcile.ts:325` (`isOnPath`), `src/bundled-runtime.ts:290` (`pathDirs`), `packages/runtime-paseo/src/sandbox.ts:59` (`findOnPath`).

### timer.ts

- **Constant:** `MAX_TIMER_MS = 2 ** 31 - 1` (`packages/shared/src/timer.ts:2`). A longer `setTimeout` delay fires at once in Node, so callers compare against this.
- **Callers:** `src/workflow/worktree.ts:579` (the ternary that skips the timer above the limit), `src/workflow/confined-step.ts:18` (import).

### type-of-service.ts

- **Augmentation:** `declare module 'node:net'` adds an optional `setTypeOfService` to `Socket` (`packages/shared/src/type-of-service.ts:3-8`).
- **Marker:** `IGNORED` is `Symbol.for('teamai.typeOfServiceRefusalIgnored')` (`:11`). It is set on the prototype (`:36`) so a second call returns early (`:24`).
- **`ignoreTypeOfServiceRefusal()`** (`:19-37`): returns early when the prototype has no `setTypeOfService` (`:22-24`), which is true before Node 24 (`:21`). It wraps the prototype method (`:26-34`). An `Error` with code `EINVAL` is swallowed and `this` returned (`:30`). Any other error is rethrown (`:32`).
- **Callers:** `src/index.ts:121` (called at module load), `packages/runtime-kit/src/serve.ts:126`.

### yaml.ts

- **`parseYaml(text)`** (`packages/shared/src/yaml.ts:16-26`): parses with `resolveKnownTags: false` (`:17`).
- **Tags kept as written:** `READ_AS_WRITTEN` lists `set`, `omap`, `pairs`, `binary`, `timestamp`, `js` (`:6-7`). Warnings for those tags are not emitted (`:20`). Every other warning goes to `process.emitWarning` (`:19-21`).
- **Failure:** the first document error is thrown (`:23`). An empty document returns null (`:25`, via `toJS`, see the comment at `:14`).
- **Callers:** `src/benchmark/arm-workflow.ts:127` (`parseYaml`), `src/benchmark/suite.ts:11` (import).

### exec.ts

- **Types:** `ExecOptions` (`packages/shared/src/exec.ts:16-21`), `ExecResult` (`:23-27`), `CommandExecutor` (`:29-33`). The executor type is the injection point for tests.
- **`execCommand`** (`:35-100`): spawns through `cross-spawn` with `shell: false` (`:40-44`) and `windowsHide` (`:45`). The default timeout is `120_000` ms (`:51`).
- **Streaming:** `options.stream` mirrors output to the process stdout and stderr (`:68`, `:74`, `:89-92`).
- **Timeout:** the child is signalled with `signalChild` (`:78`). The promise rejects with `Command timed out after <N>ms: <command, redacted>` (`:79-81`).
- **Other outcomes:** a child `error` event rejects (`:84`). A close resolves with `code ?? 1` (`:97`).
- **`probeBinary(binary, args, executor)`** (`:102-116`): timeout `5_000` (`:108`). A non-zero code returns `''` (`:110`). Any throw returns `''` (`:113-115`). It never rejects.
- **`probeVersion(binary, {env, cwd}, executor)`** (`:122-148`): creates a temp folder with `mkdtemp` under `os.tmpdir()` and prefix `teamai-version-` (`:127`). Returns `''` if that fails (`:129`). It points `XDG_DATA_HOME`, `XDG_CACHE_HOME` and `XDG_STATE_HOME` inside it (`:134-136`). The folder is removed with `rm -r` in `finally` (`:146`).
- **`formatCommand`** (`:150-156`): quotes each argument not matching `^[a-zA-Z0-9_./:@=+-]+$` with `JSON.stringify` (`:151-153`).
- **`captureTail(child, maxChars)`** (`:165-183`): keeps only the last `maxChars` characters (`:171`). The reader collapses whitespace (`:181`).
- **`detachPipe` / `detachChild`** (`:191-210`): drop `data` listeners and resume the stream (`:192-193`). `unref` the socket (`:196`). `detachChild` unrefs the child (`:205`) and detaches both pipes (`:207`, `:209`). The comment at `:185-190` says closing the pipe instead would send SIGPIPE to a child that keeps writing.
- **`batchLaunchOf(executable, args, comspec)`** (`:238-256`): applies only to `.cmd` and `.bat` (`:239`). Returns `{ ok: false }` for an argument with a newline (`:244-246`). Returns `{ ok: false }` when the escaped line is over `CMD_MAX_COMMAND_LINE = 8191` (`:213`, `:250-252`). On success it returns `comspec /d /v:off /s /c "<line>"` (`:255`).
- **`onChildPath`** (`:262-271`): a bare name is searched in the child's PATH with each `WIN_EXEC_EXTENSIONS` value (`:266-268`). `pickWindowsCommand` chooses the result (`:270`).
- **`windowsBatchOf`** (`:274-278`): runs only on `win32` (`:277`). cmd.exe comes from `process.env.ComSpec`, else `%SystemRoot%\System32\cmd.exe` (`:275`).
- **`spawnCommand`** (`:287-293`): throws an `Error` when the batch launch is refused (`:290`). A batch file runs through `nodeSpawn` with `windowsVerbatimArguments` (`:292`). Anything else goes through `cross-spawn` `spawn` (`:292`).
- **`spawnCommandSync`** (`:299-305`): does not throw. A refused batch launch returns an object with `error` and `stderr` set (`:302`).
- **`Processes`** (`:308-315`) is the interface a module uses to receive its process functions. `HOST_PROCESSES` (`:318`) is the host's implementation.
- **Callers:** `src/git-hook.ts:104` (`execCommand`), `src/agent-version.ts:71` (`probeBinary`), `src/workflow/confined-launch.ts:83` (`probeVersion`), `src/hook-dispatch-cli.ts:286` (`captureTail`), `src/post-pull.ts:199` (`detachChild`), `src/providers/github/gh-cli.ts:2` (`spawnCommand`), `src/session-flow/adapters/index.ts:37` (`HOST_PROCESSES`).

### redact.ts

- **`sanitizeGitUrl(text)`** (`packages/shared/src/redact.ts:40-42`): replaces `scheme://user@` with `scheme://***@` (`:41`).
- **`redactGitCredentials(text, secrets)`** (`:45-53`): applies `sanitizeGitUrl` (`:46`), then masks `Authorization: Basic|Bearer` values (`:46`). Then it replaces each non-empty explicit secret with `***` (`:48-50`).
- **Constants:** `SECRET_NAME_PATTERN` for env names (`:59`). `MIN_ENV_VALUE_LENGTH = 8` (`:62`). `MIN_DECLARED_SECRET_LENGTH = 4` (`:65`).
- **`SECRET_PATTERNS`** (`:79-97`): ordered `[label, regex]` pairs for vendor tokens, JWTs, PEM blocks and similar. A match is kept unchanged when its `passedOver` group takes part (`:70-78`, `:175-177`).
- **Other patterns:** `KV_PATTERN` for `key=value` (`:100-101`). `BEARER_PATTERN` (`:104`). `JOINED_WORDS_PATTERN` keeps prose such as `Bearer authentication-scheme` (`:107`, `:181-183`). `CONNECTION_STRING_PATTERN` masks a password in `proto://user:pw@host` (`:110-111`).
- **`collectEnvSecrets(env)`** (`:129-144`): skips values shorter than 8 (`:133`). Skips names that do not match `SECRET_NAME_PATTERN` (`:135`). Skips a value that is an existing absolute path (`:139`), such as `SSH_KEY_PATH`.
- **`redact(text, options)`** (`:150-190`): layer 1 masks literal env values, longest first (`:158-159`). A value under 8 characters matches only as a whole token (`:164-166`). Layer 2 runs the shape patterns unless `patterns === false` (`:173-187`).
- **`redactJson(value, envSecrets)`** (`:197-209`): masks strings with `patterns: false` (`:199`). Recurses through arrays (`:201`) and objects, masking keys and values (`:205`). Other values are returned unchanged (`:208`).
- **`redactWithEnv(text, env)`** (`:215-217`) combines both layers with `collectEnvSecrets`.
- **Callers:** `src/session-flow/scrub.ts:222` (`redactJson`), `src/dashboard-collector.ts:119` (`redactWithEnv`), `src/env-resolution.ts:480` (`collectEnvSecrets`), `src/clone.ts:74` (`redactGitCredentials`).

### regular-file.ts

- **Open flags:** `NONBLOCKING_READ` is `O_RDONLY | O_NONBLOCK` off Windows (`packages/shared/src/regular-file.ts:16`). `NONBLOCKING_READ_NO_LINK` adds `O_NOFOLLOW` (`:19`). Reason: a FIFO planted at a path blocks a plain read (`:8-10`).
- **`NotRegularFileError`** (`:39-49`): has a `kind` from `kindOf` (`:24-36`): `a link`, `a pipe`, `a directory`, `a device`, `a socket` or `a special file`. The message says teamai does not read or write it (`:46`).
- **`openRegularFile(file)`** (`:52-54`) and **`openRegularFileWith`** (`:56-70`): open with the given flags (`:58`). After `handle.stat()` a non-file throws `NotRegularFileError` (`:63`). The handle is closed on error (`:67`).
- **`readRegularFile(file, encoding?)`** (`:75-83`): reads through `openRegularFile`, then closes the handle in `finally` (`:81`).
- **`readRegularFileNoLink(file, encoding?)`** (`:92-110`): `lstat` first (`:93`). A symbolic link throws `NotRegularFileError` (`:95`). The open uses `NOFOLLOW` (`:99`). An `ELOOP` error is converted to `NotRegularFileError` (`:101`).
- **`openRegularFileSync` / `readRegularFileSync`** (`:116-144`): the same check on a file descriptor (`:121-125`).
- **Write:** `NONBLOCKING_CREATE` is `O_NONBLOCK | O_NOFOLLOW | O_CREAT` off Windows (`:154`). `openRegularFileForWrite(file, {append, mode, read})` (`:161-185`) uses `O_APPEND` or `O_TRUNC` (`:166`). `ENXIO` and `ELOOP` become `NotRegularFileError` (`:169`, `:171`). A non-file result throws (`:178`).
- **Write helpers:** `appendRegularFile` (`:188-196`), `writeRegularFile` (`:199-207`), `writeRegularFileSync` (`:210-233`), `writeNewFileSync` (`:241-244`). `writeNewFileSync` removes the target with `rmSync` (`:242`) and then writes with flag `'wx'` (`:243`), so a second writer fails.
- **`copyRegularFile(from, to)`** (`:253-277`): copies in 1 MiB chunks (`:246`, `:264-268`). A symbolic link at `to` is unlinked first (`:259`). The mode is applied with `chmod` (`:270`).
- **`copyRegularTree(from, to, options)`** (`:360-364`): refuses a destination at or inside the source, by device and inode (`:361`, `isAtOrInside` `:307-322`).
- **`copyEntry`** (`:366-394`): applies `filter` (`:367`). Creates folders recursively (`:372`). Copies a link as a link (`:385-388`). A FIFO or device throws (`:381`). `makeWay` applies the `existing` policy (`:383`).
- **`makeWay`** (`:325-351`): a folder at `to` throws (`:334`). `keep` returns false (`:338`). `fail` throws `EEXIST` (`:340`). `replace` unlinks the target (`:342`).
- **`renameRetrying`** (`:404-420`): on Windows, `EACCES`, `EPERM` and `EBUSY` are retried for up to `RENAME_RETRY_MS = 60_000` (`:397`, `:414-416`). The backoff steps by 10 ms up to 100 ms (`:407`, `:417`).
- **`stagingFolder(to)`** (`:426-428`) returns `.<name>.<8 hex>.staging` beside `to`. `isStagingName` matches that form (`:431-435`).
- **`mergeRegularTree(from, to)`** (`:442-465`) renames each entry into `to`, recursing into folders present in both (`:447-449`). A file or link at `to` is replaced by a rename (`:458`).
- **`moveRegularTree(from, to)`** (`:472-496`) renames, or on `EXDEV` copies to a staging folder, renames it into place (`:486-490`), then removes `from` (`:495`). It throws `EEXIST` when `to` exists (`:475`).
- **Callers:** `src/utils/fs.ts:472` (`mergeRegularTree`), `src/migrate.ts:518` (`copyRegularTree`), `src/session-flow/session-publish.ts:91` (`writeRegularFile`), `src/session-flow/session-publish.ts:92` (`renameRetrying`), `src/resources/skills.ts:1548` (`NotRegularFileError`).

### process-group.ts

Scope note: the file is 887 lines. This section covers its exports and the states it handles. It does not repeat every helper.

- **Purpose:** the module comment (`packages/shared/src/process-group.ts:2-8`) says it owns process identity, every signal teamai sends (`signalPid`, `signalGroup`, `signalChild`), and the stop of detached groups and attached commands.
- **Process reads:** `readProcesses` (`:43-67`) reads `/proc` on Linux when `fromProc` returns a value (`:49-56`). Otherwise it runs `ps` with `LC_ALL=C` (`:63`) and `timeout: PS_TIMEOUT_MS = 5_000` (`:19`, `:63`). A `ps` error resolves undefined (`:64`). Each read is published on the diagnostics channel `teamai:process-read` (`:25`, `:33-35`, `:53`, `:60`).
- **`/proc` parsing:** `statFields` (`:95-104`) reads ppid (field 4), pgid (field 5), foreground (field 8) and start ticks (field 22). `bootTime` reads `btime` from `/proc/stat` (`:110-114`). `USER_HZ = 100` (`:107`). `procProcesses` (`:122-150`) returns undefined when `/proc` cannot be read (`:129-131`, `:133`).
- **Identity schema:** `ProcessIdentitySchema` (`:197-205`) has `pid`, `startTicks`, `pidNamespace`, `start`, `spawnedAt` and `startedAt` (an ISO string transformed to milliseconds, `:204`).
- **Verdicts:** `ProcessVerdict` is `'same' | 'other' | 'foreign' | 'unknown'` (`:214`). `isSameProcess` (`:274-291`) returns `foreign` for another pid namespace (`:278`). It returns `other` when `signalPid(pid, 0)` says gone (`:284`) and `same` when the pid is refused, below 2 (`:286`). It returns `unknown` when the record keeps no start (`:288`). Otherwise `verdictOf` compares the start (`:290`, `verdictOf` `:244-267`).
- **Leeway constants:** `SPAWN_LEEWAY_MS = 10_000` (`:217`). `CLOCK_STEP_MS = 5_000` (`:220`).
- **Namespace:** `ownPidNamespace` readlinks `/proc/self/ns/pid` (`:846-848`) on Linux only (`:845`). It is cached in `ownNamespace` (`:231-236`).
- **`identityOf(pid)`** (`:294-298`) returns `{ pid, startTicks?, pidNamespace? }`.
- **Group records:** one file per group, `group-<pid>.json` (`:326`, `:329`, `:345`), in the caller's directory. `GROUP_FILE` matches that name (`:329`). The legacy `group.json` is also written (`:323`, `:369`).
- **First write:** `recordGroup(child, dir, {isAttached})` (`:342-373`) writes `{ pid, spawnedAt, tree? }` before it returns (`:351-352`). It reads the start after the spawn (`:356`). It then rewrites the file with the start (`:364-365`). It skips the rewrite when the child has exited or the file is gone (`:361`).
- **Pending writes:** `pendingStarts` (`:332`) is keyed by resolved directory. `stopRecordedGroup` waits for it first (`:446`).
- **Atomic write:** `writeGroup` writes `<file>.<pid>.tmp` and renames it (`:420-429`). Failure is swallowed (`:426-428`).
- **`stopRecordedGroup(dir)`** (`:444-469`): reads each record (`:450-451`). A record that does not parse is removed, since `readGroup` returns undefined (`:487-492`) and the removal at `:465` runs. A record from another namespace is kept as unconfirmed (`:455`). A `tree` record goes to `stopTree` (`:455`). Otherwise `endGroup` runs (`:455`). An unconfirmed record that found processes is rewritten with a `left` list (`:459`). The function returns the pids it could not confirm (`:468`).
- **`recordedGroups`** (`:472-484`) lists files matching the group pattern or `group.json`. A missing directory gives an empty list (`:477-478`).
- **Signal outcomes:** `SignalOutcome` is `'sent' | 'gone' | 'denied' | 'refused'` (`:509`). `isSignallable` requires a safe integer above 1 (`:499-501`). `sendSignal` refuses a non-signallable pid, or a group on Windows (`:513`). `ESRCH` returns `gone` (`:522`). `EPERM` returns `denied` (`:524`). Other errors are rethrown (`:525`).
- **`signalChild(child, name)`** (`:539-543`) refuses a child with no pid or a pid that is not signallable (`:540`). It otherwise calls `child.kill(name)` (`:542`).
- **`mayBeRunning(pid)`** (`:549-551`) is true unless `signalPid(pid, 0)` says `gone`.
- **`endGroup(group)`** (`:568-595`): on Windows it returns `unreachable` (`:569`). A group with no live signal returns `gone` (`:571`). No process table gives `unconfirmed` (`:575`). A leader with another start gives `gone` (`:579`). A leader that is not the same gives `unconfirmed` (`:581`). Otherwise it sends SIGTERM (`:582`), polls every 50 ms for up to 100 probes (`:585-592`), and sends SIGKILL at probe 100 (`:586-588`).
- **`stopTree(recorded)`** (`:683-692`) also stops the starter's group when `starterGroup` is set and that group's leader is gone (`:687`, `stopLeftStarterGroup` `:606-623`).
- **`stopRecordedTree`** (`:698-714`): returns `unconfirmed` when the process table is missing (`:702`) or the verdict is `unknown` or `foreign` (`:706`). It keeps the `left` entries that still run (`:709`). It returns `gone` when nothing is found (`:711`).
- **`endProcesses(found)`** (`:721-735`) sends SIGTERM (`:724`). It then polls and sends SIGKILL at probe 100 (`:732`). It returns false when the table cannot be read (`:724`).
- **`descendantsOf(pid)`** (`:652-654`) returns descendants, deepest first (`:674`). Unreadable table gives an empty list (`:653`).
- **`signalStillRunning(found, name)`** (`:742-746`) signals only entries whose start still matches (`:745`). It returns undefined when the table cannot be read (`:744`).
- **`stopProcess(child, exit, detached)`** (`:755-824`): returns a stop function, memoized in `stopping` (`:756`, `:823`). On Windows it runs `taskkill` with `TREE_KILL_FLAGS = ['/T', '/F']` (`:752`, `:786-788`). Detached children get `signalGroup` (`:762`). Attached children collect `descendantsOf` (`:793`) and signal them (`:795`). It escalates to SIGKILL after `STOP_GRACE_MS = 5_000` (`:749`, `:800`).
- **`ownGroups()`** (`:392-413`) returns undefined on Windows (`:393`). It reads `/proc/self/stat` on Linux (`:399`), else runs `ps -o pgid=,tpgid= -p <pid>` (`:396`).
- **`liveStartOf(pid)`** (`:858-887`) is the start read used by `isSameProcess`. It returns `{ ticks, at: NaN }` when only the ticks are known (`:886`).
- **Callers:** `src/workflow/worktree.ts:581` (`stopProcess`), `src/workflow/runtimes/host.ts:194` (`recordGroup`), `src/workflow/drivers/local/local-driver.ts:349` (`stopRecordedGroup`), `src/hook-command.ts:56` (`signalChild`), `src/utils/fs.ts:542` (`isSameProcess`), `src/utils/fs.ts:453` (`identityOf`), `src/pid-monitor.ts:238` (`mayBeRunning`), `src/utils/git.ts:440` (`descendantsOf`), `src/env-exec.ts:77` (`ownGroups`), `src/pid-monitor.ts:83` (`tellProcessRead`), `src/workflow/fleet/beats.ts:9` (`STOP_GRACE_MS`).

## Package: provider-core (`packages/provider-core/src/`)

Files: 2.

### contract.ts

- **Types:** `RepoInfo` (`packages/provider-core/src/contract.ts:1-8`), `PrCreateOptions` (`:10-19`), `PullRequestRef` (`:21-26`), `CommitRef` (`:28-32`), `CiStatus = 'passed' | 'failed' | 'pending' | 'none'` (`:34`).
- **`PullRequestLookup`** (`:36-40`): `findOpen(ref)` and `history(ref)` are required. `checks(ref)` is optional (`:39`).
- **`PullRequestRecord`** (`:42-46`) is a union on `state`: `open`, `closed` with `closedAt`, and `merged` with `closedAt` and an optional `merge` (`:43-45`).
- **`endedRequest({...})`** (`:50-56`) maps a provider's raw state. `opened`, `reopened` and `open` become `open` (`:51`). Any state other than `merged` becomes `closed`, with `closedAt ?? openedAt` (`:53`). `merged` keeps `merge` (`:55`).
- **`mergedAs({head, commit})`** (`:58-60`) returns `{head, commit}` only when both are truthy, else undefined (`:59`).
- **`Provider<TMergeRequest>`** (`:74-89`) is an interface only. It has `parseRepoInput` (`:76`), `isAuthenticated` (`:77`), `authenticate` (`:78`), `ensureInstalled` (`:79`), `cloneRepo` (`:80`), `createRepo` (`:81`), `createPullRequest` (`:82`), `pullRequests: PullRequestLookup | null` (`:83`), optional `fetchMergeRequest` (`:84`), optional `listOrgRepos` (`:85`), optional `organizationExists` and `getOrganizationCreateUrl` (`:86-87`), and `getDefaultEmailDomain` (`:88`). The file itself performs no I/O.
- **Errors** (each sets `this.name`): `RepoNotFoundError` with message `Repo "<repo>" not found.` (`:91-96`). `OrganizationNotFoundError(org, createUrl?)` (`:98-108`). `RepoCreatePermissionError(repo, createUrl?)` (`:110-120`).
- **Callers:** `src/init.ts:2469` (`instanceof RepoNotFoundError`), `src/init.ts:2514` (`instanceof OrganizationNotFoundError`), `src/providers/gitlab/gitlab-api.ts:544` (`mergedAs`). The `src/providers/cnb/cnb-cli.ts:8` import of the two error classes comes through the re-export at `src/providers/types.ts:4-10`.

### registry.ts

- **Types:** `ProviderDefinition` (`packages/provider-core/src/registry.ts:1-7`) has `name`, `hosts`, `defaultEligible` (comment `:4`: `TEAMAI_DEFAULT_PROVIDER` may select it), and `create()`. `ProviderRegistry` (`:9-15`).
- **`makeProviderRegistry(definitions)`** (`:18-56`) builds maps from one ordered list.
- **Invalid input, thrown at build time:** a duplicate `name` throws `Duplicate provider: <name>` (`:32`). A duplicate host throws `Duplicate provider host: <host>` (`:41`). Hosts are lowercased before the check (`:39`).
- **`defaultIds`** holds only definitions with `defaultEligible` true (`:36`).
- **`nameForHost(host)`** lowercases its input (`:52`) and returns undefined for an unknown host.
- **`create(name)`** (`:54`) returns undefined for a name that is not registered, and otherwise calls that definition's `create()`.
- **Callers:** `src/providers/registry.ts:42` (`REGISTRY = makeProviderRegistry(DEFINITIONS)`), `src/providers/registry.ts:10` (import).

## Package: runtime-kit (`packages/runtime-kit/src/`)

Files: 8. These helpers are shared by the Paseo, T3 and sandbox step runtimes.

### answering.ts

- **`Answering`** (`packages/runtime-kit/src/answering.ts:11-18`) exposes `handlers`, `isAnswering(op)` and `settled()`.
- **`answering(handlers)`** (`:21-64`) wraps each handler in `counted` (`:26-45`). The wrapped handler set covers `init`, `open`, `exec`, `prompt`, `cancel`, `collect`, `reattach`, `close` (`:49-56`), and `wake` when present (`:57`).
- **Counting:** `inFlight` is a per-op counter (`:23`). It goes up on entry (`:29`) and down in `finally` (`:38-43`). A request with no `op` is not counted in `inFlight` (`:27`, `:29`) but is still added to `pending` (`:31`, removed at `:36`).
- **`isAnswering(op)`** is `inFlight.has(op)` (`:59`). **`settled()`** awaits `Promise.allSettled(pending)` (`:61`), so a handler that throws still counts as settled.
- **Caller:** `packages/runtime-paseo/src/runtime.ts:447` (`answering({ init: answerOne, ... })`) and `:6` (import).

### journal.ts

- **Record types:** `RecordRead<TRecord>` (`packages/runtime-kit/src/journal.ts:18`) is `found`, `missing` or `unreadable` (with `file` and `why`). `RecordStore<TRecord>` (`:20-34`) has `read`, `write`, `update`, `remove`, `keys` and `file`.
- **File pattern:** `<dir>/<encodeURIComponent(key)>.json` (`:38`).
- **`read(key)`** (`:40-59`) reads through `readRegularFileSync` (`:45`). `ENOENT` gives `missing` (`:47`). Any other read error gives `unreadable` (`:49`). The text is parsed with `schema.safeParse(JSON.parse(text))` (`:53-55`). A failed parse gives `unreadable` with `z.prettifyError` (`:55`). A thrown parse gives `unreadable` (`:57`).
- **`write(key, record)`** (`:61-71`): creates `dir` with mode `0o700` (`:62`). Writes `<file>.<pid>.<uuid>.tmp` with mode `0o600` (`:63`, `:66`). Renames it into place (`:67`). Removes the temp in `finally` (`:69`). A crash mid-write leaves the previous record (comment `:10`).
- **`update(key, change)`** (`:76-89`) holds the key (`:77`). An `unreadable` record throws `<file> cannot be read (...), so it is not written over.` (`:82`). `change` returning undefined writes nothing (`:85`).
- **`remove(key)`** (`:90`) is `rmSync` with `force`. **`keys()`** (`:91`) lists `*.json` files, decodes the names, and sorts them. It returns `[]` when `dir` is missing.
- **Hold constants:** `HoldPidSchema` (`:97`). `HOLD_STALE_MS = 60_000` (`:103`).
- **`holdAt(file)`** (`:106-121`) reads the text and `mtimeMs` (`:111-112`). `ENOENT` gives undefined (`:114`). The pid is the first token of the text (`:118`).
- **`releaseHold({file, text})`** (`:127-142`) renames the hold aside (`:131`). If the aside text differs from `text`, it links the aside back to `file` (`:138`), so a hold another process took over is put back. The aside file is removed in `finally` (`:140`).
- **`holdFile(dir, file)`** (`:145-181`) writes the hold text `<pid> <uuid>` to a temp file (`:149-150`, `:156`). It then tries `linkSync` (`:157`). `EEXIST` is the only error that loops (`:161`). A live holder whose pid `mayBeRunning` and whose hold is younger than `HOLD_STALE_MS` makes it wait 50 ms (`:169-171`). Otherwise the stale hold is released (`:176`).
- **`hold(dir, key)`** (`:191-221`): the file name is the first 32 hex characters of the SHA-256 of the key (`:192`). Calls within one process queue on `queued` (`:184`, `:195-197`). A wait longer than `HOLD_STALE_MS` stops waiting for an in-process holder (`:207`). The result is a release function. If `holdFile` throws, `done()` runs and the error is rethrown (`:217-219`).
- **Callers:** `packages/runtime-t3/src/journal.ts:191` (`recordStore(placesDir, PlaceSchema)`), `packages/runtime-paseo/src/journal.ts:269` (`hold(path.join(root, 'opening'), ...)`), `packages/runtime-paseo/src/journal.ts:274` (`hold(path.join(root, 'providers'), url)`).

### ledger.ts

- **Types:** `OpEnd` (`packages/runtime-kit/src/ledger.ts:4`) is every `OpState` except `running`. `CancelMark = 'cancelled-unseen' | 'cancel-unread'` (`:7`).
- **`OpLedger<TRun>`** (`:15-57`): `write`, `end`, `endsOf`, `settle`, `unkept`, `forget`, `begin`, `running`, `finish`, `abandon`, `locate`, `handleOf`, `mark`, `takeMark`, `knows`.
- **`ENDS`** (`:60`) is the set of events that end an op: `ready`, `exited`, `finished`, `woken`, `cancelled`, `failed`.
- **`endLine(ended)`** (`:63-86`) maps an `OpEnd` to a protocol line. `exited` is written with `boundedStdout` (`:79`). A `finished` drops `state` and sets `event: 'finished'` (`:69-71`).
- **`opLedger({name, write})`** (`:89-165`):
  - `counted` (`:98-106`) adds one to `ends` for each `ENDS` event (`:100`). It records a handle from an `accepted` line (`:102`). Then it writes (`:105`).
  - `settle(ended, keep)` (`:108-132`) calls `keep`. If `keep` returns a promise, its rejection goes to `answerUnkept` (`:125`). A synchronous throw does too (`:128`).
  - `answerUnkept` (`:114-118`) stores the end in `unkept` (`:115`). It then writes a `notice` line: `Runtime <name> could not record how <op> ended (<why>), so only this runtime process remembers that end, until the place closes.` (`:116`), followed by the end line (`:117`).
  - `finish({op, run, ended, keep})` (`:146-150`) does nothing unless `runs.get(op) === run` (`:147`). Otherwise it deletes the run and settles (`:148-149`). This is the rule that only the first end counts.
  - `begin` (`:141-144`), `abandon` (`:151-153`), `locate` (`:154`), `takeMark` (`:157-162`, which deletes the mark on read), `knows` (`:163`).
- **Callers:** `packages/runtime-paseo/src/runtime.ts:71` (`opLedger({ name: 'paseo', ... })`), `packages/runtime-t3/src/runtime.ts:144` (`opLedger<Running>`), `packages/runtime-sandbox/src/runtime.ts:2` (import). `packages/runtime-sandbox/src/exec.ts:2` and `prompt.ts:2` import the type `OpLedger`.

### outer.ts

- **Wrapper name:** `WRAPPER_PREFIX = 'teamai-sandbox-'` (`packages/runtime-kit/src/outer.ts:21`).
- **Schemas:** `OuterHandleSchema` requires non-empty `place` and `socket` (`:24`). `AgentSchema` is a non-empty string or null (`:29`). `RegisterSchema` is `{register:{agent}}` (`:32`). `ConnectedSchema` is `{connected:{agent}}` (`:35`).
- **`registerLine(agent)`** (`:38-40`) returns the JSON line ending in `\n`.
- **`socketOf(outer)`** (`:43-51`) parses the outer handle as JSON and picks `socket`. Invalid JSON or a missing `socket` gives undefined (`:47`, `:49`).
- **`unsafeDirOf(socket)`** (`:54-69`) returns undefined when the parent directory is missing (`:66`). Otherwise it must be a directory owned by the current uid with mode `& 0o077 === 0` (`:68`). Otherwise it returns a reason string.
- **`registerThrough({outer, agent})`** (`:83-124`):
  - No socket gives `{ok:false}` (`:86`).
  - An invalid agent gives `{ok:false}` (`:89`).
  - An unsafe directory gives `{ok:false}` (`:92`).
  - `net.connect(socket)` (`:95`). A readline error destroys the client and resolves `{ok:false}` (`:102-106`).
  - A `connected` line for the same agent settles `connected` `{ok:true}` (`:110`). A socket close settles it `{ok:false}` (`:116`).
  - On connect it writes `registerLine(agent)` (`:120`) and resolves `{ok:true, close, connected}` (`:121`). `close` ends the client (`:121`).
- **Callers:** `packages/runtime-paseo/src/conversation.ts:734` (`registerThrough({ outer: through.outer, agent: ... })`), `packages/runtime-t3/src/place.ts:92` (`registerThrough({ outer, agent: null })`), `packages/runtime-sandbox/src/attempt-socket.ts:31` (`OuterHandleSchema.parse`).

### places.ts

- **`PlaceWork`** (`packages/runtime-kit/src/places.ts:7-17`) has `track`, `settled`, `release`, `isReleased` and `reopen`.
- **`placeWork()`** (`:19-56`) keeps a `working` map of pending promises by handle (`:20`) and a `released` set (`:21`).
- **`track(handle, work)`** (`:24-38`) adds the promise (`:27`). Its `done` callback removes it and deletes the handle when the set is empty (`:29-33`). The callback runs on both settle paths (`:35`).
- **`settled(handle, ms)`** (`:39-51`) returns true at once when nothing is pending (`:42`). Otherwise it races `allSettled` with a timer that resolves false after `ms` (`:44-47`).
- **`release`** adds the handle to `released` (`:52`). **`isReleased`** reads it (`:53`). **`reopen`** removes it (`:54`).
- **Caller:** `packages/runtime-t3/src/runtime.ts:145` (`placeWork()`), `packages/runtime-t3/src/runtime.ts:3` (import).

### repository.ts

- **`repositoryKey(url)`** (`packages/runtime-kit/src/repository.ts:11-32`):
  - An scp-style address (`user@host:path`) is matched first (`:12`, `:16-18`).
  - Any other URL is parsed with `new URL` (`:21-23`). A parse failure returns undefined (`:25`).
  - Leading and trailing slashes and a `.git` suffix are removed (`:29`).
  - An empty host or path returns undefined (`:31`). Otherwise the result is `host/path` in lowercase (`:31`).
- **Callers:** `packages/runtime-paseo/src/wake.ts:55` and `:72` (key comparison), `packages/runtime-t3/src/wake.ts:6` (import).

### serve.ts

- **`Handler`** (`packages/runtime-kit/src/serve.ts:17`) and **`RuntimeHandlers`** (`:23`). `wake` is optional (`:23`).
- **`ServeRuntime`** (`:25-48`): `name`, `input` (default `process.stdin`, `:112`), `env`, `ledger`, `handlers`, `holds(op)` and `stopped` (the phrase used in cancel messages, `:44-45`), and `debug`.
- **`eachLine(input, onLine)`** (`:55-59`) reads lines with `readline`. It resolves on `close` and rejects on `error` (`:57`).
- **`dispatch`** (`:68-100`):
  - `prompt` with `lease.answer === true` is refused with `runtime_protocol` (`:77-78`).
  - `wake` without a handler is refused (`:90-91`).
- **`isStartedByTeamai(env)`** (`:103-105`) is true when `env[RUNTIME_PROTOCOL_ENV] === '1'`.
- **`serveRuntime(...)`** (`:112-216`):
  - Without the env flag it writes a debug line and resolves `2` (`:115-118`). It reads no input.
  - It deletes the env flag (`:121`) and sets stderr-only logging (`:124`). It calls `ignoreTypeOfServiceRefusal()` (`:126`).
  - `failRequest` (`:132-153`) turns a handler's throw into the request's own failure. `init` gets `runtime_failed` (`:135`). `open`, `exec`, `prompt` and `wake` get an `op` failure (`:140`). A `cancel` gets `CANCEL_FAILED` with the text `so <stopped> may still run` (`:142`). `reattach`, `collect` and `close` get a handle failure (`:146`).
  - `unreadable` (`:167-182`) handles a line that is not a request. A line naming an op the runtime holds is dropped with a debug line (`:177`). A named op gets a `failed` line (`:178`). A named handle gets a `runtime_protocol` failure (`:179`). An `init` line gets `init` `ok:false` (`:180`). Any other line gets an `error` event (`:181`). That event fails every request still waiting (`protocol.ts:54-56`).
  - The loop (`:185-215`) parses with `RuntimeRequestSchema` (`:189`). Parse failures go to `unreadable` (`:191`). `exec` and `prompt` are located in the ledger (`:200`). Each request runs without waiting for the others (`:202-214`). If the op already ended during the handler, the error is only logged (`:206-210`). Otherwise `failRequest` runs (`:212`).
  - It resolves `0` once input ends (`:215`).
- **Callers:** `packages/runtime-paseo/src/runtime.ts:448` (`serveRuntime({ name: 'paseo', ... })`), `packages/runtime-t3/src/runtime.ts:4` (import), `packages/runtime-sandbox/src/runtime.ts:4` (import). `packages/runtime-sandbox/src/main.ts:4` imports `isStartedByTeamai`.

### wake.ts

- **`codexWakeLine(pool)`** (`packages/runtime-kit/src/wake.ts:12-15`) returns the first line of a woken Codex member's message. It names `WAKE_COMMAND` in backticks (`:13`) and says the command needs escalated permissions outside the sandbox (`:13-14`).
- **Callers:** `packages/runtime-paseo/src/wake.ts:91` (prompt text when `member.tool === 'codex'`), `packages/runtime-t3/src/wake.ts:7` (import).

## Package: runtime-protocol (`packages/runtime-protocol/src/`)

Files: 3. The protocol is JSON lines on stdio. The wire examples are in the header comment at `packages/runtime-protocol/src/protocol.ts:9-72`.

### protocol.ts

- **Version and env:** `RUNTIME_PROTOCOL = 1` (`packages/runtime-protocol/src/protocol.ts:85`). `RUNTIME_PROTOCOL_ENV = 'TEAMAI_RUNTIME_PROTOCOL'` (`:92`). teamai sets it to `1` on each runtime process it starts (`packages/runtime-protocol/src/protocol.ts:71-72`, and `src/workflow/runtimes/stdio.ts:377`).
- **Run variables:** `RUN_DIR_ENV = 'TEAMAI_RUN_DIR'` (`:114`). `WORKFLOW_DIR_ENV = 'TEAMAI_WORKFLOW_DIR'` (`:120`).
- **Stdout bound:** `EXITED_STDOUT_CHARS = 64 * 1024` (`:95`). `STDOUT_CUT` is the notice that starts a cut stdout (`:98`). `boundedStdout(stdout)` (`:101-108`) keeps whole text up to the bound (`:102`). Past it, it keeps the last bound characters (`:103`) with `STDOUT_CUT` in front (`:107`). A leading low surrogate is dropped so no character is split (`:106-107`).
- **Modes:** `RUNTIME_MODES = ['attended', 'unattended', 'recover', 'check']` (`:132`). The mode meanings are in the comment at `:123-131`.
- **Op ids:** `OpIdSchema` is `^op-[0-9a-f]{8,32}$`, branded `OpId` (`:137`). `RuntimeHandleSchema` is a string of 1 to 256 characters (`:142`).
- **Credentials:** `CredentialsSchema` is an env record defaulting to `{}` (`:144`, `:152`). Values travel only in requests (comment `:146-151`).
- **Cancel failure:** `CANCEL_FAILED = 'cancel_failed'` (`:161`). `reattach` reports `running` until a later stop is confirmed (comment `:156-160`).
- **Reasons:** `UNAVAILABLE_REASON_MAX = 500` (`:164`). `fitReason` truncates with `…` (`:167-169`).
- **Place view:** `PlaceViewSchema` has `worktree`, `readonly`, `result`, `runDir` and `toolHome` (`:181-187`).
- **Failure:** `RuntimeFailureSchema` has `code`, `message` and optional `key` (`:192`).
- **Display:** `DISPLAY_LINK` (`:197`) accepts a scheme URL that is not `javascript`, `data`, `file`, `vbscript` or `blob`. `inHome(text)` uses `getUserHome()` (`:200-204`). `RuntimeDisplaySchema` (`:210-215`) limits `label` to 80 characters (`:211`) and `url` to 2048 (`:212`). It allows at most 8 `fields` (`:214`). It is strict (`:215`), and it rejects any display that names a path in the member's home (`:215`).
- **Prompt types:** `PromptSessionSchema` (`:227-231`) requires an absolute `home` when present (`:230`). `PromptUsageSchema` (`:234-238`) and `PromptResultSchema` (`:244-247`).
- **`PromptLeaseSchema`** (`:255-305`): `permissions` is `approval-required` or `unattended` (`:284`). `result` is the file the agent writes (`:268`). `continue` names an earlier place and op (`:282`). `answer: true` is the host-only answer lease (`:294`). `limits` holds `budget.tokens`, `timeoutMs` and `idleMs` (`:300-304`).
- **Workspace:** `ISOLATION_LEVELS = ['none', 'worktree', 'sandbox']` (`:310`). `WORKSPACE_MODES = ['read-only', 'new', 'continue', 'clone', 'team']` (`:316`). `ConfinedOfferSchema` (`:322-326`).
- **`CanSchema`** (`:354-375`) is the offer. Its keys are `hitl`, `exec`, `workspace`, `network`, `isolation`, `env`, `tokens`, `max_turns`, `setup`, `tools`, `default_tool`, `end_turn`, `unattended`, `role` and `confined`. The meaning of each is in the comment at `:329-353`.
- **Instances and home env:** `InitCredentialsSchema` (`:387`), `InitInstanceSchema` (`:400-406`), `InitHomeEnvSchema` (`:417`).
- **`runsCommand({executable, command, expandsHome, platform})`** (`:430-443`): an exact match returns true (`:433`). An absolute `command` returns false (`:438`). On Windows it compares the basename with `command` plus each of `['', '.exe', '.cmd', '.bat']` (`:422`, `:442`). On POSIX the basename must equal `command` (`:440`).
- **`InitRequestSchema`** (`:445-452`): `protocol` is the literal `1`, `mode` is one of `RUNTIME_MODES`, and `homeEnv` is required (`:449`).
- **`OpenRequestSchema`** (`:454-489`): `deadline` is an ISO datetime with an offset (`:472`). `credentials` is an env record (`:477`). `outer` is the outer handle, which teamai never reads (`:483`). `unset` (`:488`).
- **`ExecRequestSchema`** (`:491-503`): `argv` needs at least one item (`:495`). `unset` is required (`:499`).
- **`ConfinedPromptSchema`** (`:513-518`): `dir`, `level`, `access` and an optional `schema`.
- **`PromptRequestSchema`** (`:526-543`): `provided` (`:537`), `unset`, `credentials`, `cwd` and `confined` (`:542`).
- **`WakeRequestSchema`** (`:553-563`) is strict. `pool`, `repository`, `message` and `title` are required.
- **`WAKE_COMMAND = 'teamai workflow resume'`** (`:573`).
- **`RuntimeRequestSchema`** (`:576-591`) is a discriminated union on `type`: `init`, `open`, `exec`, `prompt`, `wake`, `cancel` (`op` only), `collect` (`handle` only), `reattach` (with optional `credentials` and `unset`), and `close` (with optional `release: true`, `:590`).
- **`PROMPT_FAILURE_CODES`** (`:601`) lists `model_unavailable`, `tool_unavailable`, `agent_unavailable`, `tool_failed` and `usage_limited`.
- **`OpStateSchema`** (`:638-645`) is a union on `state`: `running`, `exited`, `finished`, `cancelled` and `failed`.
- **`runtimeMessageSchemas({display})`** (`:654-747`) builds the reply schemas. `InitReply` (`:685-698`) is strict, with optional `can`, `prompt`, `confinedPrompt`, `wake`, `toolHome`, `conversations`, `unavailable`, `permissions` and `ownLogins`. The other reply types are `OpEvent` (`:700-716`), `HandleEvent` (`:724-737`) and `Notice` (`:744`). `Message` is their union (`:746`).
- **`RuntimeMessageSchema`** (`:750`) uses the default display schema. `RuntimeMessage` is its type (`:752`).
- **Callers:** `src/workflow/runtimes/stdio.ts:420` (`RUNTIME_PROTOCOL` in `init`), `src/workflow/runtimes/host.ts:219` (`boundedStdout`), `src/workflow/runtimes/protocol.ts:22` (`runtimeMessageSchemas`), `src/workflow/fleet/owner.ts:1009` (`WAKE_COMMAND`), `packages/runtime-t3/src/add-instance.ts:80` (`runsCommand`), `packages/runtime-kit/src/serve.ts:189` (`RuntimeRequestSchema`).

### state-root.ts

- **`runtimeStateRoot(home)`** (`packages/runtime-protocol/src/state-root.ts:7-9`) returns `<home>/.teamai/runtime-state`. The comment (`:4-6`) says `teamai uninstall` removes it with the last install on that home.
- **Callers:** `src/uninstall.ts:971` (`runtimeStateRoot(getUserHome())`), `src/uninstall.ts:3559` (`runtimeStateRoot(home)`).

### step-runtime.ts

- **`newOpId()`** (`packages/runtime-protocol/src/step-runtime.ts:18-20`) returns `op-` followed by 12 hex characters from `randomBytes(6)` (`:19`), parsed by `OpIdSchema`.
- **Request aliases:** `OpenRequest` (`:23`), `ExecRequest` (`:26`), `PromptRequest` (`:36`). Each is the protocol type without `type`.
- **`ExecKind`** (`:33`) is `setup`, `command`, `tool` or `workflow`.
- **`isUnansweredFailure(failure)`** (`:45-47`) is true for codes `runtime_unanswered`, `runtime_exited` and `runtime_protocol`. The comment says the runtime may still hold what it was asked to make.
- **Result types:** `Lost` (`:53`). `ExecEnd` (`:61`) is `exited`, `cancelled`, `failed` (with optional `isStepOutcome`) or `Lost`. `PromptEnd` (`:72-76`) is `finished`, `cancelled`, `failed` or `Lost`. `WakeEnd` (`:82`). `Reattached` (`:89`) is `gone`, `alive` (with `ops` and optional `partGone`) or `failed`.
- **Events:** `ExecQuestion` (`:97`), `ExecAnswer` (`:100`), `ExecEvents` (`:102-115`) with optional `onAccepted`, `ask`, `onDisplay` and `onOutput`.
- **`Initialized<TCan>`** (`:128-130`) is `ok:true` (with `can`, `launchesAgents`, and optional `unavailable`, `ownLogins`, `wakes`, `runsOnToolHome`, `keepsConversations`) or `ok:false` with a failure.
- **`StepRuntime<TCan>`** (`:136-193`):
  - Fields: `name`, `isExecReconnected` (`:144`), `isToolPickedThere` (`:149`).
  - Methods: `init` (`:155`), `open` (`:160`), `keptHandle` (`:166`, optional), `exec` (`:167`), `prompt` (`:169`), `wake` (`:176`, optional), `cancel` (`:178`), `collect` (`:180`), `reattach` (`:185`), `close` (`:190`), `dispose` (`:192`).
- **Callers:** `src/workflow/drivers/local/local-driver.ts:862` (`newOpId()`), `src/workflow/drivers/local/local-driver.ts:32` (`StepRuntime` import), `src/workflow/runtimes/composed.ts:190` (`isUnansweredFailure`), `src/workflow/runtimes/attempt.ts:25` (`isUnansweredFailure`, `newOpId`).

## Package: runtime-paseo (`packages/runtime-paseo/src/`)

Files: 25. The runtime drives the Paseo daemon over its WebSocket client (`@getpaseo/client`, loaded from the member's install). Large files are covered by their exports and the states they handle.

### main.ts

- **Entry:** `teamai-runtime-paseo`. stdout is bound to protocol lines only; human text goes to stderr (`packages/runtime-paseo/src/main.ts:8-9`).
- **Open flags:** `stdoutOpen` and `stderrOpen` turn false on the stream's `error` event (`:13-18`). After that, writes are dropped (`:27`, `:30`), so the run continues when teamai is gone (comment `:11-12`).
- **Env read:** `PASEO_AGENT_ID` as `startedFrom` (`:21`).
- **Write path:** `write` runs `RuntimeMessageSchema.parse` (`:27`). A line that fails the schema throws (comment `:25`).
- **Journal location:** `journal(path.join(runtimeStateRoot(getUserHome()), 'paseo'))` (`:32`).
- **Exit:** `process.exit(status)` (`:36`), where `status` comes from `serve` (`:23`).

### options.ts

- **Schema:** `OptionsSchema` is strict (`packages/runtime-paseo/src/options.ts:18`). Keys:
  - `url`: must match `^(?:wss?|ws\+unix):\/\/\S+$` (`:7`).
  - `mode`: keys must pass `isPaseoTool` (`:12`).
  - `providers`: a record of non-empty strings (`:17`).
- **`parseOptions(raw)`** (`:23-35`) returns `{ok:true, options}` or `{ok:false, failure}`. The failure is `code: 'bad_option'` (`:33`). Its `key` is the first issue's path, or the first unrecognized key (`:29`).
- **Caller:** `packages/runtime-paseo/src/runtime.ts:154`.

### process-state.ts

- **`Following`** (`packages/runtime-paseo/src/process-state.ts:19-24`) is what a follower holds: `stop`, `stopped`, `created`, `landed`.
- **`ProcessState`** (`:26-87`) is the one object each request reads and changes. Its maps and sets:
  - `waiting: Map<OpId, Following>` (`:67`): prompts this process follows.
  - `stopping: Set<OpId>` (`:69`) and `closeStops: Set<OpId>` (`:74`).
  - `opens` (`:76`) and `turns` (`:78`), keyed by directory.
  - `toAdd` (`:80`): team instances whose Paseo provider is still to be added.
  - `creates: Map<OpId, Promise<void>>` (`:86`), which outlives `waiting` (comment `:81-85`).
- **`reachBy(deadline)`** (`:43`) is set by `runtime.ts` (see `runtime.ts` below).
- **Creation:** `runtime.ts:75-79` builds the object with empty maps.
- **Callers:** `packages/runtime-paseo/src/runtime.ts:75` (`state` object), `packages/runtime-paseo/src/conversation.ts:292` (`conversations(state, ...)`).

### usage.ts

- **Transcript table:** `TRANSCRIPTS` (`packages/runtime-paseo/src/usage.ts:22-27`): `claude` reads `<toolHome>/projects` with token format `claude-jsonl` (`:23`). `codex` reads `<toolHome>/sessions` with `codex-rollout` (`:24`). `opencode` is undefined (`:26`), since its sessions are in a database (comment `:25`).
- **`readsTokens(tool)`** (`:30-32`) is true when the table has an entry.
- **`unlistable(tool, folders)`** (`:35-42`) builds the `cause` and `next` text for a permission-denied folder.
- **`transcriptOf(format, ...)`** (`:48-75`): it lists conversations with a `SessionHost` whose `homeEnvAt` throws (`:55`). A permission error becomes `unmeasured` (`:65`). Any other error becomes `unmeasured` with the message (`:67`). A session not found, with skipped folders, becomes `unmeasured` (`:72`). Otherwise it is `unmeasured` (`:74`).
- **`sessionUsage({tool, toolHome, cwd, sessionId, turnSentAt})`** (`:82-89`): undefined for `opencode` (`:85`). Otherwise `stepUsage` reads the transcript (`:88`). The step never reports zero for a missing read (doc comment `:78-80`).
- **Callers:** `packages/runtime-paseo/src/conversation.ts:428` (`readsTokens`), `:434` (`sessionUsage`), `packages/runtime-paseo/src/offer.ts:166` (`readsTokens`).

### offer.ts

- **`CONFINED_KEPT`** (`packages/runtime-paseo/src/offer.ts:16`) is `{level: 'best-effort', access: 'read'}`.
- **`Offer`** (`:19`) is `steps-and-judges`, `steps` (with `noJudge`), or `nothing` (with `reason`).
- **`notOffered(offers, tool, isJudge)`** (`:25-30`) returns a `tool_unavailable` failure (`:29`) when the tool has no offer that allows the request. A tool with no entry counts as `the daemon has not installed it` (`:26`).
- **`runnableOf`** (`:57-80`) splits what init found into runnable tools and an `unavailable` map. Each unavailable name gets a reason, passed through `fitReason` (`:68`, `:76`). A foreign provider name that matches a non-Paseo instance gets its own reason (`:72-74`).
- **`checkOf(found)`** (`:83-89`) answers `init` for `mode: 'check'`. It is ok with `can.exec: false` when any tool runs (`:87`), else `ok:false` with `tool_unavailable` (`:88`).
- **`offerOf(found)`** (`:92-185`) builds the full `init` reply:
  - A notice when Paseo's default mode never asks, so the step starts in a tighter mode (`:101-104`).
  - A notice when a provider moves a tool's home (`:111-113`).
  - Maps for `targets`, `homeDirs`, `modeIds`, `sessionHomes`, `providerHomes` and `toAdd` (`:116-126`).
  - `offers`: `steps-and-judges` when the tool has the confined mode, else `steps` (`:128-133`).
  - `permissions`: `full-access` for each `bypass` mode (`:137`).
  - `reportsTokens` (`:165-166`) needs an on-machine daemon, a tool whose transcripts are read, and every session folder listable with `canList`.
  - The `init` reply (`:168-182`) sets `exec: false`, `setup: false`, `unattended: false`, `env: false`, `hitl` from the run mode (`:179`), `role: true` (`:179`), and `confined` when some tool can judge (`:180`).
- **Callers:** `packages/runtime-paseo/src/judge.ts:57` and `packages/runtime-paseo/src/conversation.ts:696` (`notOffered`). `checkOf` and `offerOf` are called from `packages/runtime-paseo/src/runtime.ts:214` and `initIn`.

### providers.ts

- **Confined modes:** `CONFINED_MODES` (`packages/runtime-paseo/src/providers.ts:22`) is `{claude: 'default', codex: 'auto', opencode: 'plan'}`. `CONFINED_OPTIONS` (`:25`) gives Codex `sandbox_mode: 'read-only'`.
- **`PaseoTool`** (`:28`) is `claude | codex | opencode`. `isPaseoTool` (`:30-32`) checks the `CONFINED_MODES` keys. `PASEO_TOOLS` (`:35`) is the list in that order.
- **`instanceHomeOf(home)`** (`:41-43`) resolves an instance home against the member's home.
- **`homeEnvAt(homeEnv, dir)`** (`:46-48`) maps each variable name to `dir`.
- **`shownPath(dir)`** (`:51-55`) returns `~/...` for a path under the member's home.
- **`homeDirOf(tool)`** (`:58-72`): `.claude` for claude (`:61`), `.codex` for codex (`:63`), `.local/share` for opencode (`:65`).
- **`CustomProvidersSchema`** (`:78`) reads `extends`, `command` and `env` of each provider. `keptOf` (`:86-92`) keeps only the env variables named in `variables`, so no secret is kept.
- **`namedProblem(named, tool, custom)`** (`:95-97`) reports a provider named in the `providers` option that does not extend the tool.
- **`daemonRuns`** (`:116-120`) calls `runsCommand` (`packages/runtime-protocol/src/protocol.ts:430`) with a platform guess from the executable's shape (`:117`).
- **`PROVIDER_ID`** (`:123`) is `^[a-z][a-z0-9-]*$`.
- **`providerOf(instance, tool, opts)`** (`:136-203`) returns one of three results: `{provider}` for a provider that runs the instance, `{cannot}` with a reason and a fix, or `{add}` for a new provider. The branches are:
  - A named provider must extend the tool and run the instance command (`:142-151`).
  - Ambiguous matches are refused (`:168-170`).
  - Off this machine, teamai does not add one (`:174-176`).
  - An invalid id is refused (`:178-180`).
  - A taken id is refused (`:184-189`).
  - A command missing from PATH is refused (`:193-195`).
  - Otherwise `{add}` with the command from `findOnPath` (`:191`, `:197-202`).
- **`addedNotice(url, {id, entry}, name)`** (`:210-216`) is the notice the person reads once teamai adds a provider. It names the config file and the reload command.
- **`providerAdds(state)`** (`:220-277`) returns `ensureProvider`. It holds the daemon's providers across runtimes (`:240`), calls `live.addProvider` (`:248`), and writes the notice when it added one (`:252`). A `cannot` result fails the op (`:254`). A success deletes the `toAdd` entry (`:255`) and records `targets`, `sessionHomes` and `providerHomes` (`:256-262`). The hold is released in `finally` (`:267`).
- **Callers:** `packages/runtime-paseo/src/conversation.ts:608` (`ensureProvider`), `packages/runtime-paseo/src/workspace.ts:70`, `packages/runtime-paseo/src/runtime.ts:131`.

### wake.ts

- **Texts:** `END_OF_WAKE` (`packages/runtime-paseo/src/wake.ts:20`). `NEXT_STEP` (`:34`).
- **Allow rules:** `WAKE_ALLOWS` (`:27-31`) lets Claude run `WAKE_COMMAND:*` (`:28`) and OpenCode run `WAKE_COMMAND *` (`:30`). Codex gets no rule (`:29`), and its prompt gets `codexWakeLine` (`:91`).
- **`wakes({ledger, write, fail})`** (`:48-184`) keeps `under` (`:49`, running wakes) and `ends` (`:51`, outcomes for repeated ops).
- **`launch(live, request, waking)`** (`:54-112`):
  - An unreadable repository gives `wake_unavailable` (`:55-57`).
  - It walks the saved hosts (`:60`). A host not online is skipped (`:63-66`).
  - It finds a workspace whose origin keys to the same repository (`:72`).
  - It picks the member's tool (`:79`) and launches the agent with `agentId` from `agentIdOf` (`:88`) and `idempotencyKey` as the id (`packages/runtime-paseo/src/daemon/host.ts:67`).
  - It sets `waking.state` to `launched` before the start is sent (`:89`).
  - An error after `launched` gives a `wake_unavailable` failure that says to look in Paseo, and does not try another host (`:102`).
  - Otherwise it reports the failure with every host checked (`:109-111`).
- **`answer(op, ended)`** (`:115-129`) writes the woken line, or `fail`, or a `cancelled` end.
- **`wake(live, request)`** (`:132-156`) writes `accepted` (`:133`), answers a repeat from `ends` (`:134-136`), and returns for an op already under way (`:138`). A cancel that came first is kept (`:153`).
- **`cancel(op)`** (`:162-181`) ends a wake still `looking` with `cancelled` (`:174-177`). A wake already launched is left to finish (comment `:159-161`).
- **Callers:** `packages/runtime-paseo/src/runtime.ts:136` (`wakes(state)`), `:327` and `:361` (`waking.cancel`, `waking.wake`).

### journal.ts

- **Layout:** the header (`packages/runtime-paseo/src/journal.ts:10-28`) lists `places/<handle>.json`, `ops/<op>.json`, `ops/<op>.cancel`, `conversations/<op>.json`, `handles/<handle>/<op>`, and `opening/<directory>`.
- **Schemas:**
  - `PlaceSchema` (`:37-62`) is `worktree` or `confined`. `member` marks the workspace as the member's (`:49`). `through` holds the outer handle and provider (`:59`).
  - `AgentEnvSchema` (`:67`) is a strict object with `TEAMAI_RUN_DIR` and an optional `TEAMAI_WORKFLOW_DIR`.
  - `AgentCreateSchema` (`:70-95`) holds `agentId` (a UUID, `:71`), `idempotencyKey`, `title`, `prompt`, `labels`, `env`, and `config` with the launch `options` union (`:88-93`).
  - `PromptRecordSchema` (`:105-145`) has three kinds: `refused` (`:106`), `pending` (`:107`), and `agent` (`:108-144`). `agent` holds `dispatched` (`:128`), `sent` (`:134`), `turn` (`:142`) and `outcome` (`:143`).
  - `ConversationSchema` (`:152`).
- **`read(file, schema)`** (`:157-168`) returns undefined for `ENOENT` (`:163`). Any other read error throws (`:166`). A parse failure throws (`:167`). The comment says an unreadable record is never taken as absent (`:156`).
- **`paseoKeyOf(directory)`** (`:174-178`) lowercases on Windows (`:177`) and does not resolve links.
- **`resolvedDir(directory)`** (`:184-190`) uses `realpathSync`, falling back to `path.resolve` (`:187-188`).
- **`write(file, value)`** (`:192-197`) writes a temp file with mode `0o600` (`:195`) and renames it (`:196`).
- **`journal(root)`** (`:199-321`) returns the store:
  - `place`, `savePlace` (`:232-236`), `handleOf` (`:241-242`), `handlesIn` (`:247-252`), `memberOn` (`:258-261`).
  - `holdOpen` (`:269`) holds the directory under `opening/`. `holdProviders` (`:274`) holds under `providers/`.
  - `prompt`, `savePrompt` (`:276-280`, indexed under `handles/`), `promptsOf` (`:281`), `cancel` (`:282-285`), `isCancelled` (`:286`).
  - `conversation`, `saveConversation` (`:290-292`, only while the handle index exists).
  - `forget(handle)` (`:294-319`) removes the handle's prompts (`:296-297`), its conversations (`:302-314`), the place file (`:317`) and the index directory (`:318`).
- **Callers:** `packages/runtime-paseo/src/main.ts:32` (`journal`), `packages/runtime-paseo/src/conversation.ts:341` (`journal.prompt`), `packages/runtime-paseo/src/workspace.ts:62` (`journal.savePlace`).

### sandbox.ts

- **`throughOf(place)`** (`packages/runtime-paseo/src/sandbox.ts:26`) returns the `through` field of a worktree place.
- **Constants:** `WRAPPER_CONNECT_MS = 30_000` (`:29`), `START_POLL_MS = 250` (`:32`).
- **`openThrough(state, live, request, target)`** (`:39-71`):
  - No socket in `outer` gives `open_failed` (`:44-46`).
  - OpenCode is refused, since one server can serve several agents (`:48`).
  - It holds the daemon's providers (`:53`), finds `teamai-sandbox-<name>` on PATH (`:59`), and asks `live.wrapperProvider` (`:60`).
  - An added provider writes a notice (`:62`). A `cannot` result fails with `tool_unavailable` (`:64`).
  - It returns `{outer, provider, home}`, where `home` is the attempt's tool home (`:65-67`).
- **`handOver(live, {...})`** (`:79-163`) races four outcomes (`:113`): the registration connected, a failed start (`:88-94`), a tool error seen by polling the agent status `error` (`:96-105`), and a 30 s timeout (`:109-111`).
  - `stopped` returns `stopped` (`:117`).
  - `connected` calls `markSent` (`:134`). A failure to journal removes the agent and returns `tool_failed` (`:136-139`).
  - If a stop came meanwhile, the agent is removed and `stopped` returned (`:142-146`).
  - `live.send` runs next (`:149`). A failed send gives `CANCEL_FAILED` (`:153`).
  - Any other outcome removes the agent and returns `isolation_unproven` (`:157-162`).
- **Callers:** `packages/runtime-paseo/src/workspace.ts:82` (`openThrough`), `packages/runtime-paseo/src/conversation.ts:834` (`handOver`), `packages/runtime-paseo/src/conversation.ts:511` and `:604` (`throughOf`).

### workspace.ts

- **`inTurn(directory, task)`** (`packages/runtime-paseo/src/workspace.ts:24`) serializes opens per directory in this process (`turns` map in `state`).
- **`displayOf`** (`:37`) builds the place display.
- **`open(live, request)`** (`:53-...`):
  - The handle is `worktree/<run>/<attempt>` or `confined/<run>/<attempt>` (`:61`). It is saved before Paseo is asked (`:62`).
  - The open is accepted at once (`:65`).
  - A team instance's missing provider is added first (`:69-77`), except through a sandbox (`:69`).
  - Through a sandbox, `openThrough` runs (`:81-93`). A failure fails the op (`:85`).
  - For a worktree with no workspace, it holds the directory (`journal.holdOpen`, `:116`), then decides whether a workspace is the member's (comment `:99-100`, `:113`).
  - A released attempt is detected by `journal.place(opened) === undefined` (`:109`). Two messages cover released before and during the open (`:110-111`).
- **`adopt(live, handle, place, dir)`** (`:189`) adopts a confined prompt's directory as a workspace.
- **`stopAgent`** (`:213`) and **`stopPlace`** (`:229`) stop agents of a place. **`unseen`** (`:305`) covers a create that may still start.
- **`keptOf(handle)`** (`:330`) lists the agents the journal keeps for a handle. **`forgetReleased(handle)`** (`:333`) removes a released place.
- **`closePlace(handle, {release})`** (`:349-360`) marks the handle's agent prompts with `closeStops` while it stops them (`:351-353`), then calls `stopAndForget` (`:356`).
- **`stopAndForget`** (`:363-...`) cancels pending prompts at once (`:375-377`) and writes `close_failed` on failure (`:368`). A released close forgets the place and names what it keeps (`:369-371`).
- **Callers:** `packages/runtime-paseo/src/runtime.ts:134` (`workspaces(state, ...)`), `:323` (`closePlace`).

### daemon/address.ts

- **Default:** `DEFAULT_URL = 'ws://127.0.0.1:6767/ws'` (`packages/runtime-paseo/src/daemon/address.ts:13`).
- **`urlOfListen(listen)`** (`:24-42`): a Windows named pipe is refused (`:27`). `unix://` and a path starting with `/` or `~` give `ws+unix://<path>:/ws` (`:29`, `:31`). A bare port gives `ws://127.0.0.1:<port>/ws` (`:33`). A host of `''`, `0.0.0.0` or `::` is read as `127.0.0.1` (`:39`). Anything else is refused (`:37`).
- **`paseoHome(env)`** (`:45`) is `PASEO_HOME` or `~/.paseo`.
- **`daemonUrl(env)`** (`:52-87`) reads `$PASEO_HOME/config.json` (`:53`).
  - A missing file gives the default (`:65`).
  - A file that does not parse, or has the wrong shape, gives `paseo_config` (`:55-58`, `:75`, `:78`).
  - No `daemon.listen` gives the default (`:83`).
- **`isOnThisMachine(url)`** (`:90-95`) is true for `ws+unix`, `localhost`, `::1` and `127.x.x.x`.
- **Callers:** `packages/runtime-paseo/src/runtime.ts:171` (`daemonUrl`), `packages/runtime-paseo/src/daemon/connect.ts:483` and `packages/runtime-paseo/src/offer.ts:165` (`isOnThisMachine`), `packages/runtime-paseo/src/providers.ts:213` (`paseoHome`).

### daemon/host.ts

- **Types:** `SavedHost` (`packages/runtime-paseo/src/daemon/host.ts:12-16`). `Host` (`:19-29`) has `checkoutOf`, `memberProvider`, `launch`, `link` and `close`.
- **`savedHosts(api)`** (`:32-36`) lists the hosts the daemon saved.
- **`routedHost(api, paseo, serverId)`** (`:39-72`):
  - `checkoutOf` pages workspaces with `limit: 200` (`:45`) and returns the first non-archived one whose remote matches (`:47`).
  - `memberProvider` returns the first of `PASEO_TOOLS` that is available (`:58`), with its default model (`:62`).
  - `launch` creates the agent with `idempotencyKey` equal to `agentId` (`:67`).
  - `link` and `close` (`:69-70`).
- **Callers:** `packages/runtime-paseo/src/daemon/connect.ts:824-825` (`savedHosts`, `routedHost`), `packages/runtime-paseo/src/wake.ts:71` (`live.host`).

### daemon/sign-in.ts

- **`claudeHomeIn(diagnostic)`** (`packages/runtime-paseo/src/daemon/sign-in.ts:14-26`) reads `configDirectory` from Claude's diagnostic (`:15`). It returns the value only when absolute (`:22`).
- **`SignIn`** (`:32`) is `canRun: false` with `problem`, or `canRun: true` with an optional `home`.
- **`SIGN_IN_CHECK_TIMEOUT_MS = 5_000`** (`:36`).
- **`signInStep({runsIn, command, login})`** (`:50-52`) builds the command a person runs to sign a tool in on the daemon host.
- **`codexLoginStatus(codex, env)`** (`:59-90`):
  - It runs `codex login status` through `spawnCommand` (`:62`). On POSIX it starts a process group (`detached`).
  - After the timeout it kills the group (`:71`) and rejects with `no answer in 5000 ms` (`:76`).
  - An error event rejects (`:81-84`). A close resolves `{code, answer}` (`:85-88`).
- **`isCodexExecutable(resolved, platform, name)`** (`:97-105`): a Windows path must be absolute and named `<name>.exe` or `<name>.cmd` (`:99-101`). A POSIX path must be absolute with basename `<name>` (`:104`).
- **Callers:** `packages/runtime-paseo/src/daemon/connect.ts:454` (`claudeHomeIn`), `:490` (`isCodexExecutable`), `:496-500` (`codexLoginStatus`), `:462` (`signInStep`).

### daemon/client.ts

- **Version floor:** `OLDEST_PASEO = '0.14.0'` (`packages/runtime-paseo/src/daemon/client.ts:34`). `atLeast(version, floor)` (`:37-46`) compares the first three numeric parts.
- **`PaseoClient`** (`:49-54`) has `createPaseoApi`, `DaemonClient`, `buildAgentDeepLink` and `WebSocket`.
- **`findClient(env, unpackInto)`** (`:93-144`):
  - `PASEO_CLIENT_PATH` names the client directory (`:94`, `:98`). Its manifest must be `@getpaseo/client`, else `client_missing` (`:100-104`).
  - Otherwise it looks for `paseo` on PATH or at `~/.local/bin/paseo` (`:107-108`). A missing CLI gives `client_missing` (`:110-115`).
  - It then tries the client beside the CLI (`:117`), or inside the app bundle (`:118`).
  - A version under `OLDEST_PASEO` gives `client_version` (`:133-137`).
- **`loadClient(env, {unpackInto})`** (`:165-185`) loads four exports: `createPaseoApi`, `DaemonClient`, `buildAgentDeepLink` and `ws.default` (`:171-176`). A load error gives `client_missing` (`:181-183`).
- **`loadExport(from, specifier, name)`** (`:148-160`) resolves `specifier` from the client's own directory, imports it, and requires the export to be a function (`:151`). Otherwise it throws `<specifier> exports no function <name>`, which `loadClient` turns into `client_missing`.
- **`manifestOf(dir)`** (`:59-66`) returns the parsed `name` and `version` of `dir/package.json`, or undefined. **`packageDir(start, name)`** (`:68-75`) walks up from `start` to the nearest directory whose package is `name`. **`clientBeside(cli)`** (`:77-91`) resolves the CLI's real path, finds `@getpaseo/cli`, then the `@getpaseo/client` that package resolves to.
- **Callers:** `packages/runtime-paseo/src/runtime.ts:105` and `:190` (`loadClient`), `packages/runtime-paseo/src/daemon/connect.ts:423` (`atLeast`), `packages/runtime-paseo/src/daemon/client.ts:118` (`clientInApp`).

### daemon/app-client.ts

- **Purpose:** the Paseo desktop app keeps its client only inside `Contents/Resources/app.asar` (header `packages/runtime-paseo/src/daemon/app-client.ts:9-17`).
- **`clientInApp(cli, {keep, unpackInto})`** (`:143-...`):
  - It resolves the script's real path (`:144`) and the `app.asar` beside it (`:146`).
  - It returns undefined unless the script is in a `bin` folder with an `app.asar` (`:148`).
  - It opens the archive (`:154`) and reads the client version from its `package.json` (`:155`).
  - The kept directory is named by version and build (`:156-157`). If it exists, it is returned (`:158`).
  - Otherwise the client is unpacked into `unpackInto` or `keep` (`:160`).
- **Callers:** `packages/runtime-paseo/src/daemon/client.ts:118`, `packages/runtime-paseo/src/daemon/client.ts:14` (import).

### daemon/connect.ts

- **Features and timeouts:** `NEEDED_FEATURES = ['creationLifecycle', 'agentRequestReceipts']` (`packages/runtime-paseo/src/daemon/connect.ts:25`). `CONNECT_TIMEOUT_MS = 10_000` (`:73`). `OPEN_QUESTION_TIMEOUT_MS = 20_000` (`:86`).
- **`StepMode`** (`:34`) is `unset`, `asks`, `tightened` (with `insteadOf`) or `bypass`.
- **`stepModeOf(tool, {defaultMode, configured, modes})`** (`:48-71`):
  - A configured mode must be listed (`:52-54`).
  - An unset default gives `unset` (`:59`).
  - A default Paseo does not list is refused (`:62`).
  - A mode with `colorTier` `dangerous` is `bypass` (`:42`, `:56`).
  - A default that never asks is `tightened` to the nearest earlier mode that asks (`:66-69`). If none, it is refused (`:70`).
- **`connect(url, paseo, abandoned)`** (`:387-...`):
  - The client has reconnect enabled (`:394`).
  - The connect races a 10 s timer and an abort signal (`:400-410`). A timeout throws (`:408`).
  - A failure gives `daemon_unreachable` with a `paseo start` hint (`:414`).
  - A server that is too old or lacks a needed feature gives `daemon_version` (`:423-427`).
- **`Daemon` interface** (`:270-348`) is the object `connect` returns. Its members include `addProvider` (`:290`), `isOpen` (`:293`, 20 s), `workspace` (`:297`), and `wrapperProvider` (`:303`). The `connect` body implements them (`:698` `isOpen` with `answeredInTime`, `:765-784` `create`, `:785-787` `agent`, `:788` `start`, `:813` `remove`, `:814` `wait`, `:815` `cancel`, `:822` `link`, `:824-825` `hosts`/`host`).
- **`create(cwd, create, {isIdle})`** (`:765-784`): opens the workspace (`:771`). A failure gives `outcome: 'unsent'` (`:773`). The agent is created without its prompt when `isIdle` (`:777-778`). A failure of that call gives `outcome: 'failed'` (`:782`).
- **Callers:** `packages/runtime-paseo/src/runtime.ts:198` (`connect(url, client)`), `:106` (`connect(url, client, abandon.signal)`).

### conversation.ts

- **Types and constants:** `Launch` (`packages/runtime-paseo/src/conversation.ts:36-47`). `STOP_SETTLE_MS = 10_000` (`:65`). `STOP_POLL_MS = 250` (`:68`). `PERMISSION_POLL_MS = 1000` (`:50`). `IDLE_POLL_MS = 2_000` (`:53`). `RECONNECT_MS = 500` (`:59`).
- **`isStopped(agent)`** (`:71`) is true for `null`, or for an agent whose status is neither `running` nor `initializing`. `late(deadline)` (`:74-76`) resolves `late` at the deadline.
- **`isStillRunning(live, agentId, deadline)`** (`:82-89`) polls until stopped or the deadline (`:84-88`).
- **`agentIdOf(op)`** (`:95-99`) hashes `teamai-runtime-paseo/<op>` with SHA-256 and formats the first 32 hex characters as a UUID. A restarted runtime finds the same agent.
- **`stepGrant(tool, result, runDir)`** (`:109-126`) gives each tool the grant to write the result directory and the run directory: `Edit(...)` for Claude (`:112`), `writable_roots` for Codex (`:115`), `external_directory` allow rules for OpenCode (`:118`).
- **`readResult(file)`** (`:152-176`):
  - A link or other non-file gives `unreadable` (`:158`).
  - `ENOENT` gives `none` (`:164`).
  - Another read error gives `unreadable` (`:166`).
  - A parse or schema failure gives `none` (`:172-174`).
- **`conversations(state, {ensureProvider})`** (`:292-1109`) returns the prompt handlers. Its state changes:
  - `settle(op, outcome, owner)` (`:339-355`): it only acts while `owner` still holds `waiting` (`:340`). An outcome already in the record is sent and removed from `waiting` (`:346-348`). Otherwise `ledger.settle` saves the outcome (`:354`).
  - `track(op)` (`:308-333`) adds `waiting` and `creates` entries. `landed` removes the create (`:323-327`).
  - `dispatch(op, dispatched)` (`:358-362`) journals whether a create was sent.
  - `cancelAgent(live, record, deadline)` (`:368-401`) returns `cancel_failed` when the cancel is late (`:383`), refused (`:390`), or the agent still runs after the deadline (`:398`).
  - `sessionOf` (`:407-415`) names the session's `home` from the target, or `through.home`.
  - `launch(live, request, following, target, how)` (`:602-674`): it ensures the provider (`:608`), lists models (`:620`), builds the create (`:623`), and checks `continue` (`:632`) and `resume` (`:639`). It writes notices for a conversation or resume it could not take (`:646-656`). It saves the record (`:667`) and the conversation for a result-file prompt that starts one (`:670`). It then calls `follow` (`:673`).
  - `refuse(op, handle, failure)` (`:677-680`) saves a `refused` record and fails the op.
  - `follow(live, op, record, following)` (`:724-751`) registers the agent through a sandbox (`:734`). A failed registration for an unsent prompt gives `isolation_unproven` (`:741`).
  - `followAgent(...)` (`:757-...`):
    - An existing turn whose agent is gone fails with `tool_failed` (`:765-772`).
    - A create is sent only when the agent is not shown (`:778-782`). An `unsent` create with no earlier `dispatched` fails `agent_create_failed` (`:785-789`).
    - A create that failed and is not shown fails with `CANCEL_FAILED` (`:794-798`).
    - `dispatch(op, 'confirmed')` runs once the agent exists (`:803`).
    - A cancel journaled meanwhile is applied (`:814-816`).
    - The wait loop (`:884`) handles `dropped` (`:888-891`) and `permission` (`:898-944`). In `permission`, a grant that matches the step's directory is allowed (`:905-908`). A confined prompt fails with `cancel_failed` or `tool_failed` (`:914-923`). An attended run waits (`:928-932`). Otherwise the prompt fails (`:934-941`).
    - `error` maps a usage-limit text to `usage_limited` (`:947`). Otherwise `tool_failed` (`:947`).
    - `idle` reads the result (`:982`), and a finished prompt calls `finishedOf` (`:977`, `:1017`).
  - `cancel(op)` (`:1030-1106`):
    - An unkept end is replayed (`:1034-1040`).
    - A refused or finished prompt returns its outcome (`:1047-1050`).
    - Otherwise `journal.cancel(op)` writes the cancel file (`:1054`), and the op joins `stopping` (`:1057`).
    - Pending prompts are cancelled without a create (`:1071-1074`). A create that did not finish in time fails with `CANCEL_FAILED` (`:1077-1084`).
    - Otherwise it reaches the daemon (`:1086`) and cancels the agent (`:1089`). The op is settled `cancelled` or `failed` (`:1092`).
- **Callers:** `packages/runtime-paseo/src/runtime.ts:132` (`conversations(state, ...)`), `:133` (`send`, `track`, `accept`, `follow`, `work`, `cancel`), `packages/runtime-paseo/src/judge.ts:32` (`judging`).

### judge.ts

- **Brief:** `confinedBrief(tool, confined, prompt)` (`packages/runtime-paseo/src/judge.ts:16-22`) builds the prompt the agent gets. It names the directory, and asks for the JSON answer with the schema if one was given (`:17-19`).
- **`CONFINED_READING`** (`:25-29`) gives each tool its read-only instruction.
- **`judging(state, {conversation, adopt})`** (`:32-94`) returns `judge(live, request, confined, place)`:
  - A level other than `best-effort` is refused with `confined_level` (`:40-47`).
  - A tool that is neither a Paseo tool nor offered is refused with `tool_unavailable` (`:51-55`).
  - `notOffered` (`:57`) and a missing target refuse the prompt (`:60-64`).
  - `begin(op, handle)` (`:66`) starts following. The place's workspace is adopted to the confined directory (`:72`). A failed adopt fails the op (`:77`).
  - `launch` runs the agent in read-only mode with `answer: { kind: 'reply' }` (`:85-88`). `following.landed()` runs in `finally` (`:90`).
- **Callers:** `packages/runtime-paseo/src/runtime.ts:135` (`judging(state, ...)`).

### testing/ (test helpers, not tests)

- **`asar.ts`:** `packAsar(file, files, corrupt?)` (`packages/runtime-paseo/src/testing/asar.ts:26`) packs an Electron archive. `clientClosure` (`:82`) and `paseoApp` (`:104`) build a fake Paseo app. The header (`:7-11`) describes the format.
- **`attempt-socket.ts`:** `serveAttemptSocket({grants, holdUntil})` (`packages/runtime-paseo/src/testing/attempt-socket.ts:44`) serves a fake attempt socket in a `/tmp` directory with mode `0o700` (`:45-46`). Without `grants`, every ask is refused (comment `:40-41`). `writeFakeWrapper` (`:120`) writes a stand-in `teamai-sandbox-<tool>` binary.
- **`fake-daemon.ts`:** `startFakeDaemon({state, port, socket})` (`packages/runtime-paseo/src/testing/fake-daemon.ts:328`) runs a fake Paseo 0.14.0 daemon. Its state files are listed in the header (`:22-30`): `agents.json`, `behaviour.json`, `requests.jsonl`, `stopped.jsonl`, `answers/`, `started.jsonl`, `waited.jsonl`. Frames are checked against Paseo's schemas (`:17-18`). `BehaviourSchema` (`:38`) has `version` with default `0.14.0` (`:40`).
- **`harness.ts`:** `bundleRuntime(dir)` (`packages/runtime-paseo/src/testing/harness.ts:20-22`) bundles `main.ts` (`:16`). `TEST_CLIENT` (`:43`) is the repo's `@getpaseo/client`. `startRuntime(executable, home, env)` (`:49-...`) sets `HOME` and `PASEO_CLIENT_PATH` (`:51`) and clears `PASEO_AGENT_ID` (`:51`).
- **`suite.ts`:** `useRuntimeSuite()` (`packages/runtime-paseo/src/testing/suite.ts:154`) sets one daemon and directory per test. `RUN` and `ATTEMPT` constants are at `:29-30`. `restartDaemon` (`:33-35`) starts the fake daemon again on the same state. `behave(behaviour)` (`:37`) writes `behaviour.json`. The `SHIPPED_HOME_ENV` map (`:81`) gives Claude `CLAUDE_CONFIG_DIR` and Codex `CODEX_HOME`.
- **Callers:** the `testing/` helpers are called by the test files under `packages/runtime-paseo/src/**/*.test.ts`. No production caller.

### host-commands.ts

- **`PASEO_COMMAND = 'paseo'`** (`packages/runtime-paseo/src/host-commands.ts:2`) is the Paseo CLI name, found on PATH or at `~/.local/bin/paseo`, where the Paseo app links it (comment `:1`).
- **`HOST_COMMANDS`** (`:5`) lists the commands this runtime runs on the member's machine: `[PASEO_COMMAND]`. The comment says it loads nothing (`:4`).
- **Use:** `packages/runtime-paseo/src/daemon/client.ts:106-107` builds the `~/.local/bin/paseo` path and finds the CLI with `findOnPath` (Read verified; see the `daemon/client.ts` section).
- **Callers:** `packages/runtime-paseo/src/daemon/client.ts:108` (`PASEO_COMMAND`, grep-located). The `HOST_COMMANDS` array has no importer in `packages/runtime-paseo/src` outside tests (grep for `HOST_COMMANDS`).

### runtime.ts

- **Entry:** `serve({input, env, write, note, journal, startedFrom})` (`packages/runtime-paseo/src/runtime.ts:70`), called from `main.ts`. `Serving` (`:50-61`) is its input type. `write` takes a protocol message, and `note` writes to stderr (`:55-57`).
- **Ledger and state:** `opLedger({name: 'paseo', write: emit})` (`:71`). The `ProcessState` object is built at `:75-79` with empty maps for offers, targets, `waiting`, `stopping`, `closeStops`, `opens`, `turns` and `creates`. `refill` (`:64-68`) replaces a map's entries.
- **`reachBy(deadline)`** (`:95-129`) returns the daemon `init` connected to (`:96`). In recover mode (`recoverAt` set, `:98`) it connects on first need. Concurrent stops share one connection (`:101-113`). A connection that missed the deadline is not shared with the next stop (comment `:90-94`, `:118`). A connect that runs out of time gives `daemon_unreachable`, naming the 15 s limit (`:126-128`).
- **`init(request)`** (`:138-150`): a `check` mode unpacks the client into a `teamai-paseo-check-` temp directory and removes it before answering (`:142-149`). Other modes call `initIn`.
- **`initIn(request, {unpackInto, reply})`** (`:153-...`):
  - Options are parsed (`:154-160`). A bad option gives an `init` `ok:false` reply (`:157`).
  - `foreign` names are the `providers` keys with no matching instance (`:165-168`).
  - The address is `options.url`, or `daemonUrl(process.env)` (`:171`).
  - Recover mode records the address and answers `ok` with `can: {}` (`:173-179`). It does not connect (comment `:174-175`).
  - Otherwise it loads the client (`:190`), connects (`:198`), and reads the installed tools (`:208`). The reply is `checkOf` (`:214`) for check mode, or `offerOf` for other modes.
- **`answer(request)`** (`:290-369`):
  - `collect` writes `collected` (`:302-305`).
  - `reattach` reads only the journal. A missing place gives `gone` (`:309-312`). Otherwise `alive` lists each op's record outcome, or the unkept end, or `running` (`:315-317`).
  - `close` calls `closePlace` (`:322-325`).
  - `cancel` tries `waking.cancel` first (`:326-327`), then `cancel` (`:328`).
  - Recover mode and a missing daemon fail new work with `not_started` (`:336-345`).
  - `open` (`:348-350`), `exec` (`:352-354`: `exec_unsupported`, since `can.exec` is false), `prompt` (`:356-358`) and `wake` (`:360-362`) run after that check.
- **`agentNamed(op)`** (`:372-380`) names the agent of an op from its journal record. It returns `Its agent` when the record cannot be read (`:378`).
- **`holdsOp(op)`** (`:383-391`) is true when this process answers, creates or has an end for the op (`:384`), or when the journal has a record (`:387`). An unreadable record counts as held (`:389`).
- **`answerOne(request)`** (`:394-445`) is the handler wrapped by `answering` (`:447`):
  - For a prompt, or a cancel of a failed stop, the unkept end is forgotten first (`:399`).
  - A throw in `prompt` or `cancel` becomes a `CANCEL_FAILED` failure that names the agent (`:417`), or `paseo_failed` otherwise (`:417`). It is settled through the ledger and saved on the record (`:420-424`).
  - A throw in `close` writes `close_failed` with the places it keeps (`:440`). A release forgets the place first (`:432-434`).
  - Other throws write a handle failure (`:443`) or an `init` failure (`:442`).
- **`serveRuntime({ name: 'paseo', ..., holds: holdsOp, stopped: 'its Paseo agent', debug: note })`** (`:448`) runs the loop from `runtime-kit/serve.ts`.
- **Callers:** `packages/runtime-paseo/src/main.ts:23` (`serve`), `packages/runtime-paseo/src/runtime.ts:447` (`answering`), `packages/runtime-paseo/src/runtime.ts:448` (`serveRuntime`).

## Package: runtime-sandbox (`packages/runtime-sandbox/src/`)

Files: 36. Notes: `not read` means the line was located by grep and its body was not opened with Read. `body not read` means only the declaration was read.

### main.ts

- **Entry:** `teamai-runtime-sandbox`. Two modes share it: the runtime protocol over stdio, and the sandbox wrapper (`teamai-sandbox-<tool>` or `teamai-runtime-sandbox tool-exec <tool>`), chosen by `calledAs` and `process.argv` (`packages/runtime-sandbox/src/main.ts:47-52`).
- **Journal:** `sandboxJournalRoot(getUserHome())` (`:36`), then `journal(journalRoot)` (`:37`).
- **Stream guards:** `stdoutOpen` and `stderrOpen` turn false on the stream's `error` (`:27-32`). The comment at `:25-26` says an exec keeps going and records its end.
- **Windows:** on `win32`, the wrapper or a runtime not started by teamai writes `sandbox_unavailable` to stderr and sets exit code 2 (`:77-82`). Text in `NOT_ON_WINDOWS` (`:43`).
- **`remove-warm`:** with `--dry-run` it prints each saved warm image and template, and asks no engine (`:54-62`). Without it, it removes them through `removeWarmImages` and `removeWarmTemplates` (`:66-70`), writing removed lines to stdout and left lines to stderr (`:72-76`). Windows runs none (`:66`, `:56`).
- **Serve:** `serve({write, journal, warn, provider: providerOf, env})` (`:85-95`). `write` stringifies without `RuntimeMessageSchema` (`:87`), so unlike Paseo it does not validate on the way out.
- **Wrapper exit:** a signal is re-sent to this process with `signalPid` (`:99`). Otherwise `process.exit(end.code)` (`:100`).
- **Provider choice:** `providerOf(options)` (`:103-134`) maps the `provider` option to its factory: `sbx` (`:109-110`), `docker` and `podman` (`:111-121`, passing `host.user` and SELinux detection, `:120`), `seatbelt` (`:122-123`), `bwrap` (`:124-125`), `vercel` (`:126-127`). Windows returns `unreachable(...)` (`:104-106`).
- **Callers:** `packages/runtime-sandbox/src/runtime.ts:123` (`serve`) is called from `main.ts:85`. The wrapper path calls `toolExec` at `:97`.

### options.ts

- **Provider list:** `CONTAINER_ENGINES = ['docker', 'podman']` (`packages/runtime-sandbox/src/options.ts:35`). `NATIVE_SANDBOXES = ['seatbelt', 'bwrap']` (`:40`). `PROVIDERS = ['sbx', ...containers, ...natives, 'vercel']` (`:45`).
- **Warm schemas:**
  - `CacheSchema` requires at least one `cache` file (`:51`).
  - `PreparedWarmSchema` (`:56`) is `prepare` plus `cache`, strict.
  - `ContainerWarmSchema` (`:62-73`) takes exactly one of `prepare` or `containerfile`. Neither or both adds a custom issue (`:70`).
- **Per-provider schemas:** `ContainerOptionsSchema` (`:78-82`) needs `image`. `SbxOptionsSchema` (`:86-90`) refuses `agent: shell` (`:88`). `NativeOptionsSchema` takes only `provider` (`:93`).
- **Vercel:** `LifetimeSchema` accepts `1m` to `5h` (`:103-105`). `ExpirationSchema` accepts `d` or `h`, at least 1 hour (`:110-112`). `VercelWarmSchema` (`:115`). `VercelOptionsSchema` (`:124-135`) has `runtime`, `timeout`, `warm` and `provider_auth` (keys `VERCEL_TOKEN`, `VERCEL_TEAM_ID`, `VERCEL_PROJECT_ID`, `VERCEL_OIDC_TOKEN`, `:129-134`).
- **`SCHEMAS`** (`:139`) maps each provider to its schema.
- **`ProfileSchema`** (`:144`) is `{name, revision, folder?}`.
- **`parseOptions(given)`** (`:181-206`):
  - A bad `profile` returns `bad_option` with `key: 'profile'` (`:185`).
  - An unknown `provider` returns `bad_option` naming the allowed values (`:188-190`).
  - A schema failure takes the first `unrecognized_keys` issue, or the first issue (`:197-198`). The key is the dotted path (`:199`). `unknownKeyMessage` (`:172-178`) lists the keys the schema takes.
- **Callers:** `packages/runtime-sandbox/src/main.ts:10` (type import `ParsedOptions`).

### provider.ts

- **Constants:** `COMMAND_MS = 9_000` (`packages/runtime-sandbox/src/provider.ts:23`). `RUN_ID` is `^r[0-9a-f]{8}(?:[0-9a-f]{8})?$` (`:32`). `ATTEMPT_ID` is `^a[0-9a-f]{8}$` (`:33`).
- **Names:** `handleOf({run, attempt})` is `teamai-<run>-<attempt>` (`:36-38`). `placeKeyOfHandle(handle)` parses it back and returns undefined for other names (`:41-45`). `journalPrefixOf(owner)` is `teamai-<owner>-` (`:51-53`). `journalSandboxName` joins the prefix with run and attempt (`:56-58`). `journalOfSandboxName` extracts the 16-hex owner (`:61-63`). `placeOfJournalSandbox` combines both (`:66-71`).
- **`unreachable(failure, family)`** (`:79-96`) builds a provider that answers every call with the same failure. Each answer says the sandbox stays the attempt's (`:80`). A `bind` family omits `collect` (`:95`). A `copy` family adds it (`:95`).
- **`ExecSpec`** (`:98-105`), `ExecEnd` (`:107`), `Judges.create` (`:110-116`).
- **`HostRouteSchema`** (`:122`) is `{ok:true, alias}` or `{ok:false, refusal}`.
- **`SandboxOpen`** (`:130-143`) holds `view`, `tool`, `deadline`, `warmed` and `hostPorts`.
- **`Sandboxing` interface** (`:147-222`) is the methods a provider implements: `reachable` (`:152`), `offer` (`:160`), `find` (`:165`), `owned` (`:174`, optional), `create` (`:176`), `warm` (`:183`, optional), `reachesHost` (`:188`, optional), `judges` (`:190`), `release` (`:195`), `client` (`:203`), `exec` (`:205`), `stop` (`:210`), `destroy` (`:212`), `display` (`:217`), `name` (`:219`), `removal` (`:221`).
- **`Provider`** (`:228-231`) is `Sandboxing` plus a `family`: `bind` (no `collect`) or `copy` (with `collect`).
- **`sandboxOf(place, provider)`** (`:234-236`) returns the recorded id, or asks `provider.find` when no id was recorded.
- **Callers:** `packages/runtime-sandbox/src/runtime.ts:254` (`provider.find`), `packages/runtime-sandbox/src/sweep.ts:3` (`COMMAND_MS, handleOf, RUN_ID`), `packages/runtime-sandbox/src/providers/container.ts:92` (`placeKeyOfHandle`).

### journal.ts

- **Layout:** the header (`packages/runtime-sandbox/src/journal.ts:9-20`) lists `places/<handle>.json`, `places/<handle>/<op>` (one empty index file per op), `ops/<op>.json` and `ops/<op>.cancel`.
- **Schemas:**
  - `OutcomeSchema` (`:26`) is the `exited`, `finished`, `cancelled` and `failed` states of `OpStateSchema`, without `op`.
  - `ExecRecordSchema` (`:30`) is `{handle, runner: pid, outcome?}`.
  - `PlaceRecordSchema` (`:35-54`) holds `run`, `attempt`, `id` (`:39`, set once created), `confined` (`:41`), `toolHome` (`:43`), `outer` (`:49`), `options` (`:51`) and `host` (`:53`).
- **`read(file, schema)`** (`:70-77`) returns undefined only for `ENOENT` (`:74`). Any other failure throws an error naming the file and saying the sandbox is kept (`:75`).
- **`write(file, value)`** (`:84-89`) writes `<file>.<pid>.tmp` through `writeNewFileSync` with mode `0o600` (`:86-87`), then renames (`:88`).
- **`journal(root)`** (`:91-176`):
  - `owner` is the first 16 hex characters of SHA-256 over `path.resolve(root)` (`:131`). It labels containers and sbx names.
  - `place(handle)` (`:132`). `outerPlaces()` (`:134-143`) lists records with an `outer` field, and a record that cannot be read fails (`:137`).
  - `instances()` (`:145-153`) reads `instances.json` (`:146`) and throws with a delete hint if it cannot be read (`:151`).
  - `savePlace` (`:155`), `exec` (`:156`), `saveExec` (`:157-162`) indexes the op before it writes the record (`:159-161`).
  - `opsOf` (`:163`) reads only the ops the handle's index names (`:98-106`, `:109-113`).
  - `cancel` (`:164-167`) writes an empty `.cancel` file. `isCancelled` (`:168`).
  - `forget(handle)` (`:170-174`) removes the ops' files, the index directory, and the place file.
- **Callers:** `packages/runtime-sandbox/src/runtime.ts:85` (type `Journal`), `packages/runtime-sandbox/src/main.ts:37` (`journal(journalRoot)`), `packages/runtime-sandbox/src/sweep.ts:2` (type `Journal`).

### journal-root.ts

- **`sandboxJournalRoot(home)`** (`packages/runtime-sandbox/src/journal-root.ts:8-10`) returns `runtimeStateRoot(home)/sandbox`. Its comment says it loads nothing else of the runtime (`:5-7`).
- **Callers:** `packages/runtime-sandbox/src/main.ts:36`, and the `remove-warm` path at `main.ts:57-59`.

### sweep.ts

- **Constant:** `SWEEP_MS = 6 * COMMAND_MS` (`packages/runtime-sandbox/src/sweep.ts:17`).
- **`sweep({provider, journal, warn})`** (`:28-92`):
  - Returns at once when the provider has no `owned` (`:29-31`).
  - A failed listing writes a warning and stops (`:38-41`).
  - An orphan is a key whose run and attempt parse (`:45`) and whose place has no record (`:48`). A record that cannot be read keeps its sandbox (`:50-51`).
  - Sandboxes of one attempt are destroyed, then `release` runs (`:70-76`). A failure is one warning (`:75`).
  - Scratch sandboxes of warm builds are destroyed (`:78-82`). `removeLeftScratch()` runs next (`:83`).
  - Anything thrown is turned into a warning (`:84-86`).
  - Past `SWEEP_MS` it writes a warning and goes on (`:89-91`). The timeout is `by` from `deadline.ts`.
- **Caller:** `packages/runtime-sandbox/src/runtime.ts:232` (`void sweep({ provider, journal, warn })`).

### deadline.ts

- **Constant:** `BOUND_MS = 10_000` (`packages/runtime-sandbox/src/deadline.ts:10`). The comment at `:6-9` ties it to a 10 s close inside a 15 s limit.
- **`by(deadline, work)`** (`:13-22`) races `work` with a timer and returns `{kind:'done', value}` or `{kind:'late'}`. The work continues after `late` (comment `:3`, `:12`).
- **Callers:** `packages/runtime-sandbox/src/runtime.ts:378` (`BOUND_MS`), `packages/runtime-sandbox/src/sweep.ts:1` (`by`, used at `:89`).

### bounded-tail.ts

- **Constants:** `TAIL_CHARS = 64 * 1024` (`packages/runtime-sandbox/src/bounded-tail.ts:9`). `STDERR_CHARS = 8000` (`:12`).
- **`boundedTail(max)`** (`:21-52`) keeps the last `max` UTF-16 units. Older chunks are dropped (`:31-42`). An oversize chunk is cut to its last `max` (`:27`). `text()` drops a leading low surrogate (`:46-49`).
- **`boundedEnds({head, tail})`** (`:59-77`) keeps the first `head` units and the last `tail`. It joins them with a newline when cut (`:74`).
- **Callers:** `packages/runtime-sandbox/src/step.ts:63` (`boundedTail(STDERR_CHARS)`), `packages/runtime-sandbox/src/providers/cli.ts:85-86` (`boundedTail`), `packages/runtime-sandbox/src/prompt.ts:174` (`boundedEnds`).

### attempt-socket.ts

- **Answer types:** `AnswerSchema` (`packages/runtime-sandbox/src/attempt-socket.ts:59-63`) is `grant`, `refused` or `connected`. `Answer` is its type (`:65`).
- **Path length:** `SOCKET_PATH_MAX` is 103 on macOS and 107 elsewhere (`:68`).
- **`socketPathOf({result, place})`** (`:75-81`) returns `<result dir>/sandbox/attempt.sock` when it fits (`:76-78`). Otherwise it returns a `teamai-<16 hex>` folder under `os.tmpdir()` (`:80`), with the hash over the result path and place.
- **`isServed(socketPath)`** (`:93-102`) connects as a probe. A socket file with no listener gives false (`:100`).
- **`removeLeftSocket(socketPath)`** (`:109-120`) removes the socket's folder only when it is a directory owned by this uid and nothing serves it (`:113`). A failed removal is left for the next listen (`:117-118`).
- **`listen(socketPath, answer)`** (`:128-...`): a path over the limit gives `sandbox_failed` with the byte count (`:129-131`). The comment at `:122-127` says that only the registered agent is served and that an ask from another agent is refused.
- **`askSocket(socketPath, ask)`** (`packages/runtime-sandbox/src/attempt-socket.ts:284-318`) is the client side used by the wrapper. A directory that is not this user's, is not a directory, or is not mode 0700 gives `unsafe` without connecting (`:287-297`). Otherwise it connects, writes one `{ask}` line on connect (`:303`), and takes the first line as the answer (`:305-308`). A line that is not an `AnswerSchema` answer gives `unreadable`, with its byte count and never the line itself (`:310-315`). A socket error gives `unreachable` (`:302`, `:316`), and a close with no answer gives `unreachable` (`:317`).
- **Callers:** `packages/runtime-sandbox/src/outer.ts:3` (`listen`, `removeLeftSocket`), `packages/runtime-sandbox/src/wrapper.ts` (`askSocket`, called in `toolExec` at `:114`).

### outer.ts

- **`attemptSockets({journal, readyOf})`** (`packages/runtime-sandbox/src/outer.ts:22-132`) keeps `sockets` by place (`:28`). Each entry holds the socket, the step's credentials, and `unset` (`:28`).
- **`answerOn(place)`** (`:34-96`) answers a wrapper's ask. The checks, in order:
  - No record, or no `outer`, or no `client`, gives `runtime_gone` (`:41`).
  - Credentials not yet given after a restart give `credentials_pending` (`:43-45`).
  - A `cwd` outside the attempt's worktree gives `isolation_unproven` (`:47-51`).
  - A tool that is not launchable and not an instance gives `tool_unsupported` (`:60-62`).
  - A tool missing from `can.tools` gives `tool_unsupported` (`:64-66`).
  - The sandbox must exist (`:68-72`).
  - `heldProbe` runs `command -v` in the sandbox (`:76-78`). A missing command gives `tool_unsupported` (`:82-89`).
  - The grant's environment is the step's credentials, less `unset`, through `inSandbox` (`:92`), plus the tool home (`:93`).
  - `provider.client` builds the grant (`:93-95`).
- **`serveSocket`** (`:102-117`) reuses an existing socket and only updates its credentials (`:105-107`). Otherwise it calls `listen` (`:111`).
- **`unserveSocket(place, socketPath)`** (`:123-129`) closes the socket, or removes the left folder when this process does not serve it (`:127-128`).
- **Callers:** `packages/runtime-sandbox/src/runtime.ts:138` (`attemptSockets`), `:220` and `:354` (`sockets.serve`), `:213` (`sockets.unserve`).

### wrapper.ts

- **Exit values:** `REFUSED = 2` (`packages/runtime-sandbox/src/wrapper.ts:23`). `WrapperEnd` is a code or a signal (`:21`).
- **`passThrough({argv, env, signalling})`** (`:29-64`):
  - SIGINT, SIGTERM and SIGHUP are forwarded (`:34`, `:51`).
  - With a grant `signal` command, the signal goes through that command (`:43-48`). A non-zero exit or an error falls back to signalling the child (`:46-47`).
  - A spawn error prints `could not be started` and returns code 127 (`:58-60`).
  - An exit returns the code, or the signal (`:62`).
- **`refuse(line)`** (`:66-70`) writes the line to stderr and returns code 2.
- **`toolExec({name, args, env, cwd, journal})`** (`:76-132`):
  - An unreadable instances file refuses (`:80-83`). An unknown name refuses (`:88`).
  - `--version` runs the host tool with nothing of teamai's (`:92-93`).
  - The agent is `PASEO_AGENT_ID`, or null (`:94`).
  - The attempt is the outer place whose worktree contains `cwd`, longest first (`:105`). With none, the only exception is Codex `app-server` (`:109`). Otherwise it refuses (`:111`).
  - `askSocket` runs (`:114`). Each answer kind maps to a refusal line: unreachable (`:116-118`), refused (`:120`), unsafe (`:122`), unreadable (`:124`), connected (`:126`).
  - A grant runs `passThrough` with the grant's argv, env and signal (`:128`).
- **Callers:** `packages/runtime-sandbox/src/main.ts:97` (`toolExec`).

### runtime.ts

- **Types:** `Ready` (`packages/runtime-sandbox/src/runtime.ts:42-52`) holds `provider`, `options`, `profile`, `can`, `host`, `unusedGateways` and `instances`. `RuntimeDeps` (`:80-95`) holds `write`, `journal`, `warn`, `provider` (a factory from the parsed options, `:89`) and `env`.
- **Constants:** `NOT_OFFERED` (`:69`). `OPENED_ELSEWHERE` (`:72`). `CHECK_UNSUPPORTED` with code `check_unsupported` (`:75-78`).
- **`sameOptions`** (`:55-59`) compares the provider options and ignores `profile` (`:56`).
- **`shown`** (`:62-66`) adds the profile name and the first 12 characters of its revision to the display (`:65`).
- **`hostUnreachable(credentials, ready)`** (`:102-117`): a credential that points at this machine needs a host route (`:108`, `bad_option` naming the variable). On sbx, `reachesHost` checks each port (`:110-114`).
- **`serve(deps)`** (`:123-...`):
  - Before `init` the provider is `unreachable` with `runtime_failed` (`:125`).
  - `creating` tracks in-flight creations (`:130`). `toldGateway` records each tool named once (`:132`).
  - `opLedger({name: 'sandbox', write: send})` (`:135`). `execOperations` (`:137`). `attemptSockets` (`:138`).
  - `keptOf(handle, provider)` names the sandbox for a person (`:144-148`).
  - `creation(handle, work)` tracks a creation so close can wait for it (`:154-163`).
  - `open` (`:165-296`):
    - A run or attempt that is not an id fails `bad_request` (`:168-172`).
    - A judge place (no `view`) needs a credential (`:186-191`), saves a `confined` record (`:193`), and answers `ready` (`:195`).
    - An `outer` is set only for a tool, with a provider `client` and `can.isolation === 'sandbox'` (`:203`). Its socket path comes from `socketPathOf` (`:203`).
    - The place is saved (`:229`). The accepted line carries the outer handle as JSON when there is one (`:230`).
    - `sweep` starts (`:232`). The warm image is made before the sandbox (`:238`).
    - `make` (`:253-276`) finds or creates the sandbox with `hostPorts` (`:259`). If the place was forgotten meanwhile, the new sandbox is destroyed (`:266-271`).
    - An unused gateway notice is written once per tool (`:287-293`). `ready` follows (`:295`).
    - `failOpen` (`:209-217`) forgets the place only when this open created it and no sandbox id was saved (`:211-213`).
  - `collect` (`:302-336`): `bind` answers `collected` at once (`:306-308`). `copy` calls `provider.collect` (`:334`).
  - `reattach` (`:342-360`) answers from the journal only. No place gives `gone` (`:346-349`). Otherwise it re-serves the outer socket (`:353-357`) and answers `alive` with the ops (`:359`).
  - `removeSandbox` (`:363-368`) destroys the sandbox and then calls `release` (`:367`).
  - `close(given, provider, isReleased)` (`:376-...`) uses `BOUND_MS` (`:378`). `forget` removes the journal place and the ledger ends (`:383-387`). A `failed` close forgets only when released (`:389-391`).
  - `close` (`:376-444`): `close` waits for the place's creations and removes the sandbox within `BOUND_MS` (`:378-430`). An overdue step writes `sandbox_failed` and keeps the place, unless the attempt was released (`:399-404`). `forget` removes the journal place and the ledger ends (`:383-387`). `close` unserves the outer socket and writes `closed` (`:442-443`).
  - Handler dispatch (`:555-585`): `exec` goes to `execs.exec` and `prompt` to `prompt`, each with `readyOfPlace(handle)`. `cancel` goes to `execs.cancel`. `collect` and `reattach` read their provider the same way. `close` catches a throw, writes `runtime_failed`, and forgets a released place (`:568-584`).
  - `readyOfPlace(handle)` (`:531-545`) reaches the provider the place was opened with, when the options now differ. `init` (`:453-521`): `recover` mode accepts an unparsed option, `check` mode only asks whether the provider answers (`:473-480`), and a full init offers and saves the instances (`:489-518`).
- **Callers:** `packages/runtime-sandbox/src/main.ts:85` (`serve`), `packages/runtime-sandbox/src/outer.ts:9` (`Ready` type), `packages/runtime-sandbox/src/prompt.ts` (receives `Ready`).

### exec.ts

- **Constants:** `FOLLOW_MS = 100` (`packages/runtime-sandbox/src/exec.ts:26`). `RESTOP_MS = 1_000` (`:29`).
- **`execOperations({journal, ledger})`** (`:97-496`) keeps three maps:
  - `running` holds ops this process runs, each with a promise for its end (`:101`).
  - `pendingStops` holds ops whose stop is asked and not yet confirmed (`:103`).
  - `followers` holds ops this process only answers (`:105`).
- **`claim(op)`** (`:110-114`) registers a running op. `release` (`:116-119`) ends it.
- **`keep(op, kept)`** (`:125-129`) saves the outcome only when the record exists and has none (`:128`).
- **`finish(op, outcome, kept)`** (`:136-140`) returns if the op is not running (`:137`). It settles the end through the ledger (`:138`) and releases the op (`:139`).
- **`stateOf`** (`:147`) gives `running` for an op with no outcome. The comment `:143-146` says only a provider-confirmed stop ends it.
- **`reported(state)`** (`:150`) bounds an `exited` stdout with `boundedStdout`.
- **`conclude(op, outcome, keepIt)`** (`:156-161`) stops following and writes the end.
- **`follow(op, handle)`** (`:167-192`) polls the journal every `FOLLOW_MS` (`:183`). A missing record ends the op as `cancelled` (`:181`). A record with an outcome ends it with that outcome (`:182`). A journal read error rejects (`:185-186`).
- **`replay(op)`** (`:198-206`): an unkept outcome is answered again with `accepted` and then the end (`:202-204`).
- **`accept(op, {handle, place, provider})`** (`:239-263`): saves the exec with this pid as runner, answers `accepted`, and looks up the sandbox. A lookup failure finishes the op `failed`. A missing sandbox finishes it with `noSandbox`. A cancel that arrived meanwhile finishes it `cancelled` (`:256-259`).
- **`exec(request, {provider, host})`** (`:265-317`): replays a repeated id, claims the op, and refuses a judge place (`bad_request`, `:276-279`) or a missing place (`noSandbox`). Credentials are given through `givenCredentials`, and output is masked with `maskedStream` (`:293-297`). The stdout is bounded to `EXITED_STDOUT_CHARS + 2` (`:300`). Output is written as it streams (`:302-307`). The end is `cancelled` if the op was cancelled, else `failed` or `exited` with the bounded stdout (`:313`). The journal keeps a masked stdout (`:316`).
- **`stopOf(op, record, provider)`** (`:325-367`): `stop` finds the sandbox and destroys it for a judge, or stops it for a step (`:337`). An unconfirmed stop, or a stop that outlives `BOUND_MS`, gives `CANCEL_FAILED` naming `teamai workflow cancel` (`:329-332`, `:343-345`). A step's restart is re-stopped each `RESTOP_MS` while its exec runs (`:355-364`).
- **`cancel(op, provider)`** (`:369-433`): an op that already ended answers its end again, except a `CANCEL_FAILED` end, which a later cancel retries (`:372-383`). A `pendingStops` op is ignored (`:376`). A stop that could not be confirmed ends the op `CANCEL_FAILED` (`:398-413`). A confirmed stop ends it `cancelled` (`:418-421`). A recorded end the runtime wrote meanwhile is answered (`:426-431`).
- **`cancelGuarded(op, provider)`** (`:436-450`): a throw ends the op `CANCEL_FAILED`. The outcome is kept when it can be written (`:447-448`).
- **`guarded(request, run)`** (`:456-463`): a throw in a request this process runs ends it `runtime_failed` through `finish`. Otherwise it rethrows.
- **Returned object** (`:465-494`): `exec`, `guarded`, `claim`, `finish`, `replay`, `accept`, `cancel`, `stopIn` (marks each running op cancelled, `:475-482`), `endFollowersOf(handle)` (`:487-489`), `reported`, and `holds` (`:493`).
- **Callers:** `packages/runtime-sandbox/src/runtime.ts:137` (`execOperations`), `packages/runtime-sandbox/src/prompt.ts:37` (`claim`, `finish`, `replay`, `accept` from `execs`), `packages/runtime-sandbox/src/exec.ts:93` (`inSandbox` use inside `givenCredentials`).

### step.ts

- **`STEP_FAMILY`** (`packages/runtime-sandbox/src/step.ts:32`) maps `claude`, `codex` and `codebuddy` to a family. `opencode` maps to `undefined` (comment `:29-31`).
- **`stepToolOf(tool)`** (`:38-43`) returns the family and step profile, or undefined.
- **`IN_SANDBOX`** (`:49-53`) answers OpenCode major as `ASSUMED_OPENCODE_MAJOR`, a gateway env of `{}`, and a no-op `writeResult`.
- **`sandboxProcess(provider, id, unset)`** (`:62-...`):
  - stderr keeps a `STDERR_CHARS` tail (`:63`).
  - `start` launches through `toolLauncher`. `onStart` runs after the launch holds the process (`:66-76`).
  - `provider.exec` runs the command (`:80`). stderr output is pushed to the tail and counted (`:81-84`).
- **`stoppedAt(stop)`** (`:155-169`) maps `budget` and `timeout` to themselves. `max_turns` and an absent stop give undefined (`:160-162`).
- **`outcomeOf(...)`** (`:171-196`) builds the op's end:
  - A process that never started gives `failed` (`:175`).
  - A non-zero exit gives `failed`, with the last stderr line added to the message (`:177-182`).
  - No session gives `failed` with `tool_failed` (`:185`).
  - A finished result is parsed with `PromptResultSchema` after `redactJson` (`:187`). `resumed` is set when the session matches and the tool did not start fresh (`:190`). `stopped` is added when a limit stopped it (`:194`).
  - Messages are masked with `redact` (`:172`).
- **`runStep({request, tool, command, provider, id, env, masks})`** (`:203-225`) runs `runStepLaunch` with the lease's `budget`, `timeoutMs` and `idleMs` (`:219`), not interactive (`:220`), and `IN_SANDBOX` as host (`:221`).
- **Callers:** `packages/runtime-sandbox/src/prompt.ts:86` (`runStep`), `packages/runtime-sandbox/src/prompt.ts:68` (`stepToolOf`).

### prompt.ts

- **`JUDGE_REPLY_CHARS = 1024 * 1024`** (`packages/runtime-sandbox/src/prompt.ts:24`).
- **`prompts({journal, ledger, env, execs, creation})`** (`:29-...`) returns `step` and a judge path.
- **`step(request, ready)`** (`:43-94`):
  - A replayed op returns its replay (`:46-48`).
  - `claim(op)` runs before the first `await` (`:51`).
  - A confined or missing place finishes `failed` with `bad_request` or `runtime_gone` (`:54-57`).
  - An interactive step fails with `tool_unsupported` (`:60-64`).
  - A tool that the sandbox does not step fails with `tool_unavailable` (`:70-74`).
  - `accept` returns the sandbox id (`:78`). Credentials are given through `givenCredentials` (`:84`). `runStep` runs next (`:86-89`).
  - The op ends `cancelled` if `journal.isCancelled(op)` (`:93`), else with the step's outcome.
- **Judge path:** `judgePrompt` (`packages/runtime-sandbox/src/prompt.ts:97-211`) runs a judge's tool in its own container.
  - It refuses `bad_request` when the place is not a judge's (`:105-109`). It refuses `tool_unavailable` when the sandbox offers no judge for the tool (`:113-117`).
  - `judgeOf(tool, given, env)` picks the judge (`:120`). Its failure is the prompt's failure (`:122-126`).
  - `claim`, the journal save and `accepted` run before the first await (`:129-131`). The judge container is created through `creation` (`:165`). A cancel during creation destroys the container and settles `cancelled` (`:156-159`).
  - The tool is launched with the evidence path (`:169`). Only the judge's own credentials are given, less `unset` (`:171`). The stdout keeps its head and tail (`:174`), and stderr its last 4000 characters (`:175`).
  - Each outcome: a cancel gives `cancelled` (`:182-186`). A failed exec gives `failed` (`:188-192`). A non-zero exit gives `tool_failed` with the last stderr line, masked (`:197-202`). A reply that `judge.tool.read` cannot read gives `tool_failed` (`:204-208`). A reply that reads gives `finished`, with its session, result, usage and confinement (`:210`).
- **Callers:** `packages/runtime-sandbox/src/runtime.ts:137` (via `execs`), and `prompt.ts:175` (`boundedTail(4000)`).

### judge.ts

- **Constants:** `ASK` (`packages/runtime-sandbox/src/judge.ts:28`) is the instruction the judge gets: read the files in the directory, change nothing, and return only the requested JSON (Read `:28`). `EVIDENCE_DIR = '/evidence'` (`:31`). `FILTER_PORT = 3128` (`:37`).
- **Types and names:** `JUDGE_FILES` (`:34`) is the judge's own folder in its container, `"$HOME/.teamai-judge"`, never in `dir`. `JudgeLaunch` (`:39-43`) is `argv` and `env`. `JudgeReading` (`:45`) is `{ ok: true, session, result, usage? }` or `{ ok: false, message }`. `JudgeTool` (`:47-61`) holds `access`, `credentials`, `endpoint`, `baseUrlEnv`, `settings`, `signIn`, `launch` and `read`.
- **`linesOf(stdout, schema)`** (`:64-70`) keeps the JSON lines that parse against the schema and drops the rest without an error. `ClaudeResult` (`:72-79`) needs `type: 'result'` and a non-empty `session_id`, so a result without one is dropped. `CodexLine` (`:81-87`) is a union of `thread.started`, `item.completed`, `turn.completed`, `turn.failed` and `error`.
- **`JUDGE_TOOLS`** (`:91-187`, read): one entry per judge tool. The `claude` entry (`:92-120`) has read access, endpoint `api.anthropic.com:443`, and base URL variable `ANTHROPIC_BASE_URL` (`:93-96`). It runs `claude -p` with `Read,Grep,Glob` tools only and no session persistence, and asks for JSON output, with `--json-schema` when a schema is given (`:100-105`). Its environment turns off nonessential traffic and the auto-updater (`:107`). `read` takes the last JSON line. An `is_error` result fails with `Claude reported an error` (`:112-114`). The reply is `structured_output`, or JSON extracted from the result text (`:115`), and token usage comes from the usage fields (`:116`).
  - The `codex` entry (`:121-186`) has endpoint `api.openai.com:443` and base URL variable `OPENAI_BASE_URL` (`:124-125`). A fresh Codex home signs in with `CODEX_API_KEY`, and falls back to `OPENAI_API_KEY` (`:127-128`). It runs `codex exec --json --ephemeral` with the schema written to a file in the container's own judge directory (`:132-134`). The base URL reaches Codex through a `-c` option taken from the container's environment, so it stays off the argv (`:130-134`). `read` takes `turn.failed` as the error. An `error` line counts only when the turn never completes (`:146`, `:177`). No thread id gives `Codex started no thread.` (`:181`). The reply is the last `agent_message` text (`:157`), passed through `extractReply` (`:182`); text that is not JSON gives `reply_invalid` (`:184`). A `turn.failed` message wins over an `error` line (`:177`).
- **`FILTER_SCRIPT`** (`:301-350`, read in full): a Node HTTP proxy that the judge's filter container runs, listening on `0.0.0.0` once the engine names resolve (`:349`). It serves plain HTTP requests and `CONNECT` tunnels (`:327-345`). Any target that is not `http:` or not on the allow list is refused with 403 (`:329`, `:339`, `:341`). A target is allowed when it is listed as `host:port` (`:305`, `:322`) or when the filter is open (`*`, `:306`, `:323`). An open filter resolves the name and refuses any address that is this machine (`:324`). The machine's own addresses are blocked: loopback, `0.0.0.0/8`, link-local, IPv6 loopback and `fe80::/10`, and every non-internal interface subnet (`:309-310`). A `!address` rule blocks that address (`:311`). Each `@file` rule names a file of addresses that is re-read on each check (`:314-316`), and the script exits 1 when such a file is missing (`:304`). In open mode, the engine names `host.docker.internal`, `gateway.docker.internal` and `host.containers.internal` also block their /24 (IPv4) or /64 (IPv6) (`:346-349`).
- **`Judge`** (`:223-227`) holds `tool`, `hosts` (a `host:port` list) and `credentials`.
- **`judgeOf(tool, credentials, shell)`** (`:238-258`):
  - An unknown tool gives `tool_unavailable` (`:241`).
  - No credential for the tool gives `credential_missing` (`:243-244`).
  - A base URL that is not http(s) gives `bad_option` (`:253-255`).
  - The host and port come from the base URL, or the tool's endpoint (`:250`, `:257`). The port defaults to 80 for `http:` and 443 otherwise (`:257`).
- **`noJudgeCredential(shell)`** (`:264-...`) gives the Claude hint (`:265`).
- **`FILTER_SCRIPT`** (`:301`): the body is read (`:301-350`, above). Its rule parsing: `allowed` takes the `host:port` rules (`:305`), `isOpen` is set by `*` (`:306`), the `blocked` list is built from the machine's own subnets and each `!address` (`:307-311`), and the `@file` addresses are re-read on each check (`:312-318`).
- **`judgeTool(tool)`** (`:190-192`) returns the table entry, or undefined for a tool with no judge. **`offersSignedIn(offers, names)`** (`:206-212`) keeps, for each offer, only the tools whose judge credentials include one of `names`; an offer with none is dropped.
- **`inEvidenceDir(prompt, dir)`** (`:218-220`) replaces each host-path mention of `dir` with `EVIDENCE_DIR`. A mention followed by a word character, `-`, or `.` plus a word character is left as is, so `<dir>-old` keeps its host path.
- **Filter rule constants** (`:274-283`): `ANY_HOST = '*'`, `thisMachineRule(address)` returns `!address`, and `thisMachineFileRule(file)` returns `@file`.
- **Callers:** `packages/runtime-sandbox/src/prompt.ts:120` (`judgeOf`), `packages/runtime-sandbox/src/runtime.ts:188` (`noJudgeCredential`), `packages/runtime-sandbox/src/providers/container.ts:580` (`EVIDENCE_DIR` mount), `packages/runtime-sandbox/src/providers/container.ts:275` (`FILTER_SCRIPT` filter start).

### sign-in.ts

- **`SIGN_IN`** (`packages/runtime-sandbox/src/sign-in.ts:54-85`): `claude` is signed in by credentials, with env variables from `SIGN_INS` (`:55-59`) and per-provider hints (`:60-67`). `codex` has the same shape (`:69-80`). `codebuddy` (`:82`). `opencode` is `{by: 'free'}` (`:84`). The comment at `:83` says teamai gives OpenCode no sign-in variable.
- **`signInOf(tool)`** (`:88-90`) looks the tool up.
- **`isGivenSignIn(tool, credentials, login)`** (`packages/runtime-sandbox/src/sign-in.ts:103-105`): true when the login is in `credentials.logins`, or when one of the tool's sign-in variables is in `credentials.env`.
- **`UnusedGateways`** (`:112`) and **`MissingCommand`** (`:130`) are types. `MissingCommand` gives `{holder, fix}` for a command a sandbox lacks, or undefined.
- **`offerSignedIn({tools, provider, credentials, stored, env, instances, missing})`** (`:142-202`): with no credentials, every tool is offered and nothing is refused (`:151`). A tool is signed in when it is `free`, when `isGivenSignIn` holds, or when sbx keeps its login (`:153-160`). `kept` lists the stored logins (`:163`). `unusedGateways` names a gateway that the member's shell sets, when sbx keeps the login for that tool (`:165-175`). Each instance is checked for its sign-in and for its command through `missing` (`:183-191`). A tool or instance that cannot sign in is `unavailable`, with the `how` hint for the provider (`:177-201`).
- **Callers:** `packages/runtime-sandbox/src/judge.ts:94` and `:123` (`SIGN_IN.claude.env`, `SIGN_IN.codex.env`), `packages/runtime-sandbox/src/providers/container.ts:458`, `packages/runtime-sandbox/src/providers/sbx.ts:357`, `packages/runtime-sandbox/src/providers/native.ts:271` (`offerSignedIn`).

### loopback.ts

- **`isThisMachine(hostname)`** (`packages/runtime-sandbox/src/loopback.ts:19-24`) is true for `localhost`, `*.localhost`, `127.x.x.x`, `0.0.0.0`, `[::1]`, `[::]` and IPv4-mapped loopback.
- **`localUrl(value)`** (`:27-32`) parses a URL only if it is on this machine.
- **`onThisMachine(credentials)`** (`:41-49`) returns each credential name and port. The default port is 443 for `https:` and 80 otherwise (`:47`).
- **`toAlias(credentials, alias)`** (`:58-64`) replaces the host with `alias`, keeping scheme, userinfo, port and path (`:62`).
- **`rewrittenMasks`** (`:70-72`) and **`maskedAsGiven`** (`:75-77`) mask the rewritten values as the sandbox got them.
- **`inSandbox(credentials, host)`** (`:80-82`) rewrites only when the host route is `ok` (`:81`).
- **Callers:** `packages/runtime-sandbox/src/outer.ts:92` (`inSandbox`), `packages/runtime-sandbox/src/prompt.ts:119` (`inSandbox`), `packages/runtime-sandbox/src/exec.ts:93` (`inSandbox`), `packages/runtime-sandbox/src/runtime.ts:259` (`onThisMachine`).

### warm.ts

- **Constants:** `WARM_REPOSITORY = 'teamai-warm'` (`packages/runtime-sandbox/src/warm.ts:32`). `WARM_BY` is `<hostname>:<pid>` (`:38`). `TAIL = 600` (`:63`).
- **`isLeftBehind(by)`** (`:41-45`) is true when the process named by `by` on this host is not running (`mayBeRunning`, `:44`).
- **`removeLeftScratch()`** (`:51-60`) removes `teamai-warm-<pid>-*` folders in `os.tmpdir()` whose process no longer runs (`:55`, `:58`). It checks the owning uid when available (`:58`).
- **`WarmPlan`** (`:66-75`) holds `tag`, `key`, `cache` (each file's path in scratch and source) and `make` (`prepare` or `containerfile`).
- **`tailOf(output)`** (`:78-82`) keeps at most `TAIL` characters.
- **`warmFailed(what, ran)`** (`:85-89`) returns `sandbox_failed` with the code and output tail, and `No step ran; fix warm, and start again.` (`:88`).
- **`savedWarm(dir)`** (`:209-222`) records one empty file per warm tag (`:215`) and removes it on `forget` (`:219`).
- **`oneBuildPerKey()`** (`:228-239`) shares one running build per key and clears it when it settles (`:235`).
- **`planWarm({base, recipe, checkout, profile})`** (`:135-182`) builds the key: the first 16 hex digits of a sha256 over the JSON of `base`, `recipe` and the profile folder's `revision` (`:137`), then each cache file's path and bytes (`:170`). The tag is `teamai-warm:<key>` (`:181`). `make` is `prepare` or the containerfile path (`:179`), and the plan's `cache` lists the cache files, then the folder's own files (`:181`).
  - Refusals, all `bad_option`: a cache file given as an absolute path or outside the checkout (`:151-153`, key `warm.cache` or `warm.containerfile`); a file missing from the checkout (`:158-163`); a link that resolves outside the checkout (`:166-168`); a cache file and a folder file at the same path (`:176-178`).
- **`inFolder(file, profile)`** (`:95-106`) takes a containerfile from the profile folder. It refuses an absolute path or one outside the folder (`:99`), a symbolic link (`:103`), and anything that is not a file (`:105`).
- **`folderFiles(folder)`** (`:109-128`) lists the folder recursively. A link anywhere in it gives `bad_option` on `warm` (`:115`).
- **`scratchOf(cache)`** (`:188-200`) makes a `mkdtemp` directory `teamai-warm-<pid>-*` under `os.tmpdir()` (`:189`), copies each cache file in with `writeNewFileSync` and the source's mode (`:194-196`), and its `remove` deletes the directory (`:199`).
- **`WarmRemoval`** (`:203-206`) is the result of `remove-warm`: `removed` and `left` tag lists.
- **Callers:** `packages/runtime-sandbox/src/sweep.ts:83` (`removeLeftScratch`), `packages/runtime-sandbox/src/providers/container.ts:294` (`savedWarm`), `packages/runtime-sandbox/src/providers/container.ts:221`, `sbx.ts:225`, `vercel.ts:312` (`oneBuildPerKey`), `packages/runtime-sandbox/src/providers/container.ts:510` (`isLeftBehind`).

### this-machine.ts and provider-commands.ts

- **`this-machine.ts`:** `SYSTEM_BIN = '/usr/bin'` (`packages/runtime-sandbox/src/this-machine.ts:8`). `PLATFORM = process.platform` (`:11`). `OS_RELEASE = ['/etc/os-release', '/usr/lib/os-release']` (`:14`). Read in full (`:1-15`). `SYSTEM_BIN` exists so that macOS `sandbox-exec` and `sw_vers` run by absolute path and never from PATH, where a planted binary would run the step unconfined (comment `:5-7`). The test bundle swaps this module for `testing/this-machine.ts` (comment `:1-2`).
- **`provider-commands.ts`:** `PROVIDER_COMMANDS` (`packages/runtime-sandbox/src/provider-commands.ts:10-17`, read in full) maps each provider to its executable: `sbx`, `docker`, `podman` and `bwrap` by name on PATH (`:11-13`, `:15`), `seatbelt` as `SYSTEM_BIN/sandbox-exec` (`:14`), and `vercel` to `undefined`, since it runs elsewhere (`:16`). The module imports nothing that runs code, so a caller can load only the names (comment `:7-8`).
- **Callers:** `packages/runtime-sandbox/src/providers/bwrap.ts:99` (`PROVIDER_COMMANDS.bwrap`), `packages/runtime-sandbox/src/providers/container.ts:188` (`PROVIDER_COMMANDS[engine]`), `packages/runtime-sandbox/src/providers/seatbelt.ts:36` (`SYSTEM_BIN`).

### host-commands.ts

- **`HOST_COMMANDS`** (`packages/runtime-sandbox/src/host-commands.ts:4`, read in full) is built from `PROVIDER_COMMANDS`, keeping the defined ones (`vercel` drops out). It imports only `PROVIDER_COMMANDS`.

### providers/cli.ts

- **Shared pieces:** `WORKSPACES` (`packages/runtime-sandbox/src/providers/cli.ts:19`) is the workspace list the bind-mount providers accept. `LAUNCHABLE = ['claude', 'codex', 'codebuddy', 'opencode']` (`:26`).
- **`heldProbe(commands)`** (`:32-34`) returns the `/bin/sh -c` arguments that print each command the sandbox holds.
- **`commandsOf(instances)`** (`:37-39`) returns the instance commands.
- **`Ran`** (`:42`) is a finished run with code, stdout and stderr, or `unstartable` or `timed_out`.
- **`Cli`** (`:44-56`): `run(args, {env, onOutput, timeoutMs, isListing})` (`:53`). Stdout is kept to the last 64 Ki characters unless it is a listing (`:48-49`). Stderr keeps its last 8000 characters (`:50`). `why(ran)` (`:55`).
- **`cliOf({name, env, notInstalled})`** (`:63-104`) builds `Cli`. `executable` is the first directory of `env.PATH` where `name` is executable (`:64-75`), else the bare name.
  - `run(args, opts)` (`:77-102`) spawns with stdin ignored (`:78`). Stdout keeps the last 64 Ki characters (`boundedTail()`, `bounded-tail.ts:9`, `:21`), or the whole text for a listing (`:85`). Stderr keeps the last `STDERR_CHARS` = 8000 (`:86`, `bounded-tail.ts:12`).
  - With `timeoutMs`, the child gets SIGKILL and the run resolves `timed_out` with `` `<name> <first arg>` did not answer within N s `` (`:79-83`).
  - A spawn `error` with `ENOENT` resolves `unstartable` with the `notInstalled` text; any other error names the CLI and its message (`:90`). A close resolves `ran` with its code, or 137 or 143 after a signal (`:93`).
  - `why(ran)` (`:96`) is the last stderr line of a run, else the message.
- **`signalled({exec, argv})`** (`:106-114`) wraps a command in `/bin/sh -c`, which writes its pid to `/tmp/teamai-tool-<random hex>.pid` and then `exec`s it. `signal` is the command that signals that pid. **`definedOnly(env)`** (`:116-118`) drops the names that are undefined.
- **`mountsOf(name, view)`** (`:131-141`) lists the worktree, result, run directory and tool homes as `rw`, and the view's read-only paths as `ro`. It creates each `rw` path with `mkdir -p` (`:138`), so the member owns it. **`unmountable(name, at)`** (`:144-146`) refuses a path with `:` or `,` as `sandbox_failed` (`:134` calls it).
- **Callers:** `packages/runtime-sandbox/src/providers/container.ts:188` (`cliOf`), `packages/runtime-sandbox/src/providers/sbx.ts:133` (`cliOf`), `packages/runtime-sandbox/src/outer.ts:7` (`heldProbe, LAUNCHABLE`).

### providers/container.ts (docker and podman)

- **Factory:** `containerProvider({engine, image, owner, host, warm, profile, state})` (`packages/runtime-sandbox/src/providers/container.ts:183`).
- **Install hints:** `notInstalled` text differs for docker and podman (`:184-186`).
- **`execEnv(spec)`** (`:191-197`): the spec's names over the host environment, with the engine's own settings kept (`:194`).
- **`execArgs(id, spec, {isInteractive})`** (`:200-204`): each spec name is passed by name with `-e` (`:203`). Withheld names are unset with `env -u` (`:201`).
- **Engine user** (`:214`): podman uses `--userns keep-id`. Docker uses `--user uid:gid` when known.
- **`once`** (`:221`) is `oneBuildPerKey`.
- **Constants and labels** (`:59-79`, `:139-150`): `CONTAINER_HOME` is `/tmp/teamai-home` (`:59`). `IDLE` (`:62`) is the PID 1 shell that sleeps until a TERM or INT exits it. `ENGINE_SETTINGS` (`:65`) are the engine CLI's own settings, which an exec's names never replace. `HOST_GATEWAY` (`:68`) and `LOCKED` (`:71`, `--cap-drop ALL --security-opt no-new-privileges`) apply to filters and judges. The container and network names are `<handle>` and `<handle>-net`, and the filter is `<handle>-proxy` (`:73-79`).
- **`containerNamed(name)`** (`:85-95`) maps a name to its place, filter or network, and returns undefined for any other name.
- **Host addresses** (`:101-140`): `thisMachineAddresses()` (`:101-103`) lists non-internal IPv4 and IPv6 addresses, skipping `fe80`. `keepThisMachine(filters)` (`:113-130`) rewrites each filter's `this-machine` file through a rename when its content changed. `watchThisMachine` (`:135-140`) runs that every 2 s, unref'd, on docker only.
- **`dnsStaysInside(version)`** (`:152-156`): true for docker 26.0.0 or later, 25.0.5 or later, or 23.0.11 or later. Earlier versions forward DNS out of an internal network (CVE-2024-29018).
- **`execEnv(spec)`** (`:191-197`): the spec's names over the host environment, with the engine's own settings kept (`:194`).
- **`execArgs(id, spec, {isInteractive})`** (`:200-204`): each spec name is passed by name with `-e` (`:203`). Withheld names are unset with `env -u` (`:201`).
- **`lastLine`, `unavailable`, `notRunning`** (`:206-212`): `notRunning` gives a docker or podman start hint, naming the daemon or machine command to run.
- **Engine user** (`:214`): podman uses `--userns keep-id`. Docker uses `--user uid:gid` when known.
- **`once`** (`:221`) is `oneBuildPerKey`.
- **`release(key)`** (`:237-253`): removes the filter container with `rm --force` (`:238`), then its network (`:244`). Each accepts "no such" as already gone. It removes the this-machine folder last (`:250`). A failed removal is `sandbox_failed` naming the command.
- **`filtered(key, rules, {isStep})`** (`:261-291`): creates the internal network with `inhibit_ipv4` and `enable_ipv6=false` (`:264`). For a step it writes an empty this-machine file (`:270-271`). It starts the filter container from the image with `node` and `FILTER_SCRIPT` (`:275`), then connects the network (`:277`). On failure it releases the filter only when this call created the network (`:286-290`).
- **`makeWarm(plan)`** (`:296-330`): a `containerfile` plan is built with `build -t` (`:303`). Otherwise a scratch container is started from the image with `IDLE` (`:310-313`), `plan.make.prepare` runs in it (`:318`), and `commit` saves the tag (`:321`). The container is removed in `finally` (`:325`), and the scratch folder is removed too (`:328`).
- **`baseOf()`** (`:337-347`): inspects the image id, pulls once when absent, and returns `image@<id>`, or `image` when the id cannot be read.
- **`warmImageFor(checkout)`** (`:356-373`): `planWarm` keys the plan. `once` makes it when `isPresent` is false (`:363-370`), and the tag is recorded in `records` on success.
- **`createdFrom(warmed, attempt)`** (`:380-387`): a create with no warm image recorded, or a warm image that was removed since, fails `sandbox_failed` with a start-again instruction.
- **`destroy(id)`** (`:389-404`): `rm --force`, accepting "no such container". While the engine says removal is "already in progress", it polls every `REMOVAL_POLL_MS` (200 ms) until `COMMAND_MS`.
- **`find(key)`** (`:406-412`): lists containers by the run and attempt labels. A failure names the attempt and the command to remove it.
- **`engineInfo()`** (`:415-421`): `info --format` (docker reads `ServerVersion|OperatingSystem|Name`, podman reads `Version.Version`). A non-zero exit is `sandbox_unavailable` with `notRunning`.
- **`reachable()`** (`:425-429`): true when `engineInfo` succeeds.
- **`offer(credentials, instances)`** (`:430-494`):
  - Docker names this machine `host.docker.internal` on Docker Desktop only (`:438-440`). Podman uses `host.containers.internal`. Any other docker gives a refusal.
  - The image is pulled when absent (`:442-450`). A probe container runs the `LAUNCHABLE` tools, `node` and the instance commands (`:452-455`).
  - `offerSignedIn` is called with `missing` = the image lacks the command (`:458-461`).
  - `steps.isFiltered` is set only when `canFilter` (docker, `node` in the image, DNS-safe version) and the machine is known (`:469-473`). Judges are offered only when `canFilter` (`:475-485`).
  - `can.isolation` is `sandbox` only when filtered (`:488`). `ownLogins` is empty: a container keeps no login of its own (`:492-493`).
- **`owned()`** (`:498-517`): lists containers by `teamai.owner`. Each line gives `sandboxes` (run and attempt), `leftWarm` (a warm container with no run, attempt or filter, whose `teamai.warm-by` is a dead pid, per `isLeftBehind`), and `released` (networks named as containers by `containerNamed`).
- **`warm(view)`** (`:519-523`) and **`create(key, {view, warmed, hostPorts})`** (`:525-558`): `mountsOf` lists the mounts (`:526`), and `createdFrom` picks the image (`:529`). A filtered step gets its filter network and proxy env, and `NO_PROXY` for localhost (`:536-544`). A create that fails is retried as `find` when another open made it first (`:553-555`).
- **`judges.create(key, {dir, hosts})`** (`:560-587`): reuses an existing container, refuses a directory `unmountable` names (`:567`), builds the filter (`:572`), then runs the container with `LOCKED`, `NO_PROXY=` and `dir` mounted read-only at `EVIDENCE_DIR` (`:577-581`).
- **`client(id, spec)`** (`:592-599`): refused as `isolation_unproven` unless the filter is active (`:594-596`). Otherwise it returns the `exec -i` argv and the env (`:598`).
- **`exec(id, spec, onOutput)`** (`:601-605`): `cli` with `execArgs` and `execEnv`. A run that fails to start is `exec_failed`.
- **`stop(id)`** (`:607-620`): reads the bind sources (`:612`). A source that no longer exists on the host means `destroy` instead, since a restart would recreate that path (`:616`). Otherwise `restart --time 5` (`:617`).
- **`name`, `display`, `removal`** (`:624-634`): `display` shows the warm image or the base image, and names the base when a warm image is used. `removal` names `rm --force` (and the filter and network too when filtered or a judge).
- **`warmImagesSaved({engine, state})`** (`:644-646`) lists `<engine> image <tag>` for each saved warm record, without asking the engine. **`removeWarmImages({engine, state, env})`** (`:652-672`) runs `image rm` for each recorded tag and forgets one that is already gone (`:663-665`). A failure is listed as `left` with a manual command (`:668`). With no records it runs no engine command (`:657`).
- **Callers:** `packages/runtime-sandbox/src/main.ts:113` (`containerProvider`), `packages/runtime-sandbox/src/main.ts:13` (`removeWarmImages`, `warmImagesSaved`).
- **Coverage:** `container.ts` lines 1-672 read in this pass. The stale duplicated JSDoc above `baseOf` (`:332-336`) is noted, not a second behaviour.

### providers/sbx.ts (Docker Sandboxes)

- **Factory:** `sbxProvider({agent, owner, env, warm, profile, state})` (`packages/runtime-sandbox/src/providers/sbx.ts:132`).
- **`cliOf` and warm records** (`:133-134`): `savedWarm(warmRecords(state))`.
- **`execOf(id, spec, {isInteractive})`** (`:137-145`) passes only the spec's names, never sbx's own settings (`:138`).
- **Names** (`:148-151`): `journalPrefix` and `nameOf` produce `teamai-<owner>-<run>-<attempt>`.
- **`list()`** (`:156-161`) runs `sbx ls --json` within `COMMAND_MS` (`:157`). It fails with the message when the list is not parsed (`:160`).
- **`once`** (`:225`) is `oneBuildPerKey`.
- **Template and sign-in constants** (`:45-75`): `TEMPLATE_OF` (`:45`) maps claude, codex and opencode to sbx templates, and codebuddy to none. `TEMPLATE_SIGN_IN` (`:75`) names the claude template's credentials file, `.claude/.credentials.json`. `CLI_SETTING` (`:56`) is the pattern of sbx's own variables, which an exec never passes. `STARTED` (`:78`) is sbx's "started" notice, stripped from a step's first stderr chunk in `exec` (`:466`).
- **Output schemas** (`:58-67`): `ListedSchema` (`sbx ls --json`), `TemplatesSchema` (`template ls --json`), `CheckedSchema` (`policy check network --json`, `allowed`), and `StoredSchema` (`secret ls --global --json`, names only).
- **`sbxNamesListed(stdout)`** (`:117-125`) and **`sbxWarmTemplatesListed` / `sbxKitTemplatesListed`** (`:85-95`) parse the list output and return undefined for anything else. The warm templates match repository `teamai-warm`, and kit templates match `sandbox-kit-assembled`, each bare or under a registry (`:100-109`).
- **`messageOf(ran)`** (`:112-114`): the last two stderr lines, without the `✓` lines, or the spawn message.
- **`list()`** (`:156-161`): `ls --json` with `COMMAND_MS`. A failure gives the message, or "it printed no list".
- **`find(key)`** (`:163-170`): the sandbox name is the id when `list` contains it. A list failure is `sandbox_failed`.
- **`remove(name)`** (`:172-178`): `rm --force`, accepting "not found".
- **`probeTools(kit, commands)`** (`:184-198`): creates a scratch sandbox from a kit with no workspace, runs `heldProbe` in it, and removes it (`:186-190`). The result gives the `LAUNCHABLE` tools and the held commands.
- **`linkSignIns(name, toolHome, tool)`** (`:205-216`): inside the sandbox, a shell loop links the template's sign-in file into each tool-home variable's folder, unless the link or file already exists (`:210-211`). Only a link is made on the host's side.
- **`templateOf(tool)`** (`:219-223`): the agent, else the tool's own template, else `shell` for a command step.
- **`sbxVersion()`** (`:230-234`): `sbx version`, memoized. It keys the warm template (`:276`), and `unknown` on failure.
- **`isSaved(plan)`** (`:237-242`): `template ls --json`. A list sbx cannot give counts as not saved, so the template is saved again.
- **`makeWarm(plan, template, prepare)`** (`:245-267`): `create` a scratch sandbox, `exec` the prepare in it, `stop` it, `template save`, then `remove` and `scratch.remove()` in `finally`.
- **`warmFrom(template, checkout, {creating})`** (`:274-294`): with `creating`, it returns `-t <tag>` without building, so a close never waits on a build (`:282`). Otherwise `once` makes the template first (`:284-291`).
- **`storedLogins()`** (`:297-310`): `secret ls --global --json`, parsed with `StoredSchema`. A failure is `sandbox_unavailable`, naming `sbx secret ls`.
- **`reachable()`** (`:313-326`): `ls --json` must succeed, else `sandbox_unavailable` with `sbx daemon start`. A `policy ls` that says the policy was never initialized also refuses, naming `sbx policy init balanced`.
- **`offer(credentials, instances)`** (`:331-362`): `agent` picks the template, else `probeTools` looks at a kit, else every templated tool is offered (`:336-337`). `missing` checks the held set, or the template's own command (`:344-352`). `offerSignedIn` runs with `storedLogins` (`:354-357`). `can.isolation` is `sandbox`, `unattended` is true, and the host alias is `host.docker.internal` (`:358-361`).
- **`reachesHost(port, variable)`** (`:366-382`): `policy check network --json localhost:<port>`. `allowed: true` passes, `false` refuses with the `sbx policy allow network` command, and an unparsed answer also refuses.
- **`owned()`** (`:384-403`): lists the sandboxes under the owner's journal prefix (`placeOfJournalSandbox`). `leftWarm` is a scratch `warm-<pid>-<hex>` name whose pid is not running (`mayBeRunning`, `:397-401`).
- **`warm(view, tool)`** (`:405-417`): no template means no warm template. Otherwise `warmFrom` returns the tag.
- **`create(key, {view, tool})`** (`:419-450`): no template for the tool refuses `bad_option` on `agent` (`:422-424`). `mountsOf('sbx', view)` lists the mounts, with the worktree first (`:433`). `create` runs with `-t` when warm (`:435`). The sign-in is linked (`:439`). A create that fails is retried as `find` (`:445-447`).
- **`client(id, spec)`** (`:452-456`): `execOf` with `-i`, then `signalled`.
- **`exec(id, spec, onOutput)`** (`:458-474`): stdout and stderr are streamed, and the sbx notice is removed from the first stderr chunk (`:466`).
- **`stop(id)`** (`:476-482`): `stop`, or `sandbox_failed` with `rm --force`.
- **`name`, `display`, `removal`** (`:486-489`): `display` shows the agent's basename and the warm template.
- **`warmTemplatesSaved({state})`** (`:499-501`) lists `sbx template <tag>` for each saved record. **`removeWarmTemplates({state, env})`** (`:508-547`): `template ls --json` must be readable, else every tag is left (`:519-523`). A recorded template that sbx no longer lists is forgotten (`:530`). A removal that fails is left with a manual command (`:531-532`). A kit template with the same image id is named in `left` and never removed (`:540-542`).
- **Callers:** `packages/runtime-sandbox/src/main.ts:110` (`sbxProvider`), `packages/runtime-sandbox/src/providers/sbx.ts:357` (`offerSignedIn`).
- **Coverage:** `sbx.ts` lines 1-547 read in this pass.

### providers/vercel.ts and vercel-copy.ts

- **Factory:** `vercelProvider({options, owner, state, env, home})` (`packages/runtime-sandbox/src/providers/vercel.ts:153`).
- **Paths** (`:155-159`): `dirOf(id)` is `<state>/<id>`. Commands live in `<dir>/commands`. Warm records are `<state>/warm/<key>.json`.
- **`signedIn()`** (`:162`) reads the Vercel sign-in when a call needs it, through `authOf` (see above).
- **`sandboxOf(id)`** (`:165-175`) calls `Sandbox.get({name: id, ...credentials})` (`:171`). A not-found error gives `sandbox: undefined` (`:173`). Any other error gives `ok:false` with its message (`:173`).
- **`once`** (`:312`) is `oneBuildPerKey` with a snapshot id.
- **`authOf(providerAuth, env, home)`** (`packages/runtime-sandbox/src/providers/vercel.ts:77-123`): each of the four `VERCEL_AUTH` names is read from `provider_auth` when set (`:81`), else from this runtime's environment (`:84`). `env:NAME` reads that variable, and a missing one refuses (`:88-93`). `file:PATH` reads the file with `~` expanded to `home` (`:96-102`), and an unreadable file refuses. A token with team and project ids gives credentials (`:107`). An OIDC token is written into this process's own `process.env` (`:109-111`), so the SDK reads it and no sandbox gets it, and the credentials are `undefined` (`:113`). A token without both ids refuses (`:116-120`). With no token and no OIDC token, `NO_SIGN_IN` refuses (`:122`).
- **`vercel-copy.ts` `applyTar(entries, {roots, added, kept})`** (`packages/runtime-sandbox/src/providers/vercel-copy.ts:165-...`):
  - An entry under a kept path, or outside every root, is skipped (`:176`).
  - Within an added root (`:180`), a file is written only when the archive's bytes differ from its fingerprint as it went in (`added.wentIn`, `:189`). A file the step did not change keeps the host's current bytes. An added root's directory is made only when missing (`:181`).
  - Outside added roots, a directory replaces a non-directory (`:192-198`) and is created at mode `0700` until the end. A file or link replaces what is there, recursively (`:201`). Links are recreated as symlinks.
  - The deletion pass (`:226-231`) walks each root the archive lists and removes every path that is neither listed nor kept. A root the archive does not list is not touched. Directory modes are applied last, deepest first (`:233`).
  - The JSDoc at `:157-164` states the order: writes first, then deletes, and directories take their mode last.
- **`readTar(archive)`** (`:57-102`) reads ustar, pax and GNU tar entries. A zero block ends the archive (`:67`). `x` pax headers (`:73`) supply `path` and `linkpath`. `L` and `K` headers supply long names and link targets. Types `0`, NUL and `7` are files, `5` a directory, `2` a link, and `1` a hardlink whose target is joined under `/`. Devices and FIFOs are left out (`:96-101`).
- **`fingerprintOf(data)`** (`:148-150`) is the hex sha256. **`fingerprintsOf(root)`** (`:153-158`) fingerprints each regular file under `root`. **`walk(root)`** (`:135-145`) lists children before their directory, never following a link. **`hasRealParents(root, at)`** (`:121-133`) requires each parent up to `root` to be a real directory.
- **Callers:** `packages/runtime-sandbox/src/main.ts:127` (`vercelProvider`), `packages/runtime-sandbox/src/providers/vercel.ts:403` and `:449` (`sandboxOf`).

### providers/native.ts, seatbelt.ts, bwrap.ts

- **`NativeSandbox`** (`packages/runtime-sandbox/src/providers/native.ts:32-41`) holds `provider` (`seatbelt` or `bwrap`), `isolation`, `isUnattended` (`:36`, with the comment that seatbelt confines only files, `#1718`), `preflight(env)`, and `wrap(sandboxed)`.
- **`Sandboxed`** (`:44-59`) holds `argv`, `cwd`, `writable`, `readable`, `gitPaths`, `memberHome`, `home`, `tmp` and `isDetached`.
- **`nativeProvider({sandbox, state, env, home})`** (`native.ts:171`) is the provider. `applyTar` is not in this file: it is in `vercel-copy.ts` (`:165`), see the vercel section below.
  - Paths: `<state>/<id>` (`:173`) with a `pids` folder (`:174`). `create` (`:297-305`) makes each writable view path with `mkdir -p` (`:300`), then `home`, `tmp` and `pids` at mode `0700` (`:303`), and writes `view.json` (the view and `hostPorts`) at mode `0600` (`:304`).
  - `placeOf(id)` (`:216-220`) parses `view.json` with `ViewFileSchema` (`:213`); `hostPorts` defaults to `[]`. A missing file gives undefined.
  - `launchOf(id, spec, {isDetached})` (`:227-254`) returns `runtime_gone` when the place is missing (`:229`). The child environment is the kept names of the runtime's own environment (`KEPT`, `:65`), `HOME`, `TMPDIR` and `CLAUDE_CODE_TMPDIR` set to the step's own folders (`:236`), then the spec's `env`, less `spec.unset` (`:238`). The writable list is the view's rw paths plus the step's home and temp; the readable list is the view's read-only paths plus `toolRoots` (`:228-251`). The command is resolved on the runtime's PATH, else used as given (`:253`).
  - `groupsOf(id)` (`:182-195`) reads `pids/<pgid>` files. It keeps a group that is alive and whose file is newer than this machine's boot (`os.uptime()`), and removes every other file.
  - `stop(id)` (`:197-211`) sends SIGTERM to each group and waits `SIGTERM_GRACE_MS` = 2 s (`:67`). Then SIGKILL, with a wait of `COMMAND_MS - 2 s` (`:205-206`). Groups still alive give `sandbox_failed`, naming them and a `kill -KILL` command (`:208-209`).
  - `reachable` (`:256-263`) runs `sandbox.preflight` and maps a refusal to `sandbox_unavailable`. `offer` (`:265-282`) offers the LAUNCHABLE tools that `onPath` finds on the runtime's PATH, through `offerSignedIn`, and `Can` lists `unattended` only when `sandbox.isUnattended` (`:276`). The host alias is `127.0.0.1`, since a step shares this machine's network.
  - `exec(id, spec, onOutput)` (`:318-347`) spawns `/bin/sh -c LAUNCH` as a detached process group with a pipe on fd 3 (`:327`). The pid file `pids/<pid>` is written first (`:328-329`) and removed on error or close. On the child's `exit`, fd 3 is destroyed, which ends the watcher (`:332`). `close` resolves `exited` (`:340`).
  - `LAUNCH` (`:85`) is the watcher shell script: it removes its pid file, then kills the group every 0.1 s, at most 50 times, until none of it is left.
  - `destroy(id)` (`:349-355`) stops the execs first, then removes `<state>/<id>` recursively (`:353`).
  - Helpers: `onPath` (`:88`), `realOf` (`:105`), `isWithin` (`:116`), and `toolRoots(argv0, PATH, home)` (`:131-145`), which returns the PATH directories and install roots, never the member's home, a `.git` directory or WSL's Windows drives (`WINDOWS_ROOTS`, `:123`).
- **`seatbelt`** (`packages/runtime-sandbox/src/providers/seatbelt.ts:196`): `provider: 'seatbelt'`, `isolation: 'worktree'` (`:198`), `isUnattended: false` (`:199`).
  - `preflight` needs `sw_vers` (`:202`), macOS 14 or later (`:206-208`), and `sandbox-exec` (`:210`). A probe run follows (`:211`). A probe refused with "Operation not permitted" means a sandbox already runs this process (`:216-217`).
  - `profileOf({writable, readable, gitPaths, memberHome, hostPorts})` (`:158-194`) builds the profile text. Paths go in as `-D` parameters, never into the text (`:162-168`). Reads cover the system directories, the developer paths and the readable paths (`:174`, `:182`). Writes cover the writable paths (`:183`). Container engine sockets and the member's engine folders are denied (`:185`). Read-only paths inside a writable root are denied writes (`:173`, `:187`). Folders above git paths are denied rename and unlink (`anchoredOf`, `:143-155`, `:188`).
  - `developerPaths()` (`:114-131`): the `xcode-select` target, and the member's xcrun cache from `getconf DARWIN_USER_TEMP_DIR`.
  - `wrap(sandboxed)` (`:223-227`): `sandbox-exec -p <profile>` with each `-D` parameter.
- **`bwrap`** (`packages/runtime-sandbox/src/providers/bwrap.ts:93`): `provider: 'bwrap'`, `isolation: 'worktree'` (`:95`), `isUnattended: false` (`:96`).
  - `preflight` runs `bwrap` with its options and `true` (`:104-105`), with a 10 s timeout (`:105`). A refusal gives the AppArmor and user-namespace hint (`:113`).
  - `wrap` (`:118`) uses `PROVIDER_COMMANDS.bwrap` (`:118`).
  - `argsOf({argv, cwd, writable, readable, gitPaths, isDetached})` (`:79-91`): `--die-with-parent`, `--unshare-all` and `--share-net` (`:36`). `--new-session` is added unless the exec is detached (`:85`). The system directories are bound read-only (`:86`). `/proc`, `/dev` and a `/tmp` tmpfs follow (`:87`). Writable and anchor paths are `--bind`, and readable ones `--ro-bind-try`, shallowest first (`:80-81`).
  - `distributionIds()` and `notInstalled()` (`:48-62`): the os-release IDs pick the bubblewrap install command, from the `INSTALL` table (`:39-45`).
- **Callers:** `packages/runtime-sandbox/src/main.ts:123` (`nativeProvider` with `seatbelt`), `:125` (with `bwrap`), `packages/runtime-sandbox/src/providers/native.ts:271` (`offerSignedIn`), `packages/runtime-sandbox/src/main.ts:16` and `:12` (imports `seatbelt` and `bwrap`).


### testing/

- **`testing/harness.ts`** (`packages/runtime-sandbox/src/testing/harness.ts`): `bundleRuntimeWith` (`:36-38`) and `bundleRuntime` (`:41-43`) build the runtime with `this-machine` swapped (`THIS_MACHINE_STAND_IN`, `:28-33`). `fakeEngine(dir)` (`:119-229`) writes `docker`, `podman` and `sbx` shims that run `fake-engine.mjs` (`:138-140`). Its controls write marker files under the engine state, such as `down` (`:151-154`), `rm-fails` (`:200-203`) and `delay-<command>` (`:173-175`). `repair()` (`:192-199`) removes them. `containers()`, `networks()` and `savedImages()` read the state (`:222-226`). `connect(executable, env)` (`:259-294`) starts the runtime over stdio, and `invalid` lists each line that fails `RuntimeMessageSchema` (`:276-282`). `tempDir()` (`:296-298`) makes a real-path temp folder.
- **`testing/leaks.ts`**: `expectNothingLeft(scope)` (`packages/runtime-sandbox/src/testing/leaks.ts:92-94`) fails a test that leaves a runtime, a process, a directory or a sandbox. `closeLeftovers(connections)` (`:101-107`) restarts each runtime in `recover` mode and closes its places, as a crash recovery would.
- **`testing/native-harness.ts`** (`packages/runtime-sandbox/src/testing/native-harness.ts:55-86`): `nativeHost(dir)` writes `sandbox-exec`, `sw_vers` and `bwrap` stand-ins (`:64-71`). Each logs its argv as a JSON line and runs the command it was given (`standIn`, `:40-53`). `failStandIn` makes one fail by a `.fails` file (`:84-86`). `env()` sets PATH, HOME and `SANDBOX_TEST_SYSTEM_BIN` (`:79`). `calls()` reads the log (`:78`).
- **`testing/process-provider.ts`** (`packages/runtime-sandbox/src/testing/process-provider.ts:6-26`): `processProvider()` spawns exec on this machine, and `stop` sends SIGKILL to each running child (`:21-25`). Its `collect` and `family` are dropped from the `unreachable` base (`:8`).
- **`testing/this-machine.ts`** (`packages/runtime-sandbox/src/testing/this-machine.ts:6-10`): `SYSTEM_BIN` (`SANDBOX_TEST_SYSTEM_BIN` or `/usr/bin`), `PLATFORM` (`SANDBOX_TEST_PLATFORM`, else the real platform), and `OS_RELEASE` (`SANDBOX_TEST_OS_RELEASE`, else the two real files).
- **`testing/vercel-fake-sdk.ts`** (`packages/runtime-sandbox/src/testing/vercel-fake-sdk.ts:129-270`): a stand-in `@vercel/sandbox` backed by a directory under `FAKE_VERCEL_STATE`. `Sandbox.create` copies a snapshot in when given one (`:143-146`). `runCommand` spawns the command on this machine with absolute paths moved under the sandbox root (`:196-245`). `snapshot` copies the root (`:247-255`). `delete` kills running commands and removes the folder (`:257-269`).
- **Callers:** test files only, under `packages/runtime-sandbox/src/**/*.test.ts`. This was recorded earlier and was not re-checked, because the grep excluded test files.


## Verified names (gap closure, run 95)

- The default log file is `getUserHome()/.teamai/debug.log` (`packages/shared/src/debug-log.ts:24-27`); the path is computed on first use and cached in `_logFilePath` (`debug-log.ts:36-42`), so the first write decides the directory.

## Shortcut relay of progress lines (gap closure, 2026-12-04)

Source: /Users/blackened-blue/Desktop/codespaces/teamai-cli at commit 56fabd9e. All statements below were checked by reading the code at that commit.

Log helper (`/Users/blackened-blue/Desktop/codespaces/teamai-cli/packages/shared/src/log.ts`):

- `writeInfoLine(line)` is the exported writer (log.ts:55-63). With stderr-only mode off it calls `console.log` (log.ts:56-57). With it on and env `TEAMAI_PROGRESS_STREAMS` equal to `'1'`, it prefixes every `\n`-split part with the mark and calls `console.error` (log.ts:58-59). Otherwise it calls `console.error` unmarked (log.ts:61).
- The stderr-only flag is the module variable `stderrMode` (log.ts:7). `setStderrOnly(s)` sets it and returns the previous value (log.ts:28-33).
- `PROGRESS_STREAMS_ENV = 'TEAMAI_PROGRESS_STREAMS'` is exported at log.ts:40. Only the exact string `'1'` enables marking (log.ts:58). The local driver sets it to `'1'` in the env of every local command-step child (`[PROGRESS_STREAMS_ENV]: '1'`, src/workflow/drivers/local/local-driver.ts:1536). It is set whether or not a progress callback is present, because that line comes before the `const { progress } = options` check at local-driver.ts:1540.
- The marker is `const STDOUT_MARK = '\u001e';` (log.ts:42). It is not exported. The value is U+001E, the ASCII record-separator control character.
- Parse: `streamOfLine(line)` returns `stream: 'stdout'` and the text after the mark when the line starts with the mark, else `stream: 'stderr'` and the line unchanged (log.ts:45-47).
- Strip: `withoutStreamMarks(text)` runs `replaceAll(STDOUT_MARK, '')` (log.ts:50-52).
- Routing in `log`: `info`, `success`, `warn`, `dim` and `debug` all go through `writeInfoLine` (log.ts:68, :72, :76, :98, :94), so inside a step they get marked too. `log.error` calls `console.error` directly and is never marked (log.ts:87). `spinner` is an ora spinner on stderr (log.ts:106-119).

Shortcut relay (`/Users/blackened-blue/Desktop/codespaces/teamai-cli/src/workflow-commands.ts`):

- `runShortcut` starts at line 816 and calls `setStderrOnly(true)` at line 817. Between lines 816 and 1163 that is the only `setStderrOnly` call, and runShortcut does not restore the previous mode.
- Line 928 reads `const isStepProgress = process.env[PROGRESS_STREAMS_ENV] === '1'`.
- Lines 930-935 define `say(line, stream)`: when `json` is set or the stream is `'stderr'`, it calls `process.stderr.write` unmarked (line 931); else when `isStepProgress` it calls `writeInfoLine(line)` (line 932), which adds the mark; else it calls `process.stdout.write` (line 933).
- `say` is passed as `progress: say` into the shortcut's `startWorkflow` options at line 941.
- `startWorkflow`'s `startDriven` puts `progress: shortcut.progress` into the drive options at line 747 (`startDriven` begins at line 696).
- That drive reaches the local driver's options through `withPassScoring` (workflow-commands.ts:191, which spreads `...options` into `drive`), then `driveRun` in `/Users/blackened-blue/Desktop/codespaces/teamai-cli/src/workflow-drive.ts:19`, which spreads `...options` into `runLocalDriver` at workflow-drive.ts:20 and :27. `rememberDrive` also spreads `...given` (local-driver.ts:666).
- Relay point in the local driver (local-driver.ts:1540-1549): `lineSplitter` (local-driver.ts:472-484, which skips blank lines at :474) feeds each stderr line to `streamOfLine` (:1545), then calls `progress(masked(text, turn.secrets), stream)` (:1546). The marks are removed here, so `say` receives plain text plus the stream.
- Stored report: `commandReport` strips marks with `withoutStreamMarks` before storing the attempt result (local-driver.ts:425), so the report's `progress` field (local-driver.ts:435) carries no marks.
- In `--json` mode, stdout-meant lines go to stderr unmarked (workflow-commands.ts:931).

Marked-line detection:

- `streamOfLine` is called in one place, local-driver.ts:1545. `withoutStreamMarks` is called in one place, local-driver.ts:425.
- A search of `src/` and `packages/` finds the raw mark `\u001e` only at log.ts:42.
- Test coverage: a search of `src/__tests__` and `packages/` finds no test that references `TEAMAI_PROGRESS_STREAMS`, `PROGRESS_STREAMS_ENV`, `streamOfLine`, `withoutStreamMarks` or `\u001e`. The test files that mention `setStderrOnly` only mock or reset it.
- Existing prose: `/Users/blackened-blue/Desktop/codespaces/teamai-cli/docs/dev/workflow-engine.md:44` and `:108` describe the same relay and name `TEAMAI_PROGRESS_STREAMS=1`.

Side effect worth knowing: because `writeInfoLine` marks every info line when `stderrMode` is on and the env is `'1'`, a shortcut's own `log.info` lines inside a step are marked too. Example: the "Running the team's ..." line at workflow-commands.ts:114 is emitted as a marked stderr line in that case.

## Verified names (gap closure, round 2)

- writeToFile appends synchronously and swallows errors (packages/shared/src/debug-log.ts:89), and ensureLogDir skips creating the directory when it existed at process start and is now gone (packages/shared/src/debug-log.ts:48-56), so debug.log is not written in those cases.
- getUserHome (packages/shared/src/home.ts:42-44) returns installHome ?? memberHome(), and installHome is set only by useInstallHome (home.ts:52-54), so the ~/.teamai root at src/types.ts:1976 follows that; `memberHome()` (`home.ts:62-75`) takes `HOME`, then `USERPROFILE`, then `os.homedir()`, and throws when all are empty.
- On non-Linux, processStartTicks returns undefined (packages/shared/src/process-group.ts:830-831), so keepsStart depends on the record's start, spawnedAt or startedAt (process-group.ts:239-241); a dead pid returns 'other' from the signal probe alone (process-group.ts:280-281), and a live pid's start comes from ps -o lstart= in liveStartOf (process-group.ts:858-862).
