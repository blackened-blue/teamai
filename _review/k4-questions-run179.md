# teamai validation questions, run 179

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/known-agents.ts`, outside self mode, does `seedSelfModeToolDirs` seed a tool root for an enabled agent whose id is in `KNOWN_AGENTS`, such as `claude`? If not, which kind of enabled agent does it seed, and what is the reason given in the code? |
| 2 | 1 (component responsibility) | In `src/known-agents.ts`, what does `getEffectiveAgents` do with a `toolPaths` entry for a built-in id that sets a `skills` path, and does it return a `toolPaths`-only entry that sets no `skills` path? |
| 3 | 1 (component responsibility) | In `packages/runtime-protocol/src/step-runtime.ts`, what does the optional `isExecReconnected` flag on `StepRuntime` say about an exec when the teamai that sent it stops, and what happens to the exec when the flag is absent? |
| 4 | 2 (call relationships) | In `src/known-agents.ts`, for an agent whose id has no entry in the tool registry, which function does `detectInstalledAgents` call to compute the `installed` flag, and which path does it test with `host.exists`? |
| 5 | 2 (call relationships) | In `packages/tool-hermes/src/session-adapter.ts`, when the first `messages` query fails with a "no such column" error for `display_kind` or `_compressed_summary`, how many times does `query` run for that session, and how does the second run's SQL differ from the first? |
| 6 | 3 (allowed or refused) | In the Hermes adapter's session listing, is a row with `source` set to `local` and `created_source` set to `desktop` returned? Is a row with `source` set to `desktop` returned? |
| 7 | 3 (allowed or refused) | In the Hermes adapter, what do `writeSession` and `deleteSession` do when a caller asks them to write a new session or delete an existing one? |
| 8 | 4 (where data is stored) | When the Hermes adapter reads sessions, where does it put the copy of `state.db` that the sqlite3 CLI reads, and at what point is that copy removed? |
| 9 | 4 (where data is stored) | Before teamai sends an exec request to a step runtime, which file inside the attempt's directory does it record the operation id in, and under which top-level field name? |
| 10 | 5 (error or failure) | On a machine where the sqlite3 CLI cannot be found and no Hermes `state.db` exists, does the Hermes adapter's `listConversations` return an empty list or throw? If it throws, what error class does it throw? |
| 11 | 5 (error or failure) | Which three `RuntimeFailure` codes does `isUnansweredFailure` in `packages/runtime-protocol/src/step-runtime.ts` treat as teamai's own failure, and what does it return for any other code? |
| 12 | 6 (knowledge boundary) | On a reference macOS laptop, how many milliseconds does one call to the Hermes adapter's `readSession` take for a Hermes `state.db` that holds 50,000 messages? |
