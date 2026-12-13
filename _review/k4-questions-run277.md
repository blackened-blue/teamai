# teamai validation questions, run 277

Method: the candidate files were chosen by a fixed seed (`random.seed(277)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 276 (58.3%). Runs 276 and 277 are not a pair. Run 277 starts a new pair candidate only if run 278 is also at or above 80%.

Chosen files: `src/coauthor-reconcile.ts`, `src/default-folders.ts`, `src/doctor-sandboxes.ts`, `src/self-improvement.ts`, `src/builtin-agents.ts`, `src/dashboard.ts`, `src/mr-hint.ts`, `src/todowrite-hint.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `spliceCodexAttribution`, and what does it splice? |
| 2 | 1 (component responsibility) | Which module exports `buildSandboxProfileChecks`, and what does it check? |
| 3 | 1 (component responsibility) | Which module exports `builtinAgentsReplacedByTeam`, and what does it return? |
| 4 | 1 (component responsibility) | Which module exports `parseRemoteToRepo`, and what does it parse? |
| 5 | 2 (call relationships) | Which module calls `reconcileCoAuthorForConfig`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `deployBuiltinAgents`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `takePendingMrHint` return a hint more than once? |
| 8 | 4 (where data is stored) | Where does `stashMrHint` keep the hint it stashes? |
| 9 | 4 (where data is stored) | Where does `startDashboard` serve its files from? |
| 10 | 5 (error or failure) | What does `shouldSkipTodoWriteHint` do when its cache file cannot be read? |
| 11 | 6 (knowledge boundary) | How long does `teamai dashboard` take to start on a machine with 2,000 sessions? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a member saw an MR hint in their terminal? |
