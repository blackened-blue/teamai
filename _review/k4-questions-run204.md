# teamai validation questions, run 204

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `defaultProjectSlug` and `checkoutName`, and what does `defaultProjectSlug` produce? |
| 2 | 1 (component responsibility) | Which module exports `buildKiroHooks` and `ownsKiroHooks`, and what does `ownsKiroHooks` decide? |
| 3 | 1 (component responsibility) | Which module exports `resolveRoute` and `DEFAULT_ROUTES`, and what does `resolveRoute` return? |
| 4 | 1 (component responsibility) | Which module exports `deployWorkflowSkills` and `shadowedWorkflowSkills`, and what does `shadowedWorkflowSkills` list? |
| 5 | 2 (call relationships) | Which module exports `startDeepEnrich`, and which command calls it? |
| 6 | 2 (call relationships) | Which module exports `appendRecallLines`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `dryRunRefusal` refuse a command that is listed in `NO_DRY_RUN_PREVIEW`? |
| 8 | 4 (where data is stored) | Where does `recallLogPath` point? |
| 9 | 4 (where data is stored) | Where does `kiroTeamHookFile` write the team's Kiro hooks? |
| 10 | 5 (error or failure) | What does `assertHttpEndpoint` do when a local agent endpoint uses plain HTTP to a remote host? |
| 11 | 6 (knowledge boundary) | How long does `teamai codebase` take to extract a repository with 1 million lines? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a Kiro tool loads the hooks that `reconcileKiroTeamHooks` writes? |
