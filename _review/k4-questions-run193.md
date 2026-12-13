# teamai validation questions, run 193

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `interventionCounts` and `computeInterventionDelta`, and what does `computeInterventionDelta` compare? |
| 2 | 1 (component responsibility) | Which module exports `KEPT_UNTIL_CHECKOUT_SETTLED` and `generateFilename`, and what does `generateFilename` produce? |
| 3 | 1 (component responsibility) | Which module exports `envSet` and `envUnset`, and which file does `envSet` write to for a namespace? |
| 4 | 1 (component responsibility) | Which module exports `removeRecallAgentAndRule` and `recallDisable`, and what does `recallDisable` do to the recall agent? |
| 5 | 2 (call relationships) | Which module exports `creditToolCall`, and which module imports it? |
| 6 | 2 (call relationships) | Which module exports `resolveDoctorContext` and `runChecks`, and which command calls `doctor`? |
| 7 | 3 (allowed or refused) | Can `assertNotReadOnly` let a write through when the team repo is in read-only mode? |
| 8 | 4 (where data is stored) | Where does `openclawTeamHookPluginIn` place the OpenClaw team hook plugin? |
| 9 | 4 (where data is stored) | Where does `fetchLatestVersion` cache the latest version it reads from npm? |
| 10 | 5 (error or failure) | What does `restoreInterruptedInstall` do when an install was interrupted? |
| 11 | 6 (knowledge boundary) | How long does `teamai doctor` take on a machine with 30 installed agents? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an npm registry serves the version `fetchLatestVersion` reads? |
