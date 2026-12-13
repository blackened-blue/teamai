# teamai validation questions, run 286

Method: the candidate files were chosen by a fixed seed (`random.seed(286)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. `src/cli.ts` has no export, so its question asks about top-level behaviour. The questions were written from export and file names only. This is a fresh confirmation round after run 285 (83.3%). Runs 284 and 285 already formed a pair; run 286 is checked against run 285 as a consecutive set.

Chosen files: `src/openclaw-home.ts`, `src/cli-int.ts`, `src/hook-dispatch.ts`, `src/shared-instruction-source.ts`, `src/claude-hook-host.ts`, `src/cli.ts`, `src/skill-directory.ts`, `src/launch-registry.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveOpenclawWorkspace`, and what does it resolve? |
| 2 | 1 (component responsibility) | Which module exports `parseIntOption`, and what does it parse? |
| 3 | 1 (component responsibility) | Which module exports `mergeHookOutputs`, and what does it merge? |
| 4 | 1 (component responsibility) | Which module exports `existingSharedInstructionDirs`, and what does it return? |
| 5 | 2 (call relationships) | Which module calls `claudeHookOtherHostSkip`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `findSkillDirectoryBlock`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `allowsSkillDirectory` allow a skill directory that is listed in a block? |
| 8 | 4 (where data is stored) | Where does `resolveOpenclawStateDir` point? |
| 9 | 4 (where data is stored) | Where does `LAUNCH_ADAPTERS` keep its entries? |
| 10 | 5 (error or failure) | What does `executableOf` do when the launched tool has no executable? |
| 11 | 6 (knowledge boundary) | How many hook events per second can `createDispatcher` run on a 64-core machine? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that the top-level `teamai` command in `src/cli.ts` starts in under 200 ms on a member's laptop? |
