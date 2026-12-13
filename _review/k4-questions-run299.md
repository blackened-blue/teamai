# teamai validation questions, run 299

Method: the candidate files were chosen with `random.Random(299).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/import-repo-list.ts`, `src/recall.ts`, `src/skill-recommend.ts`, `src/default-scorers.ts`, `src/agy-hook-io.ts`, `src/member-settings-report.ts`, `src/pid-monitor.ts`, `src/tool-registry.ts`.

Run 298 scored 50.0%. Runs 298 and 299 are not a pair, because run 298 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `importFromRepoList`, and what does it import? |
| 2 | 1 (component responsibility) | Which module exports `isRelevantScore`, and what does it decide? |
| 3 | 1 (component responsibility) | Which module exports `displayRecommendations`, and what does it show? |
| 4 | 1 (component responsibility) | Which module exports `agyToolsFor`, and what does it map? |
| 5 | 2 (call relationships) | Which module calls `memberSettingRows`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `getProcessComm`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `DefaultScorers.isName` accept a scorer name that is not in `NAMES`? |
| 8 | 4 (where data is stored) | Where is `LEARNINGS_ABSOLUTE_FLOOR` defined, and what value does it hold? |
| 9 | 5 (error or failure) | What does `agyHookPayload` return for an event it does not handle? |
| 10 | 5 (error or failure) | What does `toolOf` return for a tool name that is not registered? |
| 11 | 6 (knowledge boundary) | How many learnings can `computeIdfBaseline` score per second in a knowledge base with one million learnings? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `walkToNonShell` finds the right parent process on a member's Windows machine? |
