# teamai validation questions, run 251

Method: the candidate files were chosen by a fixed seed (`random.seed(251)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 250.

Chosen files: `src/mcp-git-exclude.ts`, `src/section-patcher.ts`, `src/init.ts`, `src/stats.ts`, `src/recall-log.ts`, `src/recall-toggle.ts`, `src/member-env.ts`, `src/env-commands.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `patchManagedSection`, and what does it patch? |
| 2 | 1 (component responsibility) | Which module exports `aggregateUsage`, and what does it aggregate? |
| 3 | 1 (component responsibility) | Which module exports `appendRecallLine`, and what does it write? |
| 4 | 1 (component responsibility) | Which module exports `envSet`, and what does it set? |
| 5 | 2 (call relationships) | Which module calls `excludeFromGit`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `memberEnvironment`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `envSet` set a variable that a team has marked read-only? |
| 8 | 4 (where data is stored) | Where does `recallLogPath` point? |
| 9 | 4 (where data is stored) | Where does `ensureExcludedFromGit` write its exclude entries? |
| 10 | 5 (error or failure) | What does `recallDisable` do when the recall agent file is missing? |
| 11 | 6 (knowledge boundary) | How long does `teamai stats` take on a machine with ten years of usage logs? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a member's AI tool actually read the injected section? |
