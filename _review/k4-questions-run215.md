# teamai validation questions, run 215

Method: the candidate files were chosen by a fixed seed (`random.seed(215)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after the gap fixes for run 214.

Chosen files: `src/builtin-hooks.ts`, `src/save-session.ts`, `src/hooks-cmd.ts`, `src/codebase-extract.ts`, `src/git-exclude.ts`, `src/dsh-hooks.ts`, `src/clone.ts`, `src/session-analytics.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `TEAMAI_BIN_DIR`, and what is it? |
| 2 | 1 (component responsibility) | Which module exports `resolveCliEntry`, and what does it resolve? |
| 3 | 1 (component responsibility) | Which module exports `hooksRemove`, and what does it remove? |
| 4 | 1 (component responsibility) | Which module exports `checkoutName`, and what does it return? |
| 5 | 2 (call relationships) | Which module calls `withOwnerLines`, other than its own file? |
| 6 | 2 (call relationships) | Which module exports `shallowFetch`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `hooksInject` inject hooks for a tool that is not installed? |
| 8 | 4 (where data is stored) | Where does `DSH_HOOK_CONFIG_FILE` point? |
| 9 | 4 (where data is stored) | Where does `gitExcludeFile` point? |
| 10 | 5 (error or failure) | What does `remoteHeadSha` do when the remote cannot be reached? |
| 11 | 6 (knowledge boundary) | How long does `extractCodebase` take on a repository with 50,000 files? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a DSH hook fires on every tool use? |
