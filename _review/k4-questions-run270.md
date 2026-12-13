# teamai validation questions, run 270

Method: the candidate files were chosen by a fixed seed (`random.seed(270)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. `src/cli.ts` has no export, so its question is about its top-level behaviour. The questions were written from export and file names only. This is a fresh confirmation round after run 269.

Chosen files: `src/default-driver.ts`, `src/import-mr.ts`, `src/votes.ts`, `src/cli.ts`, `src/stats.ts`, `src/remove.ts`, `src/types.ts`, `src/graph-aggregate.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveDefaultDriver`, and what does it resolve? |
| 2 | 1 (component responsibility) | Which module exports `fetchMR`, and what does it fetch? |
| 3 | 1 (component responsibility) | Which module exports `pruneUpvoteLedger`, and what does it prune? |
| 4 | 1 (component responsibility) | Which module exports `aggregateUsage`, and what does it aggregate? |
| 5 | 2 (call relationships) | Which module calls `parseInstallScope`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `aggregateGlobalGraph`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `src/cli.ts` load the command table when it runs as a fleet guardian? |
| 8 | 4 (where data is stored) | Where does `withVotesLock` take its lock? |
| 9 | 4 (where data is stored) | Where does `FLEET_GUARDIAN_ENV` come from? |
| 10 | 5 (error or failure) | What does `loadUserVotes` do when the votes file cannot be read? |
| 11 | 6 (knowledge boundary) | How long does `teamai stats` take on a machine with 10,000 sessions? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a voter's upvote was counted by the dashboard? |
