# teamai validation questions, run 202

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `reviewBranchDir` and `materializeRef`, and what does `materializeRef` do? |
| 2 | 1 (component responsibility) | Which module exports `fidelityFromSession` and `previewMigration`, and what does `previewMigration` do? |
| 3 | 1 (component responsibility) | Which module exports `summarizeTokenCosts`, and what does it summarise? |
| 4 | 1 (component responsibility) | Which module exports `claimCopilotHookEvent`, and what is it for? |
| 5 | 2 (call relationships) | Which module exports `annotateCodebaseSourceFreshness`, and which module calls it? |
| 6 | 2 (call relationships) | Which module exports `deployBuiltinAgents`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can a team define an environment variable named the same as one in `TEAM_ENV_RESERVED_NAMES`? |
| 8 | 4 (where data is stored) | Where does `reviewBranchDir` place the checkout of a branch under review? |
| 9 | 4 (where data is stored) | Where does `claimCopilotHookEvent` record that a Copilot hook event was claimed? |
| 10 | 5 (error or failure) | What does `materializeRef` do when the branch reference cannot be resolved? |
| 11 | 6 (knowledge boundary) | How long does `teamai review branch` take on a repository with 5,000 commits? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a code review produced by `teamai review branch` is accurate? |
