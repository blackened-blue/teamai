# teamai validation questions, run 169

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `packages/tool-cursor/src/cursor-store.ts`, `cursorBubbleCleanupWhere` builds the SQL condition that removes one composer's bubble rows. Which key range does it select, and why does it not use a `LIKE` pattern? |
| 2 | 1 (component responsibility) | In `packages/tool-cursor/src/cursor-store.ts`, `resolveCursorWorkspaceId` finds the Cursor workspace for a project folder. Which field of each `workspace.json` does it compare with the project path, how is that value normalized before the comparison, and what does it return as `id`? |
| 3 | 1 (component responsibility) | In `src/launch-context.ts`, which function returns the run mode together with its source and any ignored `TEAMAI_MODE` value, and which function adds the one-time stderr warning? What does `sessionRun` build from the mode? |
| 4 | 2 (call relationships) | Which logger methods in `packages/shared/src/log.ts` reach the debug-log file writer `writeToFile`, and at which level does each write? Which other module calls `writeToFile` directly? |
| 5 | 2 (call relationships) | During a Cursor session write, the Cursor adapter calls `registerCursorComposer` in `packages/tool-cursor/src/session-adapter.ts`. When that call returns `{ ok: false }`, does the write fail, and what does the caller record instead? |
| 6 | 3 (allowed or refused) | Run `teamai session migrate <session-id> -s claude-code -t agy --json` with a valid session id. Which error code comes back, and does TeamAI list or read any Claude Code session before it returns? |
| 7 | 3 (allowed or refused) | On Windows, can `teamai session migrate` use `cursor` as a write target? If it is refused, which reason label does the refusal carry, and which property of the platform facts causes it? |
| 8 | 4 (where data is stored) | When TeamAI registers a migrated Cursor session, does the SQL script with the full conversation text go into a temporary file or into the `sqlite3` process? Which database file does it write to on macOS, and what does it use on Linux when `XDG_CONFIG_HOME` holds only whitespace? |
| 9 | 4 (where data is stored) | Which path does `packages/shared/src/debug-log.ts` write its log to, and what decides the home directory that path is joined to? When the log is rotated, what name does the previous backup get? |
| 10 | 5 (error or failure) | A Cursor session has a transcript on disk, and the `sqlite3` CLI is not installed. When `deleteSession` runs in `packages/tool-cursor/src/session-adapter.ts`, what does it return, and is the transcript directory removed? |
| 11 | 5 (error or failure) | The TeamAI home existed when the process started, and an uninstall deletes it while the process is still running. A later `writeToFile` call in `packages/shared/src/debug-log.ts` then runs. Does that call recreate the directory, and does the caller see an exception? |
| 12 | 6 (knowledge boundary) | Measure the wall-clock time that `registerCursorComposer` takes on a macOS machine with a 2,000-message session. What is the measured value, and what would the repository itself tell you about it? |
