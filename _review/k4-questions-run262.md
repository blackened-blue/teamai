# teamai validation questions, run 262

Method: the candidate files were chosen by a fixed seed (`random.seed(262)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 261.

Chosen files: `src/hook-dispatch-cli.ts`, `src/teamai-only-files.ts`, `src/project-agent-root.ts`, `src/launch-context.ts`, `src/migrate.ts`, `src/import-from-mr.ts`, `src/import-org.ts`, `src/hooks.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `salvageStdinFields`, and what does it salvage? |
| 2 | 1 (component responsibility) | Which module exports `judgeTeamaiOnlyFiles`, and what does it decide? |
| 3 | 1 (component responsibility) | Which module exports `createProjectToolRoots`, and what does it create? |
| 4 | 1 (component responsibility) | Which module exports `explainRunMode`, and what does it explain? |
| 5 | 2 (call relationships) | Which module calls `planMigration`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `importFromOrg`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `resolveRunMode` return a run mode that was not agreed with the member? |
| 8 | 4 (where data is stored) | Where does `OPENCLAW_TOOLS` define the tools it lists? |
| 9 | 4 (where data is stored) | Where does `queueKeptInCheckout` write its queue? |
| 10 | 5 (error or failure) | What does `hookDispatchCli` do when the stdin payload cannot be parsed? |
| 11 | 6 (knowledge boundary) | How long does `teamai migrate` take on a team repo with 300 skills? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an imported merge request was merged on the Git host? |
