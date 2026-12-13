# teamai validation questions, run 192

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `sharedSnapshotPath` and `readSnapshotsIn`, and what does `readSnapshotsIn` read? |
| 2 | 1 (component responsibility) | Which module exports `aggregateUsage` and `showStats`, and what does `aggregateUsage` add up? |
| 3 | 1 (component responsibility) | Which module exports `entryFilePath` and `listEntryFiles`, and what does `entryFilePath` return for a team entry? |
| 4 | 1 (component responsibility) | Which module exports `RECALL_AGENT` and `deployBuiltinAgents`, and what does `deployBuiltinAgents` write? |
| 5 | 2 (call relationships) | Which module exports `runBridgedTeamHooks`, and which module calls it? |
| 6 | 2 (call relationships) | Which module exports `collectTeamRepoSkills`, and which module imports it? |
| 7 | 3 (allowed or refused) | Can a member set a `toolHome` for a tool that teamai does not know? |
| 8 | 4 (where data is stored) | Where does `bridgedTeamHookDir` put the bridged team hook files? |
| 9 | 4 (where data is stored) | Where does `getSourceManifestPath` keep the source manifest for a team repo? |
| 10 | 5 (error or failure) | What does `importFromOrg` do when the organisation cannot be read? |
| 11 | 6 (knowledge boundary) | How long does `teamai stats` take over a year of session data? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that the token counts in `aggregateUsage` match the provider's billed usage? |
