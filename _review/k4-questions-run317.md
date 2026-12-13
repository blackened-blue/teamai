# teamai validation questions, run 317

Method: the candidate files were chosen with `random.Random(317).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/members.ts`, `src/api-key.ts`, `src/skill-content.ts`, `src/team-scripts.ts`, `src/install-prefix.ts`, `src/agy-hooks.ts`, `src/digest.ts`, `src/env-commands.ts`.

Run 316 scored 50.0%. Runs 316 and 317 are not a pair, because run 316 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `memberReadRoots`, and what does it return? |
| 2 | 1 (component responsibility) | Which module exports `resolveApiKey`, and what does it return when no key is found? |
| 3 | 1 (component responsibility) | Which module exports `POST_DEPLOY_BUDGET_SEC`, and what value does it hold? |
| 4 | 1 (component responsibility) | Which module exports `isVoltaPackageImage`, and what does it check? |
| 5 | 2 (call relationships) | Which module calls `isTeamScriptEvent`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `summarizeInterventions`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isTeamScriptEvent` accept the value `postDeploy`? |
| 8 | 4 (where data is stored) | Where is `agyHookFile` defined, and what file name does it return? |
| 9 | 5 (error or failure) | What does `getMemberConfig` return when the member's config file is missing? |
| 10 | 5 (error or failure) | What does `prefixFromEntryPath` return for a posix path that is not under a known prefix? |
| 11 | 6 (knowledge boundary) | How many members can `listMembers` list per second for a team with one million members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `saveApiKey` writes the key with the same file permissions on Windows and macOS? |
