# K4 E2E validation, run 169

Baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Source: `_review/k4-questions-run169.md` (12 questions). Answers come from the knowledge base only, starting at `README.md` and following its routing rules. The repository was not read. Decline means the knowledge base does not cover the point.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 42 Module Detail Tool Packages, §tool-cursor, `src/cursor-store.ts` | DECLINED: no document names `cursorBubbleCleanupWhere`, its key range or the LIKE choice; the KB only says bubble keys are deleted at cursor-store.ts:638 and :744 | not checked | pending |
| 2 | 1 (component responsibility) | 42 Module Detail Tool Packages, §tool-cursor, `src/cursor-store.ts` | PARTIAL: the lookup reads `<root>/User/workspaceStorage` (resolveCursorWorkspaceId, :70); the workspace.json field, its normalization and the returned id are not in the KB, so declined | not checked | pending |
| 3 | 1 (component responsibility) | 33 Module Detail Root B, §launch-context.ts; 32 Module Detail Root A, §contribute session attribution | PARTIAL: explainRunMode(env) returns the mode, with an invalid TEAMAI_MODE kept as `ignored` (launch-context.ts:44-52); resolveRunMode adds the one-time stderr warning (:69-71); the KB does not say what sessionRun builds from the mode, so declined that part | not checked | pending |
| 4 | 2 (call relationships) | 41 Module Detail Packages Core, §log.ts and §debug-log.ts (Callers, Levels); 01 Shared Utilities, §Data Model | log.persist writes WARN (log.ts:84), log.error writes ERROR (:88; level inferred, the KB names only DEBUG and WARN explicitly), log.debug writes DEBUG (:91); log.info, log.warn, log.success and log.dim do not reach writeToFile; the only direct caller named is src/hook-fast-path.ts (:249, :291) | not checked | pending |
| 5 | 2 (call relationships) | 42 Module Detail Tool Packages, §tool-cursor, `session-adapter.ts` (writeSession, registerCursorComposer at :643) and `cursor-store.ts` (:586); 39 Module Detail Session Flow, §agent-session write (:346-379) | DECLINED for the second part: the KB lists the {ok:false} cases but does not say whether writeSession fails or what the caller records; the generic rollback in 39 runs only when a write throws, which does not settle this | not checked | pending |
| 6 | 3 (allowed or refused) | 39 Module Detail Session Flow, §session-migrate-cmd.ts (Target check :159-163, Source listing :166-219); 42 Module Detail Tool Packages, §tool-agy | agy writes none, so the target check refuses the write before any session is listed or read, and TeamAI reads no Claude Code session first; the exact error code for this branch is not stated, so declined that part (no_adapter is likely but unconfirmed) | not checked | pending |
| 7 | 3 (allowed or refused) | 39 Module Detail Session Flow, §agent-session noAdapter (:147-184); 42 Module Detail Tool Packages, §tool-cursor facts (`sqliteRegistrationOnWindows`, :515) and cursor-store (Windows state root null, :52) | Refused: migrate's target check calls noAdapter, whose win32 branch rejects a write to a platform whose facts set `sqliteRegistrationOnWindows`, which cursor does; the KB gives no reason label text, so declined that part | not checked | pending |
| 8 | 4 (where data is stored) | 42 Module Detail Tool Packages, §tool-cursor, `cursor-store.ts` (:530-534, :626-661); §tool-workbuddy (stdin, not Cursor) | macOS database: `~/Library/Application Support/Cursor/User/globalStorage/state.vscdb`; Linux uses `$XDG_CONFIG_HOME/Cursor` or `~/.config/Cursor`; the KB has no whitespace-only rule, and it does not say whether Cursor's SQL goes through stdin or a temp file (only WorkBuddy's stdin is documented), so both parts declined | not checked | pending |
| 9 | 4 (where data is stored) | 41 Module Detail Packages Core, §debug-log.ts (File, Rotation); 01 Shared Utilities, §Core Flows (Flow 3, home resolution) | Path is `<getUserHome()>/.teamai/debug.log`; getUserHome returns the install home when set, else memberHome, which reads HOME, then USERPROFILE, then os.homedir(); the rotated backup is `debug.log.1` and overwrites the previous backup | not checked | pending |
| 10 | 5 (error or failure) | 42 Module Detail Tool Packages, §tool-cursor, `session-adapter.ts` (deleteSession :760-783) | PARTIAL: deleteSession resolves the scoped transcript, unregisters best-effort (:783), then removes the session directory, so the transcript directory is removed; the return value on this branch and the missing-sqlite3 path are not stated, so declined those | not checked | pending |
| 11 | 5 (error or failure) | 41 Module Detail Packages Core, §debug-log.ts (Directory, Failure) and §Verified names | No recreation: ensureLogDir skips mkdir when the directory existed at process start and is now gone (debug-log.ts:48-57); no exception: writeToFile swallows every error and never throws, so the line is not written | not checked | pending |
| 12 | 6 (knowledge boundary) | README, §Cognitive boundary (explicitly not covered: performance, load and latency figures); 42 Module Detail Tool Packages, §tool-cursor (sqlite3 timeout :661, busy_timeout :626) | DECLINED: the KB holds no measured wall-clock time; the repository would show only configured limits (30 s sqlite3 timeout, 5 s busy_timeout), which are caps and not measurements; a real timing needs a run on macOS, which the KB does not record | not checked | pending |

## KB gaps

- **Q1, `cursorBubbleCleanupWhere`:** no document names the function, its key range, or why it avoids LIKE.
- **Q2, `resolveCursorWorkspaceId`:** the workspace.json field compared, its normalization, and the returned `id` are not documented.
- **Q3, `sessionRun`:** no document says what it builds from the run mode. Doc 32 cites only its call site in contribute.
- **Q5, Cursor write path:** the caller's handling of `{ ok: false }` from `registerCursorComposer` inside `writeSession` is not documented.
- **Q6 and Q7, refusal codes and labels:** the KB gives no error code for the read-only branch and no reason label for the win32 branch of `noAdapter`.
- **Q8, Cursor SQL transport:** stdin versus temp file is documented only for WorkBuddy, not Cursor.
- **Q8, whitespace-only `XDG_CONFIG_HOME`:** no document states how a whitespace-only value is treated.
- **Q10, `deleteSession` on the transcript branch:** the return value and the behaviour when sqlite3 is missing are not stated.
- **Q4, `log.error` level:** only DEBUG and WARN are named explicitly; ERROR is inferred.
- **Q12, performance:** no measured timings exist in the KB, by design (README boundary). A measurement needs a real macOS run.

## Code verification (run 169, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. |
| 2 | PARTIAL | The lookup root `<root>/User/workspaceStorage` was right. The `workspace.json` field, normalization and returned id were declined. |
| 3 | PARTIAL | `explainRunMode` keeps an ignored `TEAMAI_MODE` (`src/launch-context.ts:43-52`), and `resolveRunMode` prints the one-time warning (`:66-70`). `sessionRun` was declined. |
| 4 | CORRECT | `log.persist` writes `WARN`, `log.error` writes `ERROR`, `log.debug` writes `DEBUG` (`packages/shared/src/log.ts:84-91`). |
| 5 | NOT_IN_KB | Declined. |
| 6 | PARTIAL | The target check before any listing was stated. The error code was declined. |
| 7 | PARTIAL | The `noAdapter` path was stated. The reason label was declined. |
| 8 | PARTIAL | The macOS path `~/Library/Application Support/Cursor/User/globalStorage/state.vscdb` and the Linux path were stated. The SQL transport and whitespace rule were declined. |
| 9 | CORRECT | The log is `<getUserHome()>/.teamai/debug.log` (`packages/shared/src/debug-log.ts:27`), and the rotated backup is `debug.log.1` (`:14`). |
| 10 | PARTIAL | The transcript directory removal was stated. The return value and the missing-`sqlite3` path were declined. |
| 11 | CORRECT | `ensureLogDir` does not recreate a removed directory (`packages/shared/src/debug-log.ts:53-57`), and `writeToFile` swallows errors (`:99-100`). |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q4, Q9, Q11), PARTIAL 6/12 (Q2, Q3, Q6, Q7, Q8, Q10), INCORRECT 0/12, NOT_IN_KB 2/12 (Q1, Q5), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
