# teamai validation questions, run 316

Method: the candidate files were chosen with `random.Random(316).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/autocompact-reconcile.ts`, `src/viz-render.ts`, `src/agy-hook-io.ts`, `src/viz.ts`, `src/hook-dispatch.ts`, `src/agent-version.ts`, `src/votes.ts`, `src/doctor.ts`.

Run 315 scored 75.0%. Runs 315 and 316 are not a pair, because run 315 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `autoCompactRecordPath`, and what does it return? |
| 2 | 1 (component responsibility) | Which module exports `renderReport`, and what does it render? |
| 3 | 1 (component responsibility) | Which module exports `stdinString`, and what does it read from a hook payload? |
| 4 | 1 (component responsibility) | Which module exports `clearVersionCache`, and what does it clear? |
| 5 | 2 (call relationships) | Which module calls `migrateV1ToV2`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `reconcileAutoCompactLocked`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `agyHookReply` return text for an event that `agyHookPayload` rejects? |
| 8 | 4 (where data is stored) | Where is `CURSOR_HOOK_CONTEXT_LIMIT` defined, and what value does it hold? |
| 9 | 5 (error or failure) | What does `loadAutoCompactRecord` return when the record file is missing? |
| 10 | 5 (error or failure) | What does `readUserVotesFromContent` return for content that is not valid YAML? |
| 11 | 6 (knowledge boundary) | How many agents can `getAgentVersion` query per second for a team with one million agents? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `renderDashboardReport` produces identical HTML on Windows and macOS for the same data? |
