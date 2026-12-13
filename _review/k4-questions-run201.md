# teamai validation questions, run 201

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `noAdapter` and `writeCopyOnce`, and what does `writeCopyOnce` write? |
| 2 | 1 (component responsibility) | Which module exports `namespaceConflictOf` and `startingAlias`, and what does `startingAlias` return? |
| 3 | 1 (component responsibility) | Which module exports `paginateGitLab`, and what does it stop on? |
| 4 | 1 (component responsibility) | Which module exports `isNativeModelAlias` and `TEAM_ALIASES_FILE`, and what does `isNativeModelAlias` decide? |
| 5 | 2 (call relationships) | Which module exports `withOwnerLines`, and which module calls it? |
| 6 | 2 (call relationships) | Which module exports `updateSecretStore`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `writeSecretStore` write a secret file that is readable by other users on the machine? |
| 8 | 4 (where data is stored) | Where does `getMachineSecretsPath` point? |
| 9 | 4 (where data is stored) | Where does `MCP_EXCLUDE_START` mark the start of teamai's block in the git exclude file? |
| 10 | 5 (error or failure) | What does `readSecretStore` do when the secrets file contains invalid JSON? |
| 11 | 6 (knowledge boundary) | How fast does `paginateGitLab` return on a GitLab instance with 50,000 merge requests? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a secret stored by `writeSecretStore` is never read by an AI tool? |
