# Module Detail: Session Flow and Pkg
<!-- search-anchor: Module Detail: Session Flow and Pkg, src/session-flow/archive.ts, src/session-flow/session-cmd.ts, src/session-flow/finished-sessions.ts, src/session-flow/session-cmd-shared.ts, src/pkg/commands.ts, src/hook-handlers.ts, src/session-flow/agent-session.ts, src/types.ts, src/session-owners.ts, src/session-flow/session-migrate-cmd.ts, teamai-reports, SyncManager, writeCopyOnce, loadSession, tool_unavailable, session_not_found, updatedAt, sessionId, projectRoot, sessionFile, openSessionArchive, updateReports -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Internal detail for session flow and pkg. |
| **Architecture layer** | As in the module index for the same files |
| **Upstream components** | Callers are listed per file where the code shows them |
| **Downstream components** | See each file's I/O notes |
| **Code entry** | Exports cited per file |
| **Core mechanisms** | Not applicable as a summary; see each file section |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per file |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



**Scope:** the non-test `.ts` files under `src/session-flow/` (including `src/session-flow/adapters/`) and `src/pkg/` (including `src/pkg/adapters/`). 30 files: session-flow 21, pkg 9. Tests and `__tests__/` were excluded.

**Commit baseline:** `56fabd9e8e7493efc140133ed095131e6ef26f8f`

**Companion:** the role and export table for these files is in [28_Module_Index_Session_Scorers_Resources_Utils.md](./28_Module_Index_Session_Scorers_Resources_Utils.md). This document adds the internal detail: data paths, config constants, failure behaviour, state lifecycle and callers.

**Conventions**
- All paths are relative to the repository root. Each factual line cites `file:line`.
- A claim not traced in the code says what was searched.
- Large files (`sync.ts`, `session-cmd.ts`, `session-migrate-cmd.ts`, `session-work.ts`, `session-cmd-shared.ts`) are covered by their exports, states and I/O. Each section says which ranges were not read.
- Callers come from `grep` over `src/` with tests excluded. A grep-found caller is cited at the call line.

## Table of Contents

**session-flow (21 files)**
- [src/session-flow/index.ts](#srcsession-flowindexts)
- [src/session-flow/register-gate.ts](#srcsession-flowregister-gatets)
- [src/session-flow/adapters/platform-facts.ts](#srcsession-flowadaptersplatform-factsts)
- [src/session-flow/adapters/index.ts](#srcsession-flowadaptersindexts)
- [src/session-flow/captures.ts](#srcsession-flowcapturests)
- [src/session-flow/archive.ts](#srcsession-flowarchivets)
- [src/session-flow/agent-session.ts](#srcsession-flowagent-sessionts)
- [src/session-flow/finished-sessions.ts](#srcsession-flowfinished-sessionsts)
- [src/session-flow/session-policy.ts](#srcsession-flowsession-policyts)
- [src/session-flow/scoring.ts](#srcsession-flowscoringts)
- [src/session-flow/session-publish.ts](#srcsession-flowsession-publishts)
- [src/session-flow/session-work.ts](#srcsession-flowsession-workts)
- [src/session-flow/session-evidence.ts](#srcsession-flowsession-evidencets)
- [src/session-flow/sync.ts](#srcsession-flowsyncts)
- [src/session-flow/task-candidates.ts](#srcsession-flowtask-candidatests)
- [src/session-flow/scrub.ts](#srcsession-flowscrubts)
- [src/session-flow/search.ts](#srcsession-flowsearchts)
- [src/session-flow/migrate.ts](#srcsession-flowmigratets)
- [src/session-flow/session-cmd.ts](#srcsession-flowsession-cmdts)
- [src/session-flow/session-cmd-shared.ts](#srcsession-flowsession-cmd-sharedts)
- [src/session-flow/session-migrate-cmd.ts](#srcsession-flowsession-migrate-cmdts)

**pkg (9 files)**
- [src/pkg/manifest.ts](#srcpkgmanifestts)
- [src/pkg/types.ts](#srcpkgtypests)
- [src/pkg/env-detect.ts](#srcpkgenv-detectts)
- [src/pkg/adapters/base.ts](#srcpkgadaptersbasets)
- [src/pkg/adapters/npm.ts](#srcpkgadaptersnpmts)
- [src/pkg/adapters/claude-plugin.ts](#srcpkgadaptersclaude-plugints)
- [src/pkg/commands.ts](#srcpkgcommandsts)
- [src/pkg/pkg-hint.ts](#srcpkgpkg-hintts)
- [src/pkg/register-command.ts](#srcpkgregister-commandts)

**Shared locations used across this module**
- `getDataHome(config)` returns `config.dataHome` or `getTeamaiHome(scope, projectRoot)` (`src/types.ts:3876-3884`).
- `getTeamaiHome(scope, projectRoot)` returns `<projectRoot>/.teamai` for project scope and throws when `projectRoot` is missing (`src/types.ts:3962-3971`).
- `getTeamaiHomeDir()` returns `~/.teamai` (`src/types.ts:1975-1976`).
- `assertNotReadOnly(config, op)` throws for an `http` team repo (`src/read-only.ts:10-16`).

---

# session-flow

## src/session-flow/index.ts

Barrel file for the session-flow module.

- **Re-exports:** `@teamai/tool-core/sessions/ir` (`src/session-flow/index.ts:10`), `./migrate.js` (`:12`), `./search.js` (`:14`), `./sync.js` (`:16`), `@teamai/tool-core/sessions/fs` (`:18`), `./adapters/index.js` (`:20`).
- **Not re-exported:** `captures.ts`, `archive.ts`, `scoring.ts`, `agent-session.ts` and the command files. Callers import those by path, for example `src/hook-handlers.ts:149` imports `./session-flow/captures.js`.
- **Config, data, state, failures:** none. The file holds only re-exports.
- **Callers:** No import of `session-flow/index` was found in `src/` (grep). The module is imported as a directory by none of the call sites read in this pass.

## src/session-flow/register-gate.ts

Decides whether the `teamai session` subcommands are registered for this process.

- **Input:** `argv` (default `process.argv`) and `env` (default `process.env`) (`src/session-flow/register-gate.ts:2-5`).
- **Rule:** returns `true` when `env.TEAMAI_COMMAND_TABLE_ONLY` is set (`:6`). Otherwise returns `true` only when `argv` includes `session` (`:8`).
- **Config:** env var `TEAMAI_COMMAND_TABLE_ONLY` (`:6`).
- **Failures:** none. Returns a boolean.
- **State:** none.
- **Callers:** `src/index.ts:20` (import) and `src/index.ts:1413` (`if (shouldRegisterSessionFlowCommands())`). The comment at `src/index.ts:1411-1412` says `teamai --dry-run session` and `teamai help session` skip the registration.

## src/session-flow/adapters/platform-facts.ts

Maps each session platform id to its shipped facts in the tool definitions.

- **Table:** `SESSION_PLATFORM_FACTS` has 22 keys, such as `claude-code`, `codex`, `cursor` and `hermes` (`src/session-flow/adapters/platform-facts.ts:6-27`). Each value is `BUILT_IN_FACTS.<tool>.platforms.<id>` (`:7-26`), imported from `@teamai/tool-definitions/facts` (`:2`).
- **Types:** `SessionPlatform` is the key union (`:30`). `StoredSessionPlatform` drops any platform whose `store` is `{ in: 'ide-history' }` (`:33-35`). Only the CodeBuddy IDE uses that store, and its adapter finds its own store.
- **Predicates:**
  - `isStoredSessionPlatform` returns `store.in !== 'ide-history'` (`:38-40`).
  - `isSessionPlatform` uses `Object.hasOwn` (`:42-44`).
  - `sessionPlatformFacts` returns `undefined` for an unknown id (`:46-48`).
- **Resume command:** `resumeCommand(platform, sessionId)` returns `facts.resume(sessionId)` (`:51-54`).
- **Config, state, failures:** none. No file I/O. `resumeCommand` (`src/session-flow/adapters/platform-facts.ts:51-54`) does no runtime check that `platform` is a key. A non-key gives `undefined` from the table, and `facts.resume` then throws a `TypeError`.
- **Callers:**
  - `isSessionPlatform`, `isStoredSessionPlatform`: `src/session-flow/adapters/index.ts:16`, `:101`, `:148`.
  - `resumeCommand`: `src/session-flow/session-cmd.ts:26` (import), `:945` and `:959`.
  - `SESSION_PLATFORM_FACTS`, `sessionPlatformFacts`: `src/tool-registry.ts:7`, `:23`, `:189`. `src/locate.ts:14` imports the table.

## src/session-flow/adapters/index.ts

Builds an adapter for a platform on its session store directory, and resolves that directory.

- **Registry:** `ADAPTER_REGISTRY` maps 22 platform ids to factories (`src/session-flow/adapters/index.ts:55-81`). Each built-in entry is `stored(BUILT_IN_TOOLS.<tool>.platforms.<id>)` (`:46-48`), which calls `definition.adapter(storeDir, SESSION_HOST)`. The exception is `codebuddy-ide`, whose factory calls `adapter()` with no store (`:65`).
- **Host object:** `SESSION_HOST` supplies `HOST_PROCESSES`, `executablesOf`, `homeEnvAt` (`:36-44`). `skippedFolder` logs `teamai has no permission to read <folder>` once per folder (`:38-41`). Warned folders are kept in the module-level `warnedFolders` set (`:29`), which is never cleared.
- **Store directory:** `storeDirOf(platform, root)` (`:147-155`):
  - A built-in platform gets `sessionStoreDir(platform, root)` from `src/locate.ts` (`:148`), or `''` when its store is `ide-history` (`:148`).
  - An instance platform joins `root.dir` (when `root.kind === 'tool-home'`) or `instanceHomeDir` with `store.dir` (`:154`).
- **Instances:** `instanceStore` returns `undefined` unless the instance's platform is stored, its `store.in === 'tool-home'` and it has a `home` (`:98-108`). `instancePlatforms` lists instance names that keep sessions (`:138-140`).
- **Failures:**
  - `adapterAt` throws `Unsupported platform: <id>. Registered: ...` when no factory exists (`:158-166`).
  - `listInstalledPlatforms` swallows any factory or `isReady` error and skips the platform (`:189-195`).
- **Config:** `LocalConfig['toolRoots']` (`:173`, `:181`).
- **Exports used by callers:**
  - `getAdapter(platform, toolRoots)` is `adapterOn` with a `recorded` root (`:173-175`).
  - `listAvailablePlatforms` returns the built-in keys plus instance platforms (`:177-179`).
  - `listInstalledPlatforms` keeps platforms where `adapter.isReady(projectPath)` is true (`:181-199`).
- **State:** none on disk. `warnedFolders` is in-memory (`:29`).
- **Callers:**
  - `getAdapter`: `src/session-flow/archive.ts:98`, and `src/session-flow/session-cmd-shared.ts:175` (inside `safeGetAdapter`, `:167-176`).
  - `listInstalledPlatforms`: `src/session-flow/agent-session.ts:438` and `:507`, `src/session-flow/scoring.ts:62`, `src/session-flow/session-cmd.ts:353`.
  - `adapterAt`: `src/session-flow/agent-session.ts:215`.
  - `storeDirOf`: `src/session-flow/agent-session.ts:215`.

## src/session-flow/captures.ts

Records what a session ran as when it starts, and how it ended. Other files read these records to label, judge and archive sessions (`src/session-flow/captures.ts:1-4`). Exports `SessionCaptures` (`:521`) and the schemas `SessionCaptureSchema` (`:27`) and `SessionEndSchema` (`:72`).

**Storage**
- **Session directory:** `<dataHome>/sessions/captures/<platform>/<sessionId>/` (`sessionDir`, `:97-99`). `dataHome` comes from `getDataHome(config)` (`:98`).
- **Capture file:** `<dir>/<captureId>.json`, written as `<file>.tmp` at mode `0o600`, then renamed (`:101-107`).
- **End record:** `<dir>/end`, written as a random-suffixed tmp file, then renamed (`:161`, `:199-205`). A failed write removes the tmp file (`:207`).
- **Drained marker:** `<dir>/drained`, created with `flag: 'wx'` (`:408`, `:436-444`).
- **Rewrite lock:** `<dir>/rewrite.lock`, taken with `acquireLock` from `src/update.ts` (`:18`, `:243`, `:245`).

**Schemas and constants**
- `SessionCaptureSchema` requires a uuid `captureId`, a datetime `capturedAt` and an `agent` observation. `runMode`, `teamChanged`, `sessionFile`, `teamSkills` and `teamSkillInfo` are optional (`:27-46`).
- `SEGMENT` is `^(?!\.{1,2}$)[A-Za-z0-9._-]{1,200}$` (`:61`). It guards platform and session ids in `read`, `list` and `platformsOf` (`:352`, `:415`, `:448`) and in every hook payload schema (`:65`, `:82`, `:87`, `:92`).
- `CAPTURE_PAYLOAD_KEY = 'teamai_capture'` (`:51`).
- `finishedAfter` returns `params.idle` from the workflow `teamai-finished-sessions` (`:57-59`).
- `END_GIT_TIMEOUT_MS = 2000` (`:164`).
- `LOCK_ATTEMPTS = 50`, `LOCK_RETRY_MS = 100` (`:232-233`).
- `SWEEP_AFTER_MS = 24 h` (`:372`).

**Hook entry points**
- `atStart` (`:114-158`):
  - Returns `undefined` when the session was launched by teamai (`launchedBy(env)`) or the source is `compact` (`:117`).
  - Returns `undefined` when the payload fails `StartPayloadSchema` or the tool has no platform (`:118-120`).
  - Returns `undefined` when `settleObservation` yields nothing (`:135`).
  - `sessionFile` is set only when `transcript_path` is absolute (`:142`).
  - Team skills come from `deliveredTeamSkills` when the pull record has a `delivered` entry (`:144-148`). With no delivered team skill copy it returns two empty records, `teamSkills` and `teamSkillInfo` (src/skill-use.ts:357-392).
  - Any error is logged at debug and returns `undefined` (`:153-156`).
- `atStop` (`:180-210`):
  - Does nothing when the session directory does not exist (`:188`).
  - Takes the head from the payload, or from `headWithin`, which races `getHeadState` against the 2 s cap (`:166-173`, `:191`).
  - When git gives no state, the existing end record stays (`:193-197`).
- `addToolVersion` (`:265-280`) is the background pass. It returns when `getAgentVersion` gives nothing (`:271-273`), then rewrites the capture named by `teamai_capture` (`:276`).
- `markTeamChanged` (`:325-348`) compares `checkoutRecord` before and after the session's own pull. A change sets `teamChanged: true` on every capture (`:332`, `:343`).

**Reads and rewrites**
- `read` (`:351-370`) returns the session's captures sorted by `capturedAt` (`:369`). Files that do not parse are skipped (`:363-366`).
- `endOf` (`:213-223`) returns `undefined` for a missing or unparseable end record.
- `rewrite` (`:239-262`) takes the lock. After `LOCK_ATTEMPTS` it throws `another teamai process holds <lock>` (`:245-246`). It releases the lock in `finally` (`:259-261`).
- `list` (`:411-430`) returns every captured session with `drained` (`:420`) and `end` (`:422-424`).

**Sweep** (`sweep`, `:378-394`): removes a session directory only when every capture names a `sessionFile`, is older than 24 h, and the file is gone (`:382-383`, `:389-391`). A capture with no `sessionFile` keeps its directory forever (`:382`).

**Derived facts**
- `agentOf` (`:462-478`) returns `undefined` when two captures disagree by `sameHarness` (`:468`). `teamChanged` removes the team from the comparison (`:466`, `:472`).
- `archivedFacts` (`:493-514`) finds the config from the session's cwd through `resolveHookConfig` (`:495`), else falls back to the given config (`:496`). It returns `agent`, `commits.start` from the first capture's `project` (`:509`), and `commits.end` from the end record (`:511`).
- `runModeOf` returns the mode only when all captures agree (`:517-519`).

**Failures:** `markDrained` rethrows any error except `EEXIST` (`:441-442`). `rewrite` rethrows the lock timeout (`:246`). Its callers catch it: `addToolVersion` (`:277-279`) and `markTeamChanged` (`:345-347`).

**State lifecycle**
- Created: `atStart` (`:150`), with the session directory made at `:103`.
- Updated: `atStop` writes `end` (`:204-205`), `addToolVersion` and `markTeamChanged` rewrite captures (`:256-257`), `markDrained` creates `drained` (`:440`).
- Cleared: `sweep` (`:390`). Nothing else removes a session directory in this file.

**Callers**
- `SessionCaptures.atStart`: `src/hook-dispatch-cli.ts:663`.
- `SessionCaptures.atStop`: `src/hook-handlers.ts:204`.
- `SessionCaptures.addToolVersion`: `src/hook-handlers.ts:191`. `sweep`: `src/hook-handlers.ts:192`.
- `SessionCaptures.checkoutDelivery`, `markTeamChanged`: `src/hook-handlers.ts:150-155`.
- `SessionCaptures.list`: `src/score-drain.ts:99`, `src/dashboard/session-sharing.ts:59`, `src/session-flow/finished-sessions.ts:223`.
- `SessionCaptures.markDrained`: `src/score-drain.ts:100`.
- `SessionCaptures.finishedAfter`: `src/session-outcomes.ts:277`, `src/session-flow/finished-sessions.ts:358`.
- `SessionCaptures.archivedFacts`: `src/session-flow/archive.ts:191` and `:262`, `src/session-flow/session-cmd.ts:554`.
- `SessionCaptures.read`: `src/session-flow/session-work.ts:371`, `src/session-to-task.ts:117`.
- `SessionCaptures.runModeOf`: `src/score-drain.ts:100`, `src/session-flow/finished-sessions.ts:340`.

## src/session-flow/archive.ts

The team session archive as a workflow run uses it. It pushes sessions to the archive and restores an archived session into a tool on another machine (`src/session-flow/archive.ts:1-4`). Exports `openSessionArchive` (`:59`), `archiveSessions` (`:158`), `pushSession` (`:248`) and the types `SessionArchive` (`:41`) and `ArchiveDelivery` (`:33`).

**Where the archive lives**
- The archive root is `sessionArchiveRoot(config)` (`src/session-flow/session-cmd-shared.ts:236-238`). It is the `teamai-reports` checkout (`src/session-flow/archive.ts:64`, `:165`, `:249`).
- Writes go through `updateReports` (`src/session-flow/archive.ts:13`, `:298`).
- On a git-kind team (not self mode, `:73`), a session missing from `teamai-reports` is read from origin's default branch. `fetchLatest` (`:131-149`) fetches into `refs/remotes/origin/<branch>` (`:137`), then makes a `--shared --no-checkout` clone under the OS temp dir (`:132`, `:140`) and detaches it at that commit (`:141`).

**Restore** (`openSessionArchive`, `:59-122`). Each early exit returns `fresh` with a reason:
- No archive root: `This team keeps no session archive.` (`:66`).
- No entry in either archive: `The team session archive ... has no <platform> session <id>.` (`:84`).
- Archived session unreadable: `could not be read: <message>` (`:88-92`).
- Target cannot take a write (`noAdapter(target.platform, 'write')`): (`:95-97`).
- Target not ready: `... is not installed or its session storage directory was not found.` (`:100-102`).
- Write failed: `written.failure.message` (`:110`).

A restore writes once through `writeCopyOnce` (`:104`). Thinking blocks are degraded for the target (`:105`, `degradeThinkingBlocks` at `src/session-flow/migrate.ts:129`). A later restore finds the copy and writes nothing (`:44-45`). A fetch failure becomes a stale warning, not an error (`:78`, `:112`).

**Push** (`archiveSessions`, `:158-216`): for each chain (newest first), reads the first readable session with `AgentSession.find` (`:178-179`).
- Unreadable refs go to `skipped`, with their message added to `unreadable` (`:181-184`).
- A chain with no readable session first looks for an existing archived copy (`alreadyArchived`, `:200`). If none exists the push fails with the joined messages (`:202`).
- Metadata: `defaultSyncMeta` with `SessionCaptures.archivedFacts` (`:189-192`).
- Scrubbing uses `knownSecrets(config)` and `rewriteLocalPaths: true` (`:169`).
- Evidence: `evidenceOf` collects the step's `out/` files through `SessionEvidence.collect`, leaving out `ATTEMPT_RESULT_FILE` (`:234`). A failure logs a warning and archives with `evidence: 'none'` (`:237-240`).
- Nothing readable returns `archived` with no write (`:212`).

**Single push** (`pushSession`, `:248-266`): fails with `This team keeps no session archive.` (`:249`) or with the read failure (`:252`). Author is `authorForCwd(session.cwd, config.username)` (`:257`).

**Write** (`archiveOnReports`, `:291-321`): maps `updateReports` results to `archived`, `busy` (`another teamai process is writing teamai-reports`) or `failed` (`:307-320`). `saveAll` returns the first save error or the busy message (`:324-340`).

**Config:** `config.repo.localPath` (`:74`, `:282`), `config.username` (`:168`, `:257`), `isSelfMode(config)` (`:73`, `:281`).

**Failures:** `fetchLatest` returns `{ failed }` and does not throw (`:147`). A `loadSession` throw is caught in `restore` (`:88-93`). A save error becomes `failed` (`:333-335`).

**State:** the teamai-reports checkout gains session files. Temporary clones live under `os.tmpdir()` and are removed in `close()` (`:116-120`) or in the `finally` of `alreadyArchived` (`:286-288`). The `latest` promise is cached per `openSessionArchive` call (`:60`, `:75`).

**Callers**
- `openSessionArchive`: `src/workflow/drivers/local/local-driver.ts:1028`, `src/workflow/fleet/member.ts:1001` (passed as `archive` into `runPromptStep`, Read verified; the import is at `member.ts:56`).
- `archiveSessions`: `src/session-flow/session-publish.ts:278` (Read verified), `src/workflow/handoff.ts:468` (Read verified), `src/workflow/fleet/member.ts:1222` (Read verified).
- `pushSession`: `src/session-flow/session-cmd.ts:403` (Read verified).

## src/session-flow/agent-session.ts

The `AgentSession` facade: list, find, copy and transcript a session across tools and workspaces (`src/session-flow/agent-session.ts:1-594`). Its header says a copy never overwrites, and that expected failures are values, not exceptions (`:4-9`).

**Result types** (values, not throws)
- `AgentSessionFailure` has codes `no_adapter`, `tool_unavailable`, `list_failed`, `not_found`, `unreadable`, `invalid_workspace`, `write_failed`, `copy_busy` (`:35-43`).
- `AgentSessionCopy` is `done` (with `reused`, `fidelity`, `filePath`, `notice`) or `failed` (`:45-62`).
- `AgentSessionFound` is `done` with the scrubbed session and optional subagents, or `failed` (`:88-98`).

**`noAdapter(platform, use, os)`** (`:147-184`) returns a failure or `undefined`:
- Unknown id: `Unknown platform "<id>". Known platforms: ...` (`:152-161`).
- A `write` to a `readOnly` platform (`:163-170`).
- A `write` on `win32` to a platform with `sqliteRegistrationOnWindows` (`:172-181`).

**Tool roots**
- `recordedToolRoots(cwd)` calls `resolveMemberToolRoots(cwd, { selfHeal: false, dryRun: true, suppressMigrationNotice: true })` (`:192-193`). It is read-only.
- `toolRootsLookup()` caches one promise per `cwd` for a run (`:198-211`).
- `adapterFor` runs `noAdapter` first, then `adapterAt` with `storeDir ?? storeDirOf(...)` (`:214-216`).

**Find** (`find`, `:456-482`)
- Defaults: `scrub = true`, `toolRootsFor = recordedToolRoots`, `subagents = false` (`:458`).
- Scrubbing uses `scrubSession` with the given secrets, plus `publishedPathRoots(session.cwd)` only when `rewriteLocalPaths` is set (`:469-471`).
- Subagents are read through `readSubagents`, which turns a throw into `{ status: 'unread' }` (`:484-490`).

**Read errors** (`readSource`, `:222-248`)
- `ToolUnavailableError` becomes `tool_unavailable` (`:226`).
- A missing session becomes `not_found` (`:238-240`). Any other read error becomes `unreadable` (`:242-246`).
- An existence probe that throws a non-`ToolUnavailableError` is rethrown (`:235`).

**Copy** (`copy`, `:492-542`)
- Target must be `isReady()` or the copy fails with `tool_unavailable` and lists writable installed platforms (`:501-509`).
- Scrub is off by default (`:492`). Fidelity is measured before degrading thinking blocks (`:518-520`).
- Writes through `writeCopyOnce` (`:523`). A reused copy returns `reused: true` (`:531`).
- `consumeWriteNotice` and `listedFilePath` add `notice` and `filePath` (`:532-539`).

**Write once** (`writeCopyOnce`, `:304-343`)
- Target id comes from `deriveTargetSessionId` with the target's `idFormat`, defaulting to `uuid` (`:312-318`). An error becomes `invalid_workspace` (`:320`).
- Lock file: `<teamai home>/locks/session-copy-<16 hex>.lock` (`:323-324`). The key is a sha256 of platform and target id (`:323`).
- Attempts: `COPY_LOCK_ATTEMPTS = 100`, `COPY_LOCK_RETRY_MS = 100` (`:290-291`), about 10 s. After 100 failed attempts it returns `copy_busy` (`:326-333`).
- The lock is released in `finally` (`:340-342`).

**Check and write** (`writeUnlessCopied`, `:346-379`)
- `existingCopyId` checks the derived id, then legacy ids that did not name the workspace (`:256-273`).
- A `ToolUnavailableError` during that check becomes `tool_unavailable`, so nothing is overwritten (`:355-359`).
- A write that throws calls `target.deleteSession(targetId, cwd)` as a rollback (`:366-378`).

**Listing** (`list`, `listPlatform`, `:390-450`)
- `list` uses the recorded roots, then lists the given platforms or `listInstalledPlatforms(toolRoots, cwd)` (`:434-438`). Tools run concurrently and each failure stays with its tool (`:437-449`).
- `listPlatform` returns `tool_unavailable` when `adapter.isReady(cwd)` is false (`:395-399`). A `listConversations` throw becomes `tool_unavailable` or `list_failed` (`:401-411`).
- `updatedSince` filters with `Date.parse` (`:441-445`). Results sort newest first (`:447`).

**Transcript** (`transcript`, `:582-589`): one entry per message. Tool results go to `toolOutput`, other blocks to `text` (`:584-585`).
- Tool results longer than `TOOL_RESULT_MAX_CHARS = 2000` are cut and marked with the removed count (`:548-553`).

**Other exports:** `sessionKey` returns `platform\0sessionId` (`:592`). `AgentSession` is the facade object (`:594`).

**State:** `writeCopyOnce` creates and removes `session-copy-*.lock` under `<teamai home>/locks/`. The module writes no other files; writes into a tool's store go through the adapter.

**Callers**
- `writeCopyOnce`: `src/session-flow/archive.ts:104`, `src/session-flow/agent-session.ts:523`.
- `noAdapter`: `src/session-flow/archive.ts:95`.
- `AgentSession.find`: `src/session-flow/archive.ts:179` and `:250`, `src/session-flow/session-publish.ts:120`.
- `AgentSession.copy`: `src/session-flow/session-migrate-cmd.ts:425`, `src/workflow/steps/prompt.ts:187`.
- `recordedToolRoots`: `src/session-flow/archive.ts:98`, `src/session-flow/session-cmd-shared.ts:175`.

## src/session-flow/finished-sessions.ts

Lists and starts the finished sessions of one data home, for `teamai session list --finished` and the `teamai-finished-sessions` workflow (`src/session-flow/finished-sessions.ts:1-5`). Exports `FinishedSessions = { list, shareable, start, reachedScopes, backgroundScopes }` (`:503`).

**Request parsing** (`requestOf`, `:119-131`). Each refusal is `{ ok: false, code: 'invalid_arguments', message }`:
- `idle` is not a duration (`:120-122`). Without `--idle`, `idleMs` is `null` and the workflow's `idle` decides (`:98-99`, `src/session-flow/captures.ts:57-59`).
- `publish` is not `policy`, `always` or `never` (`:51`, `:123-125`).
- `scorers` is not a JSON array of strings (`:108-117`, `:126-128`).
- Defaults: `publish = 'policy'`, `scorers = '[]'` (`:119`).

**Scope** (`scopeOf`, `:137-158`)
- Outside a workflow attempt the current config is used. Without one it returns `not_initialized`, `Run teamai init.` (`:140`).
- Inside an attempt, the marker must parse as `<run>/<attempt>`, else `invalid_arguments` (`:141-143`). The run's config comes from `findRunConfig` (`:144`).
- A publish or scorer override is refused with `policy_override_refused` unless `found.run.startedBy === 'person'` (`:147-155`).

**Scorers**
- `namedScorers` pins the names with `pinScorers` and returns `scorer_not_found` for a name with no pin (`:161-173`, `:165`).
- `candidatesOf` (`:323-336`): no names and no judging settings gives no candidates and `demand: 'auto'` (`:324`). No names with judging uses sampling scorers and generated questions (`:326-331`). Named scorers give `demand: 'named'` (`:333-335`).
- `unmarked` keeps a scorer when `Marks.startsAgain(state)` is true (`:176-185`).

**Per-session item** (`itemOf`, `:339-346`)
- Mode is `SessionCaptures.runModeOf(...) ?? 'attended'` (`:340`).
- `publish` is true when the policy allows it and the session was not archived at or after `activeAt` (`:342`).
- An item is returned when there is a publish or at least one scorer (`:345`).

**Listing** (`listIn`, `:349-365`): returns an empty list when no mode wants scoring or publishing (`:353-356`). Sessions come from `SessionWork.finished(SessionCaptures.list(config), now, wanted, idleMs ?? finishedAfter)` (`:358`).

**Policy inputs** (`wantsOf`, `:291-306`): scoring comes from `scopeScoring(config)` unless `scoringUnavailable(config)` (`:309-311`). Invalid scoring returns `scoring_settings_invalid` (`:294`). Publishing reads `SessionPolicy.publish(...)` (`:296`).

**Shareable** (`shareable`, `:204-236`), the `--all` listing:
- `--publish` or `--scorers` is refused (`:205-207`). `--sizes` without `--suite` is refused (`:209`).
- `within` defaults to `SHARE_WITHIN = '7d'` (`:197`, `:216-218`).
- Sessions with `activeAt` before `now - within` are dropped (`:222-223`).
- A session whose learning is already contributed is skipped through `readContributeState(...).contributed` (`:229`).
- Each item's first prompt comes from `SessionWork.read` (`:239-243`).

**Suite candidates** (`candidates`, `:249-267`): `TaskCandidates.suiteIn` (`:250`) and `TaskCandidates.weigh` (`:254`).

**Run start** (`start`, `:486-501`)
- `endExpired` ends runs whose hold has passed (`:455-466`, called at `:488`). A run without a deadline is cancelled (`:460-461`). Otherwise `next` is asked with `canTakeLease: false` (`:462`). A failure logs a warning (`:464`).
- A run that holds the data home returns `working` (`:489-491`).
- `hasWork` false returns `idle` (`:493`).
- Otherwise `startAsCli(client, FINISHED_WORKFLOW, { inputs: { publish: 'policy', scorers: [] }, checkout: cwd, ... })` starts the run (`:495`). An error returns `failed` (`:497`). A missing run id returns `run_unreadable` (`:500`).

**Hold rule**: `holdsUntil` is the run's deadline, else `createdAt + PASS_MS` (`:432-435`). `PASS_MS = 30 min` (`:413`).

**Working run** (`workingRun`, `:439-448`): the last `running` run of `FINISHED_WORKFLOW` that still holds the data home (`:440`). Holder is `awaits` (`:445`), `driven` when a lease was taken (`:444`), or `unassigned` (`:445`).

**Idle check** (`hasWork`, `:472-479`): true when a listing with `idleMs: 1` finds sessions or fails (`:473-475`). Otherwise it checks `ScoreSubjects.lapsed` unless scoring is unavailable (`:478`).

**Scopes**
- `reachedScopes` (`:371-386`): the project config and its workspace children (`:372-373`), then the user config (`:375`). Each data home appears once (`:376-383`).
- `backgroundScopes` (`:402-410`) keeps scopes where `worksOnAttended` is true (`:406`). That is true when the scoring or publish policy for attended sessions is `auto` (`:397-398`). A scoring error is logged (`:395`).

**Failures:** every failure is a value (`Listed`, `Shareable`, `FinishedStart`). `Refusal` is at `:68`, `refused` at `:104-106`.

**State:** this module writes no file. It starts and cancels workflow runs (`:461`, `:495`), and reads marks and contribute records (`:229`, `:478`).

**Callers**
- `FinishedSessions.backgroundScopes`: `src/hook-handlers.ts:170`.
- `FinishedSessions.start`: `src/hook-handlers.ts:449`, `src/score-drain.ts:286`.
- `FinishedSessions.reachedScopes`: `src/score-commands.ts:245`.
- `FinishedSessions.shareable`: `src/session-flow/session-cmd.ts:168`. `FinishedSessions.list`: `src/session-flow/session-cmd.ts:179`.

## src/session-flow/session-policy.ts

Resolves what teamai does with a member's captured sessions in each run mode: `off`, `ask` or `auto` (`src/session-flow/session-policy.ts:1-7`). Exports `SessionPolicy = { read, resolve, readPublish, publish, publishDefaults, setBy }` (`:150`).

- **Policy values:** `POLICIES = ['off', 'ask', 'auto']`, most restrictive first (`:14`). `resolve` takes the strictest value from the first level that sets a mode (`:99-111`).
- **Sources:** publish reads `teamai.yaml` `sessions.publish` and `config.yaml` `sessions.publish` (`:121`, `:135-136`). A machine-level `~/.teamai/config.yaml` stands in when the workspace file sets no `sessions` (`:133-135`; `ownMemberSettings` in `src/config.ts`).
- **Value shapes:** a mapping `{ attended, unattended }`, or with `booleans` a single `true` or `false` (`:62-70`). A value that cannot be used is not thrown. It becomes a problem string and is ignored (`:77`, `:87-88`, `:119`).
- **Defaults:** `publishDefaults = { attended: 'ask', unattended: 'auto' }` (`:125`).
- **HTTP team:** a team whose repo is not a branch worktree (`usesBranchWorktree`, `:140`) has every mode set to `off` (`:141-145`). A problem line is added when the configured policy would publish (`:146`).
- **Source record:** `PolicySource` is `default`, `setting` (with the key path) or `http-team` (`:21-22`). `setBy` turns it into a reason (`:25-39`).
- **Failures and state:** none. All parsing is `safeParse` (`:63`, `:72`, `:84-85`). No file I/O.
- **Callers:** `SessionPolicy.publish`: `src/session-flow/finished-sessions.ts:296` and `:398`, `src/doctor.ts:725` and `:1287`. `SessionPolicy.setBy`: `src/session-share.ts:49`.

## src/session-flow/scoring.ts

Resolves the session a `teamai score` names, read redacted, and the scope its labels are kept in (`src/session-flow/scoring.ts:1-4`). Exports `TeamSession` (`:28`), `SessionDemand` (`:37`), `NamedSession` (`:87`), `nativeSession` (`:99`) and `pushedSession` (`:126`).

**Session choice** (`sessionOf`, `:50-69`)
- The id comes from `demand.session`, else from the agent session variable, which is used only when `env.unambiguous` is set (`:51-53`).
- No id gives `session_required` (`:55`).
- The platform comes from `demand.source`, the current session, or the one platform holding captures (`:56-58`).
- If the platform is still unknown, each installed platform is probed with `AgentSession.find(..., { scrub: false })` (`:60-64`). A hit gives `source_required` naming them (`:66-68`).

**Native session** (`nativeSession`, `:99-116`): `session_not_found` when `find` fails (`:106`). When the stored id differs, archived sessions are listed and `session_ambiguous` is returned when more than one id ends with the given text (`:109-113`).

**Scope** (`scopeOf`, `:75-81`): resolves the config from the session's cwd through `resolveHookConfig` (`:78`), then adds workspace children (`:80`). Falls back to `config`.

**Pushed session** (`pushedSession`, `:126-182`)
- Reads the archive with `sessionArchives(config, { dryRun: false, read: true })` (`:130`). An error becomes `reports_unreachable` (`:131-133`). No archive gives `unsupported_repo` (`:136`).
- Looks in `teamai-reports`, then in the legacy default-branch archive (`:137-141`).
- `author` picks one pusher. Without a match, `session_not_found` (`:147-149`). Several matches give `session_ambiguous` (`:151-153`).
- A session with no platform or id is `session_not_found` (`:164`).
- Evidence that cannot be loaded returns `evidence_unreadable` and asks for a re-push (`:170-176`).
- The session is scrubbed with `scrubSession(session).session` (`:166`).
- No match: `session_not_found` with the pull hint (`:181`).

**Failure shape:** `Failure = Extract<WorkflowEnvelope, { error: unknown }>`, `{ error: { code, message } }` (`:21`, `:23-25`).

**State:** none written here. `loadSession` and `loadEvidence` read the teamai-reports checkout (`:159`, `:171`).

**Callers**
- `nativeSession` and `pushedSession`: `src/scorers/named-subject.ts:171` (grep verified). `pushedSession` is also called at `src/scorers/evidence-dir.ts:123` and `src/session-flow/session-work.ts:554`.

## src/session-flow/session-publish.ts

Records, per data home, which sessions it archived or skipped, and archives the step sessions of finished runs (`src/session-flow/session-publish.ts:1-292`). Exports `SessionPublish = { steps, waitingSteps, isRecorded, archivedAt, recordArchived }` (`:292`).

**Publication records (state)**
- File: `<dataHome>/sessions/published/<sha256(name), first 32 hex>.json` (`recordFile`, `:35-39`). `name` is `platform\0sessionId`, or `tool\0<tool>\0<sessionId>` for a session of a tool that teamai does not read (`recordName`, `:41-53`).
- Content: `{ platform, sessionId, publishedAt }` or `{ ..., skippedAt, reason }` (`PublicationRecord`, `:32`; `RecordTimeSchema`, `:63`).
- Write: a random-suffixed tmp file, `writeRegularFile` at mode `0o600`, then `renameRetrying` (`:85-92`). A failed write removes the tmp file and rethrows (`:93-95`).
- Created by `recordArchived` (`:83`), by skip records (`:270`) and after a successful archive (`:285`). This file never deletes a record.

**Read helpers**
- `hasRecord` is a file-exists check (`:56-58`). `isRecorded` uses the platform key (`:61`).
- `archivedAt` returns the `publishedAt` time, `Infinity` for a skipped record, and `undefined` when there is no record or it does not parse (`:66-80`). `finished-sessions.ts:342` reads `Infinity` as "never publish again".

**Passes**
- `unrecordedSteps` (`:203-228`) reads the runs of the data home that ended in the given mode, oldest first (`:205`). It skips running runs, isolated runs and other modes (`:205`). A run with no `runMode` counts as `attended` (`:205`). A pass is kept when it has a tool and session, is settled here, and is not private (`:217`). Kept passes get their attempt's `storeDir` (`:221`).
- `waitingSteps` counts those passes (`:231-233`).

**Publish** (`steps`, `:240-290`), per run:
- Checkout is `run.checkout`, else `SessionWork.scopeCwd(config)` (`:244`).
- Each pass is checked with `readFailure`, which calls `AgentSession.find(..., { scrub: false })` (`:115-123`).
- An unreadable pass is recorded `skippedAt` with a reason (`:268-271`). `skippedReason` builds the reason for the whole run (`:164-185`), so no later pass lists it again.
- `archiveSessions` pushes the readable sessions in one call (`:278`). On `failed` the run reports `unpublished` (`:280-282`). Each archived ref is recorded `publishedAt: now` (`:285`).
- The evidence directory is `passOutDir`, which returns `attemptOutDir(...)` or `undefined` for ids that do not parse (`:188-193`). It is set as `evidenceDir` (`:256-258`).

**Failures:** `record` rethrows after cleanup (`:93-95`). `steps` does not catch that throw, so a failed skip record stops the run's publish `run` (`src/score-drain.ts:376`) has no try around the call at `:404`, and `drainHere` (`src/score-commands.ts:243-249`) has none either. The error reaches the command boundary (`src/index.ts:91-97`), which logs it and exits 1.

**Callers**
- `SessionPublish.steps`: `src/score-drain.ts:404` (Read verified).
- `SessionPublish.archivedAt`: `src/session-flow/finished-sessions.ts:342` (Read verified).
- `SessionPublish.recordArchived`: `src/session-flow/session-cmd.ts:408` (Read verified).
- `SessionPublish.isRecorded`: `src/dashboard/session-sharing.ts:70` (Read verified).
- `SessionPublish.waitingSteps` (`src/session-flow/session-publish.ts:231`) is used by `src/dashboard/session-sharing.ts:104`.

## src/session-flow/session-work.ts

The session-judging layer: reads a session for a judge, decides which sessions are finished, and writes the evidence a scorer reads (`src/session-flow/session-work.ts:1-588`). Exports `SessionWork = { finished, read, readPushed, scopeCwd, sampledScorers, samplingScorers, sessionScorers, generatedQuestions, pinsOf, isGone }` (`:588`). Read in this pass: lines 175-188, 223-244, 303-325, 338-342, 369-372 and 440-588. A second pass read `:80-130`, `:340-440`, which cover `judgedTranscript`, the team-skill capture lookup, `firstPrompt`, the pinning helpers and the namespace helpers. A third pass read `:1-79`, `:131-174`, `:189-222`, `:245-302` and `:326-339`. The whole file (`:1-588`) is now read.

**Finished sessions** (`finished`, `:487-515`)
- Mode: `SessionCaptures.runModeOf(...) ?? 'attended'` (`:492`).
- A session whose hook-named file is gone is skipped (`:495-497`).
- Attended: finished when `activeAt + idleMs <= now` (`:500-501`).
- Unattended: finished when `drained` is set (`:503-504`).
- Results sort by `activeAt`, oldest first (`:514`).

**Last activity** (`lastActiveAt`, `:465-474`): the latest of the session files' `mtime`, the dashboard event time, and the capture times (`:473`). Returns `undefined` when a named file cannot be stat'ed (`:467-470`). `lastEvents` reads dashboard events through `readEvents` and keys them by `platform\0sessionId` (`:445-459`).

**Gone** (`isGone`, `:477-479`): true when `lastActiveAt` returns `undefined`.

**Sampling** (`samplingScorers`, `:521-531`): a scorer applies when its namespace is active for the session (`:527`, `:529`). `isSampled(scorer, subject, samplingRate)` must also pass (`:529`).

**Reading for a judge** (`read`, `:537-547`)
- The file is the last capture's `sessionFile` (`:539`). Without one, `AgentSession.find` uses the tool's store (`:540`).
- No messages, or a failed `find`, returns `{ ok: false }` (`:542`).
- Redaction uses `knownSecrets(config)` (`:543`) through `redact(text, { envSecrets })` (`:546`). `control` keeps only the first prompt (`:546`).

**Pushed sessions** (`readPushed`, `:553-561`): delegates to `pushedSession` (`:554`). A pushed session has no captures, so its archived `agent` is used (`:560`).

**Scope directory** (`scopeCwd`, `:567-569`): the project root for project scope, else `getDataHome(config)`.

**Sampled scorers** (`sampledScorers`, `:576-586`): drops a scorer that already has a label for this session (`:578`, `sameSessionKey` at `:340-342`). Keeps those whose mark `Marks.startsAgain` (`:584`).

**Judging** (`judgeSession`, `:175-188`): builds the transcript with no cap (`:186`) and the used team skills (`:188`).

**Evidence files** (`writeSessionEvidence`, `:303-325`). Written into a temporary directory through `writeEvidence`:
- `transcripts/session.md` (`:311`).
- `evidence.json`, the manifest (`:312`).
- Each pinned file, the asked files and the step's text evidence (`:314-317`).
- `prompt.md`, with the rubric and fenced evidence (`:319-323`).
- `judgeSession` manifest and body (`:189-221`): skill evidence comes from `skillsEvidence` (`:189`), and a `skills_unknown` gap is added when no capture recorded skills (`:193`). `evidence` and `evidenceLeftOut` are set only when the step left evidence (`:199-201`). The body is capped at `EVIDENCE_MAX_CHARS` less the length of the framing (`:203-216`). The agent is the archived agent, else the one the captures agree on (`:206`). `runMode` comes from `SessionCaptures.runModeOf` (`:207`). The context prompt is the masked first prompt (`:208`).
- `transcriptOf` (`:51-59`) replaces each tool call's arguments with a `keepEnds` excerpt of their masked JSON, capped at `TOOL_CALL_MAX_CHARS` (`:54-55`), then caps the whole transcript to its budget (`:58`). `maskedArguments` (`:39-45`) masks object keys as well as values.
- `ownWork` (`:75-79`) drops subagents whose first prompt contains a run scratch path (`RUN_SCRATCH`, `:72`). That is the work of a child agent for a step confined to a directory, which is not the session's work. Callers: `judgedTranscript` (`:91`) and the skill lookup (`:188`).
- `firstPromptOnly` (`:139-150`) is the control read. It keeps only the first typed text and no subagents. Callers: `SessionWork.read` (`:546`) and `src/scorers/evidence-dir.ts:130`.
- `judgeDirPath` (`:252-264`) gives each masked evidence path a segment name Windows can write (`writableSegment`, `:253`). If the path or one of its directories already names an earlier file, the whole path becomes one name, `<segments joined by _>~N`, with the first free `N` from 2 (`:256-259`).
- `stepEvidenceOf` (`:270-296`): a `text` file is written at `evidence/<judgeDirPath(...)>` with its masked text (`:278-279`) and listed with its type, size and `cut` (`:280`). A `listed` file is listed by masked path, size and `sha256` only. Its content is not read into the judge directory (`:285`).
- `sessionLabel` (`:328-338`) builds a `source: 'session'` label and adds `agent` and `runMode` when the context has them (`:333`, `:335`). No non-test caller was found by grep, only the definition.

**Constants:** `STEP_EVIDENCE_PROMPT_MAX_CHARS = 50_000` (`:225`), split evenly across a step's files (`:229`). Windows device names and unwritable characters are handled by `writableSegment` (`:235-244`).

**Failures:** `read` and `readPushed` return `{ ok: false }` (with `code` and `message` for `readPushed`, `:556`). `finished` skips a missing file rather than throwing.

**State:** `writeSessionEvidence` writes only inside the directory it is given (`:303`). It does not touch the data home.

**Callers**
- `SessionWork.sampledScorers`: `src/session-share.ts:112`.
- `SessionWork.readPushed`: `src/session-flow/session-cmd.ts:285`.
- `SessionWork.read`: `src/session-flow/session-cmd.ts:297`, `src/session-flow/finished-sessions.ts:240`.
- `SessionWork.scopeCwd`: `src/session-flow/session-publish.ts:244`, `src/session-flow/finished-sessions.ts:487`.
- `SessionWork.finished`: `src/session-flow/finished-sessions.ts:223`, `:358`.

**Transcript, skills and pins** (`:80-130`, `:340-440`)
- `judgedTranscript` (`:85-101`) returns `{ body, gaps }`. The body is the session's transcript, then each subagent under a `## Subagent (depth N)` heading (`:97`), with `, not finished` added when it did not finish. Subagents that were not read add the gap `subagents_unread` (`:94`). A subagent with an unknown start adds `subagent_boundary_unknown` (`:96`).
- `capturedTeamSkillsAt` (`:107-119`) maps a message time to the team skills of the latest capture at or before it (`:115`). A message with no time takes the one set of skills all captures agree on, else none (`:109`, `:114`).
- `firstPrompt` (`:122-127`) is the first typed text, with whitespace collapsed, cut at 200 characters and an ellipsis.
- `sessionScorers` (`:354-367`) keeps the pinned scorers whose definition sets `sessions: true` (`:361`). A scorer in a non-shared namespace directory carries that directory as `namespace` (`:359`, `:366`).
- `questionSession` (`:370-372`) returns captures only for a session subject, read through `SessionCaptures.read` (`:371`).
- `pinsOf` (`:383-399`) pins named scorers with `pinScorers` (`:385`). A generated question is pinned through `GeneratedQuestions.questionOf` (`:392`, `:394`). Its failure reason goes to `unpinned` (`:395`). A name with neither a pin nor a question is left out.
- `selectedAs` (`:407-424`) rebuilds the scope a capture's selection had. It returns undefined when the workspace children fingerprint differs (`:410`), and otherwise copies the captured roles, projects, subscribed tags and excluded skills (`:412-419`).
- `sessionNamespaces` (`:431-...`) keeps the namespaces active for every capture. With no capture the set starts empty (`:432`), so only root and shared scorers judge such a session (doc comment `:428-429`).
- `usedSkills` is imported from `../skill-use.js` (`:26`) and called in `read` with the team-skill lookup (`:188`).
- **What it reports:** `usedSkills(tool, found, teamSkillsAt)` returns the sorted team skill names that the session and its subagents loaded (src/skill-use.ts:469-491). It reads each message's skill candidates, skipping the calls whose result is an error. A candidate counts only when `recordedTeamSkills` credits it against the skills delivered at that message's time (src/skill-use.ts:452-462).

## src/session-flow/session-evidence.ts

Collects the evidence a workflow step left in its attempt's `out/` directory, for the team archive to keep beside the session (`src/session-flow/session-evidence.ts:1-4`). Exports `SessionEvidence = { collect }` (`:165`) and `ArchivedEvidenceSchema` (`:40`).

**Caps** (`:62-71`)
- `FILES_MAX = 100` files per step.
- `FILE_MAX_BYTES = 1 MiB` per text file.
- `STEP_MAX_BYTES = 10 MiB` per step.
- `TEXT_READ_MAX_BYTES = 64 MiB`: a larger file is listed, not read (`:149`).

**Kinds** (`:32-37`)
- `text`: masked content with a `cut` flag. Extensions are `.txt .log .json .jsonl .md .html .xml .csv .yaml .yml` (`:15-18`).
- `listed`: name, type, size and sha256 only (`:36`). Media types come from `LISTED_TYPES`, default `application/octet-stream` (`:21-24`, `:158`).

**Path rule** (`:27-30`): paths must be `/`-separated, with no `\`, and no empty, `.` or `..` segment. A file whose masked name fails the rule is dropped with a warning (`:130-137`).

**Collect** (`collect`, `:119-163`)
- Walks `dir` in sorted order (`:47-59`). A missing directory gives no files (`:122-127`). Other errors are rethrown (`:125`).
- `leaveOut` skips named files such as the attempt result file (`:130`).
- Returns `undefined` when no file remains (`:139`).
- Text is masked with `mask(text)`, then cut with `cutAt` (`:151-152`). `cutAt` backs off to a UTF-8 boundary (`:80-90`). The cut line names the 1 MiB and 10 MiB caps (`:89`).
- Non-UTF-8 text is listed, not kept (`:93-99`, `:149`).
- `leftOut` counts files past 100 (`:162`).
- The result is parsed with `ArchivedEvidenceSchema.parse` (`:162`).

**Throws:** `collect` rethrows non-`ENOENT` directory errors (`:125`), any error from `mask` (`:116-117`), and the final parse failure (`:162`). `src/session-flow/archive.ts:237-240` catches these and archives the session with `evidence: 'none'`.

**State:** none written. It reads `out/` and hashes files (`sha256Of`, `:101-112`).

**Callers:** `SessionEvidence.collect` at `src/session-flow/archive.ts:234` (Read verified).

## src/session-flow/sync.ts

The team session archive engine: the on-disk layout under the team repo's `sessions/`, the per-repo index, the locks around writes, and the git commit, push and pull of the archive (`src/session-flow/sync.ts:1-1988`). Main exports: `SyncManager` (`:734`), `withSessionPublicationLock` (`:676`), `withSessionIndexLock` (`:706`), `getRepoIdentity` (`:176`), `canonicalizeRemote` (`:221`), `defaultSyncMeta` (`:451`), `archivedCwd` (`:68`).

Read in this pass, by range: header `:1-32`, `:68-79`, `:176-197`, `:266-268`, `:340-348`, `:353-357`, `:393-396`, `:449-452`, `:498-501`, `:578-611`, `:632-657`, `:664-800`, `:966-986`, `:1176-1240`, `:1280-1283`, `:1301-1322`, `:1362-1373`, `:1438-1441`, `:1770-1774`, `:1797-1822`, `:1854-1857`, `:1900-1930`, `:1966-1971`. A second pass read `:284-290`, `:804-882`, `:884-967`, `:1064-1090`, `:1112-1116`, `:1188-1196` and `:1525-1730`. A third pass read `:1323-1988` (the rest of the file's tail: `loadSession` body, `loadEvidence`, `findAuthor`, listing, git commit, push, pull and status). A fourth pass read the ranges no earlier section had cited: `:33-283`, `:291-339`, `:349-352`, `:358-448`, `:453-577`, `:612-631`, `:658-663`, `:801-803`, `:883`, `:987-1063`, `:1091-1111`, `:1112-1116`, `:1117-1175`, `:1241-1279` and `:1284-1300`. Their facts are in "Names, paths and index shapes" below. With the earlier passes, every line of `sync.ts` has been read with the Read or `awk` tool.

**Layout** (header `:6-21`): `sessions/repos/<encoded identity>/<author>/<platform>_<slug>_<YYYYMMDD>.jsonl`, with `.meta.json` and `.evidence.json`. `_index.json` sits in each repo directory. Sessions from a non-git directory go to `sessions/_unattributed/`.
- `sessionPaths` returns the three file paths (`:977-985`). `indexPath` is `<repo dir>/_index.json` (`:969-970`).
- `generateSessionName` returns `{platform}_{slug(title)}_{YYYYMMDD}` (`:344-347`).

**Percent-named and unattributed archives**
- A session with no repo identity is archived under `sessions/_unattributed/` (`:811-812`). A repo directory resolves to its `encodeRepoIdentity` name, and falls back to the `%XX` name only when the new one is absent (`:810-819`). `percentEncodedRepoDirName` encodes every character outside `[A-Za-z0-9._-]` with `encodeURIComponent` (`:284-290`).
- `moveRepoDirToCurrentName` (`:829-882`, called by `saveSessionLocked` at `:1194`) renames a `%XX` directory to the current name in its own commit, `sessions: move <from> to <to>` (`:864`). It does nothing while either directory holds a local change to a tracked file (`:843`). A failed commit resets the paths and restores them from `HEAD` (`:866-880`).
- When both names exist, `foldPercentRepoDir` (`:890-967`) moves the committed sessions of the old directory into the current one. A session already held there (same platform, author and source session id, `:933`) keeps its name, and the folded copy replaces it only when its `sync.pushedAt` is later; otherwise the folded copy is deleted (`:945-948`). An unreadable meta skips that session (`:928-929`). The old `_index.json` and directory are removed when no file remains (`:959-962`), and the index is rebuilt (`:963`).

**Repo identity**
- `getRepoIdentity(cwd)` runs `git remote get-url origin` with a 3 s timeout (`:178-182`). It returns `null` on an error or empty URL (`:185-189`).
- `canonicalizeRemote` normalizes the URL (`:221`). `encodeRepoIdentity` maps the identity to a directory name (`:268`).

**Archived working directory**: `archivedCwd(cwd)` returns the cwd relative to its session root, `.` for the root, or `''` outside it (`:68-79`).

**Locks** (`:665-724`)
- `INDEX_LOCK_ATTEMPTS = 100`, `INDEX_LOCK_RETRY_MS = 100` (`:667-668`), about 10 s. Exhausting them returns `{ status: 'busy', lockPath }` (`:685`, `:715`).
- Publication lock file: `<teamai home>/locks/session-publish-<16 hex>.lock`, keyed by the real path of the repo root (`:681-682`).
- Index lock file: `<teamai home>/locks/sessions-<16 hex>.lock`, keyed by the real path of `sessions/` (`:711-712`).
- `writeArchive` wraps every `SyncManager` write in the index lock (`:735-739`).

**Write API** (`SyncManager`, `:734-800`)
- `saveSession(session, meta, { pathsRewritten, evidence })` (`:747-764`). It converts `origin.cwd` through `archivedCwd` before the lock (`:748`). With `pathsRewritten` it reads `publishedPathRoots` (`:755`).
- `evidence`: a value writes `.evidence.json`; `'none'` removes it; absent keeps the old one (`:744-745`, `:1211-1218`).
- `rebuildIndex`, `rebuildAllIndexes`, `commitRebuiltIndexes`, `deleteSession` (`:766-780`).
- `writtenFiles()` returns the paths this manager wrote, which `gitCommit` stages (`:785-797`).
- `guardWrite` calls `assertNoSymlinkedAncestors` (`:800-801`). That helper throws `Refusing to write outside the archive root` (`:644`) or `Refusing to write through a symlinked archive path` (`:654`). The reason is the link risk described at `:635-638`.

**Save transaction** (`saveSessionLocked`, `:1191-...`)
- Name choice: reuse the existing name for the same origin session id and author (`:1204-1206`). A session first pushed under a title that spelled a local path is renamed once its paths are rewritten (`:1205-1206`).
- Sets `meta.sync.pushedAt` to the current time (`:1226`).
- Each file is written as `<file>.<token>.tmp`, then installed. A replaced file is kept as `<file>.<token>.bak` (`:1229-1235`). Temp files are created with `flag: 'wx'` (`:1240`).
- A failed rollback throws an `AggregateError` naming the kept backups (`:1282`).

**Read API**
- `loadSession(repoIdentity, sessionName, author?)` (`:1301-...`). Names that are not a plain file name throw `Invalid session name` (`:1308-1310`). A missing jsonl or meta throws `Session file not found` or `Meta file not found` (`:1315-1321`).
- `loadEvidence` returns `undefined` when there is no evidence file (`:1369`). A file that fails the schema throws `Evidence file ... does not hold evidence teamai archived` (`:1370-1372`).
- `findArchived(repoIdentity, origin)` finds an index entry (`:1178`).
- `loadSession` reads the meta through `readSyncMeta` and the `.jsonl` through `readRegularFileSync`, then parses one `messageFromDict(parseJson(line))` per non-blank line (`:1324-1332`). The title is `meta.origin.title`, else the title parsed from the file name by `extractTitleFromSessionName` (`:1337`, `:1419-1429`): split on `_`, drop the platform and date segments, turn `-` into spaces; a name with fewer than three segments is used whole. `updatedAt` is set to now (`:1345`). The result carries `metadata.untrusted = true` (`:1354`), because image blocks in an archive may name absolute `filePath` values. Adapters must not read those files (`:1349-1353`).
- `loadEvidence` (`:1365-1375`) throws `Invalid session name` for a name that is not a plain file name or is `.` or `..` (`:1366`). It resolves the author through `findAuthor` when none is given (`:1367`). A missing evidence file returns `undefined` (`:1369`). A file that fails `ArchivedEvidenceSchema` throws (`:1370-1372`). Caller: `src/session-flow/scoring.ts:171`.
- `findAuthor` (`:1378-1417`) throws `Repo directory not found` when the repo directory is missing (`:1381`). It scans the author directories, skipping index files (`:1385`) and any entry that is not a real directory, including symlinks (`:1389-1397`). It matches an author whose directory holds `<sessionName>.jsonl` (`:1399`). Zero matches throw `Session <name> not found (searched all author directories)` (`:1404-1406`). Two or more throw an ambiguity error that names the authors and asks for `--author` (`:1410-1414`).
- `listSessions` returns the index entries, filtered by author when one is given (`:1440-1449`).
- `listAllSessions` reads each repo's `_index.json` as stored, `_unattributed` included (`:1452-1456`). Caller: `src/dashboard/scorers.ts:137`.
- `listRepos` returns `[]` when `repos/` is missing (`:1464`). It lists directories only (`:1466-1468`).
- `listAllRepoIdentities` (`:1480-1528`) reads each repo directory's `_index.json` through `IndexIdentitySchema` and keeps its `repoIdentity`. A directory with no index, no identity, or an unparsable index is skipped without a message (`:1488-1498`). `_unattributed` is returned as `null` when its `_index.json` exists or it holds an author directory (`:1503-1525`). Callers: `src/session-flow/session-cmd.ts:812` and `:986`.

**Delete and index rebuild**
- `deleteSession` runs `deleteSessionLocked` (`:1530-1544`). It finds the author when none is given (`:1531`), refuses symlinked ancestors (`:1535`), unlinks the `.jsonl`, `.meta.json` and `.evidence.json` that exist (`:1537-1541`), and removes the index entry (`:1543`).
- `rebuildIndexLocked` (`:1555-1653`) returns `0` when the directory is missing (`:1558`). It skips symlinked author directories (`:1567`) and any `.meta.json` it cannot read, without a message (`:1601-1603`). The message count is the number of non-blank lines in the `.jsonl` (`:1578-1580`). The author comes from `meta.origin.author`, with the directory name as fallback (`:1587`). Entry order and `updatedAt` come from the current `_index.json` (`:1607-1626`). The file is rewritten only when its session list changed (`:1628-1650`).
- Callers: `rebuildIndex` (`:767`), `rebuildAllIndexes` (`:770-771`), `readIndexForWrite` when the index is missing or corrupt (`:1074`, `:1087`), `foldPercentRepoDir` (`:963`) and `commitRebuiltIndexesLocked` (`:1931`).
- `rebuildAllIndexesLocked` (`:1662-1727`) visits each `repos/` directory once per identity. A directory whose name differs from the current encoding is renamed to it (`:1701`). If the current name already exists, it logs a warning and leaves both in place (`:1695-1698`). `_unattributed` is included when it exists (`:1716-1718`). It returns repo and session counts (`:1726`). `pull --all` calls it (`src/session-flow/session-cmd.ts:708`).

**Git operations**
- `gitCommit(message)` returns `GitCommitResult` (`:1772`, type at `:593-596`).
- `gitPush(remote='origin', branch?)` (`:1797-1822`). A `HEAD` ref throws `Refusing to push without an explicit branch refspec` (`:1800-1802`). On a push error it retries only when `isBehindRemote` says the remote is ahead (`:1806-1812`). It then runs `gitPull` and pushes again (`:1814-1819`). A `stopped` pull throws (`:1816`).
- `gitPull(remote='origin', branch?)` (`:1856-...`) runs `git pull --no-rebase --ff --no-edit` with autostash off (`:1902-1904`). A conflict only in session indexes returns `indexes-conflicted` (`:1911-1913`). Any other conflict aborts the merge (`:1914`) and returns `stopped` with a reason (`:1921-1924`).
- `commitRebuiltIndexesLocked` finishes a merge left on `indexes-conflicted` (`:1928-1929`).
- `getSyncStatus` returns `uncommitted`, `ahead`, `behind` (`:1969-1971`, `SyncStatus` at `:580-584`). `uncommitted` counts `status --porcelain` lines (`:1970-1971`). `ahead` and `behind` come from `rev-list --left-right --count HEAD...@{upstream}` (`:1975`). The call does not throw, so a branch with no upstream reports `0` and `0` (`:1977-1984`).
- `runGit` (`:1747-1762`) runs `git` in `repoRoot` with a 30 s timeout (`:1749-1752`) and `LANGUAGE=en` so the CLI's English output can quote git (`:1754-1755`). With `check = false` a failure returns `''` (`:1758-1760`).
- `gitCommit` (`:1772-1795`) stages the paths this run wrote, or `sessions/` when it wrote none (`:1776-1777`). A scope with nothing staged returns `no-changes` (`:1779-1782`). The commit is limited to the same pathspec (`:1784-1787`), so other staged files are not committed. A failed commit returns `failed` with the first line of the message (`:1789-1791`). Success returns `committed` with `git rev-parse HEAD` (`:1794`).
- `gitPull` stops before pulling in three cases: a rebase in progress (`:1857-1858`), a merge in progress with no unmerged paths (`:1864-1869`), and a merge in progress with non-index conflicts (`:1872-1881`). Unmerged paths with no merge in progress also stop it (`:1887-1891`). A merge in progress whose conflicts are only index files returns `indexes-conflicted` with `pending: true` (`:1884`). After the pull, an error re-reads the unmerged paths and rethrows when there are none (`:1908-1910`). Index-only conflicts return `indexes-conflicted` (`:1913`). Any other conflict runs `merge --abort` (`:1914`) and returns `stopped` (`:1921-1924`).
- `isBehindRemote` (`:1825-1836`) fetches the ref (`:1827`). A fetch error returns `false` (`:1828-1829`). Otherwise it asks git whether `FETCH_HEAD` is an ancestor of `HEAD` (`:1832`) and returns `true` only on a definite `no` (`:1835`).
- `askGit` (`:1839-1848`) runs `spawnSync` git in `repoRoot` with the 30 s timeout (`:1840`). A git that never started (no pid) becomes `unstartedGit`, and one killed by a signal becomes `stoppedGit` (`:1843-1845`). Otherwise it returns the code, stdout and stderr (`:1847`).
- `commitRebuiltIndexesLocked` (`:1929-1936`) rebuilds each conflicted index in its own directory (`:1931`), stages it (`:1932`), then commits with `--no-edit` (`:1935`).
- `conflictedIndexIdentity` (`:1939-1953`) reads the identity from stage 2, then stage 3, with `git show :<stage>:./<index>` (`:1942`). A stage that is missing or unparsable is skipped (`:1945-1947`). Otherwise `_unattributed` gives `null`, and any other directory name is decoded from the legacy encoding (`:1950-1952`).
- `identityOfRepoDir` (`:1730-1741`) returns the index's `repoIdentity`, or `null` when there is no index, the index does not parse, or no identity is set. Caller: `rebuildAllIndexesLocked` (`:1679`).
- `gitPathExists` (`:1955-1957`) resolves `git rev-parse --git-path <name>` against `repoRoot`. `unmergedPaths` (`:1960-1967`) lists conflicted paths with `diff --name-only -z --diff-filter=U` (`:1961`), then strips the cwd prefix from them (`:1964-1966`).

**Names, paths and index shapes (fourth pass)**
- Imports (`:33-48`) show the locks come from `../update.js` (`acquireLock`, `releaseLock`, `:38`), the git anchors from `resolveAnchors` (`:39`), and the teamai home from `getTeamaiHomeDir` (`:37`).
- `sessionRoot(cwd, projectRoot?)` (`:82-105`) returns nothing for an `md5:` placeholder or a relative cwd (`:83`). Without anchors or a `projectRoot` it detects the project config, walking up until one has a `projectRoot` (`:87-98`). The root is `anchors.workspaceRoot`, else `projectRoot`, else the config's (`:100`), resolved through `realpath` (`:104`).
- `publishedPathRoots(cwd)` (`:111-139`) lists the directories a published session must not name: the repo root and the spelling the cwd was written with (`:130-134`), the home directory, the temp directories, and `/tmp/claude-<uid>` and `/private/tmp/claude-<uid>` (`:117-119`). `/private` is stripped from `/tmp`, `/var` and `/etc` spellings (`:112-114`). Without a root, the cwd itself is the only workdir, with `archived: ''` (`:121-125`). With a root, a written path outside the repo keeps a `workdir.archived` relative path, `.` for the root (`:136-138`).
- `getGitAuthor(cwd?)` (`:145-164`) reads `git config user.name`, then `user.email`, with a 3 s timeout (`:146-153`). Errors are swallowed (`:158-160`). It returns `unknown` when neither is set (`:163`).
- `repoIdentitiesOf(url, cwd?)` (`:197-209`) returns the canonical form of the URL as written, plus the form `git ls-remote --get-url` rewrites it to (`:201-203`), deduplicated (`:208`). A failed `ls-remote` keeps only the URL as written (`:204-206`). Callers: `src/session-flow/session-cmd.ts:236`.
- `canonicalizeRemote` (`:221-251`) drops a `.git` suffix (`:222`) and the scheme (`:224`). It drops userinfo even when the password contains a `/` (`:228-234`), which keeps tokens out of metadata and indexes. It turns the scp colon into `/` (`:236`), and lowercases only the host (`:242-248`), because hosts are case-insensitive and paths are not.
- `encodeRepoIdentity` (`:268-281`) keeps `[A-Za-z0-9._-]` and writes every other UTF-8 byte as `~XX` in uppercase hex (`:272-277`). The escape is `~` rather than `%`, because GitHub and GitLab decode a path once and a `%2F` directory name 404ed (`:262-264`).
- `percentEncodedRepoDirName` (`:284-292`) is the previous `encodeURIComponent` name. It is still read, and the next save moves it (`:283`). `decodeRepoIdentity` (`:295-304`) maps `~` back to `%` when the name has no `%` (`:298`). A malformed escape returns the raw string (`:299-303`).
- `decodeLegacyRepoDirName` (`:628-630`) decodes a `%` or `~` name, else maps `_` to `/`. It is the fallback when an index is missing (`:624-627`).
- `isSessionIndexPath` (`:612-618`) is true only for `sessions/_unattributed/_index.json` and `sessions/repos/<dir>/_index.json`.
- `sanitizePathSegment` (`:317-330`) replaces `<>:"|?*` and control characters with `_` (`:323`), then `/` and `\` (`:324`), dot-only names (`:325`) and trailing dots or spaces (`:326`). An empty result is `unknown` (`:329`). `isIndexFileName` (`:313-315`) matches `_index.json` only.
- `slugify(title, maxLength = 50)` (`:335-339`) turns runs of non-alphanumeric characters (CJK kept) into `-`, trims the ends, truncates to 50 characters, and falls back to `untitled` (`:338`).
- `SessionSyncMeta` (`:359-389`): `origin` (`:360-369`, with `title` persisted verbatim), `migration` (`:370-376`), `sync` with `version` and `pushedAt` (`:377-380`), `status` (`:381`), and optional `agent` (`:386`) and `commits` (`:388`). `SessionSyncMetaSchema` (`:391-416`) passes unknown keys through. `commits` is parsed with `.optional().catch(undefined)` (`:397`), so an invalid value reads as absent. `SyncPushedAtSchema` (`:419`) reads only `sync.pushedAt`, which the fold compares.
- `readSyncMeta` (`:422-431`) parses the file, drops `agent` and `commits`, and adds back only the values that parsed.
- `teamRevisionOf` (`:434-436`) copies `agent.team.revision` into the index entry. `commitsOf` (`:439-441`) copies `commits`.
- `defaultSyncMeta(partial, createdAt?)` (`:465-494`): `origin.createdAt` is the given value or now (`:472`). `migration` starts at `fidelityScore` 1.0 with no degradations (`:475-481`). `sync` starts at version 1 with `pushedAt` null (`:482-485`). `status` is `active` (`:486`). `agent` and `commits` are set only when given (`:489-491`).
- `IndexEntry` (`:500-523`): `sessionId` is optional. The push dedup key is `sessionId` plus `author`, and an index without the field falls back to the old name-conflict rule (`:514-516`). `teamRevision` (`:520`) and `commits` (`:522`) are optional.
- `RepoIndex` (`:525-530`). `IndexEntrySchema` (`:536-550`) defaults every field to empty, so an older or hand-edited entry reads (`:533-534`). `RepoIndexSchema` (`:553-558`) defaults `version` to 1 and `sessions` to `[]`. `IndexIdentitySchema` (`:561`) reads `repoIdentity` alone. `KnownSessionsSchema` (`:564-569`) keeps `sessionName`, `author` and `updatedAt` so a rebuild keeps the order (`:563`). `IndexRebuildCount` (`:574-577`) is `{ repos, sessions }`.
- `readIndexFile` (`:995-1008`) returns the parsed index. A missing file returns an empty index without a warning (`:997`, `:1007`). A corrupt file warns twice (`:1003-1004`) and also returns an empty index (`:1007`).
- `writeIndex` (`:1016-1055`) runs `guardWrite` before `mkdir` (`:1021-1022`). If the file already holds the same sessions it is left alone (`:1028-1033`), so `updatedAt` does not change without a change. Otherwise it sets `updatedAt` (`:1037`), writes `_index.json.<pid>.tmp`, and renames it into place (`:1041-1045`). The temp file is removed on error (`:1047-1053`).
- `readIndexForWrite` (`:1064-1097`) rebuilds a missing index when its repo directory exists (`:1067-1074`), and rebuilds a corrupt one (`:1086-1087`). If the index is still unreadable after the rebuild, it throws `corrupted session index at <path>` (`:1089-1095`).
- `upsertIndexEntry` (`:1099-1110`) keys an entry by `sessionName:author` (`:1100`), replaces a match or appends (`:1101-1107`), and writes (`:1109`). `removeIndexEntry` (`:1112-1119`) reads with the write-path read and filters out the matching `sessionName` and `author` (`:1115-1117`).
- `resolveNameConflict` (`:1130-1140`) returns the base name when none of its files exists (`:1131-1133`). Otherwise it returns the first `<base>_<n>` with none of its files, so an orphaned evidence or meta file also takes the name (`:1126-1129`).
- `findByOriginSessionId` (`:1152-1172`) reads through `readIndexForWrite` (`:1161`), so a corrupt index is repaired before the dedup lookup. It matches `sessionId`, then `author` if given, then `platform` if given (`:1163-1171`). The platform is in the key, so a session migrated to another platform does not replace the first archive (`:1167-1169`).
- The save install (`:1241-1251`): each existing file is renamed to its backup (`:1243-1246`), and a staged file with content is renamed into place (`:1248-1250`). A retired name is removed from the index first (`:1253`). The index entry is then upserted with `sessionId` from `meta.origin` (`:1254-1268`), with `teamRevision` and `commits` (`:1266-1267`).
- On failure (`:1270-1285`), installed files are unlinked and backups restored in reverse order (`:1273-1277`). Rollback errors are collected (`:1278`) and the original error is rethrown (`:1285`). The `finally` block removes the temp files (`:1288`), and deletes a backup only when the save committed (`:1291`). The return value is the `.jsonl` path relative to the repo root (`:1295`).
- `assertNoSymlinkedAncestors` (`:644-663`) throws only for a refusal, and returns quietly when a component does not exist yet (`:656-660`). `guardWrite` (`:800-803`) runs it and records the written path relative to the repo root (`:801-802`).

**Result types:** `ArchiveWriteResult` is `written` or `busy` (`:671-673`). `PullResult` (`:604-607`). `PushResult` (`:610`).

**Metadata:** `SessionSyncMetaSchema` is a `looseObject` (`:395-396`). `SessionCommitsSchema` holds `start` and `end` commit states (`:355`). `defaultSyncMeta` builds the default metadata (`:451`). `IndexEntry` is at `:500`.

**State:**
- Writes under `<repo>/sessions/` (the team repo or `teamai-reports`).
- Lock files under `<teamai home>/locks/`.
- Git commands: `add`, `commit`, `push`, `pull`, `merge --abort` (`:1807`, `:1819`, `:1904`, `:1914`).

**Callers**
- `SyncManager`: `src/session-flow/archive.ts:68` and `:79`, `src/session-flow/scoring.ts:140`, `src/session-flow/session-cmd-shared.ts:325` and `:385-398`.
- `getRepoIdentity`: `src/session-flow/archive.ts:67`, `src/session-flow/scoring.ts:126`.
- `withSessionIndexLock`: called by the `SyncManager` write path (`src/session-flow/sync.ts:736`). No other caller outside `sync.ts` (grep).
- `withSessionPublicationLock`: `src/session-flow/session-cmd.ts:603`, `:735`, `:761` and `src/session-flow/session-migrate-cmd.ts:600` (grep).

## src/session-flow/task-candidates.ts

Weighs finished sessions as candidates for a benchmark suite. It works out each session's start and solution commits, its change size, and why it is left out (`src/session-flow/task-candidates.ts:1-194`). Exports `TaskCandidates = { parseSizes, suiteIn, weigh, leftOutLine }` (`:194`) and `LEFT_OUT` (`:64`).

- **Sizes** (`parseSizes`, `:31-46`). The text is `S=<lines>,<files> M=... L=...`. Each of S, M and L appears once (`:39`). Any other form returns `invalid_arguments` with the example `S=40,3 M=200,10 L=800,30` (`:26`, `:32`). `SIZE_PART` is `^(S|M|L)=(\d+),(\d+)$` (`:28`).
- **Size of a change** (`sizeOf`, `:49-51`): the smallest of S, M and L whose line and file limits both fit, else `XL`.
- **Suite lookup** (`suiteIn`, `:54-61`): matches a cached suite by its directory through `listCachedSuites`. A miss returns `suite_not_found` (`:60`).
- **Left-out reasons** (`LEFT_OUT`, `:64-73`): `unrecorded`, `noStart`, `noEnd`, `dirtyStart`, `dirtyEnd`, `noCommit`, `taken`, `unreachable`.
- **Commit pair** (`recordedPair`, `:113-128`): each reason is checked in order (`:114`, `:117`, `:119`, `:121`, `:123`, `:125`).
- **Change size** (`changeOf`, `:102-110`): `git diff --numstat --no-renames start solution` in the commit cache (`:103`). A binary row counts as a file with no lines (`:107`). A non-zero exit returns `undefined` (`:105`).
- **Weighing** (`weigh`, `:140-184`):
  - Commits are checked with `firstUnreachable` (`:163`), defined in `src/workflow/place/clone.ts:139`.
  - `taken` checks whether a task of the suite already names the solution commit or the same session and platform (`:131-134`, `:157-160`).
  - The commit cache is `commitCacheOf(config, suite.repo)` (`:141`), defined in `src/workflow/place/clone.ts:131`.
- **Failures:** `parseSizes` and `suiteIn` return a `Refusal` value (`:15`). `weigh` counts reasons instead of throwing.
- **State:** none written here. It reads the cached suite and commit cache, and runs `git diff` and fetches through `firstUnreachable`.
- **Callers:** `TaskCandidates.parseSizes` and `suiteIn`: `src/session-flow/finished-sessions.ts:210` and `:250`, `src/session-flow/session-cmd.ts:227` and `:233`. `weigh`: `src/session-flow/finished-sessions.ts:254` (Read verified).

## src/session-flow/scrub.ts

Redacts a session before it leaves the machine: secret-looking values, this machine's paths, and image paths (`src/session-flow/scrub.ts:1-352`). Exports `ScrubResult` (`:29`), `LocalPathRoots` (`:41`), `titleSpellsLocalPath` (`:272`), `textScrubber` (`:290`) and `scrubSession` (`:314`).

- **Result:** `ScrubResult = { session, redactedCount }` (`:29-33`). `redactedCount` counts each replacement.
- **Marker:** replacements read `<REDACTED:...>` (`REDACTED_MARKER`, `:35`).
- **Local path roots** (`LocalPathRoots`, `:37-44`): `repo`, `home`, `tmp`, and the session's workdir, each in every spelling. The root matcher requires whole path segments (`:62-74`). Before a root only an ASCII name character counts (`:65`).
- **`scrubSession(session, { dropImagePaths, secrets, localPaths })`** (`:314-352`):
  - `dropImagePaths` defaults to `true` (`:318`). `src/session-flow/agent-session.ts:518` passes `false` for a local copy.
  - Each block goes through `scrubBlock` (`:325-327`). Message metadata is rewritten only with `localPaths` (`:334`).
  - The title is masked, with the cut checked first (`:345`), then local paths are rewritten (`:346`).
  - Returns a new session, not a mutated input (`:348-351`).
- **`textScrubber(cwd, opts)`** (`:290-294`) returns `rewrite(mask(text))`.
- **Secrets:** the given `secrets` join the environment-derived ones (`:307-308`, `:319`). Callers supply `knownSecrets(config)`: `src/session-flow/archive.ts:169`, `src/session-flow/session-work.ts:543`.
- **Failures:** the functions do not throw on content. Errors from `mask` propagate.
- **Config and state:** none. `localPaths` comes from `publishedPathRoots` (`src/session-flow/sync.ts:111`).
- **Callers:** `scrubSession`: `src/session-flow/agent-session.ts:471` and `:474`, `src/session-flow/scoring.ts:166`. `textScrubber`: `src/session-flow/archive.ts:234`.

## src/session-flow/search.ts

In-memory BM25 search over sessions the caller has already loaded (`src/session-flow/search.ts:1-303`). Exports `SearchHit` (`:18`), `tokenize` (`:39`), `LoadedSession` (`:189`) and `SessionSearchEngine` (`:200`).

- **Input:** `LoadedSession = { sessionName, author, session }` (`:189-193`). The caller reads sessions from disk (`src/session-flow/session-cmd.ts:978-993`), so this module reads nothing.
- **Tokenizing:** `tokenize` lowercases and splits text into words (`:39-...`).
- **Search** (`SessionSearchEngine.search`, `:208-302`):
  - An empty query or no tokens returns `[]` (`:215-219`). No sessions returns `[]` (`:221`).
  - Three BM25 fields: title, body and tool output (`:249-251`).
  - Score is `body + TITLE_WEIGHT x title + TOOL_OUTPUT_WEIGHT x tool output` (`:253-255`), with `TITLE_WEIGHT = 3` (`:195`) and `TOOL_OUTPUT_WEIGHT = 0.1` (`:198`).
  - BM25 defaults are `k1 = 1.5`, `b = 0.75` (`:127-128`).
  - Time decay: `timeDecay(createdAt, halfLifeDays = 30)` (`:102-112`). The final score is `raw x (0.7 + 0.3 x decay)` when `enableDecay` is on (`:213`, `:266-267`).
  - Scores of 0 or less are dropped (`:263`). Results sort by score and are cut to `limit`, default 20 (`:213`, `:299-301`).
  - Each hit lists up to 3 messages whose text contains the lowercased query (`:281`).
- **Failures:** none. Empty inputs return empty results.
- **State:** none.
- **Callers:** `src/session-flow/session-cmd.ts:998` (`new SessionSearchEngine()`, Read verified at the `search` command, `:964-998`).

## src/session-flow/migrate.ts

Migration helpers for `teamai session migrate`: the fidelity report, thinking-block degradation, the target workspace choice and the preview (`src/session-flow/migrate.ts:1-207`). Exports `fidelityFromSession` (`:32`), `degradeThinkingBlocks` (`:129`), `resolveTargetCwd` (`:178`), `previewMigration` (`:191`), and re-exports `getAdapter`, `listAvailablePlatforms`, `listInstalledPlatforms` (`:207`).

- **Fidelity** (`fidelityFromSession`, `:32-...`): counts blocks as preserved, degraded or lost against the target's facts. `thinking` defaults to `true` and `images` to `false` (`:48-49`). Native tools come from the facts (`:50`). The report has `score`, `mode: 'A'`, counts and the lists `losses`, `degradations`, `warnings`, `platformSpecificLosses` (`:18-30`).
- **Thinking degradation** (`degradeThinkingBlocks`, `:129-145`): when the target does not support thinking, each `thinking` block becomes a `text` block wrapped in `<thinking>` tags (`:130`, `:137-138`).
- **Target workspace** (`resolveTargetCwd`, `:178-188`): explicit value first, then the source session's cwd when usable, then the fallback (`:183-187`). `isUsableCwd` needs a leading `/` or a Windows drive path, which rejects `md5:<hash>` placeholders (`:163-168`).
- **Preview** (`previewMigration`, `:191-205`): returns the platforms, id, title, cwd, message count and fidelity. It writes nothing.
- **Failures:** none thrown. `resolveTargetCwd` returns `undefined` when nothing usable exists (`:187-188`).
- **State:** none.
- **Callers:** `previewMigration`: `src/session-flow/session-migrate-cmd.ts:382`. `degradeThinkingBlocks`: `src/session-flow/agent-session.ts:523`, `src/session-flow/archive.ts:105`. `fidelityFromSession`: `src/session-flow/agent-session.ts:520`. `resolveTargetCwd`: `src/session-flow/session-migrate-cmd.ts:423`.

## src/session-flow/session-cmd.ts

The `teamai session` command group. Exports `registerSessionFlowCommands` (`src/session-flow/session-cmd.ts:322`). Read in this pass: `:162-191`, `:282-297`, `:322-372`, `:366-425`, `:548-556`, `:677-702`, `:940-960`, `:964-993`, `:1026-1071`. A second pass read `list` (`:778-858`), `showSession` (`:261-310`), `resume` (`:877-938`) and `push --all` through `:530`. A third pass read `:512-676`, which covers the rest of `push --all`: `archiveInto` and the publication path. A fourth pass read the ranges no section had cited (`:1-74`, `:87-160`, `:192-260`, `:305-321`, `:373-429`, `:703-776`, `:859-876`, `:939-941`, `:961-963`, `:994-1025`, `:1072`). The facts are in "Other ranges (fourth pass)" below. Every line of `session-cmd.ts` has now been read.

**Subcommands**
- `platforms` (`:349`): prints each platform as installed or not, from `listInstalledPlatforms(await recordedToolRoots(undefined))` (`:352-353`).
- `push` (`:366`), `pull` (`:677`), `list` (`:778`), `show` (`:862`), `resume` (`:877`), `search` (`:964`), `rollback` (`:1026`).
- `migrate` is registered by `registerMigrationCommand(sessionCmd, isDryRun)` (`:362`).

**Shared wiring**
- A `preAction` hook loads the project or user config and the team config (`:340-345`).
- `--dry-run` comes from the root program (`:336-337`).
- EPIPE on stdout exits 0 (`:326-327`).

**Push** (`:366-...`)
- `--source` is required. Without it the command prints a usage line and calls `process.exit(1)` (`:380-384`).
- `--session` pushes one session to `teamai-reports` only. It is refused with `--all` or `--repo-root` (`:386-394`). Dry-run prints one line (`:396-400`).
- A successful push calls `SessionPublish.recordArchived` with the current time (`:405-411`). `busy` and `failed` set `process.exitCode = 1` (`:412-421`).
- `--limit` defaults to `5` (`:372`). `--scrub` rewrites local paths (`:375`).

**Pull** (`:677-...`)
- Resolves the archive root with `resolveRepoRoot` (`:684`). Dry-run prints the root and stops (`:686-690`).
- `pullInto` runs `pullArchive` on a `SyncManager` (`:693-695`). A failure prints `Error: <reason>` and returns `false` (`:697-700`).

**Push --all and the confirmation gate** (`:430-530`)
- Pushes the newest `--limit` sessions (default 5 when the value is not a positive integer, `:439-441`), or all of them with `--all`, sorted by `updatedAt` descending (`:442-443`). `--all` lists every workspace of the source platform (`:436`).
- Dry run prints `Dry-run: would archive ...` and stops, writing nothing (`:452-461`).
- With `--all` and more than 5 sessions, it needs `-y` or an interactive "yes". Without a terminal it prints a refusal and sets exit code 1 (`:465-471`). Any answer other than `y` or `yes` prints `Cancelled.` (`:481-487`).
- `confirmUnredactedArchive` (`:490`) returns `refused`, which sets exit code 1 (`:495-499`), or `declined`, which prints a hint to rerun with `--scrub` (`:503-505`).
- The commit message is `sync: push N session(s) from <source>`, with ` (all workspaces)` added under `--all` (`:512`).
- `archiveInto` (`:515-600`) saves each selected session. It reads the session with `AgentSession.find` using the scrub setting and the tool roots (`:525-528`). A failed read prints `✗ Not archived` and the batch continues (`:530-535`). The metadata takes its author from `authorForCwd`, its repo identity from `deriveArchiveIdentity`, and the capture facts from `SessionCaptures.archivedFacts` (`:545-555`). `saveSession` runs with `pathsRewritten` set from `--scrub` (`:563`). A `busy` write reports the lock and returns `undefined` (`:565-568`). A thrown save prints `Error:`, sets exit code 1 and returns `undefined` (`:570-575`). Unreadable sessions set exit code 1 once the batch ends (`:586-588`). With `--scrub` it prints the redacted count (`:591-592`). Without it, and with sessions saved, it warns that archived transcripts are team-readable (`:593-597`).
- Publication (`:602-669`) runs under `withSessionPublicationLock(repoRoot)` (`:603`). With a `teamai-reports` checkout, `archiveToReports` runs `archiveInto` and the commit (`:604-605`). Its status sets the output: `busy` and `failed` set exit code 1 (`:608-611`, `:623-626`), and `already-present` prints `No changes to push` (`:619-621`). Without a checkout, `gitCommit` runs through `runGitStep` (`:636-646`). On `committed`, `pushToRemote` runs. A failed push prints `committed locally but not pushed` and sets exit code 1 (`:648-656`). On `failed`, the output says the files are left staged and sets exit code 1 (`:659-663`). Otherwise it prints `No changes to push` (`:664-665`). A busy publication lock is reported at `:669`.

**List** (`:778-858`)
- `--finished` goes to `listFinished` (`:793-797`). `--suite` or `--sizes` goes to `listPushedCandidates` (`:799-803`).
- Otherwise reads the team archive with `resolveRepoRoot(..., { read: true })` (`:806`). Lists the current repo identity, or every identity with `--all` (`:810-812`), through `archivedSessions` (`:75`).
- Empty result prints `No team sessions found.` (`:816-818`). Footer prints the count (`:857`).

**Show** (`:861-873`, `showSession` `:261-304`)
- Refuses with `invalid_arguments` when `--author` or `--suite` is given without `--team-session` (`:262`, `:264`), when both `--team-session` and `--source` are given (`:266`), or when neither is given (`:272`). `refuseCommand` writes the error (JSON when `--json`), prints to stderr and sets exit code 1 (`:188-192`).
- Refuses with `not_initialized` when the directory has no teamai config (`:278`).
- With `--team-session`, `SessionWork.readPushed` reads the pushed session (`:285`). An id that differs from the argument is refused as `session_not_found` (`:289-291`). Prints `pushed.judged.body` (`:293`).
- With `--source`, `SessionWork.read` reads the local session (`:297`). A failure is refused as `session_not_found` (`:299-301`). Prints `read.judged.body` (`:303`).
- `printTranscript` writes `{"session","source","transcript"}` as JSON with `--json`, else the raw transcript (`:307-310`).

**Search** (`:964-...`)
- Resolves the archive with `read: true` (`:973`). `--limit` defaults to 10 (`:969`, `:975-976`).
- Loads sessions with `loadSession` and skips ones that throw (`:989-993`). Ranks them with `SessionSearchEngine` (`:998`).

**Rollback** (`:1026-1071`)
- Refuses an id that is not a single path segment (`:1032-1037`).
- Dry-run prints and stops (`:1040-1047`).
- Calls `adapter.deleteSession` (`:1053`). `false` prints `Session not found` (`:1064-1068`).

**Resume** (`:877-938`)
- Refuses a `--platform` with no writable adapter, through `noAdapter(..., 'write')`, and sets exit code 1 (`:887-891`).
- Looks the name up in the archive for the current repo identity, with `--author` as the filter (`:901-902`). `loadSession` errors print the message and an identity hint, then `process.exit(1)` (`:911-917`).
- Sets `session.cwd` to `--cwd` or the current directory (`:920-922`). Dry run prints one line and stops (`:924-930`).
- The copy goes through `writeCopyOnce`, which never overwrites an earlier restore (`:932-933`). A `failed` result sets exit code 1 (`:935-937`).
- After a copy it prints `resumeCommand(...)` (`:945`, `:959`).

**Other ranges (fourth pass)**
- Imports (`:21-69`) bring in `SyncManager`, `repoIdentitiesOf` and `withSessionPublicationLock` from `sync.ts` (`:34`), `pushSession` from `archive.ts` (`:40`), `isInteractive` (`:37`), `updateReports` (`:38`), `dashboardWorkspaces` (`:50`), and the shared helpers from `session-cmd-shared.ts` (`:51-69`).
- `archivedSessions` (`:72-98`) takes the resolved archive, an identity lookup and an optional author, as its call at `:237` shows. It reads the index entries of each identity from each archive, the legacy default-branch archive last (`:72-74`, `:87`). It keeps one entry per identity, session name and author (`:88-92`), so a session both archives hold appears once.
- `listPushSource(platform, cwd, all)` (`:108-144`) uses the plain `listSource` unless `--all` is set on `pi` (`:109`). For `pi` it adds the global list and the sessions of each project workspace whose `<root>/.pi/settings.json` has a non-empty `sessionDir` (`:101`, `:113-124`). An unreadable settings file is skipped silently (`:121-122`), and a failed scoped listing prints `Skipped` (`:129`). Sessions are deduplicated by resolved `filePath`, else by `sessionId` plus `cwd` (`:136-142`).
- `listFinished` (`:157-185`) refuses `--author` or `--repo-root` (`:160`), `--within` without `--all` (`:162`), and `--suite` or `--sizes` without `--all` (`:164`), each with `invalid_arguments`. With `--all` it calls `FinishedSessions.shareable` (`:168`) and prints candidates when the answer has `leftOut` (`:172`). Without `--all` it calls `FinishedSessions.list` (`:179`). `--json` prints `{"list"}` (`:173`, `:183`).
- `printShareable` (`:195-199`) prints one line per session, and `-` for an empty prompt (`:198`). An empty list prints one line (`:196`).
- `printCandidates` (`:205-218`) with `--json` prints `{list, leftOut}` (`:207`). Each line shows the first seven characters of the start and solution commits (`:214`). The `leftOutLine` text follows (`:215-217`).
- `listPushedCandidates` (`:225-248`) requires `--suite` (`:226`) and parses `--sizes` (`:227-229`). It refuses with `not_initialized` when teamai is not set up (`:230-232`). It resolves the suite with `TaskCandidates.suiteIn` (`:233`), reads the repo identities with `repoIdentitiesOf` (`:236`) and the archive entries (`:237`), and weighs them with `TaskCandidates.weigh` (`:239-241`). `printCandidates` prints the result (`:247`).
- `printFinished` (`:251-255`) prints `publish` or `-`, then the scorer names or `-`. An empty list prints one line (`:252`).
- `printTranscript` (`:307-310`) writes `{"session","source","transcript"}` with `--json`, else the raw transcript.
- `currentConfig(cwd)` (`:313-320`) returns `autoDetectInit(cwd).localConfig`, and `undefined` on any throw (`:316-319`).
- `pull` after the pull (`:703-729`): `--all` calls `rebuildAllIndexes` (`:708`) and prints the repo and session counts (`:717`). A busy lock is reported and the pull returns (`:710-713`). Without `--all` it rebuilds the current repo identity (`:719-720`) and prints the count (`:728`).
- `pull` publication (`:735-770`) runs under `withSessionPublicationLock(repoRoot)` (`:735`). With a `teamai-reports` checkout, the pull runs inside `updateReports` (`:740-744`). A busy result sets exit code 1 (`:746-750`), and so does a failed one (`:753-757`). With a `legacy` default-branch archive, that archive is pulled under its own lock (`:761`), and its busy or failed result is reported (`:763-766`). A busy outer lock is reported at `:772`, and a false pull result exits 1 (`:773`).
- `show` registration (`:859-873`) takes `<sessionId>` and the options `--source`, `--team-session`, `--author`, `--suite`, `--cwd` and `--json` (`:864-870`), then calls `showSession` (`:872`).
- `search` output (`:994-1025`) skips sessions that fail to load (`:994-995`). With no hits it prints `No results found.` (`:1002`). Each hit prints its name, author and date, with `unknown` when there is no `createdAt` (`:1011-1014`). The snippet is cut at 150 characters (`:1012-1013`). The score has two significant digits (`:1015-1016`). The footer gives the count (`:1021`).

**Shared list state:** `FinishedSessions.shareable` and `FinishedSessions.list` get `ctx.env = process.env` (`:165`, `:168`, `:179`).

**Failures:** most errors set `process.exitCode = 1` (`:391`, `:414`, `:419`, `:1034`, `:1057`). `process.exit(1)` appears at `:383` and `:917`.

**Callers:** `registerSessionFlowCommands` is called from `src/index.ts:1413` through `shouldRegisterSessionFlowCommands()` (Read verified).

## src/session-flow/session-cmd-shared.ts

Helpers shared by the `teamai session` commands: printing, prompts, archive-root resolution, and archive push and pull (`src/session-flow/session-cmd-shared.ts:1-500`). Read in this pass: `:165-204`, `:236-301`, `:316-369`, `:385-414`, `:436-462`.

- **Archive root** (`sessionArchiveRoot`, `:236-238`): the `teamai-reports` directory when `usesBranchWorktree(config)` is true, else `undefined`. `getReportsDir` (`src/types.ts:3918-3920`) returns the reports worktree directory.
- **`resolveRepoRoot(repoRoot, options)`** (`:248-276`):
  - `--repo-root` wins (`:252`).
  - Otherwise the workspace install, then the user install (`:253-258`). With neither it throws `teamai is not set up for this directory ...` (`:261-264`).
  - With no archive it throws `This teamai install keeps no team repo clone ...` (`:269-273`).
- **`sessionArchives(cfg, options)`** (`:282-299`): returns `undefined` without a repo path or an archive root (`:286-288`). A reader gets `readableReportsWorktree` (`:295`). A read failure is rethrown as a safe message (`:296-298`). `legacy` is the team clone unless self mode (`:289`).
- **`safeGetAdapter(platform, cwd)`** (`:167-176`): `process.exit(1)` when `noAdapter` fails (`:170-172`). Otherwise `getAdapter(platform, await recordedToolRoots(cwd))` (`:175`).
- **`archiveToReports`** (`:316-338`): runs `updateReports` with a writer (`:324-329`). A failed result returns `{ status: 'failed', saved, reason }` (`:335`).
- **`pushToRemote`** (`:349-358`): prints `Remote push failed (local commit kept)` on failure (`:355`).
- **`pushArchive`** (`:361-378`): calls `gitPush` (`:363`). An `indexes-conflicted` result rebuilds the indexes (`:365-366`). A busy lock throws (`:368`). Any error returns `failed` with a reason (`:377`).
- **`pullArchive`** (`:385-...`): calls `gitPull` (`:398`). An index conflict is finished with `commitRebuiltIndexes` and pulled again (`:400-405`). `stopped` returns `failed` (`:407`).
- **`runGitStep`** (`:438-446`): prints `Error: <what> failed in <repo>` and calls `process.exit(1)` (`:442-444`).
- **Busy messages** (`:448-462`): `archiveBusyMessage` and `mergeBusyMessage` name the lock path (`:448-455`). `reportArchiveBusy` sets `process.exitCode = 1` (`:461`).
- **Identity helpers:** `authorForCwd` (`:187-197`, falls back when git gives `unknown`), `resolveRepoIdentity` (`:203-205`), `deriveArchiveIdentity` (`:220`).
- **Failures:** `safeGetAdapter` and `runGitStep` exit the process. Other helpers return values.
- **Callers:** `sessionArchiveRoot`: `src/session-flow/archive.ts:163`. `resolveRepoRoot`: `src/session-flow/session-cmd.ts:684`. `pullArchive`: `src/session-flow/session-cmd.ts:695`. `pushArchive`: `src/session-flow/session-cmd-shared.ts:350`. `safeGetAdapter` (`src/session-flow/session-cmd-shared.ts:167`): `src/session-flow/session-cmd.ts` calls it at `:921` and `:1049` (the `rollback` command).

## src/session-flow/session-migrate-cmd.ts

`teamai session migrate`: previews a session, then copies it into another tool (`src/session-flow/session-migrate-cmd.ts:1-720`). Exports `registerMigrationCommand` (`:693`), which registers the `migrate` command (`:696`). Read in this pass: `:245-251`, `:284-290`, `:378-384`, `:404-430`, `:692-696`. A second pass read `:35-36`, `:40-482`, `:674-720`. A third pass read `:1-39` and `:483-682`, so the whole file (`:1-720`) is now read.

- **Confirmation:** without a TTY, a batch migrate prints `Refusing to migrate ... without confirmation` and calls `process.exit(1)` (`:247-250`).
- **Flow:**
  - Builds a preview with `previewMigration` (`:382`).
  - Prints fidelity warnings (`:405-407`).
  - Dry-run stops after the preview (`:413-417`).
  - Target cwd is `resolveTargetCwd(opts.targetCwd, preview.cwd, sourceProjectPath) ?? preview.cwd` (`:423`).
  - The write is `AgentSession.copy({ from, to, scrub: Boolean(opts.scrub), toolRootsFor })` (`:425-430`). Scrub is off unless `--scrub` is passed (`:428`).
- **Options** (`:696-709`): `-s`/`-t` name the platforms and are prompted for when missing (`:149-156`). `--all` migrates every session unless `--limit` caps it (`:224-231`). The `--all` help text at `:706` still says "not just the 5 most recent", which the code no longer does.
- **JSON mode** (`:127-143`): never prompts. `--all` is refused as `unsupported_option` (`:130-134`). Missing `-s`, `-t` or session id is refused as `prompt_refused` (`:136-138`), and so is `--push` without `--scrub` or `-y` (`:140-142`).
- **Target check** (`:159-163`): `noAdapter(target, 'write')` fails once, before any copy.
- **Source listing** (`:166-219`): a `AgentSession.list` failure is returned as an error (`:168`). With `--all` and no `--cwd`, sessions are listed across all directories (`:175-185`). When the current directory has none, an interactive y/N offers the list across directories (`:192-208`). After that expansion the source lookup is global (`:212`). No sessions gives `{empty}` (`:217-219`).
- **Selection** (`:224-353`): `--all` sorts by `updatedAt` descending and caps at `--limit` only when positive (`:228-231`). More than `BATCH_CONFIRM_THRESHOLD` (10, `:35`) sessions need `-y` or an interactive yes. Without a terminal it exits 1 (`:247-250`), and any answer other than yes returns `{cancelled: true}` (`:253-257`). A session id matches by prefix (`:260-262`). No match is `not_found` (`:264-266`). More than one match is `ambiguous_id` under JSON (`:270-283`), or a stderr list followed by `process.exit(1)` (`:284-289`). With no id, a paged picker shows `SESSION_PICKER_PAGE_SIZE` (10, `:36`) sessions per page (`:293-353`). Enter, `q`, `quit` or `exit` cancels (`:329-331`).
- **Copy loop** (`:356-476`): each session is found with `AgentSession.find` and scrub off (`:370-373`). A failed find returns the error under JSON, and otherwise counts as `failed` and continues (`:375-379`, `:432-440`). A reused copy is reported and never overwritten (`:442-449`). A new copy prints its target id and cwd (`:451-453`) and is recorded in `migratedTargets` for `--push` (`:473`).
- **Exit and return** (`:479-481`, `:674-689`): any failed session sets exit code 1, and the others still run. The return is `{summary: {copied, dryRun, total, migrated, reused, failed}}` (`:674`). A thrown error becomes `unexpected_error` under JSON. Otherwise a message matching `/cancel/i` becomes `{cancelled: true}`, and any other becomes `unexpected_error` (`:675-689`).
- **Rendering** (`:93-120`, `:72-79`): an error goes to stderr with exit code 1, or to a JSON envelope under `--json` (`:96-98`). Under JSON a successful copy prints `{data: copied}` (`:109-111`). Otherwise one summary line is printed (`:115-118`). `printEnvelope` writes one JSON line to stdout and sets exit code 1 on an error (`src/session-flow/session-cmd-shared.ts:465-469`). Under `--json`, `reserveStdoutForEnvelope` sends `console.log` to stderr for the run (`:72-79`).
- **Push** (`:483-673`):
  - `--push` asks `confirmUnredactedArchive` (`:485`). A refusal prints the `--scrub` or `-y` hint and sets exit code 1 (`:493-496`). A decline prints a cancel hint and returns without setting an exit code (`:497`). Either way the local copy stays (`:491`).
  - `archiveFailed` (`:504-505`) builds the `--json` error `Copied as <id> in <cwd>, but not archived: <reason>`, so the envelope names the local copy.
  - `resolveRepoRoot(opts.repoRoot, { dryRun })` (`:510`) runs under `--json` and returns `archive_failed` when it throws (`:511-515`); otherwise the throw propagates.
  - `--scrub` sets `{ secrets: knownSecrets(reports), rewriteLocalPaths: true }` when a teamai-reports checkout exists, and `{}` secrets otherwise (`:519`). The author is `getGitAuthor` of the first migrated target's cwd (`:521-522`).
  - `archiveInto` (`:527-595`) re-reads each migrated copy from the target with `AgentSession.find` and the archive's scrub setting (`:535-538`). That drops image paths from the archived copy, which the migration keeps for the target (`:532-534`). A failed read is `stopped` under `--json` (`:540-545`), and otherwise counted and skipped (`:547-549`). Metadata uses the target platform, the session's cwd, and the migration fields `migratedAt`, `sourcePlatform`, `targetPlatform` and `fidelityScore` (`:555-570`). A `busy` write or a thrown save sets `stopped` with `archive_failed` or `busy` (`:575-583`). Unreadable copies set exit code 1 (`:589-592`).
  - The commit message is `sync: migrate N session(s) <source>→<target>` (`:597`).
  - With a teamai-reports checkout, `archiveToReports` runs. `busy` returns `archive_failed` with `busy` (`:605-606`). `failed` sets exit code 1 and, under `--json`, returns `archive_failed` (`:615-620`). Without one, `SyncManager(repoRoot)` runs `archiveInto` and `gitCommit` (`:628-646`). A failed push after a commit prints the local-only message, sets exit code 1 and, under `--json`, names the commit hash (`:647-652`). A failed commit sets exit code 1 and, under `--json`, says the files are left staged (`:655-662`).
  - A busy publication lock returns `busy` under `--json` (`:669`). Otherwise a value from the publication callback is returned (`:671`).
- **State:** the copy writes into the target tool's store through the adapter. The push path writes the archive described in the `sync.ts` section.
- **Callers:** `registerMigrationCommand` at `src/session-flow/session-cmd.ts:362` (Read verified).

---

# pkg

## src/pkg/manifest.ts

Paths, reads and writes for `teamai.yaml` (the package manifest) and `teamai.lock` (the lock). Also computes the declaration hashes (`src/pkg/manifest.ts:1-233`). Main exports: `PACKAGE_MANIFEST_FILENAME` (`:21`), `packageLockDir` (`:44`), `loadPackageManifest` (`:115`), `packageProjectKey` (`:215`).

**Paths**
- Manifest: `<repoPath>/teamai.yaml` (`packageManifestPath`, `:21`, `:24-26`). `repoPath` is `localConfig.repo.localPath` (`src/pkg/commands.ts:221`).
- Lock: `<dir>/teamai.lock` (`packageLockPath`, `:22`, `:28-30`). `dir` comes from `packageLockDir`.
- `packageLockDir` returns `getDataHome(localConfig)` (`:45`). Project scope with a `projectRoot` also checks the legacy `<projectRoot>/.teamai/teamai.lock` (`:47-48`).

**Legacy migration** (project scope only, `:50-93`). It is skipped when the legacy directory equals the data home (`:50-51`).
- If the legacy lock exists and git tracks it (`gitTracks(legacy).kind !== 'untracked'`, `:55-58`), the lock is copied to the data home with `copyRegularTree(..., { existing: 'fail' })` (`:61-62`). On a copy error the legacy directory is returned (`:65-68`).
- Otherwise it is moved with `moveRegularTree` (`:72-73`). If the move fails and the data-home lock already exists, the legacy file is removed (`:75-78`). If not, the legacy directory is returned (`:79-81`).
- The legacy `.teamai/.gitignore` is removed when its only line is `teamai.lock`, the call is not `readOnly`, the mode is not self mode, and git reports it untracked (`:86-92`).
- `readOnly` (a dry run or doctor) moves nothing and reads the old lock in place (`:56`).

**Manifest read and write**
- `loadPackageManifest` throws `Package manifest not found: <path>` (`:119-121`). It parses with `parseYamlObject`, which throws `<path> must contain a YAML object` (`:107-110`). It takes `name` or `team` through `TeamNameSchema` (`:98-102`, `:124`) and `packages` (`:128`).
- `savePackageManifest` keeps every non-package key and rewrites `packages` (`:142-147`). It sets `name` from the manifest when the file has neither `name` nor `team` (`:146`).

**Lock read and write**
- `loadPackageLock` returns `null` for a missing file (`:153`) and for content that fails to parse or validate (`:155-159`). It does not throw.
- `savePackageLock` writes `YAML.stringify(PackageLockSchema.parse(lock))` (`:162-163`). A schema failure throws.

**Hashes** (`:183-212`)
- `packageDeclarationHash` is sha256 over the canonicalized `packages` object (`:183-192`).
- `sharedPackageDeclarationHash` covers global npm specs and the claude ecosystem (`:195-205`).
- `projectNpmDeclarationHash` covers non-global npm specs and returns `null` when there are none (`:208-212`).

**Project key:** `packageProjectKey(cwd)` takes the realpath (lowercased on win32) and returns the first 24 hex characters of its sha256 (`:215-226`). The comment at `:214` says absolute project paths are not stored in the lock.

**Config:** `localConfig.scope`, `localConfig.projectRoot`, `localConfig.dataHome` (through `getDataHome`, `src/types.ts:3876`).

**Failures:** see the throws above. `hasPackageDeclarations` is pure (`:229-233`).

**State:** the lock lives under the data home. Legacy project locks at `<projectRoot>/.teamai/` are moved there by the first call without `readOnly` (`:55-83`).

**Callers**
- `packageLockDir`: `src/pkg/commands.ts:223` (install, `readOnly: options.dryRun`), `src/pkg/commands.ts:353` (doctor, `readOnly: true`), `src/pkg/pkg-hint.ts:90`.
- `loadPackageManifest`: `src/pkg/commands.ts:221`, `:336`, `src/pkg/pkg-hint.ts:57`.
- `packageProjectKey`: `src/pkg/pkg-hint.ts:81`, `src/pkg/commands.ts:273`.

## src/pkg/types.ts

Zod schemas for the manifest, the lock and the package status (`src/pkg/types.ts:1-158`).

- **Scope:** `PackageScopeSchema` is `user | project | local` (`:3`).
- **npm spec:** `NpmSpecSchema` is strict (`:28`). `name` must be non-empty with no whitespace (`:8-10`). `version` defaults to `'*'` (`:11`). `registry` must be an `http:` or `https:` URL with no username or password (`:15-27`). `global` is optional (`:13`).
- **Claude:** `ClaudeMarketplaceSchema` (`:30-34`) and `ClaudePluginSpecSchema` (`:36-40`) are strict. `ClaudeEcosystemSchema` defaults `marketplaces` and `plugins` to `[]` (`:42-45`).
- **Manifest:** `PackageManifestSchema` (`:52-89`) defaults `name` to `''` (`:53`) and `packages` to `{}` (`:54`). Its `superRefine` rejects a duplicate marketplace name (`:59-69`), a plugin name with no `@` or an empty marketplace part (`:71-80`), and a plugin whose marketplace is not declared (`:81-87`).
- **Lock:** `PackageLockSchema` (`:129-142`) has `version` literal `1` (`:130`), `declarationHash` (`:132`), `projectDeclarationHashes` (`:134`), and `packages` with `npm` and `claude` sections (`:135-141`).
- **Lock entries:** `ClaudePluginLockSchema` defaults `version` to `'unknown'`, `scope` to `'user'`, `enabled` to `true` (`:121-127`).
- **Status:** `PackageStatus` (`:152-158`).
- **Failures:** schema failures throw from `.parse`. `loadPackageLock` turns them into `null` (`src/pkg/manifest.ts:155-159`).
- **Callers:** `PackageManifestSchema`: `src/pkg/commands.ts:32`. The types are imported across `src/pkg/`.

## src/pkg/env-detect.ts

Probes the Node, npm and Claude Code versions for the package doctor report (`src/pkg/env-detect.ts:1-29`).

- **Input:** `CommandExecutor` (optional) (`:15-17`).
- **Commands run:** `node --version`, `npm --version` and `claude --version`, each through `probeBinary` (`:18-22`).
- **Output:** three `EnvironmentVersion` items in fixed order Node, npm, Claude Code (`:24-28`). `available` is the truthiness of the probe result (`:25-27`).
- **Version parsing:** `normalizeVersion` takes the first `v?N.N(.N)*` match, else the first line trimmed, else `''` (`:9-13`).
- **Failures:** the function does not throw. `probeBinary` (`packages/shared/src/exec.ts:102-115`) runs the binary with a 5 s timeout (`:108`) and returns `''` when the exit code is non-zero (`:110`) or the call throws (`:113-114`). Otherwise it returns the trimmed stdout, or stderr when stdout is empty (`:112`). A missing binary therefore reads as unavailable.
- **Config and state:** none.
- **Callers:** `src/pkg/commands.ts:361` (`detectPackageEnvironment`, inside `pkgDoctorReport`).

## src/pkg/adapters/base.ts

Abstract `PackageAdapter<TDeclaration, TLockSection>` that each package ecosystem adapter extends (`src/pkg/adapters/base.ts:12-30`).

- **Contract:** `ecosystem` is `'npm' | 'claude'` (`:13`). Abstract `detect`, `install` and `status` (`:21-29`).
- **Context:** `PackageInstallContext` holds `cwd`, `scope`, optional `dryRun`, and optional `previousPackages` (the prior lock's packages) (`:5-10`).
- **Executor seam:** the constructor takes a `CommandExecutor`, defaulting to `execCommand` from `@teamai/shared/exec` (`:2`, `:17-19`). Tests inject a fake through this seam.
- **Failures and state:** none in this file.
- **Callers:** `NpmAdapter` (`src/pkg/adapters/npm.ts:131`) and `ClaudePluginAdapter` (`src/pkg/adapters/claude-plugin.ts:96`) extend it. `PackageInstallContext` is imported at `src/pkg/commands.ts:11`.

## src/pkg/adapters/npm.ts

Installs and snapshots npm and pnpm packages (`src/pkg/adapters/npm.ts:131-310`). Exports `NpmAdapter` (`:131`) and `extractNpmLockEntries` (`:109`).

**Package manager detection** (`detectLocalPackageManager`, `:63-93`). It walks from `cwd` to the filesystem root (`:64`).
- `pnpm-workspace.yaml` at any level means pnpm. `isWorkspaceRoot` is true only at `cwd` (`:65-67`).
- `pnpm-lock.yaml` or `node_modules/.pnpm` means pnpm (`:69-74`).
- A `package.json` `packageManager` of `pnpm` means pnpm; of `npm` it stops the walk as npm (`:76-89`).
- Reaching the root means npm (`:91`).

**Install** (`install`, `:215-276`)
- An empty declaration returns `[]` (`:219`).
- Local specs with no `package.json` in `cwd` throw `npm packages are declared, but package.json was not found in <cwd>` (`:222-224`).
- Specs group by global flag and registry (`:226-233`). Each group runs one command. The verb is `install` for npm and `add` for pnpm (`:242`). `--global` applies to global specs (`:243`). `--workspace-root` applies to pnpm at a workspace root (`:244`). `--registry` is added when set (`:246`).
- `dryRun` logs `[dry-run] Would run:` lines and returns `snapshotLocal` (`:249-257`).
- Each command has a 10-minute timeout and streams output (`:264-268`). A non-zero exit throws `<command> <verb> failed (exit N): <stderr>` (`:270-272`).
- Returns `snapshot` after the installs (`:275`).

**Snapshot** (`snapshot`, `:206-213`) runs `snapshotLocal` and `snapshotGlobal` in parallel (`:207-210`).
- `snapshotLocal` on pnpm runs `pnpm list --depth=0 --json` with a 30 s timeout (`:143-149`). A non-zero exit or any error returns `[]` (`:151`, `:160-162`).
- On npm it reads `<cwd>/package-lock.json` through `NpmPackageLockSchema` (`:166-168`). A malformed file returns `[]`.
- `snapshotGlobal` runs `npm list --global --depth=0 --json` with a 30 s timeout (`:176-181`). Any error returns `[]` (`:201-202`).
- `extractNpmLockEntries` reads `packages["node_modules/<name>"]`, falling back to `dependencies[<name>]` (`:116-117`). An entry with no version is skipped (`:119`).

**Status** (`status`, `:278-309`): a version that does not satisfy the declared range is reported as `declared X, installed Y` (`:303-304`). Dist tags are accepted without a registry lookup (`:95-103`).

**Failures:** `install` throws as listed above. `detect` returns a boolean (`:134-136`).

**State:** the adapter writes no teamai state. It runs `npm` or `pnpm` in the project, which changes `node_modules` and the project lockfile.

**Callers:** `new NpmAdapter()` in `src/pkg/commands.ts:224` and `:350`. `extractNpmLockEntries` is called at `src/pkg/adapters/npm.ts:160` and `:168`.

## src/pkg/adapters/claude-plugin.ts

Installs Claude Code plugins and marketplaces by running the `claude` CLI, and records them in the lock (`src/pkg/adapters/claude-plugin.ts:96-416`). Exports `ClaudePluginAdapter` (`:96`), `marketplaceSourceLocation` (`:60`), `ClaudeLockSection` (`:44`).

**Commands run** (through the injected executor)
- Detect: `claude plugin --help`, 5 s timeout. Exit 0 means available (`:99-107`).
- Plugin list: `claude plugin list --json` (`:111-115`). Marketplace list: `claude plugin marketplace list --json` (`:127-131`). A non-zero exit or a throw returns `[]` (`:117`, `:120-121`, `:133`, `:136-137`).
- Marketplace add: `claude plugin marketplace add <source> --scope <scope>` (`:274-281`). Marketplace remove: `claude plugin marketplace remove <name> --scope <scope>` (`:258-262`).
- Plugin install: `claude plugin install <name> --scope <scope> --yes` (`:292-300`).

**Source string** (`marketplaceSource`, `:49-57`): a `ref` is appended with `#` for URL or `.git` sources and `@` otherwise (`:52-55`).

**Location** (`marketplaceSourceLocation`, `:60-74`): `repo`, then `url`, then `path`, then a `source` containing `/`, `:` or `\` (`:63-73`).

**Install rules** (`install`, `:194-311`)
- An unavailable CLI throws `Claude plugin CLI is unavailable. Install or upgrade Claude Code, then retry.` (`:225-229`).
- `sourceChanged` compares the declared repo with the installed location (`:244-247`). `declarationChanged` compares repo or ref with the previous lock (`:249-250`).
- `pinnedButUnverified`: an installed, pinned marketplace with no previous ref is re-added once, because `list --json` shows no ref (`:252-254`).
- A replaced marketplace is removed first. A failed remove throws `Claude marketplace replacement failed for "<name>"` (`:258-268`).
- A failed add throws `Claude marketplace add failed for "<name>"` (`:283-287`). A failed plugin install throws `Claude plugin install failed for "<name>"` (`:302-306`).
- Dry run logs `[dry-run] Would run:` and returns an empty section (`:202-223`).

**Snapshot** (`snapshot`, `:145-192`) keeps only the marketplaces and plugins the manifest declares (`:161`, `:178`). A plugin entry defaults `version` to `unknown`, `scope` to `user`, `enabled` to `true` (`:182-184`).

**Status** (`status`, `:313-343`): a version mismatch counts only when the installed version is known and not `unknown` (`:324-327`).

**marketplaceStatus** (`:345-415`): `declared ... registered ...` on a source mismatch (`:380-385`). `ref ... is not verified` when the ref cannot be confirmed (`:398-403`).

**Parsing:** list output goes through zod with `.catch(undefined)` on each field (`:20-40`). `parseJsonArray` throws `expected a JSON array` for other shapes (`:91`). Callers catch the throw and return `[]` (`:119-121`).

**Config:** `context.scope`, `plugin.scope`, `context.cwd`. No config file.

**State:** teamai writes no marketplace or plugin state itself. The `claude` CLI owns it. teamai records a snapshot in `teamai.lock`.

**Callers:** `new ClaudePluginAdapter()` in `src/pkg/commands.ts:225` and `:351`. `marketplaceSourceLocation` is called at `src/pkg/commands.ts:131`.

## src/pkg/commands.ts

The install flow for `teamai packages` and `teamai packages install` (`pkgInstall`, `src/pkg/commands.ts:216-321`), and the package doctor report (`pkgDoctorReport`, `:328-421`).

**Install flow** (`pkgInstall`)
- Loads config with `autoDetectInit(undefined, { dryRun })` (`:220`) and the manifest from `localConfig.repo.localPath` (`:221`).
- Flag checks (`:227-237`):
  - `--npm` with `--claude` throws `--npm and --claude are mutually exclusive` (`:227-229`).
  - `--global` or `--registry` with `--claude` throws (`:231-233`).
  - Any of the four flags with no target throws (`:235-237`).
- A target calls `assertNotReadOnly` (`:239`), which throws for an `http` repo (`src/read-only.ts:10-16`).
- `addTarget` adds the target to the in-memory manifest (`:240`, `:149-205`). A target with no `@` part is npm (`:172`). `--claude` with no marketplace part throws (`:168-170`). An unknown marketplace with `--claude` throws (`:177-182`). An unknown ambiguous target throws and suggests `--npm` (`:184-187`).
- No declarations: logs `No packages are declared in teamai.yaml` and returns (`:242-246`).
- `validateOrThrow` throws `Invalid package declarations:` with the messages (`:207-214`, `:248`).
- The lock starts from the previous lock (`:250-263`). Without a target the declaration hash is set. User scope uses the shared hash and a per-project npm hash keyed by `packageProjectKey(cwd)` (`:266-275`). Other scopes use the full hash (`:277`).
- npm install runs when npm specs exist and either there is no target or the target is npm (`:281-291`). Claude install follows the same rule (`:293-306`).
- `--dry-run` logs `Dry run — no manifest or lockfile changes made` and returns before any write (`:308-312`).
- Writes: the manifest only when a target was given (`:314-317`), then the lock (`:319`).

**Errors thrown directly**
- `parseNpmTarget` throws on a scoped name with no `/` (`:58`).
- `resolveClaudeTarget` throws when a registered marketplace has no determinable repo (`:133-137`).

**Doctor report** (`pkgDoctorReport`, `:328-421`)
- Returns `null` when there is no manifest (`:332`) or no declarations (`:348`).
- An invalid manifest returns one `✖ Package manifest is invalid:` line with `allPassed: false` (`:336-345`).
- Reads the lock with `readOnly: true` so it moves nothing (`:352-353`).
- Environment rows for the ecosystems declared (`:361-378`), npm rows (`:380-388`), marketplace rows (`:390-398`), plugin rows (`:400-416`).
- A failing report ends with `→ Run \`teamai packages\`` (`:418`).

**Config:** `localConfig.scope`, `localConfig.repo.localPath`, `localConfig.repo.kind`, and the flags in `GlobalOptions`.

**Callers**
- `pkgInstall`: `src/pkg/register-command.ts:32-33` (lazy import in the default `run`).
- `pkgDoctorReport`: `src/doctor.ts:1253-1254`.

## src/pkg/pkg-hint.ts

Session-start hint that names the packages the team declares but this machine or project has not acknowledged yet (`src/pkg/pkg-hint.ts:1-221`).

**Data read**
- Team manifest and lock: `loadPackageManifest` (`:57`), `loadPackageLock` (`:90`).
- Local config: `detectProjectConfig(cwd) ?? loadLocalConfig()` (`:54`). The lint exemption is at `:53`.
- Hint text: the default hook `teamai-package-hint` through `DefaultFolders.load` (`:96-100`). Language from `loadTeamAgentLanguage` (`:100`).

**Config and environment**
- `TEAMAI_PACKAGE_HINT_DISABLED === '1'` disables the hint (`:85`).
- A team with `repo.kind === 'http'` gives no context (`:56`).
- No package declarations gives no context (`:59`).

**Acknowledgement** (`isDeclarationAcknowledged`, `:64-82`)
- No lock: not acknowledged (`:70`).
- Non-user scope: acknowledged when `lock.declarationHash` equals the full hash (`:72-74`).
- User scope: the shared hash must match (`:76`). If the project has non-global npm specs, `projectDeclarationHashes[packageProjectKey(cwd)]` must match too (`:77-81`).

**Output:** `packageHintOutput` returns `{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":...}}` (`:104-111`).

**Files** (under `~/.teamai/package-hints/`, from `getUserHome()`, `:129-131`)
- Claim marker: `<sanitized session id>.<first 16 chars of manifest hash>.claimed` (`claimPath`, `:133-138`). Created with `flag: 'wx'` and content `{}` (`:149`). `EEXIST` returns `false`, which means already claimed (`:153`). Any other error returns `true`, so the hint still shows (`:156-157`).
- Pending hint: `<sanitized session id>.pending.json` (`pendingPath`, `:140-142`), written atomically with `{ message }` (`:203`).
- The session id is sanitized with `/[^a-zA-Z0-9._-]/g` to `_` (`:125-127`).

**Pending lifecycle**
- Written by `stashPackageHintAfterPull`, only when the manifest hash changed across a detached pull (`:197-203`).
- Drained by `takePendingPackageHint`. The file is parsed with `PendingHintSchema` (`message` non-empty, `:210`). A valid file is unlinked (`:218`). An invalid file returns `null` and is not removed (`:217`).

**Failures:** every exported function catches errors and returns `null` or does nothing (`:117-121`, `:171-176`, `:185-186`, `:204-206`). `claimPackageHint` treats a non-`EEXIST` error as a claim, so the hint still shows (`:156-157`).

**Callers**
- `claimPackageHintOutput`: `src/hook-handlers.ts:1062-1067` (the `package-hint` handler).
- `stashPackageHintAfterPull`: `src/hook-handlers.ts:156-160`.
- `takePendingPackageHint`: `src/hook-handlers.ts:773-777` (the `package-pending-hint` handler).
- `packageManifestHashForCwd`: `src/hook-handlers.ts:139`, and `src/pkg/pkg-hint.ts:197`.
- `computePackageHintOutput`: no non-test caller. A grep over `src/` finds it only in `src/pkg/pkg-hint.ts:113` and in tests (`src/__tests__/pkg-hint.test.ts`).
- `src/hook-fast-path.ts:184-191` reads the pending file path directly in `promptAnswersInForeground`, without importing this module.

## src/pkg/register-command.ts

Registers the `packages` command and its `install` subcommand (`src/pkg/register-command.ts:26-57`).

- **Options:** `-g, --global`, `--registry <url>`, `--npm`, `--claude` (`:7-13`). They are declared on both the parent and `install`, so either spelling accepts them.
- **Action:** each action passes `command.optsWithGlobals()` to `run` (`:36-37`). The default `run` lazily imports `./commands.js` and calls `pkgInstall` (`:28-34`).
- **Failures:** none in this file. Errors from `pkgInstall` reach commander.
- **Callers:** `src/index.ts:428` (`registerPackagesCommand(program)`), imported at `src/index.ts:19`.

---

## Coverage notes

- **Files skipped:** none. All 30 files are covered by a section.
- **Partial reads:** these files were covered by their exports, states and I/O, not every line. The line ranges read are listed in each section. A second pass (this revision) read the ranges that were previously missing, as the sections now state.
  - `src/session-flow/sync.ts`: every line has been read (`:1-1988`), across four passes. The fourth pass covered the ranges no section had cited, and its facts are in "Names, paths and index shapes".
  - `src/session-flow/session-cmd.ts`: every line has been read (`:1-1072`), across four passes. The fourth pass covered the ranges no section had cited, and its facts are in "Other ranges (fourth pass)".
  - `src/session-flow/session-migrate-cmd.ts`: the whole file (`:1-720`) is now read.
  - `src/session-flow/session-work.ts`: the whole file (`:1-588`) is now read.
- **Unverified claims:** each one says what was searched or which file was not read.
- **Scope boundary:** `src/session-flow/` and `src/pkg/` callers outside these folders are cited where grep found them. The helpers they call (`src/locate.ts`, `src/types.ts`, `src/read-only.ts`, `src/workflow/...`) are described only where a citation is needed.
- **Repository not changed.** Only read and grep commands ran. Nothing was written to the repository, `~/.teamai`, or the team repo.

## Verified names (gap closure, 2026-12-04)

Facts checked against the source at `56fabd9e` while closing open gaps from the K4 runs. Each bullet is one verified name with its location.

- sessionArchiveRoot (src/session-flow/session-cmd-shared.ts:236) is called by openSessionArchive's restore (src/session-flow/archive.ts:64), archiveSessions (src/session-flow/archive.ts:163) and pushSession (src/session-flow/archive.ts:249), by src/dashboard/session-sharing.ts:158 and src/dashboard/scorers.ts:133, and in src/session-flow/session-cmd-shared.ts:286.
- sessionArchiveRoot is called first in openSessionArchive's restore (src/session-flow/archive.ts:64) and in pushSession (src/session-flow/archive.ts:249), and src/session-flow/archive.ts contains no dry-run check, so any dry-run check lives in the callers (not read).
- src/session-flow/finished-sessions.ts exports FinishedSessions (line 503: list, shareable, start, reachedScopes, backgroundScopes), imported by src/session-flow/session-cmd.ts:44, src/hook-handlers.ts:167, src/score-commands.ts:244 and src/score-drain.ts:16.
- getGitAuthor(cwd?) is defined at src/session-flow/sync.ts:145 and called from src/session-flow/session-cmd-shared.ts:191, src/session-flow/session-cmd.ts:433 and src/session-flow/session-migrate-cmd.ts:522.

## Verified names (gap closure, run 95)

- `openSessionArchive` (`src/session-flow/archive.ts:59`) is opened by the local workflow driver at `src/workflow/drivers/local/local-driver.ts:1028`.
- `fetchLatest` (`src/session-flow/archive.ts:131-141`) makes the temporary clone with `mkdtemp` under `os.tmpdir()` (`teamai-sessions-`) and `git clone --shared --no-checkout`; the archive's `close()` removes it (`src/session-flow/archive.ts:116-120`).

## Session owner index and intervention snapshot paths (gap closure, 2026-12-04)

### 1. Session owner index

- The index file is `session-owners.jsonl` under the machine dashboard directory: `sessionOwnersPath()` returns `path.join(getMachineDashboardDir(), 'session-owners.jsonl')` (/Users/blackened-blue/Desktop/codespaces/teamai-cli/src/session-owners.ts:76-78). The data home plays no part in choosing this path.
- `getMachineDashboardDir()` returns `getTeamaiHomeDir()/dashboard`, and `getTeamaiHomeDir()` returns `getUserHome()/.teamai`, so the index sits at `~/.teamai/dashboard/session-owners.jsonl` (/Users/blackened-blue/Desktop/codespaces/teamai-cli/src/types.ts:2001-2003 and 1975-1977). The file's own header gives the same path (src/session-owners.ts:56).
- Record format: one JSON object per line, `{"sessionId":"<tool's own ID>","dataHomeKey":"<key>"}` (src/session-owners.ts:56). The key comes from `dataHomeKey()`, a 16-hex-character SHA-256 prefix of the data home's realpath, with case and separators folded on Windows paths (src/dashboard-collector.ts:1511-1518). The file stores no path.
- An optional `credit` object can also appear on a line. It is written only for IDs seeded from split per-scope snapshots (src/session-owners.ts:255-260, 321-323).
- First line per ID wins: `parseSessionOwners` keeps the first entry for each `sessionId` (src/session-owners.ts:404-421, first-wins check at 413-414). `parseOwnerCredits` does the same (src/session-owners.ts:351-352).
- Writers: `recordSessionOwners` appends lines with `appendFile`, skipping IDs that start with `pid-` and IDs that already have an owner (src/session-owners.ts:437-450, filter at 439, append at 445-446). Its only caller is `team-push.ts`, which passes the key of the scope's data home (src/team-push.ts:1159-1162).
- Seeding: when the file is missing, `readSessionOwnersContent` writes it once with exclusive create (`flag: 'wx'`). A dry run keeps the seed in memory only (src/session-owners.ts:388-402, exclusive write at 395).

### 2. Session store and capture paths

- `sessionStoreDir(platform, root, host)` returns the tool's own session store, not a teamai data path (src/locate.ts:1665-1700). Its inputs are the tool's platform facts and the member's recorded tool roots.
  - A `tool-home` root gives `join(root.dir, store.dir or store.child)` (src/locate.ts:1673).
  - For `pi` and `omp`, the `PI_CODING_AGENT_SESSION_DIR` env var takes precedence (src/locate.ts:1675-1677).
  - For `xdg-data` stores, the path is `$XDG_DATA_HOME` or `<profileHome>/.local/share`, plus the store's child (src/locate.ts:1697-1698).
  - Otherwise the path comes from the recorded tool root, or the tool home under `profileHome`, joined with the store's directory (src/locate.ts:1680-1694).
- Scope affects only which tool roots are read. `locateSessions` uses the install's roots for a user-scope install and `userViewOf` for others, then calls `sessionStoreDir` (src/locate.ts:1714). The directory shape does not change with scope.
- Captures live under the data home, not the tool store: `sessionDir` returns `path.join(getDataHome(config), 'sessions', 'captures', platform, sessionId)` (src/session-flow/captures.ts:97-99). The captures root is the same `sessions/captures` path in three other functions (src/session-flow/captures.ts:379, 412, 449).
- Data home rule (`getDataHome`): an attached `dataHome` wins. Without one, the rule is `getTeamaiHome(scope, projectRoot)` (src/types.ts:3876-3882).
  - Project scope: `<projectRoot>/.teamai` (src/types.ts:3971). A partition home, when attached, lives under `projectsRootDir()`, which is `~/.teamai/projects` (src/utils/partition.ts:449-451, src/types.ts:1119-1121). The partition is attached by config detection or init when a git anchor resolves (src/types.ts:1119-1121).
  - User scope: `~/.teamai` (src/types.ts:3974).
- Resulting capture paths:
  - Project scope, legacy: `<projectRoot>/.teamai/sessions/captures/<platform>/<sessionId>`.
  - User scope: `~/.teamai/sessions/captures/<platform>/<sessionId>`.

### 3. Reported-interventions snapshot

- Scope-specific snapshot name: `snapshotPathIn(dataHome, name)` (src/session-owners.ts:46-52).
  - When `dataHome` is not `~/.teamai`, the file is `<dataHome>/dashboard/reported-<name>.json`. For interventions that is `<dataHome>/dashboard/reported-interventions.json` (src/session-owners.ts:49).
  - When `dataHome` is `~/.teamai` (user scope), the file is `~/.teamai/dashboard/user-reported-<name>.json` (src/session-owners.ts:51).
- Shared pre-#786 file: `sharedSnapshotPath(name)` returns `~/.teamai/dashboard/reported-<name>.json` (src/session-owners.ts:41-43).
- Path choice for a scope's own snapshot: `scopeSnapshotPath(name, config)` returns `snapshotPathIn(getDataHome(config), name)` when a config exists, otherwise the shared path (src/team-push.ts:201-203). The header comment lists the three locations (src/team-push.ts:186-189).
- Writer: `writeReportedInterventions` writes JSON to `scopeSnapshotPath('interventions', config)` (src/team-push.ts:272-276). The JSON write goes through `writeJson` (src/utils/fs.ts:373-375), which calls `writeFile` (src/utils/fs.ts:224-228). `writeFile` creates the directory first.
- Merge write: after a successful report, the code merges the existing snapshot with the new entries and writes the result. The merge happens only when `hasInterventions` is set (src/team-push.ts:1316-1318).
- `INTERVENTION_SCAN_MAX_BYTES` is defined as `50 * 1024 * 1024` in packages/tool-core/src/tokens.ts:100-101. Its doc comment says it caps bytes scanned from a transcript "when counting interventions", but the constant is used beyond intervention counting:
  - `forEachJsonLine` in tool-core tokens.ts skips oversized files and logs a warning (packages/tool-core/src/tokens.ts:121-124).
  - `unreadable()` in packages/tool-core/src/step-usage.ts:7 (import) and 41-42 returns an error when the transcript is over the limit.
  - packages/tool-codebuddy/src/codebuddy-tokens.ts:7 (import) and 131 returns undefined for oversized index files.
  - src/dashboard-collector.ts:19 (import) and 384-385, 769 and 866 each skip or return early on oversized transcripts.

## Verified names (gap closure, round 2)

- No no-origin message exists: getRepoIdentity returns null when there is no origin (src/session-flow/sync.ts:176-190), deriveArchiveIdentity passes that null through (src/session-flow/session-cmd-shared.ts:220-225), and the only warning on that path (session-cmd-shared.ts:228-230) is for a non-absolute cwd, not a missing origin.
- The store values are in each tool's facts file, per tool and not per platform: packages/tool-claude/src/facts.ts:9 (tool-home, dir 'projects'), packages/tool-codex/src/facts.ts:8 (dir 'sessions'), and packages/tool-opencode/src/facts.ts:8 (xdg-data, child 'opencode'), which SESSION_PLATFORM_FACTS takes from BUILT_IN_FACTS at src/session-flow/adapters/platform-facts.ts.
