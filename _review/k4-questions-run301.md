# teamai validation questions, run 301

Method: the candidate files were chosen with `random.Random(301).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/kiro-hooks.ts`, `src/roles.ts`, `src/usage-tracker.ts`, `src/openclaw-hooks.ts`, `src/projects.ts`, `src/member-settings-report.ts`, `src/script-commands.ts`, `src/dsh-hooks.ts`.

Run 300 scored 66.7%. Runs 300 and 301 are not a pair, because run 300 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `kiroTeamHookFile`, and what path does it return? |
| 2 | 1 (component responsibility) | Which module exports `isRoleId`, and what does it check? |
| 3 | 1 (component responsibility) | Which module exports `extractSkillName`, and what does it extract? |
| 4 | 1 (component responsibility) | Which module exports `resolveDshHookConfigPath`, and what does it resolve? |
| 5 | 2 (call relationships) | Which module calls `isValidSkillName`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `scriptRun`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isValidSkillName` accept a skill name that contains a slash? |
| 8 | 4 (where data is stored) | Where is `OPENCLAW_A2A_CONTROL_RECORD` defined, and what file name does it hold? |
| 9 | 5 (error or failure) | What does `isDshInstalled` return when the DSH hook plugin is not installed? |
| 10 | 5 (error or failure) | What does `reconcileKiroTeamHooks` do when the Kiro hook file is missing? |
| 11 | 6 (knowledge boundary) | How many skill names can `extractSkillName` parse per second for a team with one million skill calls? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `reconcileKiroTeamHooks` keeps a member's own Kiro hooks when the team pushes a new version? |
