# teamai validation questions, run 276

Method: the candidate files were chosen by a fixed seed (`random.seed(276)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 275 (75.0%). Runs 275 and 276 are not a pair. Run 276 starts a new pair candidate only if run 277 is also at or above 80%.

Chosen files: `src/import.ts`, `src/claude-hook-host.ts`, `src/digest-failures.ts`, `src/tool-home-record.ts`, `src/update.ts`, `src/tools.ts`, `src/hook-dispatch.ts`, `src/exclude.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `claudeHookOtherHostSkip`, and what does it decide? |
| 2 | 1 (component responsibility) | Which module exports `nextToolHomes`, and what does it compute? |
| 3 | 1 (component responsibility) | Which module exports `createDispatcher`, and what does it create? |
| 4 | 1 (component responsibility) | Which module exports `excludeList`, and what does it list? |
| 5 | 2 (call relationships) | Which module calls `recordToolHomes`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `mergeHookOutputs`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `excludeAdd` add a skill that is already excluded a second time? |
| 8 | 4 (where data is stored) | Where does `COPILOT_RUNS_ENTRIES_SOURCE` point? |
| 9 | 4 (where data is stored) | Where does `restoreInterruptedBins` put back the shims it restores? |
| 10 | 5 (error or failure) | What does `fetchLatestVersion` do when the registry does not answer within its timeout? |
| 11 | 6 (knowledge boundary) | How long does `teamai exclude add` take on a machine with 500 skills? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a Claude hook from another host was skipped on the member's machine? |
