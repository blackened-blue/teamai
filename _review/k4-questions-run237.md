# teamai validation questions, run 237

Method: the candidate files were chosen by a fixed seed (`random.seed(237)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 236.

Chosen files: `src/roles-cmd.ts`, `src/openclaw-hooks.ts`, `src/dashboard.ts`, `src/dsh-hooks.ts`, `src/update.ts`, `src/lint-resource-graph.ts`, `src/cache-cmd.ts`, `src/skill-cmd.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `effectiveRoles`, and what does it give? |
| 2 | 1 (component responsibility) | Which module exports `resolveOpenClawHooksDir`, and what does it resolve? |
| 3 | 1 (component responsibility) | Which module exports `isDshInstalled`, and what does it check? |
| 4 | 1 (component responsibility) | Which module exports `lintResourceGraph`, and what does it lint? |
| 5 | 2 (call relationships) | Which module calls `isCacheValid`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `memberScopeGraphs`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `skillShow` show a skill that is installed only in a member's agent folder when there is no team config? |
| 8 | 4 (where data is stored) | Where does `DSH_HOOK_CONFIG_FILE` point? |
| 9 | 4 (where data is stored) | Where does `resolveDshHookConfigPath` point? |
| 10 | 5 (error or failure) | What does `restoreInterruptedInstall` do when the CLI entry still exists in the package directory? |
| 11 | 6 (knowledge boundary) | How long does `teamai cache` take to clear a cache of 10 GB? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a dashboard page shows the events of a member's machine in real time? |
