# teamai validation questions, run 227

Method: the candidate files were chosen by a fixed seed (`random.seed(227)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 226.

Note: `src/cli.ts` has no export, so its question (row 1) is written from the file name only.

Chosen files: `src/kiro-hooks.ts`, `src/votes.ts`, `src/session-to-task.ts`, `src/import-repo.ts`, `src/cli.ts`, `src/mcp-reconcile.ts`, `src/enrich-with-ai.ts`, `src/team-push.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | What does the file `src/cli.ts` do? |
| 2 | 1 (component responsibility) | Which module exports `pruneUpvoteLedger`, and what does it prune? |
| 3 | 1 (component responsibility) | Which module exports `repoSlugForUrl`, and what does it return? |
| 4 | 1 (component responsibility) | Which module exports `teamMcpRefusal`, and what does it refuse? |
| 5 | 2 (call relationships) | Which module calls `ownsKiroHooks`? |
| 6 | 2 (call relationships) | Which module calls `interventionCounts`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `previewRepoImport` write a repository into the team repo? |
| 8 | 4 (where data is stored) | Where does `kiroTeamHookFile` point? |
| 9 | 4 (where data is stored) | Where does `recordRepoSync` record the sync? |
| 10 | 5 (error or failure) | What does `migrateV1ToV2` do when the vote file is not in the version 1 format? |
| 11 | 6 (knowledge boundary) | How long does `teamai team-push` take with 1,000 skills in the team stats? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a session converted to a task was completed by the member? |
