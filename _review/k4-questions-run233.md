# teamai validation questions, run 233

Method: the candidate files were chosen by a fixed seed (`random.seed(233)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 232.

Chosen files: `src/session-share.ts`, `src/version.ts`, `src/roles.ts`, `src/deep-enrich.ts`, `src/plugin-lifecycle.ts`, `src/dry-run-guard.ts`, `src/usage-tracker.ts`, `src/namespaced-entries.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `SessionShare`, and what does it share? |
| 2 | 1 (component responsibility) | Which module exports `compareVersions`, and what does it compare? |
| 3 | 1 (component responsibility) | Which module exports `loadRolesManifest`, and what does it load? |
| 4 | 1 (component responsibility) | Which module exports `reconcilePlugins`, and what does it reconcile? |
| 5 | 2 (call relationships) | Which module calls `dryRunRefusal`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `appendUsageEvent`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `isValidSkillName` accept a name that contains a path separator? |
| 8 | 4 (where data is stored) | Where does `entryFilePath` point? |
| 9 | 4 (where data is stored) | Where does `DeepEnrich` write its results? |
| 10 | 5 (error or failure) | What does `loadRolesManifest` do when `manifest/roles.yaml` does not exist? |
| 11 | 6 (knowledge boundary) | How long does `teamai roles list` take on a team with 200 roles? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a plugin's teardown succeeded on the member's machine? |
