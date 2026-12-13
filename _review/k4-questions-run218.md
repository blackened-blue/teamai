# teamai validation questions, run 218

Method: the candidate files were chosen by a fixed seed (`random.seed(218)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after the gap fixes for run 217.

Chosen files: `src/graph-aggregate.ts`, `src/default-folders.ts`, `src/codebase-upgrade-wiki.ts`, `src/tool-home-record.ts`, `src/resource-namespaces.ts`, `src/import-iwiki.ts`, `src/hooks-cmd.ts`, `src/doctor-agent-models.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `aggregateGlobalGraph`, and what does it write? |
| 2 | 1 (component responsibility) | Which module exports `upgradeCodebaseWiki`, and what does it upgrade? |
| 3 | 1 (component responsibility) | Which module exports `describeToolHomeChange`, and what does it describe? |
| 4 | 1 (component responsibility) | Which module exports `isNamespaceDir`, and what does it check? |
| 5 | 2 (call relationships) | Which module exports `reconcileIwikiWithCodebase`, and which module calls it? |
| 6 | 2 (call relationships) | Which module exports `buildAgentModelChecks`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `hooksRemove` remove hooks from a tool whose settings file is not valid JSON? |
| 8 | 4 (where data is stored) | Where does `recordToolHomes` write the tool homes it records? |
| 9 | 4 (where data is stored) | Where does `ImportFromIwiki` read the iWiki pages from? |
| 10 | 5 (error or failure) | What does `loadFailure` do when the agent model configuration cannot be loaded? |
| 11 | 6 (knowledge boundary) | How long does `teamai upgrade wiki` take on a codebase with 10,000 files? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a recorded tool home is still in use by the member? |
