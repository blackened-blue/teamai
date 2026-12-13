# teamai validation questions, run 252

Method: the candidate files were chosen by a fixed seed (`random.seed(252)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 251.

Chosen files: `src/tool-registry.ts`, `src/roles-cmd.ts`, `src/agy-hooks.ts`, `src/session-to-task.ts`, `src/git-hook.ts`, `src/projects.ts`, `src/contribute.ts`, `src/viz.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `toolInstancesFor`, and what does it return? |
| 2 | 1 (component responsibility) | Which module exports `assignedRolesNotice`, and what does it report? |
| 3 | 1 (component responsibility) | Which module exports `reconcileAgyHooks`, and what does it reconcile? |
| 4 | 1 (component responsibility) | Which module exports `SessionToTask`, and what does it convert? |
| 5 | 2 (call relationships) | Which module calls `effectiveRoles`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `loadProjectsManifest`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `gitHookStatus` report a git hook as installed when a foreign hook line is in the same file? |
| 8 | 4 (where data is stored) | Where does `resolveLearningsSubdir` point? |
| 9 | 4 (where data is stored) | Where does `agyHookFile` write the Antigravity hook file? |
| 10 | 5 (error or failure) | What does `validateProjectsManifest` do when the manifest has an unknown resource type? |
| 11 | 6 (knowledge boundary) | How long does `teamai viz` take to render a team with 10,000 members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a git hook actually ran on a member's last commit? |
