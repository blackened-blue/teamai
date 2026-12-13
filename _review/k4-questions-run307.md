# teamai validation questions, run 307

Method: the candidate files were chosen with `random.Random(307).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/score-commands.ts`, `src/package-info.ts`, `src/graph-aggregate.ts`, `src/tool-home-record.ts`, `src/shared-instruction-source.ts`, `src/global-options.ts`, `src/pid-monitor.ts`, `src/namespaced-entries.ts`.

Run 306 scored 66.7%. Runs 306 and 307 are not a pair, because run 306 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `scoreCommand`, and what does it score? |
| 2 | 1 (component responsibility) | Which module exports `getCurrentPackageName`, and what does it return? |
| 3 | 1 (component responsibility) | Which module exports `scopeGlobalGraph`, and what does it scope? |
| 4 | 1 (component responsibility) | Which module exports `existingSharedInstructionDirs`, and what does it check in the repo? |
| 5 | 2 (call relationships) | Which module calls `parseProcessTable`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `entryFileAbsolutePath`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `shadowedSharedInstructionFiles` treat a file in the preferred directory as shadowed? |
| 8 | 4 (where data is stored) | Where is `GLOBAL_OPTIONS` defined, and what does each entry hold? |
| 9 | 5 (error or failure) | What does `getParentPid` return when the process has no readable parent? |
| 10 | 5 (error or failure) | What does `entryLayout` return for an unknown entry type? |
| 11 | 6 (knowledge boundary) | How many scores can `scoreCommand` produce per second for a team with one million runs? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `aggregateGlobalGraph` gives the same graph on Windows and macOS for the same wiki? |
