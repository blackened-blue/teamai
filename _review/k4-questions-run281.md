# teamai validation questions, run 281

Method: the candidate files were chosen by a fixed seed (`random.seed(281)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 280 (83.3%). Runs 280 and 281 form the pair only if run 281 is at or above 80%.

Chosen files: `src/api-key.ts`, `src/hermes-hooks.ts`, `src/env-exec.ts`, `src/codebase.ts`, `src/mcp-reconcile.ts`, `src/mcp-git-exclude.ts`, `src/outcomes.ts`, `src/viz-render.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveApiKey`, and what does it resolve? |
| 2 | 1 (component responsibility) | Which module exports `commandSignalPolicy`, and what does it decide? |
| 3 | 1 (component responsibility) | Which module exports `gatherRepoContext`, and what does it gather? |
| 4 | 1 (component responsibility) | Which module exports `findMcpGitExcludes`, and what does it find? |
| 5 | 2 (call relationships) | Which module calls `saveApiKey`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `renderReport`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `ensureExcludedFromGit` add an exclude entry for a file that is already excluded? |
| 8 | 4 (where data is stored) | Where does `getApiKeyPath` point? |
| 9 | 4 (where data is stored) | Where does `addOutcomeStats` store the outcome counts it adds? |
| 10 | 5 (error or failure) | What does `terminalReachesCommand` do when the terminal cannot be read? |
| 11 | 6 (knowledge boundary) | How long does `teamai viz` take to render a report for 5,000 sessions? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a Hermes instructions plugin was loaded by a running Hermes? |
