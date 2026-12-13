# teamai validation questions, run 189

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `argvVerdict` and `childPayload`, and what does `argvVerdict` decide? |
| 2 | 1 (component responsibility) | Which module exports `prefixFromEntryPath` and `isVoltaPackageImage`, and what does `prefixFromEntryPath` return for a CLI entry path? |
| 3 | 1 (component responsibility) | Which module exports `cursorUserRulesDir` and `cursorUserRulesText`, and what does the text contain? |
| 4 | 1 (component responsibility) | Which module exports `reconcilePlugins` and `substituteVars`, and what does `substituteVars` replace? |
| 5 | 2 (call relationships) | Which module exports `getAgentVersion` and `clearVersionCache`, and which module calls `clearVersionCache`? |
| 6 | 2 (call relationships) | Which module exports `noDryRunPreview` and `dryRunRefusal`, and which module imports `dryRunRefusal`? |
| 7 | 3 (allowed or refused) | Can `teamai` run a migration when the workspace already has a migrated config? |
| 8 | 4 (where data is stored) | Where is `resolvedMcpFilesPath` located, and which module reads it? |
| 9 | 4 (where data is stored) | Where does `stashMrHint` keep a pending MR hint between calls? |
| 10 | 5 (error or failure) | What does `driverIdentity` do when the workspace has no identity to read? |
| 11 | 6 (knowledge boundary) | How long does `teamai migrate` take on a workspace with 500 projects? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that Cursor loads the user rules text teamai writes? |
