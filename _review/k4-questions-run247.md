# teamai validation questions, run 247

Method: the candidate files were chosen by a fixed seed (`random.seed(247)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 246.

Chosen files: `src/member-settings-report.ts`, `src/import-codebase.ts`, `src/api-key.ts`, `src/import-iwiki.ts`, `src/models-cmd.ts`, `src/tool-instances.ts`, `src/builtin-skills.ts`, `src/roles-cmd.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `memberSettingLines`, and what does it format? |
| 2 | 1 (component responsibility) | Which module exports `reconcileTeamwiki`, and what does it reconcile? |
| 3 | 1 (component responsibility) | Which module exports `saveApiKey`, and what does it save? |
| 4 | 1 (component responsibility) | Which module exports `reconcileIwikiWithCodebase`, and what does it reconcile? |
| 5 | 2 (call relationships) | Which module calls `personalToolInstances`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `deployBuiltinSkills`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `ignorePersonalToolInstances` make a personal tool instance count again after it is ignored? |
| 8 | 4 (where data is stored) | Where does `getApiKeyPath` point? |
| 9 | 4 (where data is stored) | Where does `personalToolsDir` point? |
| 10 | 5 (error or failure) | What does `modelsRemove` do when the profile it is asked to remove does not exist? |
| 11 | 6 (knowledge boundary) | How long does `teamai models switch` take on a machine with 200 model profiles? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an API key saved by `saveApiKey` is accepted by the provider? |
