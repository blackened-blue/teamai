# teamai validation questions, run 259

Method: the candidate files were chosen by a fixed seed (`random.seed(259)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 258.

Chosen files: `src/builtin-agents.ts`, `src/version.ts`, `src/push-file.ts`, `src/code-knowledge-recall.ts`, `src/manifest-schema.ts`, `src/remove.ts`, `src/openclaw-hooks.ts`, `src/secret-store.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `shippedAgentRender`, and what does it render? |
| 2 | 1 (component responsibility) | Which module exports `compareVersions`, and what does it compare? |
| 3 | 1 (component responsibility) | Which module exports `isFilePush`, and what does it decide? |
| 4 | 1 (component responsibility) | Which module exports `queryCodeKnowledge`, and what does it query? |
| 5 | 2 (call relationships) | Which module calls `isSafeNamespaceSegment`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `refreshOpenClawTeamHooks`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `isSafeNamespaceSegment` accept a namespace segment that contains a path separator? |
| 8 | 4 (where data is stored) | Where does `resolveOpenClawHooksDir` point? |
| 9 | 4 (where data is stored) | Where does `getTeamSecretsPath` store the team's secret values? |
| 10 | 5 (error or failure) | What does `remove` do when no resource names are given? |
| 11 | 6 (knowledge boundary) | How long does `teamai push` take for a single file on a slow network? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an OpenClaw gateway reloaded its hooks after a refresh? |
