# teamai validation questions, run 264

Method: the candidate files were chosen by a fixed seed (`random.seed(264)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 263.

Chosen files: `src/roles-cmd.ts`, `src/tool-registry.ts`, `src/session-outcomes.ts`, `src/git-hook.ts`, `src/pull.ts`, `src/default-workflows.ts`, `src/pi-hooks.ts`, `src/dashboard-scope.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `rolesInit`, and what does it set up? |
| 2 | 1 (component responsibility) | Which module exports `useToolInstances`, and what does it switch on? |
| 3 | 1 (component responsibility) | Which module exports `SessionOutcomes`, and what does it record? |
| 4 | 1 (component responsibility) | Which module exports `gitHookStatus`, and what does it report? |
| 5 | 2 (call relationships) | Which module calls `settleLateUsageReport`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `injectPiHooks`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `filterEventsByScope` return events from a scope the member did not ask for? |
| 8 | 4 (where data is stored) | Where does `PI_HOOK_FILE` point? |
| 9 | 4 (where data is stored) | Where does `resolvePiProjectExtensionsDir` point for a project? |
| 10 | 5 (error or failure) | What does `gitHookStatus` report when the git hook file is missing? |
| 11 | 6 (knowledge boundary) | How long does `teamai roles init` take on a team repo with 60 roles? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that the Pi agent loaded the team hook extension? |
