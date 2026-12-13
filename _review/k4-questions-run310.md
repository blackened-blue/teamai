# teamai validation questions, run 310

Method: the candidate files were chosen with `random.Random(310).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/push-namespaces.ts`, `src/claude-hook-host.ts`, `src/default-scorers.ts`, `src/self-improvement.ts`, `src/env-reserved.ts`, `src/dashboard-html.ts`, `src/git-exclude.ts`, `src/recall-toggle.ts`.

Run 309 scored 50.0%. Runs 309 and 310 are not a pair, because run 309 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `NAMESPACE_AXIS`, and what does it describe? |
| 2 | 1 (component responsibility) | Which module exports `claudeHookUsesPowerShell`, and what does it decide? |
| 3 | 1 (component responsibility) | Which module exports `getDashboardHtml`, and what does it return? |
| 4 | 1 (component responsibility) | Which module exports `recallStatus`, and what does it print? |
| 5 | 2 (call relationships) | Which module calls `reservedTeamEnvKeys`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `isPlaceableType`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `DefaultScorers.isName` accept a name that is listed in `NAMES`? |
| 8 | 4 (where data is stored) | Where is `MCP_EXCLUDE_START` defined, and what text does it hold? |
| 9 | 5 (error or failure) | What does `recallEnable` do when the team has no recall setting? |
| 10 | 5 (error or failure) | What does `claudeHookOtherHostSkip` return when the hook is not from another host? |
| 11 | 6 (knowledge boundary) | How many dashboard pages can `getDashboardHtml` render per second for a team with one million members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `removeRecallAgentAndRule` removes the same files on Windows and macOS? |
