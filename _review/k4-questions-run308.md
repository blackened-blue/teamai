# teamai validation questions, run 308

Method: the candidate files were chosen with `random.Random(308).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/default-folders.ts`, `src/contribute.ts`, `src/kiro-hooks.ts`, `src/import-local.ts`, `src/import.ts`, `src/version.ts`, `src/opencode-version.ts`, `src/env-sh-exports.ts`.

Run 307 scored 66.7%. Runs 307 and 308 are not a pair, because run 307 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveLearningsSubdir`, and what does it resolve? |
| 2 | 1 (component responsibility) | Which module exports `reconcileKiroTeamHooks`, and what does it do when no team hooks are declared? |
| 3 | 1 (component responsibility) | Which module exports `compareVersions`, and what does it return for two equal versions? |
| 4 | 1 (component responsibility) | Which module exports `envShExportsPath`, and what path does it build? |
| 5 | 2 (call relationships) | Which module calls `generateFilename`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `markedAsExported`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isEnvShMarker` accept a key that does not start with the marker prefix? |
| 8 | 4 (where data is stored) | Where is `KEPT_FOR_ITS_INSTALL` defined, and what kind of text does it hold? |
| 9 | 5 (error or failure) | What does `ownsKiroHooks` return when the Kiro hook file is missing? |
| 10 | 5 (error or failure) | What does `opencodeMajorVersion` return when the `opencode` binary cannot be run? |
| 11 | 6 (knowledge boundary) | How many learnings can `importCmd` import per second for a team with one million learnings? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `reconcileKiroTeamHooks` writes byte-identical hook files on Windows and macOS? |
