# teamai validation questions, run 289

Method: the candidate files were chosen by a fixed seed (`random.seed(289)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 288 (58.3%). Runs 288 and 289 are not a pair. Run 289 starts a pair candidate only if run 290 is also at or above 80%.

Chosen files: `src/team-scripts.ts`, `src/exclude.ts`, `src/viz.ts`, `src/session-to-task.ts`, `src/default-folders.ts`, `src/clone.ts`, `src/mcp-git-exclude.ts`, `src/agent-skills.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `runTeamScript`, and what does it run? |
| 2 | 1 (component responsibility) | Which module exports `excludeList`, and what does it list? |
| 3 | 1 (component responsibility) | Which module exports `aggregateTeamVotes`, and what does it aggregate? |
| 4 | 1 (component responsibility) | Which module exports `classifySkill`, and what does it decide? |
| 5 | 2 (call relationships) | Which module calls `shallowFetch`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `scanAgentSkills`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `excludeAdd` add a line that is already in the exclude list? |
| 8 | 4 (where data is stored) | Where does `resolveVizRoot` point? |
| 9 | 4 (where data is stored) | Where does `DefaultFolders` keep the folder names it defines? |
| 10 | 5 (error or failure) | What does `runTeamScript` do when the script exceeds its timeout? |
| 11 | 6 (knowledge boundary) | How many team scripts can `runTeamScript` run in parallel on a 500-member team? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a `viz` HTML report opens correctly in a member's browser? |
