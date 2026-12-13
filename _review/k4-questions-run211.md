# teamai validation questions, run 211

Method: the candidate files were chosen by a fixed seed (`random.seed(211)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/read-only.ts`, `src/import-mr.ts`, `src/tags.ts`, `src/enrich-with-ai.ts`, `src/api-key.ts`, `src/hook-dispatch-cli.ts`, `src/save-session.ts`, `src/push-file.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `fetchMR`, and what does it fetch? |
| 2 | 1 (component responsibility) | Which module exports `tagsList`, and what does it list? |
| 3 | 1 (component responsibility) | Which module exports `salvageStdinFields`, and what does it salvage? |
| 4 | 1 (component responsibility) | Which module exports `isFilePush`, and what makes a push a file push? |
| 5 | 2 (call relationships) | Which module calls `fetchMR`? |
| 6 | 2 (call relationships) | Which module calls `isFilePush`? |
| 7 | 3 (allowed or refused) | Can `teamai push` change a team repo that is served read-only over HTTP? |
| 8 | 4 (where data is stored) | Where does `tagsList` read the tags from? |
| 9 | 4 (where data is stored) | Where does `saveSession` write the session summary? |
| 10 | 5 (error or failure) | What does `fetchMR` do when the merge request cannot be found? |
| 11 | 6 (knowledge boundary) | How long does `teamai import mr` take for a merge request with 300 review threads? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a merge request's review threads are complete when fetched? |
