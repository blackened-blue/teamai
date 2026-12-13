# teamai validation questions, run 302

Method: the candidate files were chosen with `random.Random(302).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/push.ts`, `src/projects-cmd.ts`, `src/push-namespaces.ts`, `src/launch-context.ts`, `src/mr-hint.ts`, `src/default-scorers.ts`, `src/votes.ts`, `src/bridged-team-hooks.ts`.

Run 301 scored 41.7%. Runs 301 and 302 are not a pair, because run 301 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `collectUnsafeDirtyPaths`, and what does it collect? |
| 2 | 1 (component responsibility) | Which module exports `projectsMembers`, and what does it show? |
| 3 | 1 (component responsibility) | Which module exports `parseRemoteToRepo`, and what does it return for an unrecognised URL? |
| 4 | 1 (component responsibility) | Which module exports `isBridgedTeamHookTool`, and what does it decide? |
| 5 | 2 (call relationships) | Which module calls `withVotesLock`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `computeMrHintOutput`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isNestedPlaceableType` return true for `skills`? |
| 8 | 4 (where data is stored) | Where is `RUN_MODE_ENV` defined, and what name does it hold? |
| 9 | 5 (error or failure) | What does `explicitBranchRefusal` return when no branch is given? |
| 10 | 5 (error or failure) | What does `readUserVotes` return when the votes file does not exist? |
| 11 | 6 (knowledge boundary) | How many votes can `withVotesLock` process per second for a team with one million members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `bridgedTeamHookEvents` reads each tool's hook events identically on Windows and on macOS? |
