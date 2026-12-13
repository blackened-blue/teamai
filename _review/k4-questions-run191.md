# teamai validation questions, run 191

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `runCodebuddyTeamHook` and `parseCodebuddyTeamGate`, and what does the gate parser read? |
| 2 | 1 (component responsibility) | Which module exports `OPENCODE_MCP_FILE` and `opencodeMcpFile`, and what file name does `OPENCODE_MCP_FILE` hold? |
| 3 | 1 (component responsibility) | Which module exports `OMP_HOOK_FILE` and `buildOmpExtensionSource`, and what does the generated source do with the CLI entry? |
| 4 | 1 (component responsibility) | Which module exports `syncTeamModelProfiles`, and what does it synchronise? |
| 5 | 2 (call relationships) | Which module exports `withOwnerLines`, and which module imports it? |
| 6 | 2 (call relationships) | Which module exports `saveScopeSelection`, and which command calls it? |
| 7 | 3 (allowed or refused) | Can `teamai exclude remove` remove an entry that the team declared? |
| 8 | 4 (where data is stored) | Where does `loadWebhookConfig` read the webhook configuration from? |
| 9 | 4 (where data is stored) | Where does `gitExcludeFile` place the git exclude file for a linked worktree? |
| 10 | 5 (error or failure) | What does `loadLocalAgentConfig` do when the local agent configuration file is not valid? |
| 11 | 6 (knowledge boundary) | How long does `teamai models list` take with 50 model profiles? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a webhook receiver accepts the payload that `sendWebhook` posts? |
