# teamai validation questions, run 265

Method: the candidate files were chosen by a fixed seed (`random.seed(265)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 264.

Chosen files: `src/viz.ts`, `src/instruction-targets.ts`, `src/namespace-resolver.ts`, `src/workflow-drive.ts`, `src/hook-dispatch-cli.ts`, `src/namespaced-entries.ts`, `src/pid-monitor.ts`, `src/doctor-agent-models.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveVizRoot`, and what does it resolve? |
| 2 | 1 (component responsibility) | Which module exports `deliversInstructionsByHook`, and what does it decide? |
| 3 | 1 (component responsibility) | Which module exports `isActiveNamespace`, and what does it check? |
| 4 | 1 (component responsibility) | Which module exports `parseProcessTable`, and what does it parse? |
| 5 | 2 (call relationships) | Which module calls `walkToNonShell`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `buildAgentModelChecks`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `hookLimitProblem` accept a hook text longer than the tool's limit? |
| 8 | 4 (where data is stored) | Where does `entryFilePath` point for a namespaced entry? |
| 9 | 4 (where data is stored) | Where does `generateReportHtml` write its report? |
| 10 | 5 (error or failure) | What does `isProcessAlive` return when the process table cannot be read? |
| 11 | 6 (knowledge boundary) | How long does `teamai viz` take to render a team with 1,000 sessions? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a team member saw the rendered team report? |
