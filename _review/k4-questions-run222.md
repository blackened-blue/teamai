# teamai validation questions, run 222

Method: the candidate files were chosen by a fixed seed (`random.seed(222)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 221.

Note: `src/bin.ts` has no export, so its question (row 1) is written from the file name only.

Chosen files: `src/tools.ts`, `src/codebase-upgrade-wiki.ts`, `src/dsh-hooks.ts`, `src/git-exclude-notices.ts`, `src/hermes-hooks.ts`, `src/bootstrap.ts`, `src/bin.ts`, `src/namespaced-entries.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | What does the file `src/bin.ts` do? |
| 2 | 1 (component responsibility) | Which module exports `STEP_LAUNCH_ADAPTERS`, and what does it map? |
| 3 | 1 (component responsibility) | Which module exports `bootstrapSelfMode`, and what does it do? |
| 4 | 1 (component responsibility) | Which module exports `readGitExcludeNotices`, and what does it read? |
| 5 | 2 (call relationships) | Which module calls `removeHermesA2aControl`? |
| 6 | 2 (call relationships) | Which module calls `entryFilePath`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `upgradeCodebaseWiki` run without a `docs/team-codebase/repos` folder? |
| 8 | 4 (where data is stored) | Where does `resolveDshHookConfigPath` point? |
| 9 | 4 (where data is stored) | Where does `readSelfModeMarker` read its marker from? |
| 10 | 5 (error or failure) | What does `recordGitExcludeFailure` do when a git exclude write fails? |
| 11 | 6 (knowledge boundary) | How long does `teamai bootstrap` take on a 20 GB repository? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a self-mode checkout is kept up to date on every machine? |
