# teamai validation questions, run 241

Method: the candidate files were chosen by a fixed seed (`random.seed(241)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 240.

Chosen files: `src/session-trends.ts`, `src/project-agent-root.ts`, `src/team-scripts.ts`, `src/codebase-freshness.ts`, `src/import-local.ts`, `src/skill-command.ts`, `src/webhook.ts`, `src/skill-directory.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `takeDailySession`, and what does it record? |
| 2 | 1 (component responsibility) | Which module exports `seedProjectAgentRoot`, and what does it seed? |
| 3 | 1 (component responsibility) | Which module exports `isTeamScriptEvent`, and what does it check? |
| 4 | 1 (component responsibility) | Which module exports `ImportLearnings`, and what does it import? |
| 5 | 2 (call relationships) | Which module calls `seedInheritedCheckoutRoots`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `testWebhook`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `allowsSkillDirectory` allow a skill directory that is a link to a path outside the skill base? |
| 8 | 4 (where data is stored) | Where does `loadWebhookConfig` read its configuration from? |
| 9 | 4 (where data is stored) | Where does `createProjectToolRoots` place a project's tool roots? |
| 10 | 5 (error or failure) | What does `runTeamScript` do when a script exceeds `POST_DEPLOY_BUDGET_SEC`? |
| 11 | 6 (knowledge boundary) | How many webhook endpoints can `teamai` deliver to per second in a live team? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a team script's output reached a member's screen? |
