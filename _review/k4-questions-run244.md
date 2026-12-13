# teamai validation questions, run 244

Method: the candidate files were chosen by a fixed seed (`random.seed(244)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 243.

Chosen files: `src/team-scripts.ts`, `src/uninstall.ts`, `src/session-share.ts`, `src/launch-context.ts`, `src/install-prefix.ts`, `src/update.ts`, `src/recall-provenance.ts`, `src/migrate.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `teamScriptEnv`, and what does it build? |
| 2 | 1 (component responsibility) | Which module exports `uninstall`, and what does it remove? |
| 3 | 1 (component responsibility) | Which module exports `SessionShare`, and what does it share? |
| 4 | 1 (component responsibility) | Which module exports `resolveRunMode`, and what does it resolve? |
| 5 | 2 (call relationships) | Which module calls `prefixFromEntryPath`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `planMigration`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `isCacheValid` accept a cache whose stamp is older than its cooldown? |
| 8 | 4 (where data is stored) | Where does `RECALL_TRACE_ENV` point? |
| 9 | 4 (where data is stored) | Where does `queueKeptInCheckout` place the queued items? |
| 10 | 5 (error or failure) | What does `restoreInterruptedBins` do when a binary is only half installed? |
| 11 | 6 (knowledge boundary) | How long does `teamai uninstall` take on a machine with 1 TB of cached sessions? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a session share reached the team's remote? |
