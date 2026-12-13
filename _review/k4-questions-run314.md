# teamai validation questions, run 314

Method: the candidate files were chosen with `random.Random(314).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/digest-failures.ts`, `src/member-env.ts`, `src/codebase-wiki-lint.ts`, `src/deep-enrich.ts`, `src/agent-observation.ts`, `src/save-session.ts`, `src/roles.ts`, `src/git-hook.ts`.

Run 313 scored 58.3%. Runs 313 and 314 are not a pair, because run 313 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `formatWikiLintReport`, and what does it format? |
| 2 | 1 (component responsibility) | Which module exports `memberEnvironmentWithoutScope`, and what does it take as its data homes? |
| 3 | 1 (component responsibility) | Which module exports `gitHookCommand`, and what does it return for an event? |
| 4 | 1 (component responsibility) | Which module exports `isRoleId`, and what does it check? |
| 5 | 2 (call relationships) | Which module calls `formatResourceGraphLine`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `guardedGitHookLine`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `ObservedEffortSchema` accept an object with only `reported` set? |
| 8 | 4 (where data is stored) | Where is `GIT_HOOK_TOOL` defined, and what value does it hold? |
| 9 | 5 (error or failure) | What does `saveSession` do when `--push` is set and the team repo is read-only? |
| 10 | 5 (error or failure) | What does `memberEnvironment` return for a key that no data home defines? |
| 11 | 6 (knowledge boundary) | How many wiki pages can `lintTeamwiki` lint per second for a wiki with one million pages? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `gitHookCommand` produces the same command text on Windows and on macOS? |
