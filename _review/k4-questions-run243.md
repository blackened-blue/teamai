# teamai validation questions, run 243

Method: the candidate files were chosen by a fixed seed (`random.seed(243)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 242.

Chosen files: `src/plugin-lifecycle.ts`, `src/hook-dispatch-cli.ts`, `src/locate.ts`, `src/builtin-skills.ts`, `src/mcp-resolved-files.ts`, `src/read-only.ts`, `src/hermes-hooks.ts`, `src/dashboard-scope.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `commandFingerprint`, and what does it fingerprint? |
| 2 | 1 (component responsibility) | Which module exports `trySpawnDetachedViaWmi`, and what does it spawn? |
| 3 | 1 (component responsibility) | Which module exports `deliveryPlaceOf`, and what does it return? |
| 4 | 1 (component responsibility) | Which module exports `pruneLegacyBuiltinSkills`, and what does it prune? |
| 5 | 2 (call relationships) | Which module calls `assertNotReadOnly`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `untrackResolvedMcpFiles`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `assertNotReadOnly` let a write through when the read-only flag is set? |
| 8 | 4 (where data is stored) | Where does `resolvedMcpFilesPath` point? |
| 9 | 4 (where data is stored) | Where does `HERMES_INSTRUCTIONS_PLUGIN` point? |
| 10 | 5 (error or failure) | What does `removeHermesA2aControl` do when its control record is missing? |
| 11 | 6 (knowledge boundary) | How many plugins can `reconcilePlugins` process per second on a team with 500 members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a dashboard viewer saw a filtered event list in their browser? |
