# teamai validation questions, run 255

Method: the candidate files were chosen by a fixed seed (`random.seed(255)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 254.

Chosen files: `src/bundled-runtime.ts`, `src/hook-handlers.ts`, `src/score-commands.ts`, `src/scope-selection.ts`, `src/update.ts`, `src/recall-quality.ts`, `src/builtin-hooks.ts`, `src/import.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveWorkbuddyNode`, and what does it resolve? |
| 2 | 1 (component responsibility) | Which module exports `buildAdoptedSummary`, and what does it build? |
| 3 | 1 (component responsibility) | Which module exports `scoreCommand`, and what does it do? |
| 4 | 1 (component responsibility) | Which module exports `restoreInterruptedBins`, and what does it restore? |
| 5 | 2 (call relationships) | Which module calls `resolveNpmCommand`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `resolveCliEntry`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `isCacheValid` treat an update cache as valid after the cached check is older than one hour? |
| 8 | 4 (where data is stored) | Where does `saveScopeSelection` write the scope's config? |
| 9 | 4 (where data is stored) | Where does `TEAMAI_BIN_DIR` point? |
| 10 | 5 (error or failure) | What does `readRecallQuality` return when the session has no recorded hits or misses? |
| 11 | 6 (knowledge boundary) | How long does `teamai update` take on a slow network connection? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a bundled runtime starts on a member's Windows machine? |
