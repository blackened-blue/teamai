# teamai validation questions, run 296

Method: the candidate files were chosen with `random.Random(296).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/cli-int.ts`, `src/env-exec.ts`, `src/import.ts`, `src/opencode-version.ts`, `src/session-owners.ts`, `src/builtin-hooks.ts`, `src/save-session.ts`, `src/recall-adoption.ts`.

Run 295 scored 66.7%. Runs 295 and 296 are not a pair, because run 295 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `parseIntOption`, and what does it do with a value outside the minimum or maximum? |
| 2 | 1 (component responsibility) | Which module exports `envExec`, and what does it run? |
| 3 | 1 (component responsibility) | Which module exports `importCmd`, and what does it import from? |
| 4 | 1 (component responsibility) | Which module exports `sharedSnapshotPath`, and what does it return? |
| 5 | 2 (call relationships) | Which module calls `commandSignalPolicy`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `resolveCliEntry`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isShellDependentTool` return true for a tool that needs a shell? |
| 8 | 4 (where data is stored) | Where is `TEAMAI_BIN_DIR` defined, and what value does it hold? |
| 9 | 5 (error or failure) | What does `opencodeMajorVersion` return when the `opencode` binary cannot be run? |
| 10 | 5 (error or failure) | What does `saveSession` do when it is run outside a session? |
| 11 | 6 (knowledge boundary) | How many sessions can `saveSession` save per second for a team of 50,000 members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `creditAdoptedDocs` credits the right documents when two members share one session ID? |
