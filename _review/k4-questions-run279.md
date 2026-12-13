# teamai validation questions, run 279

Method: the candidate files were chosen by a fixed seed (`random.seed(279)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 278 (58.3%). Runs 278 and 279 are not a pair. Run 279 starts a new pair candidate only if run 280 is also at or above 80%.

Chosen files: `src/launch-registry.ts`, `src/import-local.ts`, `src/uninstall.ts`, `src/builtin-skills.ts`, `src/openclaw-home.ts`, `src/default-folders.ts`, `src/import-from-mr.ts`, `src/coauthor-reconcile.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `launchAdapterOf`, and what does it return? |
| 2 | 1 (component responsibility) | Which module exports `pruneLegacyBuiltinSkills`, and what does it remove? |
| 3 | 1 (component responsibility) | Which module exports `resolveOpenclawConfigPath`, and what does it resolve? |
| 4 | 1 (component responsibility) | Which module exports `coAuthorLocalSettingsFiles`, and what does it list? |
| 5 | 2 (call relationships) | Which module calls `deployBuiltinSkills`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `launchAdapterIdOf`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `uninstall` remove teamai's config from a tool whose config it did not write? |
| 8 | 4 (where data is stored) | Where does `resolveOpenclawStateDir` point? |
| 9 | 4 (where data is stored) | Where does `ImportFromMr` store the learning draft it writes? |
| 10 | 5 (error or failure) | What does `executablesOf` do when a launch adapter has no executable? |
| 11 | 6 (knowledge boundary) | How long does `teamai uninstall` take on a machine with 20 tools installed? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an OpenClaw team hook plugin was loaded by OpenClaw? |
