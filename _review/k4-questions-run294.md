# teamai validation questions, run 294

Method: the candidate files were chosen with `random.Random(294).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/default-driver.ts`, `src/bootstrap.ts`, `src/namespaced-entries.ts`, `src/digest-failures.ts`, `src/status.ts`, `src/code-knowledge-recall.ts`, `src/manifest-schema.ts`, `src/skill-health.ts`.

This is the second round after run 293 (58.3%). Runs 293 and 294 are not a pair, because run 293 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveDefaultDriver`, and what does it resolve? |
| 2 | 1 (component responsibility) | Which module exports `previewSelfBootstrap`, and what does it preview? |
| 3 | 1 (component responsibility) | Which module exports `entryFilePath`, and what path does it build for a namespace? |
| 4 | 1 (component responsibility) | Which module exports `DigestFailures`, and what window does its `read` use? |
| 5 | 2 (call relationships) | Which module calls `calculateSkillHealth`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `isSafeNamespaceSegment`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isSafeNamespaceSegment` accept a namespace segment named `..`? |
| 8 | 4 (where data is stored) | Where does `ENTRY_NOUN` keep the word used for each entry type? |
| 9 | 5 (error or failure) | What does `readSelfModeMarker` return when the directory has no self-mode marker? |
| 10 | 5 (error or failure) | What does `queryCodeKnowledge` do when the knowledge base it reads is missing? |
| 11 | 6 (knowledge boundary) | How many entries can `status` print in one second for a team of 50,000 members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `calculateTeamHealth` gives the same score on Windows and Linux for the same team? |
