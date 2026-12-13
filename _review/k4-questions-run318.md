# teamai validation questions, run 318

Method: the candidate files were chosen with `random.Random(318).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/skill-cmd.ts`, `src/secret-store.ts`, `src/builtin-rules.ts`, `src/member-env.ts`, `src/kiro-hooks.ts`, `src/team-scripts.ts`, `src/local-agent.ts`, `src/dashboard-scope.ts`.

Run 317 scored 66.7%. Runs 317 and 318 are not a pair, because run 317 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `skillShow`, and what does it show? |
| 2 | 1 (component responsibility) | Which module exports `storedEntryKind`, and what does it classify? |
| 3 | 1 (component responsibility) | Which module exports `isDeployedRecallRule`, and what does it check? |
| 4 | 1 (component responsibility) | Which module exports `filterEventsByScope`, and what does it filter by? |
| 5 | 2 (call relationships) | Which module calls `teamScriptPrompts`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `ownsKiroHooks`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isDeployedRecallRule` accept a rule whose content is empty? |
| 8 | 4 (where data is stored) | Where is `TEAMAI_CONTEXT_RULE_NAME` defined, and what value does it hold? |
| 9 | 5 (error or failure) | What does `getTeamSecretsPath` return when the team config is missing? |
| 10 | 5 (error or failure) | What does `buildKiroHooks` return when there are no team hooks declared? |
| 11 | 6 (knowledge boundary) | How many events can `filterEventsByScope` filter per second for a team with one million events? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `reconcileKiroTeamHooks` removes the same file on Windows and macOS? |
