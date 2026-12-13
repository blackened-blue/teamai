# teamai validation questions, run 315

Method: the candidate files were chosen with `random.Random(315).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/launch-context.ts`, `src/shared-instruction-source.ts`, `src/launch-registry.ts`, `src/hooks.ts`, `src/agy-hook-io.ts`, `src/import.ts`, `src/recall-quality.ts`, `src/score-drain.ts`.

Run 314 scored 50.0%. Runs 314 and 315 are not a pair, because run 314 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `RUN_MODES`, and what values does it list? |
| 2 | 1 (component responsibility) | Which module exports `LAUNCH_ORDER`, and what does its order decide? |
| 3 | 1 (component responsibility) | Which module exports `agyToolsFor`, and what does it map? |
| 4 | 1 (component responsibility) | Which module exports `readRecallQuality`, and what does it read? |
| 5 | 2 (call relationships) | Which module calls `shadowedSharedInstructionFiles`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `recordRecallQuality`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `agyHookPayload` return a payload for a `prompt-submit` event with an invocation count above zero? |
| 8 | 4 (where data is stored) | Where is `OPENCLAW_TOOLS` defined, and what tools does it list? |
| 9 | 5 (error or failure) | What does `readRecallQuality` return when no recall quality record exists for the session? |
| 10 | 5 (error or failure) | What does `Drain.drainsUnattendedRun` return when the run is attended? |
| 11 | 6 (knowledge boundary) | How many recall queries can `recordRecallQuality` record per second for a team with one million members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `importCmd` imports the same learnings on Windows and macOS for the same source? |
