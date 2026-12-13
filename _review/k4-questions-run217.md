# teamai validation questions, run 217

Method: the candidate files were chosen by a fixed seed (`random.seed(217)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after the gap fixes for run 216.

Chosen files: `src/git-exclude.ts`, `src/dsh-hooks.ts`, `src/default-folders.ts`, `src/env-exec.ts`, `src/skill-cmd.ts`, `src/env-commands.ts`, `src/codex-project-trust.ts`, `src/import-from-mr.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `encodeOwnerSegment`, and what does it encode? |
| 2 | 1 (component responsibility) | Which module exports `isDshInstalled`, and what does it check? |
| 3 | 1 (component responsibility) | Which module exports `terminalReachesCommand`, and what does it decide? |
| 4 | 1 (component responsibility) | Which module exports `skillShow`, and what does it show? |
| 5 | 2 (call relationships) | Which module calls `envSet`, other than its own file? |
| 6 | 2 (call relationships) | Which module exports `codexTrustFix`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `envUnset` remove a variable that a team's env file still declares? |
| 8 | 4 (where data is stored) | Where does `MCP_EXCLUDE_OWNER` mark its block in the git exclude file? |
| 9 | 4 (where data is stored) | Where does `codexProjectTrust` write the Codex project trust? |
| 10 | 5 (error or failure) | What does `ImportFromMr` do when the merge request has no review threads? |
| 11 | 6 (knowledge boundary) | How long does `teamai skill list` take with 300 installed skills? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a Codex project trust entry is honoured by Codex on its next start? |
