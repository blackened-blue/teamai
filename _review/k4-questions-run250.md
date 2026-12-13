# teamai validation questions, run 250

Method: the candidate files were chosen by a fixed seed (`random.seed(250)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 249.

Chosen files: `src/installations.ts`, `src/kiro-hooks.ts`, `src/dashboard-collector.ts`, `src/read-gates.ts`, `src/session-collector.ts`, `src/claude-hook-host.ts`, `src/skill-content.ts`, `src/builtin-agents.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `readInstallations`, and what does it read? |
| 2 | 1 (component responsibility) | Which module exports `reconcileKiroTeamHooks`, and what does it reconcile? |
| 3 | 1 (component responsibility) | Which module exports `readGateVerdict`, and what does it read? |
| 4 | 1 (component responsibility) | Which module exports `deployBuiltinAgents`, and what does it deploy? |
| 5 | 2 (call relationships) | Which module calls `registerRunningInstallation`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `collectSession`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `claudeHookOtherHostSkip` skip a hook entry that belongs to Claude Code itself? |
| 8 | 4 (where data is stored) | Where does `installationsPath` point? |
| 9 | 4 (where data is stored) | Where does `appendMonthlyLog` write its log? |
| 10 | 5 (error or failure) | What does `readInstallations` do when the installations file is not valid JSON? |
| 11 | 6 (knowledge boundary) | How long does `teamai pull` take when a team has 500 agents? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a Kiro user's IDE loaded the team hooks? |
