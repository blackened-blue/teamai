# teamai validation questions, run 312

Method: the candidate files were chosen with `random.Random(312).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/script-commands.ts`, `src/contribute.ts`, `src/section-patcher.ts`, `src/init.ts`, `src/bootstrap.ts`, `src/status.ts`, `src/hook-handlers.ts`, `src/dry-run-guard.ts`.

Run 311 scored 66.7%. Runs 311 and 312 are not a pair, because run 311 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `scriptRun`, and what does it run? |
| 2 | 1 (component responsibility) | Which module exports `hashBody`, and what does it hash? |
| 3 | 1 (component responsibility) | Which module exports `resolveInitProvider`, and what does it return for an unknown provider name? |
| 4 | 1 (component responsibility) | Which module exports `buildAdoptedSummary`, and what does it build? |
| 5 | 2 (call relationships) | Which module calls `joinSections`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `KEPT_UNTIL_CHECKOUT_SETTLED`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `dryRunRefusal` refuse a command that is listed in `DRY_RUN_PREVIEW`? |
| 8 | 4 (where data is stored) | Where is `ALL_PROJECTS_SELECTOR` defined, and what value does it hold? |
| 9 | 5 (error or failure) | What does `previewSelfBootstrap` return when the directory has no self-mode marker? |
| 10 | 5 (error or failure) | What does `readSelfModeMarker` return when the marker file is missing? |
| 11 | 6 (knowledge boundary) | How many hook events can `buildHandlerRegistry` register per second for a team with one million members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `hashBody` gives the same digest on Windows and macOS for the same text? |
