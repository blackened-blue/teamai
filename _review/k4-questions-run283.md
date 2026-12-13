# teamai validation questions, run 283

Method: the candidate files were chosen by a fixed seed (`random.seed(283)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 282 (58.3%). Runs 282 and 283 are not a pair. Run 283 starts a pair candidate only if run 284 is also at or above 80%.

Chosen files: `src/skill-use.ts`, `src/api-key.ts`, `src/command-shell.ts`, `src/post-pull.ts`, `src/env-resolution.ts`, `src/member-env.ts`, `src/team-ref.ts`, `src/roles.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `usedSkills`, and what does it find? |
| 2 | 1 (component responsibility) | Which module exports `commandShell`, and what does it choose? |
| 3 | 1 (component responsibility) | Which module exports `runPostPull`, and what does it run after a pull? |
| 4 | 1 (component responsibility) | Which module exports `effectiveTeamEnvVariables`, and what does it compute? |
| 5 | 2 (call relationships) | Which module calls `resolveTeamRef`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `memberEnvironmentWithoutScope`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isRoleId` accept a role id that contains a space? |
| 8 | 4 (where data is stored) | Where does `getApiKeyPath` point? |
| 9 | 4 (where data is stored) | Where does `loadRolesManifest` read the roles from? |
| 10 | 5 (error or failure) | What does `teamRefBlocker` do when the repo is in detached HEAD? |
| 11 | 6 (knowledge boundary) | How many skills can `skill-use` track for a team of 2,000 members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a `runPostPull` hook finished within its budget on a member's machine? |
