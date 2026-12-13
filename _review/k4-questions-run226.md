# teamai validation questions, run 226

Method: the candidate files were chosen by a fixed seed (`random.seed(226)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 225.

Chosen files: `src/namespaced-entries.ts`, `src/bootstrap.ts`, `src/score-drain.ts`, `src/push-file.ts`, `src/recall-toggle.ts`, `src/remove.ts`, `src/builtin-rules.ts`, `src/deep-enrich.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `entryLayout`, and what does it give? |
| 2 | 1 (component responsibility) | Which module exports `previewSelfBootstrap`, and what does it preview? |
| 3 | 1 (component responsibility) | Which module exports `Drain`, and what does it do? |
| 4 | 1 (component responsibility) | Which module exports `isFilePush`, and what does it decide? |
| 5 | 2 (call relationships) | Which module calls `removeRecallAgentAndRule`? |
| 6 | 2 (call relationships) | Which module calls `deployBuiltinRules`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `isDeployedRecallRule` return true for a rule file that teamai did not deploy? |
| 8 | 4 (where data is stored) | Where does `TEAMAI_CONTEXT_RULE_NAME` set the name of the context rule? |
| 9 | 4 (where data is stored) | Where does `DeepEnrich` write its results? |
| 10 | 5 (error or failure) | What does `remove` do when the target is not installed? |
| 11 | 6 (knowledge boundary) | How long does `teamai recall enable` take on a repository with 1,000 tool instances? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a removed rule disappears from every AI tool's context? |
