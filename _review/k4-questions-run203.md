# teamai validation questions, run 203

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `deliversInstructionsByHook` and `hookLimitProblem`, and what does `hookLimitProblem` report? |
| 2 | 1 (component responsibility) | Which module exports `assertNotReadOnly`, and what does it check? |
| 3 | 1 (component responsibility) | Which module exports `creditAdoptionVerdicts` and `recordToolCall`, and what does `recordToolCall` record? |
| 4 | 1 (component responsibility) | Which module exports `assertCanPromote` and `promotionCandidate`, and what makes a learning a promotion candidate? |
| 5 | 2 (call relationships) | Which module exports `rebuildWikiIndex`, and which command calls it? |
| 6 | 2 (call relationships) | Which module exports `memberReadRoots`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `hooksRemove` remove a hook that a team defines in its team repo? |
| 8 | 4 (where data is stored) | Where does `saveProjectsManifest` write the projects manifest? |
| 9 | 4 (where data is stored) | Where does `recordGitExcludeFailure` store a failure to write the git exclude file? |
| 10 | 5 (error or failure) | What does `validateProjectsManifest` do when a projects manifest names an unknown resource type? |
| 11 | 6 (knowledge boundary) | How many projects can `teamai projects` list without slowing down? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a project's namespace resources reach the AI tool's context window? |
