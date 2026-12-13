# teamai validation questions, run 325

Method: the candidate files were chosen with `random.Random(325).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. Seeds 321 to 325 reproduce the eight files of their runs. The questions were written by a fresh `claude -p` process started outside the knowledge base, with read access only to the eight chosen files and grep within `src/` for callers. It did not read the knowledge base. The answer key was not given to the answering agent.

Chosen files: `src/cli-int.ts`, `src/codex-project-trust.ts`, `src/codex-team-hooks.ts`, `src/dashboard.ts`, `src/push-file.ts`, `src/read-only.ts`, `src/section-patcher.ts`, `src/skill-recommend.ts`.

| No. | Type | Question |
| --- | --- | --- |
| 1 | 1 (component responsibility) | Which module exports `parseIntOption`, and what does it do? |
| 2 | 1 (component responsibility) | Which module exports `codexProjectTrust`, and what does it do? |
| 3 | 1 (component responsibility) | Which module exports `pushFile`, and what does it do? |
| 4 | 1 (component responsibility) | Which module exports `getRecommendations`, and what does it do? |
| 5 | 2 (call relationships) | Which module calls `isFilePush`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `runCodexDispatcher`, other than its own file? |
| 7 | 3 (allowed or refused) | Which team-path inputs does `destinationOf` refuse, and what does it return for an allowed benchmark task path? |
| 8 | 4 (where data is stored) | Where is `LOOKUP_TIMEOUT_MS` defined, and what does it hold? |
| 9 | 5 (error or failure) | What does `dispatchedCodexHooks` return when the project has no record in the index? |
| 10 | 5 (error or failure) | What does `patchManagedSection` report when the slug is not in the markdown? |
| 11 | 6 (knowledge boundary) | How long does one `pushSessions` run inside `startDashboard` take on a 100,000-event events file? |
| 12 | 6 (knowledge boundary) | How long does a concurrent `setCodexDispatcherHooks` call wait for the index lock on a loaded machine? |
