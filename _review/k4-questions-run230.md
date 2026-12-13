# teamai validation questions, run 230

Method: the candidate files were chosen by a fixed seed (`random.seed(230)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 229.

Chosen files: `src/skill-content.ts`, `src/dashboard-html.ts`, `src/hermes-config.ts`, `src/workflow-commands.ts`, `src/skill-use.ts`, `src/session-owners.ts`, `src/projects-cmd.ts`, `src/agy-hooks.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `shareGate`, and what does it gate? |
| 2 | 1 (component responsibility) | Which module exports `getDashboardHtml`, and what does it return? |
| 3 | 1 (component responsibility) | Which module exports `upsertSoulRules`, and what does it write? |
| 4 | 1 (component responsibility) | Which module exports `usedSkills`, and what does it report? |
| 5 | 2 (call relationships) | Which module calls `reconcileAgyHooks`? |
| 6 | 2 (call relationships) | Which module calls `workflowNext`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `projectsRemove` remove a project that has members? |
| 8 | 4 (where data is stored) | Where does `sharedSnapshotPath` point? |
| 9 | 4 (where data is stored) | Where does `getHermesAllowlistPath` point? |
| 10 | 5 (error or failure) | What does `startWorkflow` do when the workflow cannot be found? |
| 11 | 6 (knowledge boundary) | How long does `teamai dashboard` take to load on a team with 500 members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a skill the member used was actually triggered by the member's AI tool? |
