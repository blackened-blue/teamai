# teamai validation questions, run 248

Method: the candidate files were chosen by a fixed seed (`random.seed(248)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 247.

Chosen files: `src/workflow-published-runs.ts`, `src/lint-resource-graph.ts`, `src/skill-use.ts`, `src/usage-tracker.ts`, `src/namespace-resolver.ts`, `src/skill-owned-files.ts`, `src/digest.ts`, `src/skill-command.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `PublishedRuns`, and what does it record? |
| 2 | 1 (component responsibility) | Which module exports `lintResourceGraph`, and what does it lint? |
| 3 | 1 (component responsibility) | Which module exports `skillCandidates`, and what does it list? |
| 4 | 1 (component responsibility) | Which module exports `installSkillZip`, and what does it install? |
| 5 | 2 (call relationships) | Which module calls `memberScopeGraphs`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `ownedSkillFiles`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `isValidSkillName` accept a skill name that contains a slash? |
| 8 | 4 (where data is stored) | Where does `appendUsageEvent` write its events? |
| 9 | 4 (where data is stored) | Where does `buildSkillChangePathspec` point the git pathspec? |
| 10 | 5 (error or failure) | What does `resolveNamespacedItems` do when two namespaces declare the same item? |
| 11 | 6 (knowledge boundary) | How long does `teamai skill install` take for a 2 GB zip file? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a usage event reached the team's dashboard? |
