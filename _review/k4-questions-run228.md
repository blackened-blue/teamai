# teamai validation questions, run 228

Method: the candidate files were chosen by a fixed seed (`random.seed(228)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 227.

Chosen files: `src/teamai-only-files.ts`, `src/skill-cmd.ts`, `src/section-patcher.ts`, `src/doctor-scorers.ts`, `src/recall-adoption.ts`, `src/doctor.ts`, `src/migrate.ts`, `src/rebuild-wiki-index.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `judgeTeamaiOnlyFiles`, and what does it judge? |
| 2 | 1 (component responsibility) | Which module exports `patchManagedSection`, and what does it patch? |
| 3 | 1 (component responsibility) | Which module exports `scorerNotes`, and what does it note? |
| 4 | 1 (component responsibility) | Which module exports `creditAdoptedDocs`, and what does it credit? |
| 5 | 2 (call relationships) | Which module calls `runMigration`? |
| 6 | 2 (call relationships) | Which module calls `rebuildWikiIndex`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `skillShow` show a skill that is not in the team repo or the packaged skills? |
| 8 | 4 (where data is stored) | Where does `opencodeV1Leftovers` look for files? |
| 9 | 4 (where data is stored) | Where does `planMigration` record the migration it plans? |
| 10 | 5 (error or failure) | What does `formatCheckResult` print when a check fails? |
| 11 | 6 (knowledge boundary) | How long does `teamai doctor` take on a team repo with 3,000 resource files? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a recorded recall adoption reflects what the member's AI tool actually used? |
