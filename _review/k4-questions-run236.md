# teamai validation questions, run 236

Method: the candidate files were chosen by a fixed seed (`random.seed(236)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 235.

Note: `src/cli.ts` has no export, so its question (row 1) is written from the file name only.

Chosen files: `src/session-outcomes.ts`, `src/import-repo.ts`, `src/openclaw-hooks.ts`, `src/stats.ts`, `src/import-local.ts`, `src/cli.ts`, `src/init.ts`, `src/skill-directory.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | What does the file `src/cli.ts` do? |
| 2 | 1 (component responsibility) | Which module exports `SessionOutcomes`, and what does it fold? |
| 3 | 1 (component responsibility) | Which module exports `detectCrossRepoEdges`, and what does it detect? |
| 4 | 1 (component responsibility) | Which module exports `injectOpenClawHooks`, and what does it inject? |
| 5 | 2 (call relationships) | Which module calls `showStats`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `resolveInheritUserScope`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `previewRepoImport` write a repository into the team repo? |
| 8 | 4 (where data is stored) | Where does `OPENCLAW_A2A_CONTROL_RECORD` point? |
| 9 | 4 (where data is stored) | Where does `recordRepoSync` record the sync? |
| 10 | 5 (error or failure) | What does `describeSkippedSkillDirectory` tell the member when a skill directory is skipped? |
| 11 | 6 (knowledge boundary) | How long does `teamai stats` take on a machine with 50,000 sessions? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an OpenClaw hook ran during a member's session? |
