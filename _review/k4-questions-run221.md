# teamai validation questions, run 221

Method: the candidate files were chosen by a fixed seed (`random.seed(221)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 220.

Chosen files: `src/env-advisories.ts`, `src/locate.ts`, `src/code-knowledge-recall.ts`, `src/openclaw-home.ts`, `src/git-exclude-delivered.ts`, `src/push.ts`, `src/webhook.ts`, `src/tool-home.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `reportMissingSecrets`, and what does it report? |
| 2 | 1 (component responsibility) | Which module exports `deliveryPlaceOf`, and what does it give? |
| 3 | 1 (component responsibility) | Which module exports `queryCodeKnowledge`, and what does it query? |
| 4 | 1 (component responsibility) | Which module exports `resolveOpenclawConfigPath`, and what does it resolve? |
| 5 | 2 (call relationships) | Which module calls `createDeliveryRecorder`? |
| 6 | 2 (call relationships) | Which module calls `sendWebhook`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `explicitBranchRefusal` let a push go to a branch the member named explicitly? |
| 8 | 4 (where data is stored) | Where does `DELIVERED_FOLDERS_OWNER` mark its block in the git exclude file? |
| 9 | 4 (where data is stored) | Where does `loadWebhookConfig` read the webhook settings from? |
| 10 | 5 (error or failure) | What does `testWebhook` do when the URL matches no configured endpoint? |
| 11 | 6 (knowledge boundary) | How long does `teamai push` take with 2,000 changed files? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a webhook receiver accepts the events teamai sends? |
