# teamai validation questions, run 249

Method: the candidate files were chosen by a fixed seed (`random.seed(249)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 248.

Chosen files: `src/exclude.ts`, `src/recall-quality.ts`, `src/resource-relations.ts`, `src/git-exclude-delivered.ts`, `src/remove.ts`, `src/roles.ts`, `src/review-store.ts`, `src/scope-selection.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `readRecallQuality`, and what does it read? |
| 2 | 1 (component responsibility) | Which module exports `classifyTreePath`, and what does it classify? |
| 3 | 1 (component responsibility) | Which module exports `deliveredOwnerElsewhere`, and what does it check? |
| 4 | 1 (component responsibility) | Which module exports `loadRolesManifest`, and what does it load? |
| 5 | 2 (call relationships) | Which module calls `saveScopeSelection`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `createDeliveryRecorder`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `excludeRemove` remove a name that teamai did not add to the exclude list? |
| 8 | 4 (where data is stored) | Where does `getPendingReviewPath` point? |
| 9 | 4 (where data is stored) | Where does `RESOURCE_RELATIONS` get its data from? |
| 10 | 5 (error or failure) | What does `remove` do when the target is not installed? |
| 11 | 6 (knowledge boundary) | How long does `teamai exclude add` take on an exclude list with 100,000 entries? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a member's roles were applied on their own machine? |
