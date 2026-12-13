# teamai validation questions, run 229

Method: the candidate files were chosen by a fixed seed (`random.seed(229)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 228.

Chosen files: `src/post-pull.ts`, `src/config.ts`, `src/doctor.ts`, `src/project-agent-root.ts`, `src/manifest-edit.ts`, `src/update.ts`, `src/env-resolution.ts`, `src/workflow-commands.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveLegacyRole`, and what does it resolve? |
| 2 | 1 (component responsibility) | Which module exports `seedInheritedCheckoutRoots`, and what does it seed? |
| 3 | 1 (component responsibility) | Which module exports `pushManifestChange`, and what does it push? |
| 4 | 1 (component responsibility) | Which module exports `resolveTeamEnv`, and what does it resolve? |
| 5 | 2 (call relationships) | Which module calls `restoreInterruptedBins`? |
| 6 | 2 (call relationships) | Which module calls `workflowRespond`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `runDeclaredPostPull` run a script that resolves outside the team checkout? |
| 8 | 4 (where data is stored) | Where does `fetchLatestVersion` cache the latest version it finds? |
| 9 | 4 (where data is stored) | Where does `runShortcut` record the run it starts? |
| 10 | 5 (error or failure) | What does `runManifestEdit` do when the manifest cannot be pushed? |
| 11 | 6 (knowledge boundary) | How long does `teamai update` take on a slow network connection? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a workflow started by `runShortcut` will finish successfully? |
