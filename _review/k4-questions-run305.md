# teamai validation questions, run 305

Method: the candidate files were chosen with `random.Random(305).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/default-drivers.ts`, `src/recall-log.ts`, `src/rebuild-wiki-index.ts`, `src/instruction-targets.ts`, `src/save-session.ts`, `src/self-improvement.ts`, `src/git-exclude-notices.ts`, `src/pid-monitor.ts`.

Run 304 scored 75.0%. Runs 304 and 305 are not a pair, because run 304 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `shippedDriverFile`, and what file does it return for a driver name? |
| 2 | 1 (component responsibility) | Which module exports `rebuildWikiIndex`, and what does it rebuild? |
| 3 | 1 (component responsibility) | Which module exports `instructionHookText`, and what does it take as input? |
| 4 | 1 (component responsibility) | Which module exports `SelfImprovement`, and what does its `pick` decide? |
| 5 | 2 (call relationships) | Which module calls `deliversInstructionsByHook`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `localAgentGitExcludeNotices`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isBackgroundPull` count a call as a background pull when `silent` is true? |
| 8 | 4 (where data is stored) | Where does `RelatedRef` get its fields from, and where does a recalled doc record it? |
| 9 | 5 (error or failure) | What does `teamaiBin` return when the package manifest cannot be read? |
| 10 | 5 (error or failure) | What does `getProcessComm` return when the process does not exist? |
| 11 | 6 (knowledge boundary) | How many wiki pages can `rebuildWikiIndex` index per second for a wiki with one million pages? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `walkToNonShell` never returns a shell process on a Linux server with a custom shell? |
