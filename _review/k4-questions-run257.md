# teamai validation questions, run 257

Method: the candidate files were chosen by a fixed seed (`random.seed(257)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 256.

Chosen files: `src/hook-dispatch.ts`, `src/launch-registry.ts`, `src/codebase-extract.ts`, `src/env-sh-exports.ts`, `src/project-agent-root.ts`, `src/plugin-lifecycle.ts`, `src/doctor-git-exclude.ts`, `src/agy-hook-io.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `mergeHookOutputs`, and what does it merge? |
| 2 | 1 (component responsibility) | Which module exports `launchAdapterOf`, and what does it return? |
| 3 | 1 (component responsibility) | Which module exports `extractCodebase`, and what does it extract? |
| 4 | 1 (component responsibility) | Which module exports `readEnvShExports`, and what does it read? |
| 5 | 2 (call relationships) | Which module calls `seedProjectAgentRoot`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `reconcilePlugins`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `unresolvedPlaceholders` report a placeholder that `substituteVars` did resolve? |
| 8 | 4 (where data is stored) | Where does `envShExportsPath` point? |
| 9 | 4 (where data is stored) | Where does `agyHookReply` write its reply? |
| 10 | 5 (error or failure) | What does `checkoutName` do when the checkout path is the filesystem root? |
| 11 | 6 (knowledge boundary) | How long does `teamai codebase extract` take on a repository with 50,000 files? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a plugin command ran successfully on the member's machine? |
