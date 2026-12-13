# teamai validation questions, run 205

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `parseMrUrl` and `githubApiUrl`, and what does `parseMrUrl` return for a merge request URL? |
| 2 | 1 (component responsibility) | Which module exports `extractMarkerId` and `shouldWrite`, and what does `shouldWrite` decide? |
| 3 | 1 (component responsibility) | Which module exports `gitHookStatus` and `guardedGitHookLine`, and what does `gitHookStatus` report? |
| 4 | 1 (component responsibility) | Which module exports `aggregateUsage` and `showStats`, and what does `aggregateUsage` add up? |
| 5 | 2 (call relationships) | Which module exports `saveSession`, and which command calls it? |
| 6 | 2 (call relationships) | Which module exports `listInstallationRecords`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `sourceRemove` remove a source that still has projects bound to it? |
| 8 | 4 (where data is stored) | Where does `getSourceManifestPath` point? |
| 9 | 4 (where data is stored) | Where does `postIndividualComments` write its comments on a merge request? |
| 10 | 5 (error or failure) | What does `readRejections` do when a rejections file is missing? |
| 11 | 6 (knowledge boundary) | How many merge requests can `teamai ci` process in one hour? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a comment posted by `postOrUpdateMrComment` is read by a reviewer? |
