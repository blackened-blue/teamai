# Shared Utilities Internal Design
<!-- search-anchor: shared utilities, C12, @teamai/shared, packages/shared, src/utils, shared helpers, log, json, exec, getUserHome, redact, regular-file, process-group, spawnCommand, createGit -->
> Project: teamai-cli | Repository: https://github.com/Tencent/teamai-cli | Architecture layer: Foundation (C12)
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f | Code roots: `packages/shared/src/` (15 public modules via `packages/shared/package.json` exports) and `src/utils/` (58 non-test files, 17,828 lines)
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.12 Shared utilities](./teamai-cli-Technical-Architecture.md#412-shared-utilities)

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | Cross-cutting helpers used by every layer: logging, JSON/YAML parsing, child-process spawn and group stop, home-directory resolution, secret redaction, safe regular-file I/O. `src/utils/` also holds domain helpers (git, learnings, search index). |
| **Architecture layer** | Foundation → imported by L1 CLI and hooks, L2 resource sync, workflow engine and sessions, L3 providers, tool packages and runtimes (`packages/shared/src/log.ts:65`; import counts in section 5) |
| **Upstream components** | Every package and layer: 468 non-test files import `@teamai/shared/*` (grep of `.ts`, `.tsx`, `.mts`, `.js` and `.mjs` files under `src` and `packages`, excluding tests and `dist`; a `.ts`-only grep gives 466) (`grep`, section 5). Largest consumers: `src/workflow/` (68 files), `src/utils/` (32), `src/resources/` (24), `src/providers/` (17), `packages/tool-core` (15), `packages/runtime-paseo` (16); C1 CLI core (reverse link from 13); C2 Resource sync (reverse link from 07); C4 Dashboard (reverse link from 12); C5 Hooks (reverse link from 10); C6 Git providers (reverse link from 03); C7 Codebase knowledge (reverse link from 06); C9 Tool adapters (reverse link from 04); C10 Runtimes (reverse link from 05) |
| **Downstream components** | None inside the component. `packages/shared/src` depends only on Node built-ins and `chalk`, `ora`, `zod`, `yaml`, `cross-spawn` (`packages/shared/src/log.ts:1-2`, `packages/shared/src/redact.ts:33-35`); C1 CLI core (13 root-level modules, 39 import statements from 24 files in `src/utils/`; Known inconsistency 6); C10 Runtimes (reverse link from 05) |
| **Code entry** | `packages/shared/src/log.ts` → `log` (`:65`); `packages/shared/src/home.ts` → `getUserHome()` (`:42`); `packages/shared/src/exec.ts` → `execCommand()` (`:35`) and `spawnCommand()` (`:287`); `src/utils/git.ts` → `createGit()` (`:227`); `src/utils/path-safety.ts` → `assertSafePath()` (`:15`) |
| **Core mechanisms** | Safe reads that refuse FIFOs, pipes, directories and devices before any byte is read; `readRegularFileNoLink` also refuses links (`packages/shared/src/regular-file.ts:7-12`, `:52`, `:92`); process-group recording and group stop (`packages/shared/src/process-group.ts:342`, `:564`); install-home override that moves teamai's home without moving the member's environment (`packages/shared/src/home.ts:52`, `:62`); literal plus regex secret redaction (`packages/shared/src/redact.ts:150`) |
| **Mutual exclusion** | No lock inside the component. Callers take file locks: `acquireImportLock()` (`src/utils/import-lock.ts:177`) and `withQueueLock()` (`src/utils/pending-learnings.ts:89`). The parse caches in `packages/shared` are per-process maps with no cross-process guard |
| **Data flow** | Caller input (paths, env, child stdout, files) → helper (parse, redact, spawn, resolve) → caller output (stdout/stderr, files under `~/.teamai`, `debug.log`) |
| **Tech stack** | TypeScript (ESM) + Node 20+ built-ins (`node:fs`, `node:child_process`, `node:os`) + `zod` (schemas) + `yaml` + `chalk` + `ora` + `cross-spawn` (`packages/shared/package.json`); `simple-git` in `src/utils/git.ts` |
| **Scheduled tasks** | None. No timer, cron or interval is registered by these modules (`grep` for `cron`, `setInterval` in `packages/shared/src` and `src/utils` returns no hit) |

## 📋 Project Overview
1. Provide one logging surface (`log.info/success/warn/error/debug/dim/persist`) that writes to stdout or stderr and to `~/.teamai/debug.log` (`packages/shared/src/log.ts:65-100`, `packages/shared/src/debug-log.ts:89-104`).
2. Provide the JSON and YAML readers every config and manifest parser uses: `parseJson`, `parseYaml`, `isJsonObject`, `lenientList` (`packages/shared/src/json.ts:22-59`, `packages/shared/src/yaml.ts:16`).
3. Spawn external programs with a deadline and a fixed environment, and find executables on PATH (`packages/shared/src/exec.ts:35-51`, `packages/shared/src/lookpath.ts:98-103`, `packages/shared/src/cli-path.ts:132`).
4. Resolve the member's home directory and the install home that teamai uses for a step's clone (`packages/shared/src/home.ts:42-75`).
5. Mask credentials and secret values in text before it is persisted or shared (`packages/shared/src/redact.ts:40-215`).
6. Read and write files without following links or blocking on FIFOs (`packages/shared/src/regular-file.ts`).
7. Hold Git access for the domain code: non-interactive Git environment, long-path configuration, a stall-timeout Git instance, and path guards (`src/utils/git.ts:163-308`, `src/utils/git-env.ts:43`, `src/utils/path-safety.ts:15-104`).

ASCII position in the architecture:
```
 L1 CLI / hooks    L2 resource sync, workflows, sessions    L3 providers, tool packages, runtimes
        │                     │                                        │
        └─────────────────────┼────────────────────────────────────────┘
                              ▼
                  C12 Shared utilities  (Foundation)
                  ├── packages/shared/src   @teamai/shared/*  (no src/ imports)
                  └── src/utils/            domain + Git helpers (imports src/*.ts root modules)
                              │
                              ▼
                  L4 data on disk: ~/.teamai/{debug.log, projects/<slug>, cache/repos}
```

## 🏗️ Architecture Design
Two code roots with different rules:

| Root | Files | Rule visible in code | Evidence |
|---|---|---|---|
| `packages/shared/src/` | 15 public modules in `package.json` `exports` | Imports only Node built-ins and third-party packages. No import of `src/` or of another workspace package except `@teamai/shared/regular-file` inside itself | `packages/shared/package.json` `exports`; `packages/shared/src/*.ts` import scan |
| `src/utils/` | 58 non-test files, 17,828 lines | Mixed: small helpers and large domain modules. 24 files import 39 root-level `src/*.js` modules | `src/utils/git.ts` (2,456 lines), `src/utils/search-index.ts` (1,589), `src/utils/branch-worktree.ts` (1,615), `src/utils/iwiki-client.ts` |

Module map of `packages/shared/src`:

| Module | Role | Main exports (line) |
|---|---|---|
| `log.ts` | Console output with stream marks | `log` (`:65`), `setVerbose` (`:11`), `setSilent` (`:15`), `writeInfoLine` (`:55`), `spinner` (`:106`) |
| `debug-log.ts` | Synchronous append to `~/.teamai/debug.log` | `writeToFile` (`:89`), `MAX_LOG_BYTES` (`:18`) |
| `json.ts` | JSON value types and parsing | `parseJson` (`:33`), `isJsonObject` (`:22`), `mapStrings` (`:49`), `lenientList` (`:59`), `JsonSyntax` (`:46`) |
| `yaml.ts` | YAML to JSON value | `parseYaml` (`:16`) |
| `exec.ts` | Child processes with timeout and fixed env | `execCommand` (`:35`), `probeBinary` (`:102`), `probeVersion` (`:122`), `spawnCommand` (`:287`), `spawnCommandSync` (`:299`), `HOST_PROCESSES` (`:318`) |
| `home.ts` | Home directory and install-home override | `getUserHome` (`:42`), `useInstallHome` (`:52`), `memberHome` (`:62`), `legacyUserHome` (`:86`), `expandHome` (`:112`), `normalizeHomePath` (`:16`) |
| `regular-file.ts` | Non-blocking file I/O; links are refused only by `readRegularFileNoLink` and the write helpers | `NotRegularFileError` (`:39`), `openRegularFile` (`:52`), `readRegularFile` (`:75`), `readRegularFileSync` (`:135`), `writeRegularFile` (`:199`), `copyRegularFile` (`:253`) |
| `redact.ts` | Secret scrubbing | `redact` (`:150`), `redactWithEnv` (`:215`), `sanitizeGitUrl` (`:40`), `redactGitCredentials` (`:45`), `collectEnvSecrets` (`:129`) |
| `process-group.ts` | Process identity and group stop | `recordGroup` (`:342`), `stopRecordedGroup` (`:444`), `stopGroup` (`:564`), `descendantsOf` (`:652`), `signalChild` (`:539`) |
| `lookpath.ts` | PATH lookup | `isOnPath` (`:98`), `findOnPath` (`:103`) |
| `cli-path.ts` | Resolve a CLI name to an absolute, launchable path | `resolveCliPath` (`:132`), `pickWindowsCommand` (`:27`) |
| `fs-failure.ts` | Classify `fs` errors | `isMissing` (`:17`), `isPermissionDenied` (`:22`), `canList` (`:35`) |
| `entries-under.ts` | Directory listing | `entriesUnder` (`:10`) |
| `timer.ts` | Timer limit | `MAX_TIMER_MS` (`:2`, 2^31 - 1) |
| `type-of-service.ts` | Ignore an unsupported `setTypeOfService` error | `ignoreTypeOfServiceRefusal` (`:19`) |

Domain-free helpers in `src/utils/` (selected):

| File | Role | Main exports (line) |
|---|---|---|
| `fs.ts` | Folder helpers, draft detection, refused writes | `syncFolders` (`:30`), `isIgnored` (`:37`), `isDraft` (`:48`), `DRAFT_SUFFIX` (`:45`), `RefusedWriteError` (`:136`), `ensureDir` (`:191`), `writeFile` (`:224`), `writeFileAtomic` (`:272`) |
| `path-safety.ts` | Path containment | `assertSafePath` (`:15`), `assertWithinRoot` (`:42`), `resolveReal` (`:66`), `defaultAllowedRoots` (`:85`), `assertSafeResourceName` (`:104`) |
| `git.ts` | Git instance factory and Git helpers (79 exports) | `gitBinary` (`:44`), `disableGitTerminalPrompt` (`:163`), `gitBlockTimeoutMs` (`:188`), `longPathArgs` (`:213`), `createGit` (`:227`), `createGitWithBlockTimeout` (`:308`), `GitStalledError` (`:384`), `endProcessTree` (`:430`), `commitSkippingHooks` (`:468`) |
| `git-env.ts` | Non-interactive Git environment | `applyNonInteractiveGitEnv` (`:43`), `withoutGitRepositoryEnv` (`:77`) |
| `partition.ts` | Per-project data home | `projectSlug` (`:221`), `projectDataHome` (`:274`), `resolvePartitionDir` (`:322`), `projectsRootDir` (`:449`), `isCaseInsensitiveFs` (`:68`) |
| `prompt.ts` | Interactive detection | `isInteractive` (`:27`), `envFlag` (`:34`) |
| `cache-index.ts`, `repo-cache.ts` | Repo cache root and index | `getCacheRoot` (`cache-index.ts:96`), `getCacheRoot` (`repo-cache.ts:18`) |

Core signatures:
```ts
// packages/shared/src/home.ts:42
export function getUserHome(): string;
// packages/shared/src/exec.ts:35
export const execCommand: CommandExecutor; // (command: string, args: string[], options?: ExecOptions) => Promise<ExecResult>
// packages/shared/src/regular-file.ts:75
export async function readRegularFile(file: string, encoding?: BufferEncoding): Promise<string | Buffer>;
// packages/shared/src/json.ts:33
export function parseJson(text: string): JsonValue;
// src/utils/git.ts:227
export function createGit(basePath?: string, abort?: AbortSignal): SimpleGit;
// src/utils/path-safety.ts:15
export function assertSafePath(target: string, allowedRoots: string[]): void;
// src/utils/partition.ts:221
export function projectSlug(anchor: string): string;
```

## 📊 Data Model
This component owns no database and no SQL tables. The persisted shapes it writes or locates are:

```
~/.teamai/debug.log           (packages/shared/src/debug-log.ts:26-27, appended per line "<ISO time> [LEVEL] msg")
~/.teamai/debug.log.1         (rotation target, packages/shared/src/debug-log.ts:72-82, when size >= 5 MB, MAX_LOG_BYTES at :18)
~/.teamai/projects/<slug>     (src/utils/partition.ts:274; slug = <safe path prefix>-<sha256(anchor)[:16]>, :221-241)
~/.teamai/cache/repos         (src/utils/cache-index.ts:96-97; overridden by TEAMAI_CACHE_DIR)
```

Data flow of the debug log:
```
log.debug / log.error / log.persist ──► writeToFile(level, msg)      (debug-log.ts:89)
                                         ├─ ensureLogDir()          (:48)
                                         ├─ maybeRotate()           (:72)  size >= 5 MB → rename to .1
                                         └─ fs.appendFileSync(path) (:98)   failures swallowed (:99-100)
```

## 🔌 Interface Design
Interface check type: NONE. No HTTP, MQ or RPC surface. The interface is the exported function set.

Exported surface used by callers (counts are non-test files with an import of the module, from `grep`):

| Subpath | Files importing it | Typical use |
|---|---|---|
| `@teamai/shared/log` | 232 | `log.info`, `log.warn`, `log.debug`, `spinner` |
| `@teamai/shared/regular-file` | 195 | safe reads and writes of files teamai later reads |
| `@teamai/shared/json` | 158 | `parseJson`, `isJsonObject`, `JsonValue` |
| `@teamai/shared/home` | 71 | `getUserHome`, `memberHome`, `expandHome` |
| `@teamai/shared/yaml` | 50 | `parseYaml` |
| `@teamai/shared/exec` | 48 | `spawnCommand`, `execCommand`, `HOST_PROCESSES` |
| `@teamai/shared/process-group` | 47 | `recordGroup`, `stopRecordedGroup`, `signalChild` |
| `@teamai/shared/redact` | 42 | `redact`, `redactWithEnv` |
| `@teamai/shared/lookpath`, `cli-path` | 10 each | `findOnPath`, `resolveCliPath` |
| `@teamai/shared/timer`, `entries-under`, `fs-failure` | 8, 8, 7 | timers, directory listing, error classification |
| `@teamai/shared/type-of-service`, `debug-log` | 2, 1 | narrow use |

Error types callers match on:

| Error | Defined at | Meaning |
|---|---|---|
| `NotRegularFileError` | `packages/shared/src/regular-file.ts:39` | The path is a link, pipe, directory, device or socket |
| `RefusedWriteError` | `src/utils/fs.ts:136` | A write was refused by a guard |
| `GitStalledError` | `src/utils/git.ts:384` | A git command produced no output for `gitBlockTimeoutMs()` |
| `ImportLockHeldError` | `src/utils/import-lock.ts` (exported class) | Another import run holds the lock |

## ⚙️ Core Flows
**Flow 1: spawn with a deadline (`execCommand`, `packages/shared/src/exec.ts:35-51`)**
```mermaid
sequenceDiagram
    participant Caller
    participant Exec as execCommand
    participant Child as child process
    Caller->>Exec: execCommand(command, args, options)
    Exec->>Child: spawn(command, args, stdio pipe, shell false, windowsHide)
    Note over Exec: timeoutMs = options.timeoutMs ?? 120000 (exec.ts:51)
    Child-->>Exec: stdout / stderr chunks (byte-split safe decoding)
    alt exits before timeout
        Child-->>Exec: close(code)
        Exec-->>Caller: { stdout, stderr, code }
    else timeout elapses
        Exec->>Child: signalChild (exec.ts:77-78)
        Exec-->>Caller: reject "Command timed out after Nms" (credentials redacted)
    end
```
Steps:
1. `spawn` uses `shell: false` and `stdio: ['ignore', 'pipe', 'pipe']` (`packages/shared/src/exec.ts:40-46`).
2. Output is decoded across chunk boundaries with string decoders (`packages/shared/src/exec.ts:60`).
3. `finish` runs at most once and clears the timer (`exec.ts:53-58`). A timeout does not return partial output: it signals the child (`exec.ts:77-78`) and rejects with the timed-out command, with credentials removed by `redactGitCredentials` (`exec.ts:79-82`).
4. On Windows, `.cmd`/`.bat` shims are resolved through `windowsBatchOf` and `batchLaunchOf` (`packages/shared/src/exec.ts:238`, `:277`) inside `spawnCommand` (`:287`).

**Flow 2: safe file read (`readRegularFile`, `packages/shared/src/regular-file.ts`)**
1. Open with `O_NONBLOCK` so a FIFO does not block the open (`regular-file.ts:16`, opened at `:53`). A symbolic link is followed; `readRegularFileNoLink` adds `O_NOFOLLOW` (`:19`) and refuses links instead.
2. Check the opened handle's type before reading a byte; a pipe, directory, device or socket raises `NotRegularFileError` (`regular-file.ts:39`, `:7-12` rationale). A symlink to a regular file passes this check.
3. Decode to `string` only when an encoding is passed (`regular-file.ts:75-88`).

**Flow 3: home resolution (`packages/shared/src/home.ts`)**
1. `getUserHome()` returns the install home when `useInstallHome()` set one, else `memberHome()` (`home.ts:43`).
2. `memberHome()` reads `HOME`, then `USERPROFILE`, then `os.homedir()`, normalises Git Bash paths and throws when none is set (`home.ts:62-75`).
3. `legacyUserHome()` returns the old `os.homedir()` path when it differs, so an upgraded `~/.netrc` is still read (`home.ts:86-107`).

**Flow 4: Git instance creation (`src/utils/git.ts:227-245`)**
1. `createGit` builds the `longPathConfig()` override, the `gitBinary()` path and an `allowEnvironment` list, then creates a simple-git instance (`git.ts:227-245`).
2. Every instance inherits the process-wide `GIT_TERMINAL_PROMPT=0` set by `disableGitTerminalPrompt()` (`git.ts:163`; doc comment `git.ts:217-226`).
3. `createGitWithBlockTimeout()` kills git and its process tree when no output arrives for `gitBlockTimeoutMs()` and throws `GitStalledError` (`git.ts:308`, `:384`, `:430`).

**Exception handling**
- File, spawn and timeout failures surface as errors to the caller: `NotRegularFileError` (`regular-file.ts:39`), the timeout rejection (`exec.ts:79-82`), and `GitStalledError` for git (`git.ts:384`).
- `writeToFile` swallows its own I/O errors so logging never breaks a command (`debug-log.ts:99-100`).
- `log.error` prints to stderr and writes to the debug log (`log.ts:86-89`).

## 🔧 Configuration
| Item | Default | Description | Impact scope | Read at |
|---|---|---|---|---|
| `TEAMAI_PROGRESS_STREAMS` | unset (off) | `1` marks stdout-meant lines so a shortcut reprints them on stdout | Command output of step runs | `packages/shared/src/log.ts:40`, `:58` |
| `TEAMAI_INIT_PUSH_TIMEOUT_MS` | `30000` | Stall timeout for Git commands in `createGitWithBlockTimeout` | Init and push Git commands | `src/utils/git.ts:189`, `:199` |
| `TEAMAI_CACHE_DIR` | `~/.teamai/cache/repos` | Root of the repo cache | Repo cache location | `src/utils/cache-index.ts:97`, `src/utils/repo-cache.ts:19` |
| `TEAMAI_CACHE_MAX_BYTES` | `DEFAULT_MAX_BYTES` (defined at `cache-index.ts:14`) | Cache size cap | Cache garbage collection | `src/utils/cache-index.ts:311` |
| `TEAMAI_NONINTERACTIVE`, `CI` | unset | Either set makes `isInteractive()` false | All prompts | `src/utils/prompt.ts:27-30` |
| `TEAMAI_AGENT_SESSION_ID` | unset | Session id taken from the agent environment | Session identity | `src/utils/session-id.ts` (`AGENT_SESSION_ENV`) |
| `MAX_LOG_BYTES` | 5 MB | `debug.log` rotates to `.1` at this size; total disk up to twice the limit | Debug log size | `packages/shared/src/debug-log.ts:18`, `:72-82` |
| `HOME` / `USERPROFILE` | from environment | Member home when no install home is set | Every `~/.teamai` path | `packages/shared/src/home.ts:62-65` |
| `execCommand` timeout | 120000 ms | Default deadline when the caller passes none | Every `execCommand` call | `packages/shared/src/exec.ts:51` |
| `MAX_TIMER_MS` | 2^31 - 1 ms | Largest value `setTimeout` accepts | Timers | `packages/shared/src/timer.ts:2` |

Config change risk: changing `TEAMAI_CACHE_DIR` moves the cache and leaves the old one unreferenced; `TEAMAI_INIT_PUSH_TIMEOUT_MS` set too low ends slow but healthy Git fetches.

## 📈 Monitoring and Alerting
None in this component. No metric, counter or histogram is emitted from `packages/shared/src` or `src/utils` (`grep` for metric names returns no emitter). The only observability output is the log surface in section 📋 point 1 and `~/.teamai/debug.log`.

## 🐛 Common Issues and Troubleshooting
1. **Windows Git Bash `HOME` points at a drive-root path.** `normalizeHomePath` converts `/c/Users/x` to `C:\Users\x`, and only for a single-letter root (`packages/shared/src/home.ts:16-24`). A genuine POSIX home such as `/home/x` is left alone.
2. **`GitStalledError` on a slow remote.** Raise `TEAMAI_INIT_PUSH_TIMEOUT_MS` (`src/utils/git.ts:189`). The error names the stalled command.
3. **A path rejected as "not a regular file".** The path is a FIFO, socket, device or directory (`packages/shared/src/regular-file.ts:39`), or a link when the caller used `readRegularFileNoLink`. Replace it with a regular file.
4. **Missing home directory error.** `memberHome()` throws when `HOME`, `USERPROFILE` and `os.homedir()` are all empty (`packages/shared/src/home.ts:67-72`). Set `HOME`.
5. **Debug log lost on rotation.** Only one backup is kept; `debug.log.1` is overwritten at the next rotation (`packages/shared/src/debug-log.ts:76-77`).
6. **Known inconsistency: layering.** `src/utils/` imports 13 root-level `src/*.js` modules (39 import statements) from 24 files (for example `src/utils/hook-output.ts:1` imports `../tool-registry.js`, `src/utils/search-index.ts:30` imports `../resource-relations.js`). `packages/shared` does not import `src/` at all. The intent is not documented. Whether this inversion is intended is an open question; the architecture map lists it as one.
7. **Known inconsistency: language.** 8 non-test files in `packages/shared/src` and `src/utils` contain CJK characters (`cli-path.ts`, `cache-index.ts`, `iwiki-client.ts`, `tokenizer.ts`, `search-index.ts`, `dedup.ts`, `repo-cache.ts`, `team-codebase-paths.ts`), for example `packages/shared/src/cli-path.ts:13`. AGENTS.md requires no Chinese in production code. Most hits are comments: 20 of the 233 CJK lines are code (keyword lists and a regex in `src/utils/search-index.ts` (15), `tokenizer.ts` (3) and `dedup.ts` (2)), and the rest are comments.
8. **Known inconsistency: duplicated cache root.** `getCacheRoot()` is defined twice with the same body (`src/utils/repo-cache.ts:18-19` and `src/utils/cache-index.ts:96-97`). A change to one must be made in the other.

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (package.json version 0.22.0)
