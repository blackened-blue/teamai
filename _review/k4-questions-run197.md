# teamai validation questions, run 197

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveTeamEnv` and `collectTeamSecrets`, and what does `collectTeamSecrets` collect? |
| 2 | 1 (component responsibility) | Which module exports `parseEnvFile` and `readEnvBackup`, and what does `readEnvBackup` read? |
| 3 | 1 (component responsibility) | Which module exports `untrackResolvedMcpFiles` and `settleResolvedMcpFiles`, and what does `settleResolvedMcpFiles` do to the list of tracked files? |
| 4 | 1 (component responsibility) | Which module exports `readGateVerdict` and `readGateCheckName`, and what does `readGateVerdict` read? |
| 5 | 2 (call relationships) | Which module exports `sweepStalePayloads`, and which module calls it? |
| 6 | 2 (call relationships) | Which module exports `installGitHook`, and which command calls it? |
| 7 | 3 (allowed or refused) | Can `teamai` write a git hook into a repository where `core.hooksPath` is set by the member? |
| 8 | 4 (where data is stored) | Where does `resolvedMcpFilesPath` place the record of resolved MCP files? |
| 9 | 4 (where data is stored) | Where does `readTokenUsage` look for token usage data? |
| 10 | 5 (error or failure) | What does `readTokenUsage` do when a model name has no price? |
| 11 | 6 (knowledge boundary) | How long does `teamai pkg doctor` take on a machine with 50 packages? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that the token counts from `readTokenUsage` match the provider's invoice? |
