# teamai validation questions, run 182

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/bridged-team-hooks.ts`, which function decides how the decisions of several matching hooks combine for one event, and what does it do for a `PreToolUse` event when more than one hook blocks? |
| 2 | 1 (component responsibility) | In `packages/runtime-kit/src/journal.ts`, a hold file names a live process other than the caller, and the hold is older than the module's stale limit. Which function decides whether the caller waits or takes the hold over, and what happens to the stale hold before the caller tries again? |
| 3 | 1 (component responsibility) | In `packages/runtime-kit/src/places.ts`, which member of the object returned by `placeWork()` records that a person released a place, and which member makes a close wait for the work still under way in that place? |
| 4 | 2 (call relationships) | In `src/bridged-team-hooks.ts`, when a bridged tool's team-hook file is not a valid hook file, does `runBridgedTeamHooks` call `runEvent` for any hook? Which function builds the message written to stderr, and what is the call path from `runBridgedTeamHooks` to it? |
| 5 | 2 (call relationships) | In `packages/runtime-kit/src/journal.ts`, when `update(key, change)` on a record store finds that the record on disk cannot be read, which functions are called and in what order? Are `change` and the write function called at all? |
| 6 | 3 (allowed or refused) | With `TEAMAI_HOOKS_DISABLED=1` set on a machine, which entries in a bridged tool's team-hook file still run when `runBridgedTeamHooks` handles a `PreToolUse` event, and what test on the entry's description decides it? |
| 7 | 3 (allowed or refused) | Two calls to `hold(dir, 'k')` are made in the same process, and the first call's release function has not been called yet. Does the second call resolve, wait, or reject? What ends its wait? |
| 8 | 4 (where data is stored) | A record store is created with `recordStore('/x/dir', schema)`, and then `write('a/b c', record)` is called. Which file path holds the record, and what file mode does the record file end up with? |
| 9 | 4 (where data is stored) | While `hold(dir, key)` holds a key, where is its lock kept? How is the lock file's name derived from the key, and what text does the lock file contain? |
| 10 | 5 (error or failure) | A Hermes team-hook file contains the valid JSON object `{"hooks": "none"}`. Calling `runBridgedTeamHooks('hermes', 'PreToolUse', '{}')` returns a reply. What exit code, stdout, and stderr does it return? |
| 11 | 5 (error or failure) | A record file in a record store exists and holds valid JSON, but the JSON does not match the store's schema. What does `read(key)` return for that key? When `update(key, change)` is then called on the same key, is the file overwritten? |
| 12 | 6 (knowledge boundary) | On a typical macOS laptop, how many milliseconds does `runBridgedTeamHooks` take to answer a Kiro `PreToolUse` event when the team-hook file has five hooks, each running a shell command that exits 0? |
