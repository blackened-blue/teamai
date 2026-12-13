# teamai validation questions, run 234

Method: the candidate files were chosen by a fixed seed (`random.seed(234)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 233.

Chosen files: `src/import-from-mr.ts`, `src/env-resolution.ts`, `src/bundled-runtime.ts`, `src/recall-provenance.ts`, `src/launch-registry.ts`, `src/outcomes.ts`, `src/skill-directory.ts`, `src/namespaced-entries.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `ImportFromMr`, and what does it import? |
| 2 | 1 (component responsibility) | Which module exports `resolvesTeamEnv`, and what does it decide? |
| 3 | 1 (component responsibility) | Which module exports `ensureBundledRuntimeOnPath`, and what does it ensure? |
| 4 | 1 (component responsibility) | Which module exports `recordRecallIndexes`, and what does it record? |
| 5 | 2 (call relationships) | Which module calls `launchAdapterOf`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `describeSkippedSkillDirectory`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `allowsSkillDirectory` allow a skill directory that the team has not declared? |
| 8 | 4 (where data is stored) | Where does `RECALL_TRACE_ENV` point? |
| 9 | 4 (where data is stored) | Where does `WorkOutcomeSchema` store the outcomes it reads? |
| 10 | 5 (error or failure) | What does `resetBundledRuntimeCache` do when no runtime is cached? |
| 11 | 6 (knowledge boundary) | How long does `teamai import --from-mr` take for a merge request with 300 changed files? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a launched AI tool started with the resolved executable? |
