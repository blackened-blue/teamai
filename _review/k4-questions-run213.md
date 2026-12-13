# teamai validation questions, run 213

Method: the candidate files were chosen by a fixed seed (`random.seed(213)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/copilot-hook-claim.ts`, `src/launch-context.ts`, `src/doctor-scorers.ts`, `src/git-exclude-notices.ts`, `src/api-key.ts`, `src/default-scorers.ts`, `src/lint-resource-graph.ts`, `src/projects.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `claimCopilotHookEvent`, and what does it claim? |
| 2 | 1 (component responsibility) | Which module exports `resolveRunMode`, and what does it resolve? |
| 3 | 1 (component responsibility) | Which module exports `scorerNotes`, and what does it report? |
| 4 | 1 (component responsibility) | Which module exports `recordGitExcludeFailure`, and what does it record? |
| 5 | 2 (call relationships) | Which module calls `noticeGitExclude`? |
| 6 | 2 (call relationships) | Which module exports `lintResourceGraph`, and which command calls it? |
| 7 | 3 (allowed or refused) | Can `saveApiKey` store a key that has only spaces around it? |
| 8 | 4 (where data is stored) | Where does `RUN_MODE_ENV` get its value from? |
| 9 | 4 (where data is stored) | Where does `saveProjectsManifest` write the projects manifest? |
| 10 | 5 (error or failure) | What does `loadProjectsManifest` do when the projects manifest file is missing? |
| 11 | 6 (knowledge boundary) | How long does `teamai doctor` take to run on a team repo with 500 scorers? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a copilot hook event is claimed exactly once across two concurrent processes? |
