# teamai validation questions, run 295

Method: the candidate files were chosen with `random.Random(295).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/workflow-drive.ts`, `src/git-exclude-notices.ts`, `src/viz-render.ts`, `src/skill-directory.ts`, `src/models-cmd.ts`, `src/hook-dispatch.ts`, `src/uninstall.ts`, `src/recall-toggle.ts`.

Run 294 scored 66.7%. Runs 294 and 295 are not a pair, because run 294 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `driveRun`, and what does it do for a run? |
| 2 | 1 (component responsibility) | Which module exports `readGitExcludeNotices`, and what does it read? |
| 3 | 1 (component responsibility) | Which module exports `findSkillDirectoryBlock`, and what does it find? |
| 4 | 1 (component responsibility) | Which module exports `renderReport`, and what does it render? |
| 5 | 2 (call relationships) | Which module calls `describeSkillDirectoryBlock`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `isBackgroundPull`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isBackgroundPull` count a call as a background pull when `silent` is false but `gitHook` is true? |
| 8 | 4 (where data is stored) | Where is `CURSOR_HOOK_CONTEXT_LIMIT` defined, and what value does it hold? |
| 9 | 5 (error or failure) | What does `recallStatus` do when recall was never enabled? |
| 10 | 5 (error or failure) | What does `removeRecallAgentAndRule` return when neither the agent nor the rule exists? |
| 11 | 6 (knowledge boundary) | How many skill directories can `findSkillDirectoryBlock` scan in one second in a repository with one million files? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `uninstall` leaves no files behind on a member's Windows laptop after a team pull? |
