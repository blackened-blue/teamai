# teamai validation questions, run 232

Method: the candidate files were chosen by a fixed seed (`random.seed(232)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 231.

Note: `src/cli.ts` has no export, so its question (row 1) is written from the file name only.

Chosen files: `src/git-exclude-delivered.ts`, `src/codex-project-trust.ts`, `src/dry-run-guard.ts`, `src/cli.ts`, `src/cli-int.ts`, `src/exclude.ts`, `src/webhook.ts`, `src/dashboard-html.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | What does the file `src/cli.ts` do? |
| 2 | 1 (component responsibility) | Which module exports `createDeliveryRecorder`, and what does it record? |
| 3 | 1 (component responsibility) | Which module exports `codexTrustFix`, and what does it fix? |
| 4 | 1 (component responsibility) | Which module exports `dryRunRefusal`, and what does it refuse? |
| 5 | 2 (call relationships) | Which module calls `parseIntOption`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `excludeAdd`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `excludeRemove` remove an entry that teamai did not add? |
| 8 | 4 (where data is stored) | Where does `DELIVERED_FOLDERS_OWNER` point? |
| 9 | 4 (where data is stored) | Where does `codexProjectTrust` record the trust it grants? |
| 10 | 5 (error or failure) | What does `listWebhooks` do when no webhook endpoints are configured? |
| 11 | 6 (knowledge boundary) | How long does `teamai exclude list` take in a repository with 10,000 files? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a dashboard user can see live events from the machine? |
