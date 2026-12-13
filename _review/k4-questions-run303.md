# teamai validation questions, run 303

Method: the candidate files were chosen with `random.Random(303).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/bootstrap.ts`, `src/enrich-with-ai.ts`, `src/tags.ts`, `src/default-workflows.ts`, `src/code-knowledge-recall.ts`, `src/read-only.ts`, `src/roles-cmd.ts`, `src/env-reserved.ts`.

Run 302 scored 58.3%. Runs 302 and 303 are not a pair, because run 302 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `groupFactsByModule`, and what does it group by? |
| 2 | 1 (component responsibility) | Which module exports `tagsSubscribe`, and what does it change? |
| 3 | 1 (component responsibility) | Which module exports `extractSourceDescriptions`, and what does it extract? |
| 4 | 1 (component responsibility) | Which module exports `reservedTeamEnvWarning`, and what does it return when no key is reserved? |
| 5 | 2 (call relationships) | Which module calls `assertNotReadOnly`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `isReservedTeamEnvKey`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isReservedTeamEnvKey` treat a key that is in `TEAM_ENV_RESERVED_NAMES` as reserved? |
| 8 | 4 (where data is stored) | Where is `TEAM_ENV_RESERVED_NAMES` defined, and what does it hold? |
| 9 | 5 (error or failure) | What does `assertNotReadOnly` do when the config is read-only? |
| 10 | 5 (error or failure) | What does `previewSelfBootstrap` return when the directory is not a self-mode project? |
| 11 | 6 (knowledge boundary) | How many tags can `tagsList` print per second for a team with one million tags? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `bootstrapSelfMode` writes the same member config on Windows and on Linux? |
