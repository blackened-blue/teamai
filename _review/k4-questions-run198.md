# teamai validation questions, run 198

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `namespaceRank` or `activeNamespaceRank`, and what does `activeNamespaceRank` rank? |
| 2 | 1 (component responsibility) | Which module exports `DefaultWorkflows` and `RunOriginSchema`, and what does `RunOriginSchema` describe? |
| 3 | 1 (component responsibility) | Which module exports `adapterAt` and `storeDirOf`, and what does `storeDirOf` return for a platform? |
| 4 | 1 (component responsibility) | Which module exports `parseAgentYaml` and `serializeAgentYaml`, and where are agent files parsed from? |
| 5 | 2 (call relationships) | Which module exports `runShortcut`, and which command calls it? |
| 6 | 2 (call relationships) | Which module exports `resolveRootOverrides`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `workflowRetry` retry a run that another member started? |
| 8 | 4 (where data is stored) | Where does `agentFileExtensionForTool` decide the file extension for an agent file? |
| 9 | 4 (where data is stored) | Where does `buildSkillDirChecks` look for a skill directory? |
| 10 | 5 (error or failure) | What does `parseAgentYaml` do when the agent file is not valid YAML? |
| 11 | 6 (knowledge boundary) | How long does `teamai workflow start` take to finish a workflow run? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an AI tool reads the agent file that teamai writes? |
