# teamai validation questions, run 300

Method: the candidate files were chosen with `random.Random(300).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/resource-namespaces.ts`, `src/import-mr.ts`, `src/import-from-repo.ts`, `src/agent-observation.ts`, `src/openclaw-home.ts`, `src/post-pull.ts`, `src/webhook.ts`, `src/locate.ts`.

Run 299 scored 58.3%. Runs 299 and 300 are not a pair, because run 299 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `usesMemberFilters`, and what does it decide? |
| 2 | 1 (component responsibility) | Which module exports `extractRepoUrlFromMrUrl`, and what does it return? |
| 3 | 1 (component responsibility) | Which module exports `resolveOpenclawConfigPath`, and what does it resolve? |
| 4 | 1 (component responsibility) | Which module exports `deliveryPlaceOf`, and what does it build? |
| 5 | 2 (call relationships) | Which module calls `withStepRoleKnowledge`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `sendWebhook`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `usesMemberFilters` return true for a config that has no `stepRole`? |
| 8 | 4 (where data is stored) | Where is `OPENCLAW_TEAM_HOOK_PLUGIN` defined, and what value does it hold? |
| 9 | 5 (error or failure) | What does `formatMrThreads` return when the MR has no threads? |
| 10 | 5 (error or failure) | What does `testWebhook` do when no webhook URL is configured? |
| 11 | 6 (knowledge boundary) | How many webhooks can `sendWebhook` deliver per second to a team of 50,000 members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `runPostPull` stops a hanging post-pull script on a member's Windows laptop? |
