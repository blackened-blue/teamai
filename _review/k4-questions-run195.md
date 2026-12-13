# teamai validation questions, run 195

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `recordRecallQuality` and `readRecallQuality`, and what does `recordRecallQuality` keep per session? |
| 2 | 1 (component responsibility) | Which module exports `projectsMembers` and `projectsUpdate`, and what does `projectsMembers` list? |
| 3 | 1 (component responsibility) | Which module exports `mcpExcludePatternPath` and `findMcpGitExcludes`, and what does `findMcpGitExcludes` look for? |
| 4 | 1 (component responsibility) | Which module exports `storedEntryKind` and `updateSecretStore`, and what does `updateSecretStore` do with the file? |
| 5 | 2 (call relationships) | Which module exports `nextToolHomes`, and which module calls it? |
| 6 | 2 (call relationships) | Which module exports `resetBundledRuntimeCache`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `projectsAdd` add a project to a team's project list when the team repo is an HTTP source? |
| 8 | 4 (where data is stored) | Where does `recordRecallQuality` store the recall quality record? |
| 9 | 4 (where data is stored) | Where does `getMachineSecretsPath` place the machine secrets file? |
| 10 | 5 (error or failure) | What does `readSecretStore` do when the secret file exists but is not valid? |
| 11 | 6 (knowledge boundary) | How long does `teamai projects list` take with 200 projects in the manifest? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a project's secrets stay out of a git commit made by a member? |
