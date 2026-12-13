# teamai validation questions, run 199

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `codexBuildsIdentity` and `oldestCodexBuildVersion`, and what does `oldestCodexBuildVersion` return? |
| 2 | 1 (component responsibility) | Which module exports `upsertSoulRules` and `removeSoulRules`, and which file do they edit? |
| 3 | 1 (component responsibility) | Which module exports `isNestedPlaceableType` and `isAtSharedRoot`, and what does `isAtSharedRoot` decide? |
| 4 | 1 (component responsibility) | Which module exports `loadCachedSuite` and `listCachedSuites`, and where does a suite cache live? |
| 5 | 2 (call relationships) | Which module exports `heldAgentNames`, and which module calls it? |
| 6 | 2 (call relationships) | Which module exports `skillShow`, and which command calls it? |
| 7 | 3 (allowed or refused) | Can `removeOwnedCodexProjectTrust` remove a trust entry that the member wrote by hand? |
| 8 | 4 (where data is stored) | Where does `getHermesAllowlistPath` point? |
| 9 | 4 (where data is stored) | Where does `openclawTeamHookPluginIn` put the OpenClaw team hook plugin for a given state directory? |
| 10 | 5 (error or failure) | What does `trustCodexProject` do when the Codex config file cannot be parsed? |
| 11 | 6 (knowledge boundary) | How long does `teamai skill list` take with 500 skills? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that Codex trusts a project that teamai marks as trusted? |
