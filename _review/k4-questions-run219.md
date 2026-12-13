# teamai validation questions, run 219

Method: the candidate files were chosen by a fixed seed (`random.seed(219)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after the gap fixes for run 218.

Chosen files: `src/skill-cmd.ts`, `src/score-commands.ts`, `src/import-from-mr.ts`, `src/post-pull.ts`, `src/builtin-agents.ts`, `src/hooks-cmd.ts`, `src/skill-health.ts`, `src/stats.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `scoreCommand`, and what does it run? |
| 2 | 1 (component responsibility) | Which module exports `runPostPull`, and what does it run after a pull? |
| 3 | 1 (component responsibility) | Which module exports `calculateTeamHealth`, and what does it calculate? |
| 4 | 1 (component responsibility) | Which module exports `aggregateUsage`, and what does it add up? |
| 5 | 2 (call relationships) | Which module calls `runDeclaredPostPull`? |
| 6 | 2 (call relationships) | Which module calls `scoreToStars`? |
| 7 | 3 (allowed or refused) | Can `deployBuiltinAgents` overwrite a built-in agent that a team has replaced by name? |
| 8 | 4 (where data is stored) | Where does `COLD_PULL_WORST_CASE_MS` get its value? |
| 9 | 4 (where data is stored) | Where does `skillList` read the installed skills from? |
| 10 | 5 (error or failure) | What does `ImportFromMr` do when the merge request cannot be fetched? |
| 11 | 6 (knowledge boundary) | How long does `teamai stats` take to run on 2 years of sessions? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a skill health score reflects how often members use a skill? |
