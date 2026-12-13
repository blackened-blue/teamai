# 75. Deep Branches, Round 31
<!-- search-anchor: Deep Branches, Round 31, src/pull.ts, src/score-drain.ts, src/score-commands.ts, src/dashboard.ts, src/dashboard-collector.ts, src/cursor-user-rules.ts, src/index.ts, src/session-flow/sync.ts, src/hook-handlers.ts, packages/shared/src/log.ts, repoKey, repoLabel, logSyncDetail, finishSessions, scoreCommand, teamai-share-session, publishPendingRecords, saveSessionLocked, isFold, cursorUserRulesDir, rebuildSessions, scopedEvents -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: events payload builder, pull verbose output, drain side steps, session rename path, cursor rules no-op exits, drain conflict code |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Scope: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (verified with `git rev-parse HEAD`). Read-only: no build, test run, or command that writes to ~/.teamai or the team repo. Every `file:line` below was read in this round unless marked otherwise. Line numbers refer to that commit.

---

## 1. Dashboard /events connect payload

**Rule.** Each new `GET /events` connection receives one SSE frame at connect time. Its `data` is the JSON array that `rebuildSessions` builds from the events of the requested workspace scope plus the session outcomes. Later pushes (file watch) use the same builder and are not part of the connect payload.

**Code path.**
- Route match: `src/dashboard.ts:910` (`if (url.pathname === '/events')`).
- Scope id is read from the `workspace` query parameter: `src/dashboard.ts:520`, and the same handler reuses it at `src/dashboard.ts:919` (`clientScopes.set(res, scopeId)`).
- SSE headers, leading newline, client registration: `src/dashboard.ts:912-920`.
- Scoped events: `src/dashboard.ts:79-85` (`scopedEvents`). It reads all events, finds the workspace whose id matches, and returns `workspaceEvents(...)` for it; otherwise it returns all events.
- Connect send: `src/dashboard.ts:922-925`. It reads `scopedEvents(scopeId)` and `readSessionOutcomes(eventsPath)` in parallel (`:923`), calls `rebuildSessions(events, outcomes)` (`:924`), and writes `data: ${JSON.stringify(sessions)}\n\n` (`:925`).
- Errors on the connect send are swallowed: `src/dashboard.ts:926-928`.
- Outcome reader: `src/dashboard-collector.ts:1759` (`readSessionOutcomes`, returns `SessionOutcomeEvent[]`).

**Builder.** `src/dashboard-collector.ts:1890` is the signature `rebuildSessions(events, outcomes = [])`, returning `DashboardSession[]`.
- Outcomes are grouped per session id first: `src/dashboard-collector.ts:1895-1897`.
- A session object is created on its first event, with `status: 'running'`, `repoKey`, `repoLabel`, `prompts: []`, `interventions` zeroed, and `outcomes: delivered.get(...)`: `src/dashboard-collector.ts:1904-1922`.
- Each session is pushed to the result: `src/dashboard-collector.ts:2024`.
- Sort: active sessions first, stopped last, then longest runtime first: `src/dashboard-collector.ts:2027-2041`.
- Return: `src/dashboard-collector.ts:2042`.

**Payload fields.** A JSON array of `DashboardSession` objects (`src/types.ts:2415-2459`): `sessionId`, `tool`, `status`, `cwd`, `repoKey`, `repoLabel`, `promptSummary`, `lastActivity`, `startedAt`, `lastTool`, `prompts`, `stoppedOutput`, `stoppedAt`, optional `monitorPid`, `interventions` (`interrupt`, `toolReject`, `correction`), `interventionCount`, `promptCount`, `tokens`, `outcomes`.

**Result.** One SSE frame per connection, containing the full scoped session list. A client without a valid workspace id receives every session.

**Not verified.** The client-side handling of the frame was not read. The connect payload is not filtered by `repoKey` on the server beyond the workspace scope.

---

## 2. Pull --verbose output

**Rule.** `--verbose` is a global option. It turns on the debug console stream and adds two listing blocks to pull output: item names in a dry run, and `updated:` names for skills in a real pull. It does not change the `new:` line or the summary lines.

**Option wiring.**
- Global option definition: `src/global-options.ts:8` (`'-v, --verbose'`, "Verbose output").
- Registered on the root program: `src/index.ts:130`.
- Read in the root `preAction` hook (`src/index.ts:133`): `if (opts.verbose) setVerbose(true);` at `src/index.ts:151`.
- `pull` receives the global options: `src/index.ts:269-283`. `pull(options: GlobalOptions, ...)` is at `src/pull.ts:3777`.

**Logger gate.**
- `log.debug` writes to debug.log always, and prints to the console only when `verboseEnabled` is set and not silent: `packages/shared/src/log.ts:90-94` (gate at `:93`).
- `log.dim` is not gated by verbose; it prints unless silent: `packages/shared/src/log.ts:96-98`.
- `src/pull.ts` contains 68 `log.debug` calls (counted with grep; not each one read). They appear only under `--verbose`.

**Extra lines.**
1. **Dry run, per type, item names.** Condition: `options.dryRun` (`src/pull.ts:2815`) and `options.verbose` (`src/pull.ts:2835`). It prints one dim line per item name, `  <name>` (`src/pull.ts:2836-2837`), after the `[dry-run] Would pull ...` summary lines (`src/pull.ts:2826-2833`). It applies to every resource type, not only skills.
2. **Real pull, skills only, updated names.** `logSyncDetail` is called with `!!options.verbose` (`src/pull.ts:2887`) only when `canReceive` (`src/pull.ts:2885`) and `type === 'skills'` (`src/pull.ts:2886`). Inside `logSyncDetail` (`src/pull.ts:635-665`), the line `    updated: <names>` prints only when `verbose && updated.length > 0` (`src/pull.ts:661-663`). `updated` is the items whose names already exist locally (`src/pull.ts:645`).
3. **Not verbose-gated.** For skills, the `    new: <names>` line prints whenever there are new items (`src/pull.ts:655-656`). Non-skill types print only the `Synced N <type>` line (`src/pull.ts:2888-2893`) and no name list.

**Result.** Without `--verbose`: summary lines and, for skills with new items, a `new:` line. With `--verbose`: additionally `updated:` names for skills, dry-run item names for every type, and debug-level lines.

**Not verified.** The exact text of each of the 68 `log.debug` calls was not read.

---

## 3. Score --drain side steps

**Rule.** `teamai score --drain` runs, for each scope the directory reaches, a fixed sequence. The scoring itself is the teamai-finished-sessions run (`finishSessions`). The other steps are publish steps, pending data, session archive, and usage. Per scope, the order is:

**Entry.**
- Option help: `src/index.ts:1064`. It names the same steps listed here, and ends "exits 1 only when a judgment, a publish or that run failed".
- `drainHere` (`src/score-commands.ts:243-248`): reaches the scopes with `FinishedSessions.reachedScopes(process.cwd())` (`:245`), calls `Drain.run(scopes, { mode: resolveRunMode(process.env) })` (`:245`), prints with `Drain.print` (`:246`), and sets exit code 1 when `Drain.hasFailed` (`:248`).
- `scoreCommand` takes this path only when `drain` is set, `scorer` is empty, and every other option is `undefined` or `false` (`src/score-commands.ts:255-256`).

**Sequence in `run()` (`src/score-drain.ts:376-414`), per scope:**
1. Load the team config: `src/score-drain.ts:377`.
2. **Unattended captures finished.** Only in `unattended` mode: `src/score-drain.ts:382`, which calls `finishUnattended` (`:98-103`). It marks each unattended captured session as drained.
3. **Scoring (finished-sessions run).** `finishSessions` at `src/score-drain.ts:383`. It starts teamai-finished-sessions (`startHere`, `:285`), decides the driver (`:251`), drives the run (`:275`), and reads the result (`readDriven`, `:229`). A run may work until its own deadline, else 30 minutes after it started, before a later start takes the data home (`holdsUntil`, `src/session-flow/finished-sessions.ts:413`, `:431-435`). Inside it, a finished `teamai-share-session` publish step counts as an archived captured session (`readPublish`, `src/score-drain.ts:188-190`).
4. **Publish workflow run records.** `src/score-drain.ts:395`, function at `:326`. Publishes queued run records through `publishPendingRecords`; failures become `unpublished` entries of kind `runRecords` (`:326-343`).
5. **Publish labels.** `src/score-drain.ts:398`, function at `:346`. Calls `LabelStore.publish`; `unsupported` is not an error (`:346-365`).
6. **Pending data.** `src/score-drain.ts:401`, function at `:371-373`. Calls `DataBranches.sendPending` and keeps the messages, except the `teamai-reports` message when run records or labels are still pending (`hasReportsPending`).
7. **Session archive of step sessions.** Condition: `SessionPolicy.publish(config, team).policies[mode].policy === 'auto'` (`src/score-drain.ts:403`). Calls `SessionPublish.steps` (`:404`), and failures become `unpublished` entries of kind `sessions` (`:405-406`).
8. **Usage report.** Condition: `usesBranchWorktree(config) && isUsageReportEnabled(config, team ?? {})` (`src/score-drain.ts:410`). Calls `reportUsage` (`:411`), which writes `stats/<username>.yaml` (`src/team-push.ts:1230`).

Step 2 is the only step that depends on the run mode inside `run()`; steps 3 to 8 run in every mode, and step 7 also depends on the `sessions.publish` policy for the mode.

**Usage citation check.** The help text at `src/index.ts:1064` says "report usage to stats/<member>.yaml". The code writes `stats/${username}.yaml` (`src/team-push.ts:1230`); the name differs only in wording (`username` vs `member`). The help's exit-code clause "exits 1 only when a judgment, a publish or that run failed" is narrower than the code: `hasFailed` (`src/score-drain.ts:473-474`) also returns 1 when `dataPending` is non-empty (step 6) or when a usage report was not delivered (`result.usage.some(!reported)`). This is a documentation gap, not a behavior gap.

**Result.** Printed by `print` (`src/score-drain.ts:543-549`) as success lines for judged passes and sessions, run records, labels, captured archives, and step sessions (`:490-507`), then left-open and failure lines (`:517-541`).

**Not verified.** `DataBranches.sendPending` (`src/utils/data-branches.ts:214-218`) returns the pushes that did not deliver, each with a message. Its internals, and those of `LabelStore.publish`, `publishPendingRecords` and `SessionPolicy.publish` (call sites at `src/score-drain.ts:346-365`, `:326-343`, `:403`), are outside this note. Whether the shipped `teamai-finished-sessions` workflow archives sessions through a `teamai-share-session` publish step was not read; the claim rests on the comment at `src/score-drain.ts:188-190`.

---

## 4. Session rename plain path

**Rule.** When a session repo directory moves from its legacy `%XX` name to the current encoded name, and the destination does not already exist, the move is a plain `renameSync`. It is committed only if the archive tracks committed files under the old name.

**Code path** (`src/session-flow/sync.ts`).
- Caller: `saveSessionLocked` calls `moveRepoDirToCurrentName(repoId)` (`src/session-flow/sync.ts:1194`).
- Method start: `src/session-flow/sync.ts:829`.
- Guards that return without moving:
  - no repo identity: `:830`;
  - names equal (no legacy name): `:834`;
  - legacy directory absent: `:838`;
  - local uncommitted changes to committed files under either name: `:843` (`git status --porcelain --untracked-files=no`);
  - symlinked ancestors: `:844-845`.
- Fold check: `const isFold = fs.existsSync(to);` (`:848`).
- **Plain rename branch** (`isFold` false): `fs.renameSync(from, to);` (`:855`), and `added` = the committed files mapped to the new prefix (`:856`).
- The fold branch (`isFold` true) is at `:853` (`foldPercentRepoDir`) and is out of scope here.
- Commit: `if (committed.length === 0) return;` (`:859`), then `git add` and `git commit -m "sessions: move <from> to <to>"` (`:862-864`).
- Rollback on commit failure: for the plain branch, `fs.renameSync(to, from);` (`:876`), then a warning that the move stays under its old name (`:880`).

**Name helpers.** `encodeRepoIdentity` (current name, `src/session-flow/sync.ts:268`) and `percentEncodedRepoDirName` (legacy `%XX` name, `:284`).

**Observed behavior.** On the plain branch, the directory is renamed on disk even when it tracks no committed file. The commit is then skipped (`:859`), so the rename is not committed. This follows from the order of `:855` and `:859`.

**Not verified.** The session-level rename (the `retired` name used in `saveSessionLocked`, `src/session-flow/sync.ts:1190-1200`) is outside this note; the lines read are `:1184-1196` and `:1206-1216`. The archive lock that wraps this call was not read.

---

## 5. Cursor user rules no-op exits

**Rule.** The `cursor-user-rules` session-start hook adds text only when Cursor's own walk does not reach the user-scope rules directory and the text fits under the hook limit. Every other case returns `null`, which is a no-op.

**Handler exits** (`src/hook-handlers.ts:1160-1172`):
- Not cursor, or no config: `src/hook-handlers.ts:1162` returns `null`.
- No working directory from stdin: `src/hook-handlers.ts:1165` returns `null`.
- Module returns null text: `src/hook-handlers.ts:1169` returns `null`.

**Module exits** (`src/cursor-user-rules.ts`, `cursorUserRulesContext`, `:63-83`):
- **User config missing, or cursor excluded for the user:** `src/cursor-user-rules.ts:67` returns `null`. The config is loaded at `:65` (the user config is used directly when the scope is user).
- **Team config missing:** `src/cursor-user-rules.ts:68-70` returns `null` when `loadTeamConfig` gives nothing.
- **Rules directory absent (no files-channel directory for Cursor):** `cursorUserRulesDir` (`:43-47`) returns `undefined` unless the Cursor rules placement is a `dir` in the `files` channel (`ownOf` at `src/locate.ts:420-421` returns `null` for any other channel). `src/cursor-user-rules.ts:71-72` returns `null` when it is `undefined`.
- **Walk already reaches the directory (workspace under home):** `src/cursor-user-rules.ts:73` returns `null` when `cursorWalkReaches(workspace, rulesDir)` (`:29-40`) is true.
- **Empty text:** `cursorUserRulesText` (`:50-55`) returns `null` when neither part is non-empty (`:51-54`). `teamRulesContext` returns `null` for an empty string (`src/resources/rules.ts:2114-2117`), and `:52` drops falsy parts.
- **Over the size limit:** `src/cursor-user-rules.ts:76-80` logs a debug line and returns `null` when `text.length > CURSOR_HOOK_CONTEXT_LIMIT`. The limit is `10_000` (`src/hook-dispatch.ts:74`).

**Related exit in the dispatcher (not specific to this module).** When the merged reply of a Cursor session-start hook is over the limit and some handler has `yieldsToContextLimit` (this handler does, `src/hook-handlers.ts:1364`), the dispatcher drops that handler's output if the rest fits (`src/hook-dispatch.ts:294-305`).

**Not verified.** The code does not check whether the rules directory exists on disk. "Rules directory missing" means the locate result has no `dir` placement. No `fs` existence check on the directory is in `src/cursor-user-rules.ts` or the `cursorUserRulesDir` path (grep). Whether `locate` (`src/locate.ts:358`) stats the disk is outside this note.

---

## 6. Drain conflict error code

**Rule.** `--drain` combined with any other score option returns the error code `invalid_arguments` with the message `--drain goes alone: teamai score --drain`.

**Code.**
- Error: `src/score-commands.ts:154`: `if (options.drain) return failure('invalid_arguments', '--drain goes alone: teamai score --drain');`
- Envelope shape: `src/score-commands.ts:42-44` returns `{ error: { code, message } }`.
- Exit code: `src/score-commands.ts:36-40`; `writeEnvelope` sets `process.exitCode = 1` on any `error` envelope.
- Call path: `score(options)` calls `flagConflict(options)` first (`src/score-commands.ts:213-214`). `scoreCommand` reaches `score` only when the drain-alone condition at `src/score-commands.ts:255` is false, and then writes the envelope at `:266`.

**Conflict condition.** Any of these triggers the error: `--drain` with a non-empty `--scorer` list, or with any other option that is set (not `undefined` and not `false`) (`src/score-commands.ts:255`). A bare `--drain` takes the drain path (`:256`) and does not reach this error.

**Test.** `src/__tests__/score-drain.test.ts:968-992`. The case table at `:975-978` covers `--push` and `--scorer`; the assertion at `:992` checks `code: 'invalid_arguments'` with the message above.

**Not verified.** Only `--push` and `--scorer` are in the test table. Other combinations (for example `--driver`, `--label`) follow from the same guard but were not tested in this round.

---

## Summary of citations and unverified markers

- Sections: 6
- Explicit `file:line` citations: 82 (77 distinct locations)
- Open items in sections 3, 4 and 5: 5 (three, one and one).
