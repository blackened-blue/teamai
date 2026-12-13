# teamai validation questions, run 220

Method: the candidate files were chosen by a fixed seed (`random.seed(220)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after the gap fixes for run 219.

Chosen files: `src/team-ref.ts`, `src/tool-home-record.ts`, `src/dry-run-guard.ts`, `src/skill-recommend.ts`, `src/env-commands.ts`, `src/member-env.ts`, `src/folder-markers.ts`, `src/kiro-hooks.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveTeamRef`, and what does it resolve? |
| 2 | 1 (component responsibility) | Which module exports `noDryRunPreview`, and what does it produce? |
| 3 | 1 (component responsibility) | Which module exports `getRecommendations`, and what does it recommend? |
| 4 | 1 (component responsibility) | Which module exports `memberEnvironmentWithoutScope`, and what does it return? |
| 5 | 2 (call relationships) | Which module calls `describeToolHomeChange`? |
| 6 | 2 (call relationships) | Which module calls `reconcileKiroTeamHooks`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `dryRunRefusal` let a command write to disk in a dry run? |
| 8 | 4 (where data is stored) | Where does `kiroHookFile` point? |
| 9 | 4 (where data is stored) | Where does `FOLDER_MARKERS` declare the markers it checks for? |
| 10 | 5 (error or failure) | What does `DirtyTeamRepoError` tell the member when the team repo has uncommitted changes? |
| 11 | 6 (knowledge boundary) | How long does `teamai skill recommend` take with 5,000 skills in the team repo? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a recommended skill will be useful to a given member? |
