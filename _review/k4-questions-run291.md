# teamai validation questions, run 291

Method: the candidate files were chosen by a fixed seed (`random.seed(291)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 290 (75.0%). Runs 290 and 291 are not a pair. Run 291 starts a pair candidate only if run 292 is also at or above 80%.

Chosen files: `src/section-patcher.ts`, `src/mr-hint.ts`, `src/stats.ts`, `src/scope-selection.ts`, `src/opencode-version.ts`, `src/workflow-drive.ts`, `src/code-knowledge-recall.ts`, `src/installations.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `patchManagedSection`, and what does it patch? |
| 2 | 1 (component responsibility) | Which module exports `takePendingMrHint`, and what does it take? |
| 3 | 1 (component responsibility) | Which module exports `aggregateUsage`, and what does it aggregate? |
| 4 | 1 (component responsibility) | Which module exports `saveScopeSelection`, and what does it save? |
| 5 | 2 (call relationships) | Which module calls `opencodeMajorVersion`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `driveRun`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `hashBody` give the same hash for two bodies that differ only in whitespace? |
| 8 | 4 (where data is stored) | Where does `saveScopeSelection` write the selected scope? |
| 9 | 4 (where data is stored) | Where does `stashMrHint` store the hint it stashes? |
| 10 | 5 (error or failure) | What does `registerRunningInstallation` do when the installations file cannot be written? |
| 11 | 6 (knowledge boundary) | How many sections can `splitToSections` split a 50 MB file into per second? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a recall query returns the same results on a member's machine as on the team's CI? |
