# teamai validation questions, run 231

Method: the candidate files were chosen by a fixed seed (`random.seed(231)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 230.

Chosen files: `src/api-key.ts`, `src/codex-team-hooks.ts`, `src/webhook.ts`, `src/init.ts`, `src/tool-registry.ts`, `src/hook-dispatch.ts`, `src/team-scripts.ts`, `src/rebuild-wiki-index.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `saveApiKey`, and what does it save? |
| 2 | 1 (component responsibility) | Which module exports `codexDispatcherProjects`, and what does it list? |
| 3 | 1 (component responsibility) | Which module exports `loadWebhookConfig`, and what does it load? |
| 4 | 1 (component responsibility) | Which module exports `resolveActiveProjects`, and what does it resolve? |
| 5 | 2 (call relationships) | Which module calls `runTeamScript`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `mergeHookOutputs`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `testWebhook` send a test event to a webhook that is not configured? |
| 8 | 4 (where data is stored) | Where does `codexTeamHookIndexPath` point? |
| 9 | 4 (where data is stored) | Where does `getApiKeyPath` point? |
| 10 | 5 (error or failure) | What does `runTeamScript` do when the script does not exist? |
| 11 | 6 (knowledge boundary) | How long does `teamai init` take on a machine with 10 AI tools installed? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a webhook delivery reached its receiver? |
