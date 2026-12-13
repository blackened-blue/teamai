# teamai validation questions, run 285

Method: the candidate files were chosen by a fixed seed (`random.seed(285)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 284 (91.7%). Runs 283 and 284 already formed a pair; run 285 is checked against run 284 as a consecutive set.

Chosen files: `src/recall-provenance.ts`, `src/git-exclude-notices.ts`, `src/installations.ts`, `src/rebuild-wiki-index.ts`, `src/recall-toggle.ts`, `src/member-settings-report.ts`, `src/code-knowledge-recall.ts`, `src/env-exec.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `recordRecallIndexes`, and what does it record? |
| 2 | 1 (component responsibility) | Which module exports `noticeGitExclude`, and what does it show? |
| 3 | 1 (component responsibility) | Which module exports `describeInstallation`, and what does it describe? |
| 4 | 1 (component responsibility) | Which module exports `rebuildWikiIndex`, and what does it rebuild? |
| 5 | 2 (call relationships) | Which module calls `recallDisable`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `memberSettingsReport`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isBackgroundPull` treat a pull started by a hook as a background pull? |
| 8 | 4 (where data is stored) | Where does `installationsPath` point? |
| 9 | 4 (where data is stored) | Where does `recordGitExcludeFailure` store the failure it records? |
| 10 | 5 (error or failure) | What does `terminalReachesCommand` do when the terminal cannot be read? |
| 11 | 6 (knowledge boundary) | How many recall queries per second can `queryCodeKnowledge` answer on a 10 GB wiki? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a member's machine-only setting is shown in `memberSettingsReport` for that member? |
