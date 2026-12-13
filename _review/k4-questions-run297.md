# teamai validation questions, run 297

Method: the candidate files were chosen with `random.Random(297).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/plugin-lifecycle.ts`, `src/import-repo.ts`, `src/team-ref.ts`, `src/known-agents.ts`, `src/builtin-agents.ts`, `src/skill-recommend.ts`, `src/hook-fast-path.ts`, `src/workspace-children.ts`.

Run 296 scored 66.7%. Runs 296 and 297 are not a pair, because run 296 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `commandFingerprint`, and what does it fingerprint? |
| 2 | 1 (component responsibility) | Which module exports `repoSlugForUrl`, and what does it return? |
| 3 | 1 (component responsibility) | Which module exports `teamRefNotice`, and what does it tell the member? |
| 4 | 1 (component responsibility) | Which module exports `normalizeAgentList`, and what does it do with a single agent name? |
| 5 | 2 (call relationships) | Which module calls `shippedAgentRender`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `readWorkspaceChildren`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `teamRefBlocker` block a team ref when the project is a self-mode project? |
| 8 | 4 (where data is stored) | Where is `LOGIN_DEFERRED_ENV` defined, and what name does it hold? |
| 9 | 5 (error or failure) | What does `resolveTeamRef` raise when the ref does not exist in the team repo? |
| 10 | 5 (error or failure) | What does `getRecommendations` return when the member has no agent and no recent sessions? |
| 11 | 6 (knowledge boundary) | How many workspace children can `readWorkspaceChildren` read per second in a workspace with 10,000 children? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `reconcilePlugins` leaves each plugin in the same state after two runs on a member's Windows laptop? |
