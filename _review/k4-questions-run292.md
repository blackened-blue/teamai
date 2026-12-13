# teamai validation questions, run 292

Method: the candidate files were chosen by a fixed seed (`random.seed(292)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 291 (58.3%). Runs 291 and 292 are not a pair. Run 292 cannot start a pair, because it is below 80%; the next pair candidate is runs 293 and 294.

Chosen files: `src/tool-home.ts`, `src/contribute.ts`, `src/tool-home-record.ts`, `src/git-hook.ts`, `src/copilot-hook-claim.ts`, `src/session-analytics.ts`, `src/workflow-published-runs.ts`, `src/hook-handlers.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `toolHome`, and what does it return? |
| 2 | 1 (component responsibility) | Which module exports `rebuildIndexAfterContribute`, and what does it rebuild? |
| 3 | 1 (component responsibility) | Which module exports `describeToolHomeChange`, and what does it describe? |
| 4 | 1 (component responsibility) | Which module exports `gitHookStatus`, and what does it report? |
| 5 | 2 (call relationships) | Which module calls `claimCopilotHookEvent`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `attributeByRepo`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `guardedGitHookLine` add a guard to a git hook line it writes? |
| 8 | 4 (where data is stored) | Where does `recordToolHomes` store the tool home it records? |
| 9 | 4 (where data is stored) | Where does `PublishedRuns` keep the list of runs it has published? |
| 10 | 5 (error or failure) | What does `describeMissingGitHook` say when the git hook is missing? |
| 11 | 6 (knowledge boundary) | How many contributions per minute can `contribute` process on a team of 10,000? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a Copilot hook event is claimed by one process only when two run at the same time on a member's laptop? |
