# teamai validation questions, run 271

Method: the candidate files were chosen by a fixed seed (`random.seed(271)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 270.

Chosen files: `src/namespaced-entries.ts`, `src/secret-store.ts`, `src/import-mr.ts`, `src/import-codebase.ts`, `src/session-owners.ts`, `src/deep-enrich.ts`, `src/import.ts`, `src/plugin-lifecycle.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `entryLayout`, and what does it return? |
| 2 | 1 (component responsibility) | Which module exports `getMachineSecretsPath`, and what does it locate? |
| 3 | 1 (component responsibility) | Which module exports `extractRepoUrlFromMrUrl`, and what does it extract? |
| 4 | 1 (component responsibility) | Which module exports `reconcileTeamwiki`, and what does it reconcile? |
| 5 | 2 (call relationships) | Which module calls `reconcilePlugins`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `readSecretStore`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `publishStaging` publish evidence for a slug that was not staged? |
| 8 | 4 (where data is stored) | Where does `sharedSnapshotPath` point? |
| 9 | 4 (where data is stored) | Where does `importCmd` write the imported knowledge? |
| 10 | 5 (error or failure) | What does `parseGetConfig` do when its input is not valid? |
| 11 | 6 (knowledge boundary) | How long does `teamai import --from-mr` take for a merge request with 200 review threads? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a plugin's teardown ran on the member's machine? |
