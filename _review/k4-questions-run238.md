# teamai validation questions, run 238

Method: the candidate files were chosen by a fixed seed (`random.seed(238)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 237.

Chosen files: `src/update.ts`, `src/import.ts`, `src/code-knowledge-recall.ts`, `src/manifest-schema.ts`, `src/skill-recommend.ts`, `src/score-commands.ts`, `src/checkout-roles.ts`, `src/coauthor-reconcile.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveNpmCommand`, and what does it resolve? |
| 2 | 1 (component responsibility) | Which module exports `importCmd`, and what does it dispatch? |
| 3 | 1 (component responsibility) | Which module exports `isSafeNamespaceSegment`, and what does it check? |
| 4 | 1 (component responsibility) | Which module exports `displayRecommendations`, and what does it display? |
| 5 | 2 (call relationships) | Which module calls `recordCheckoutRole`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `reconcileCoAuthorForConfig`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `isSafeNamespaceSegment` accept a namespace name that contains `..`? |
| 8 | 4 (where data is stored) | Where does `recordCheckoutRole` record the role of a checkout? |
| 9 | 4 (where data is stored) | Where does `coAuthorLocalSettingsFiles` point? |
| 10 | 5 (error or failure) | What does `scoreCommand` do when no scorer is defined? |
| 11 | 6 (knowledge boundary) | How long does `teamai recommend` take with 2,000 skills in the team repo? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a co-author trailer was written into a member's commit? |
