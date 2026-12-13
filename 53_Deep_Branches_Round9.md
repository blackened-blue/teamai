# 53. Deep Branches, Round 9
<!-- search-anchor: Deep Branches, Round 9, src/push-file.ts, src/kiro-hooks.ts, src/utils/import-lock.ts, src/score-drain.ts, src/resources/marketplace.ts, src/remove.ts, src/utils/teamwiki-root.ts, src/index.ts, src/scorers/marks.ts, src/push.ts, refreshMarketplace, removeCore, ImportLockHeldError, startsAgain, reconcileKiroTeamHooks, removeKiroHooks, pushFile, removeItem, finishSessions, MARK_LAPSES, scoreCommand, kiroHookFile -->
## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: marketplace refresh callers, teamwiki lock, score drain retry and output, Kiro file recognition, push --file refusals |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Position in the overall architecture: [teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)

Code read at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f. Paths are relative to the teamai-cli repository root. Every `file:line` below was read in this pass, by Read, `sed -n`, or `grep -n` showing the line text. Where a search was narrow, the item says what was searched and what was not traced. No repository file was modified and no teamai command was run.

---

## 1. Marketplace refresh in push and remove

**Rule.** `refreshMarketplace(repoPath)` rewrites `.codebuddy-plugin/marketplace.json` from the `skills/` directory. The path is the constant `MARKETPLACE_PATH` (`src/resources/marketplace.ts:21`), and the function is declared at `src/resources/marketplace.ts:80`. It only updates entries that are auto-managed (`strict: false`). Entries with `strict: true` or no `strict` field are not rewritten, but they are moved: the plugins array is rebuilt as the non-auto entries first, then the auto-managed entries sorted by name (`src/resources/marketplace.ts:178-181`, `src/resources/marketplace.ts:70-75` doc).

**Every caller in `src/`** (a grep for `refreshMarketplace` found exactly these three references, plus the definition and its test):

| Caller | Condition that triggers the refresh | When it runs | Error handling |
|---|---|---|---|
| `pushGroup` in `src/push.ts` | `items.some((i) => i.type === 'skills')`, true only when the pushed group contains a skill item (`src/push.ts:1034`) | After every item of the group is written to the team repo working tree (`src/push.ts:1021-1031`), before the branch commit and push | Wrapped in try/catch; a failure is logged at debug level and push goes on (`src/push.ts:1043-1045`) |
| `removeCore` in `src/remove.ts` | `type === 'skills'`, where `type` is the resource type argument (`src/remove.ts:94`, `src/remove.ts:307`) | After the `removeItem` loop over the found names (`src/remove.ts:301-304`), before the `totalRemoved === 0` check (`src/remove.ts:320`) | Wrapped in try/catch; a failure is logged at debug level (`src/remove.ts:315-317`) |

`removeCore` is reached from two places inside `remove()`: `src/remove.ts:54` (inside a checkout-scoped body) and `src/remove.ts:81` (direct call). The refresh sits in `removeCore` itself, so both paths reach it.

**What the refresh does with the result.**
- `refreshMarketplace` returns `false` without writing when: the file does not exist (`src/resources/marketplace.ts:83-85`); the file reads empty (`src/resources/marketplace.ts:87-89`); the JSON does not parse, which logs a warning (`src/resources/marketplace.ts:93-99`); the parsed object fails `MarketplaceFileSchema` (`src/resources/marketplace.ts:101`); or nothing changed (`src/resources/marketplace.ts:173`).
- It writes and returns `true` only when something changed (`src/resources/marketplace.ts:181-184`). A skill is "changed" when it is new (`src/resources/marketplace.ts:151-159`), when its description differs from its `SKILL.md` frontmatter (`src/resources/marketplace.ts:142-144`), or when its entry is left over for a skill directory that no longer exists (`src/resources/marketplace.ts:165-170`).
- In push, `true` adds `.codebuddy-plugin/marketplace.json` to `pushedFiles` so it is committed on the same branch (`src/push.ts:1039-1040`). In remove, `true` only writes a debug line (`src/remove.ts:311-314`); the file path is not added to any list in the lines read.

**Result.** A push that carries a skill also re-indexes the marketplace file on the same branch. A push of only rules, agents or other types does not touch it. The `--file`/`--path` route does not call `refreshMarketplace`: `proposeFile` (`src/push-file.ts:176-284`) writes one blob and never reaches it, as the grep shows no caller there.

**Not verified.**
- `removeItem` for skills does not touch the marketplace entry. `refreshMarketplace` does, after the removal (`src/remove.ts:306-313`): a `strict: false` plugin whose skill no longer has a `SKILL.md` is dropped (`src/resources/marketplace.ts:163-170`).
- `SkillsHandler.removeItem` (`src/resources/skills.ts:1566`) deletes the team repo's source files and records a tombstone so the skill is not pushed again (`:1638-1645`). It then removes the owned delivered copies.

---

## 2. Team-repo lock taken by teamwiki

**Rule.** `lockTeamwiki(target, runDir?)` takes one exclusive import lock and returns its release function (`src/utils/teamwiki-root.ts:56-62`). The lock holder depends on the target:
- A teamwiki that belongs to a team repo (`target.team` set): the holder is the team repo's local path, `target.team.localConfig.repo.localPath` (`src/utils/teamwiki-root.ts:62`). Before the lock, `assertTeamwikiWritable` runs (`src/utils/teamwiki-root.ts:60`), which calls `assertAttachedTeamRepo` (`src/utils/teamwiki-root.ts:45`). That throws `DetachedTeamRepoError` when the repo's HEAD is detached (`src/utils/git.ts:793-797`).
- A teamwiki with no team (`--output`): the holder is `target.wikiRoot` (`src/utils/teamwiki-root.ts:59`).

A team teamwiki lives at `<team repo>/teamwiki` (`src/utils/teamwiki-root.ts:35`), and an `--output` teamwiki at `<output>/teamwiki` (`src/utils/teamwiki-root.ts:31`). In the team case the lock therefore names the team repo, not the teamwiki directory.

**The lock file.** `lockPathFor(holder)` hashes the resolved holder path with SHA-256 and keeps 16 hex characters, giving `<member home>/.teamai/locks/import-<hash>.lock` (`src/utils/import-lock.ts:50-53`). The file sits outside every checkout, so no git operation sees it (`src/utils/import-lock.ts:45-49` doc).

**When it is taken and released.**
- `import-from-repo` takes it before its shortcut run (`src/import-from-repo.ts:130`) and releases it in a `finally` (`src/import-from-repo.ts:150-153`).
- `codebase` takes it before the run (`src/codebase-cmd.ts:64`) and releases it in a `finally` (`src/codebase-cmd.ts:76-77`).
- The `codebase` sync path takes it only when there is a team and the run is not a dry run (`src/codebase-cmd.ts:253`, `src/codebase-cmd.ts:255`), and releases it at `src/codebase-cmd.ts:291`.
- `whileTeamwikiLocked` (`src/utils/teamwiki-root.ts:86-96`) wraps the import publish and finish verbs (`src/index.ts:1900-1901`, `src/index.ts:1930-1931`). It passes the workflow run directory only when `EPHEMERAL_CONFIG_ENV` is unset (`src/utils/teamwiki-root.ts:89-90`), so a run that can be resumed holds the lock as its own. It releases in `finally` (`src/utils/teamwiki-root.ts:94-95`).

**What happens when the lock is held.**
- `acquireImportLock` throws `ImportLockHeldError` (`src/utils/import-lock.ts:96-98`) when `createLockFile` fails and the lock is still live (`src/utils/import-lock.ts:209`). Before that, the existing lock is taken over only if it is stale, through a short takeover lock with 20 attempts 50 ms apart (`src/utils/import-lock.ts:124`, `src/utils/import-lock.ts:207`).
- The error message depends on the holder. If the holder is a workflow run, it names the run and tells the person to `teamai workflow resume <run>` or `teamai workflow cancel <run>` (`src/utils/import-lock.ts:114-117`). Otherwise it says to wait, or to remove the lock file if no import is running (`src/utils/import-lock.ts:119-120`).
- The error is re-thrown by the outer catch (`src/utils/import-lock.ts:213-214`). Any other error while writing the lock file is only logged at debug level, and the import goes on without a lock (`src/utils/import-lock.ts:215`).
- Re-entry in the same process is counted, so a second acquire in one process does not refuse (`src/utils/import-lock.ts:179`, `src/utils/import-lock.ts:219`). A lock held by the same run directory is also reused (`src/utils/import-lock.ts:197-203`).
- A lock is stale when older than `LOCK_TTL_MS`, which is 2 hours (`src/utils/import-lock.ts:13`, `src/utils/import-lock.ts:292`). A run that is still live keeps its lock regardless of age (`src/utils/import-lock.ts:286`). For a lock from the same host, the pid check begins at `src/utils/import-lock.ts:299`; only that first line was read.

**Result.** One team teamwiki is written by one import or codebase run at a time, and the lock is per team repo. A second import of the same team repo is refused with `ImportLockHeldError` and an English message that names the holder. A crashed import leaves a lock that becomes stale after 2 hours or when its process is gone.

**Not verified.**
- On the same host, a lock whose pid still answers is held. Otherwise it is stale and removed (`src/utils/import-lock.ts:298-305`). A lock from another host counts as held while it is inside the TTL, because it cannot be probed (`:308-309`). A lock older than the TTL is stale (`:289-296`).
- `importVerb` (`src/index.ts:1722`) logs the message of an `ImportLockHeldError` and sets exit code 1. Only an `ImportInputError` takes the other path (`src/index.ts:1732-1736`).
- `isRunLive` (`src/utils/import-lock.ts:85-93`, called at `:286`) counts a lock as live only when its run directory exists on this host. A lock with no run directory, or from another host, is not live.

---

## 3. Score drain retries and its output

**Rule.** A failed judgment is not retried in the same drain, and the automatic drain does not start it again later. The drain text says so.

**Evidence that one drain does not retry.**
- `run` in `src/score-drain.ts` calls `finishSessions` exactly once per config (`src/score-drain.ts:379`, `src/score-drain.ts:383`). `finishSessions` starts the run once through `startHere` (`src/score-drain.ts:252`). A `failed` start goes to `broke`, not to a retry (`src/score-drain.ts:311-313`).
- The type doc says: "A judgment that failed here. It is final: no drain judges it again." (`src/score-drain.ts:39-40`).
- Failures are recorded from two places: a write step that did not store labels, code `score_step_failed` (`src/score-drain.ts:161`), and each failure code a label step returned (`src/score-drain.ts:166-167`).

**Evidence for why automatic judging does not restart it later.**
- A failed attempt becomes a mark in state `failed` with restart state `FRESH` (`src/scorers/marks.ts:47`, `src/scorers/marks.ts:289-290`, `src/scorers/marks.ts:362-363`).
- The automatic restart predicate `startsAgain` accepts only `unmarked`, `waiting`, or `lapsed` with fewer than `MARK_LAPSES` lapses (`src/scorers/marks.ts:306-308`). `MARK_LAPSES` is 4 (`src/scorers/marks.ts:19`). A `failed` mark is not in that set.
- The list the drain restarts is built by `restartable`, which keeps only `waiting` or `lapsed` marks that `startsAgain` accepts (`src/scorers/marks.ts:493-497`). `ScoreSubjects.lapsed` uses it (`src/scorers/score-subjects.ts:165-169`).
- The `rescore` step in the finished-sessions workflow runs what `teamai score subjects --lapsed` lists (`workflows/teamai-finished-sessions/WORKFLOW.yaml:32`, `workflows/teamai-finished-sessions/WORKFLOW.yaml:37-43`).
- A named launch is different. `canLaunch` lets a named demand start any mark that is not `open` (`src/scorers/marks.ts:341-343`). The printed command for a new judgment is built as a named launch (`src/score-commands.ts:147` and `src/score-commands.ts:313`, both `demand: 'named'`). So the printed command can restart a failed mark when a person runs it.

**The printed text.** `failedText` (`src/score-drain.ts:444-451`) prints one line per failure:

`<scorers> on <subject>: <code> (<why>). A failed judgment is final and is not retried. To ask for a new one: <command>`

- The subject is `<platform> session <id>` for a session, or `pass <pass> of step <step> in run <run>` for a run pass (`src/score-drain.ts:447-449`).
- The `<why>` part appears only when a reason was recorded, with its final period removed (`src/score-drain.ts:451`).
- The command is `teamai score --session <id> --source <platform> --scorer <name> ...` for a session, or `teamai score --run <run> --step <step> --pass <pass> --scorer <name> ...` for a run pass (`src/score-drain.ts:448-449`).
- The line is printed with `log.error` for each failure (`src/score-drain.ts:498`), inside `printDone` (`src/score-drain.ts:490`), which `print` calls first (`src/score-drain.ts:543-544`).
- `hasFailed` is true when any judgment failed (`src/score-drain.ts:473-475`). The `--drain` option help says the command exits 1 in that case (`src/index.ts:1064`). `scoreCommand`'s drain path sets the exit code: `if (Drain.hasFailed(drained)) process.exitCode = 1` (`src/score-commands.ts:248`).

**Result.** A failed judgment is printed once per drain, with its scorer, subject, code and reason, and with the exact command that a person can run to ask for a new judgment. The automatic drain does not retry it.

**Not verified.**
- The text "is not retried" is in the drain message for a failed judgment (`src/score-drain.ts:451`). A session with a `failed` mark stays out of automatic judging: `startsAgain` accepts only unmarked, waiting, or lapsed-before-the-fourth states (`src/scorers/marks.ts:307-309`), and the listing filters scorers with that test (`src/session-flow/finished-sessions.ts:176`, `:343`). The `session list --finished` step is `workflows/teamai-finished-sessions/WORKFLOW.yaml:17`.
- `scoreCommand` hands a scored start to `startScore` (`src/score-commands.ts:264`). That function starts `SCORE_WORKFLOW` with the scorers, label and batch as inputs and `demand: named` (`:311-319`).
- The "next drain retries it" wording holds. Each drain publishes the pending labels (`src/score-drain.ts:346`, `:398`) and the pending run records (`:330`). A record that fails to publish stays pending.

---

## 4. How teamai recognises its own Kiro files

**Rule.** teamai does not decide ownership by file name. It checks the file's content, and the content marker differs for each of the two files.

**Two files in the same Kiro hook directory.** Kiro loads every file in that directory, so teamai keeps its own file and the team's file side by side (`src/kiro-hooks.ts:30-33` doc).
- `teamai.json`, the built-in file, is `kiroHookFile()` (`src/kiro-hooks.ts:26-27`).
- `teamai-team.json`, the team file, is `kiroTeamHookFile()` (`src/kiro-hooks.ts:34-35`).
- Both live under `hookAdapterDir('kiro-hooks')` (`src/kiro-hooks.ts:27`, `src/kiro-hooks.ts:35`). That resolver returns `<kiro home>/hooks` (`src/locate.ts:1532-1533`).

**Marker for the team file.**
- Every team entry name is `TEAM_HOOK_NAME + event`, with `TEAM_HOOK_NAME = 'teamai-team-'` (`src/kiro-hooks.ts:39`, `src/kiro-hooks.ts:46-50`, name built at `src/kiro-hooks.ts:48`).
- `ownsKiroTeamHooks` returns true when the file parses to a `hooks` array (`src/kiro-hooks.ts:53-56`), and every entry has a string `name` that starts with `teamai-team-` (`src/kiro-hooks.ts:57-61`).
- An empty `hooks` array counts as owned, because `every` on an empty list is true (`src/kiro-hooks.ts:57`). A file with no `hooks` key does not count as owned, because the list schema then fails (`src/kiro-hooks.ts:10`, `src/kiro-hooks.ts:55`).

**Marker for the built-in file.**
- The built-in entry is named `teamai-session-start` (`src/kiro-hooks.ts:16`, `src/kiro-hooks.ts:80`), and its command is `getDispatchCommand('session-start', 'kiro')` (`src/kiro-hooks.ts:81`).
- `ownsKiroHooks` reads the file, requires a `hooks` array (`src/kiro-hooks.ts:91`), and returns true when some entry matches `OwnKiroHookSchema` and its `action.command` contains `hook-dispatch session-start --tool kiro` (`src/kiro-hooks.ts:93-96`).
- The command text comes from `getDispatchCommand`, which builds `<shell> -lc "<bin> hook-dispatch <event> --tool <tool>..."` (`src/builtin-hooks.ts:296`).

**Not a marker.** `hasKiroHooks` compares the file byte for byte against `buildKiroHooks()` (`src/kiro-hooks.ts:103-104`). It answers "is the file exactly what teamai writes", not "does teamai own this file". Doctor and hooks status use it (`src/doctor.ts:506-507`, `src/hooks-cmd.ts:228`).

**What the test controls.**
- `reconcileKiroTeamHooks` throws when `teamai-team.json` exists and is not owned (`src/kiro-hooks.ts:68-70`). It removes the file when the team has no hook events and writes it otherwise (`src/kiro-hooks.ts:72-75`).
- `injectKiroHooks` throws when `teamai.json` exists and is not owned (`src/kiro-hooks.ts:150-151`). It then writes the built-in file and reconciles the team file (`src/kiro-hooks.ts:184-185`).
- `removeKiroHooks` removes each file only when it is owned (`src/kiro-hooks.ts:189`, `src/kiro-hooks.ts:191`).

**Callers.** `reconcileKiroTeamHooks` is called from `src/hooks.ts:3400-3401`. `removeKiroHooks` is called from `src/hooks-cmd.ts:472`, `src/hooks.ts:4270` and `src/uninstall.ts:3067`. `uninstall` gates the built-in file on `ownsKiroHooks` (`src/uninstall.ts:629-633`).

**Result.** A user-written `teamai.json` or `teamai-team.json` without the markers is never overwritten or deleted: the write paths throw with a message to move the file aside.

**Not verified.**
- `uninstall` removes `teamai-team.json` only inside `removeKiroHooks` (`src/uninstall.ts:3065-3067`, `src/kiro-hooks.ts:188-192`). That call runs only when the plan holds `kiroHookFile`, and the plan sets it only when `teamai.json` is teamai's (`src/uninstall.ts:629-633`). A team file stays behind when `teamai.json` is absent or not teamai's.
- The `teamai-team-` check is a prefix test (`src/kiro-hooks.ts:53-62`). A file counts as teamai's when every hook name starts with that prefix, and an empty list counts too. So a hand-written `teamai-team.json` whose hooks all carry the prefix is overwritten or removed. A file with any other name makes `reconcileKiroTeamHooks` throw (`:68-69`).

---

## 5. The push --file refusals

**Rule.** `pushFile` refuses in two layers. Layer one checks flags and the path with no repo (`destinationOf`, `src/push-file.ts:63-84`). Layer two checks the team repo's tree (`placementAt`, `src/push-file.ts:301-334`). Every refusal goes through `refuse(message, code)` (`src/push-file.ts:87-90`), which prints the message with `log.error` and sets `process.exitCode` to `code`, default 1. A code of 2 marks a usage error.

**Every refusal, in the order a run reaches it.**

| # | Condition | Message (abridged; full text in source) | Exit code | Location |
|---|---|---|---|---|
| 1 | `--file` without `--path`, or `--path` without `--file` | `--file and --path go together: ...` | 2 | `src/push-file.ts:101-104` (message at 102) |
| 2 | `--path` combined with `--skill`, `--role`, `--project`, `--shared`, `--all` or `--carried` | `--path names the destination, so it cannot be combined with ...` | 2 | `src/push-file.ts:107-111` (message at 108) |
| 3 | Path has a backslash, is absolute, or has an empty, `.` or `..` segment | `... is not a path inside the team repo. Give a relative path with "/" ...` | 2 | `src/push-file.ts:66-68`, returned to `src/push-file.ts:115-118` and refused at 116 |
| 4 | Path's first segment is not a placeable type, or the path has fewer than 2 segments | `... is not under a team resource directory. ...` | 2 | `src/push-file.ts:72-74` |
| 5 | Path under `benchmarks/` that does not match the task pattern `benchmarks/[<namespace>/]<suite>/tasks/<task>.yaml` | `... is not a benchmark task path. ...` | 2 | `src/push-file.ts:77-81` (message at 80) |
| 6 | `--file` does not exist or is not a regular file | `<file> is not a file. Give the local file to push with --file.` | 2 | `src/push-file.ts:122-126` (message at 125) |
| 7 | Non-self team repo whose path is not a dedicated git root | `Cannot push: team repo path is not a dedicated git root. Run teamai init ...` | 1 | `src/push-file.ts:134-137` (message at 135) |
| 8 | Another pull or push holds the sync lock for this project | `Another teamai pull/push is in progress for this project. ...` | 1 | `src/push-file.ts:142-145` (message at 143) |
| 9 | `--branch` names the team repo's default branch | `--branch <default> is the team repo's default branch, so the file would skip review. ...` | 2 | `src/push-file.ts:187-191` (message at 188) |
| 10 | Fetch of `origin/<default>` fails | `Could not fetch <default>: <error>` | 1 | `src/push-file.ts:196-203` (exit set at 200) |
| 11a | A directory on the path is a symlink in the team repo tree | `<path> goes through the symlink <dir> in the team repo, so it is not pushed. ...` | 2 | `src/push-file.ts:314-316` (code at 315) |
| 11b | A directory on the path is a file in the tree | `<path> goes through the file <dir> in the team repo, so it is not pushed. ...` | 2 | `src/push-file.ts:318-320` (code at 319) |
| 11c | The destination exists as a non-blob entry, or as a symlink | `<path> is not a regular file in the team repo, so it is not pushed. ...` | 2 | `src/push-file.ts:325-327` (code at 326) |
| 11d | A benchmark task whose suite has no `suite.yaml` blob | `<suite>/suite.yaml does not exist, so <path> belongs to no suite. ...` | 1 | `src/push-file.ts:329-331` (code at 330) |
| 12 | Destination already holds these bytes on the default branch, but an open request for `--branch` still proposes other bytes | `The open pull request <pr> still proposes other bytes for <path>, ...` | 1 | `src/push-file.ts:219-227` (message at 226) |
| 13 | `--branch` already exists on origin, and no open pull request of it is found | `--branch <branch> already exists on origin and teamai found no open pull request of it, ...` | 2 | `src/push-file.ts:249-253` (message at 250) |
| 14 | `git push` of the new commit fails | `Push failed: <error>` | 1 | `src/push-file.ts:275-280` (exit set at 277) |
| 15 | Opening or updating the pull request fails | No message here; exit 1 | 1 | `src/push-file.ts:161-164` (exit at 163) |

The exit code of row 11 is taken from `placement.code` (`src/push-file.ts:208-209`). The `Placement` type carries it (`src/push-file.ts:294`).

**Not refusals, for contrast.** Same bytes already on the default branch with no open request print "No changes to push" and do not set an exit code (`src/push-file.ts:231`). A dry run prints what it would do and sets no exit code (`src/push-file.ts:236-241`).

**Result.** Usage errors exit 2 and environment or state errors exit 1. The symlink-in-path refusal (row 11a) exits 2, with the message at `src/push-file.ts:315`.

**Not verified.**
- `autoDetectInit` (`src/push-file.ts:130`) and `assertNotReadOnly` (`:131`) can throw. A read-only HTTP team throws from `src/read-only.ts:10-17`. Any throw reaches the command boundary `reportCommandError` (`src/index.ts:91-97`), which logs one line and exits 1.
- `createPrWithFallback` (`src/push.ts:436`, called at `src/push-file.ts:161`) returns `null` after it prints `Failed to create PR: <error>`, `Branch <name> has been pushed. You can create a PR manually.`, and a provider hint (`src/push.ts:486-511`). `pushFile` then sets exit code 1 (`src/push-file.ts:162`).
- The route: `--file <local file>` is an option of `push` (`src/index.ts:247`), and its action calls `pushFile` when `isFilePush(options)` holds (`src/index.ts:257-263`).
