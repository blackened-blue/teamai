# teamai validation questions, run 290

Method: the candidate files were chosen by a fixed seed (`random.seed(290)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 289 (83.3%). Runs 289 and 290 form the pair only if run 290 is at or above 80%.

Chosen files: `src/projects.ts`, `src/import-codebase.ts`, `src/openclaw-home.ts`, `src/recall.ts`, `src/agent-skills.ts`, `src/codex-trust.ts`, `src/env-commands.ts`, `src/builtin-agents.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `loadProjectsManifest`, and what does it load? |
| 2 | 1 (component responsibility) | Which module exports `publishStaging`, and what does it publish? |
| 3 | 1 (component responsibility) | Which module exports `resolveOpenclawWorkspace`, and what does it resolve? |
| 4 | 1 (component responsibility) | Which module exports `isRelevantScore`, and what does it decide? |
| 5 | 2 (call relationships) | Which module calls `classifyInstalledSkill`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `trustCodexHooks`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `envSet` accept a value for a key that is reserved by teamai? |
| 8 | 4 (where data is stored) | Where does `loadProjectsManifest` read the projects from? |
| 9 | 4 (where data is stored) | Where does `envSet` write a value without the `--global` option? |
| 10 | 5 (error or failure) | What does `envUnset` do when the key is not set? |
| 11 | 6 (knowledge boundary) | How long does `publishStaging` take for a wiki with 3,000 codebases? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a Codex trust entry is honoured by Codex at launch? |
