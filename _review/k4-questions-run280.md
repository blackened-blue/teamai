# teamai validation questions, run 280

Method: the candidate files were chosen by a fixed seed (`random.seed(280)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 279 (58.3%). Runs 279 and 280 are not a pair. Run 280 starts a new pair candidate only if run 281 is also at or above 80%.

Chosen files: `src/hook-command.ts`, `src/mcp-reconcile.ts`, `src/secret-store.ts`, `src/team-ref.ts`, `src/clone.ts`, `src/roles.ts`, `src/env-reserved.ts`, `src/mcp-resolved-files.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `runHookCommand`, and what does it run? |
| 2 | 1 (component responsibility) | Which module exports `teamMcpRefusal`, and what does it refuse? |
| 3 | 1 (component responsibility) | Which module exports `resolveTeamRef`, and what does it resolve? |
| 4 | 1 (component responsibility) | Which module exports `reservedTeamEnvKeys`, and what does it list? |
| 5 | 2 (call relationships) | Which module calls `shallowFetch`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `untrackResolvedMcpFiles`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isReservedTeamEnvKey` treat a key with a lowercase name as reserved? |
| 8 | 4 (where data is stored) | Where does `resolvedMcpFilesPath` point? |
| 9 | 4 (where data is stored) | Where does `getTeamSecretsPath` store the team's secret values? |
| 10 | 5 (error or failure) | What does `loadRolesManifest` do when the roles manifest is missing? |
| 11 | 6 (knowledge boundary) | How long does `teamai pull` take on a team repo with 300 roles? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a shallow clone finished on the member's network? |
