# teamai validation questions, run 235

Method: the candidate files were chosen by a fixed seed (`random.seed(235)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 234.

Chosen files: `src/import-from-repo.ts`, `src/skill-use.ts`, `src/packaged-skill-digests.ts`, `src/tool-instances.ts`, `src/bridged-team-hooks.ts`, `src/env-commands.ts`, `src/cli-skill-names.ts`, `src/code-knowledge-recall.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `ImportFromRepo`, and what does it import? |
| 2 | 1 (component responsibility) | Which module exports `deliveredTeamSkills`, and what does it list? |
| 3 | 1 (component responsibility) | Which module exports `teamToolInstances`, and what does it list? |
| 4 | 1 (component responsibility) | Which module exports `runBridgedTeamHooks`, and what does it run? |
| 5 | 2 (call relationships) | Which module calls `isCliOwnedSkillName`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `queryCodeKnowledge`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `envRemove` remove a variable that is not set in the team env? |
| 8 | 4 (where data is stored) | Where does `personalToolsDir` point? |
| 9 | 4 (where data is stored) | Where does `bridgedTeamHookFile` point? |
| 10 | 5 (error or failure) | What does `ImportInputError` signal? |
| 11 | 6 (knowledge boundary) | How long does `teamai env list` take with 500 variables in the team env? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a bridged team hook ran in the member's AI tool? |
