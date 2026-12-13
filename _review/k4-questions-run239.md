# teamai validation questions, run 239

Method: the candidate files were chosen by a fixed seed (`random.seed(239)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 238.

Chosen files: `src/codebuddy-team-hooks.ts`, `src/default-workflows.ts`, `src/workflow-commands.ts`, `src/skill-directory.ts`, `src/copilot-hook-claim.ts`, `src/lint-resource-graph.ts`, `src/codebase-freshness.ts`, `src/manifest-schema.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `encodeCodebuddyProjectGate`, and what does it encode? |
| 2 | 1 (component responsibility) | Which module exports `RunOriginSchema`, and what does it describe? |
| 3 | 1 (component responsibility) | Which module exports `claimCopilotHookEvent`, and what does it claim? |
| 4 | 1 (component responsibility) | Which module exports `annotateCodebaseSourceFreshness`, and what does it annotate? |
| 5 | 2 (call relationships) | Which module calls `describeSkillDirectoryBlock`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `computeLintResourceGraph`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `findSkillDirectoryBlock` allow a skill directory that is a link into another repository? |
| 8 | 4 (where data is stored) | Where does `DefaultWorkflows` point for a team's workflows? |
| 9 | 4 (where data is stored) | Where does `NAMESPACE_RULE` apply? |
| 10 | 5 (error or failure) | What does `startWorkflow` do when the workflow name is not found? |
| 11 | 6 (knowledge boundary) | How long does `teamai pull` take with 300 copilot hook events per minute? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a CodeBuddy team hook ran for the right project? |
