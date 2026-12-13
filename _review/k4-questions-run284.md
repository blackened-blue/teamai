# teamai validation questions, run 284

Method: the candidate files were chosen by a fixed seed (`random.seed(284)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 283 (83.3%). Runs 283 and 284 form the pair only if run 284 is at or above 80%.

Chosen files: `src/bootstrap.ts`, `src/webhook.ts`, `src/git-exclude-delivered.ts`, `src/import-repo.ts`, `src/codebase-freshness.ts`, `src/member-env.ts`, `src/graph-aggregate.ts`, `src/workflow-drive.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `previewSelfBootstrap`, and what does it preview? |
| 2 | 1 (component responsibility) | Which module exports `sendWebhook`, and what does it send? |
| 3 | 1 (component responsibility) | Which module exports `deliveredOwnerElsewhere`, and what does it decide? |
| 4 | 1 (component responsibility) | Which module exports `detectCrossRepoEdges`, and what does it detect? |
| 5 | 2 (call relationships) | Which module calls `annotateCodebaseSourceFreshness`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `scopeGlobalGraph`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `testWebhook` send a real webhook request to the configured URL? |
| 8 | 4 (where data is stored) | Where does `createDeliveryRecorder` record the folders it delivers? |
| 9 | 4 (where data is stored) | Where does `recordRepoSync` store the sync record? |
| 10 | 5 (error or failure) | What does `unsupportedDriver` do when the driver name is not known? |
| 11 | 6 (knowledge boundary) | How many webhooks can a team register before `teamai` slows down? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a webhook receiver accepted the payload sent by `sendWebhook`? |
