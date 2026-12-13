# teamai validation questions, run 274

Method: the candidate files were chosen by a fixed seed (`random.seed(274)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 273 (58.3%). Runs 272 and 273 are not a pair. Run 274 is the first of a new pair candidate only if run 275 is also at or above 80%.

Chosen files: `src/contribute-check.ts`, `src/member-settings-report.ts`, `src/import-repo.ts`, `src/local-agent.ts`, `src/builtin-hooks.ts`, `src/update.ts`, `src/doctor-delivery.ts`, `src/autocompact-reconcile.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `sanitizeSessionId`, and what does it do? |
| 2 | 1 (component responsibility) | Which module exports `memberSettingRows`, and what does it produce? |
| 3 | 1 (component responsibility) | Which module exports `resolveRoute`, and what does it resolve? |
| 4 | 1 (component responsibility) | Which module exports `resolveTeamaiEntryScript`, and what does it locate? |
| 5 | 2 (call relationships) | Which module calls `fetchLatestVersion`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `buildDeliveryChecks`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `restoreInterruptedBins` run while an install is still in progress? |
| 8 | 4 (where data is stored) | Where does `autoCompactRecordPath` point? |
| 9 | 4 (where data is stored) | Where does `readContributeState` read its state from? |
| 10 | 5 (error or failure) | What does `loadLocalAgentConfig` do when its config file is not valid? |
| 11 | 6 (knowledge boundary) | How long does `teamai doctor` take on a machine with 50 installed tools? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a local agent was reached at its configured endpoint? |
