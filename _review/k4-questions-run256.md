# teamai validation questions, run 256

Method: the candidate files were chosen by a fixed seed (`random.seed(256)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 255.

Chosen files: `src/openclaw-home.ts`, `src/hook-command.ts`, `src/manifest-edit.ts`, `src/import-repo-list.ts`, `src/index.ts`, `src/viz-render.ts`, `src/builtin-agents.ts`, `src/member-settings-report.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveOpenclawWorkspace`, and what does it resolve? |
| 2 | 1 (component responsibility) | Which module exports `runHookCommand`, and what does it run? |
| 3 | 1 (component responsibility) | Which module exports `pushManifestChange`, and what does it push? |
| 4 | 1 (component responsibility) | Which module exports `memberSettingRows`, and what does it list? |
| 5 | 2 (call relationships) | Which module calls `importFromRepoList`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `renderReport`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `builtinAgentsReplacedByTeam` report that a team replaced an agent the team did not ship? |
| 8 | 4 (where data is stored) | Where does `resolveOpenclawConfigPath` point? |
| 9 | 4 (where data is stored) | Where does `machineUnreadKeys` read its data from? |
| 10 | 5 (error or failure) | What does `reportCommandError` do with an error that has no message? |
| 11 | 6 (knowledge boundary) | How long does `teamai manifest` take on a team with 300 manifest entries? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an OpenClaw gateway loaded the team hook plugin? |
