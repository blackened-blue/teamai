# teamai validation questions, run 288

Method: the candidate files were chosen by a fixed seed (`random.seed(288)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 287 (58.3%). Runs 287 and 288 are not a pair. Run 288 starts a pair candidate only if run 289 is also at or above 80%.

Chosen files: `src/git-exclude-notices.ts`, `src/openclaw-hooks.ts`, `src/update.ts`, `src/status.ts`, `src/namespace-resolver.ts`, `src/models-cmd.ts`, `src/builtin-rules.ts`, `src/package-info.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `clearGitExcludeFailure`, and what does it clear? |
| 2 | 1 (component responsibility) | Which module exports `refreshOpenClawTeamHooks`, and what does it refresh? |
| 3 | 1 (component responsibility) | Which module exports `restoreInterruptedBins`, and what does it restore? |
| 4 | 1 (component responsibility) | Which module exports `status`, and what does it report? |
| 5 | 2 (call relationships) | Which module calls `activeNamespaceRank`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `modelsSwitch`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isDeployedRecallRule` treat a rule named in `LEGACY_RULE_NAMES` as deployed? |
| 8 | 4 (where data is stored) | Where does `resolveOpenClawHooksDir` point? |
| 9 | 4 (where data is stored) | Where does `getCurrentPackageName` read the package name from? |
| 10 | 5 (error or failure) | What does `fetchLatestVersion` do when the registry cannot be reached? |
| 11 | 6 (knowledge boundary) | How many npm registries can `resolveRegistryForPackage` query at the same time on a 1,000-member team? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a model switched by `modelsSwitch` was used by the next AI run? |
