# teamai validation questions, run 254

Method: the candidate files were chosen by a fixed seed (`random.seed(254)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 253.

Chosen files: `src/import.ts`, `src/opencode-version.ts`, `src/env-exec.ts`, `src/launch-context.ts`, `src/self-improvement.ts`, `src/import-from-mr.ts`, `src/doctor-sandboxes.ts`, `src/agent-observation.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `importCmd`, and what does it import? |
| 2 | 1 (component responsibility) | Which module exports `opencodeMajorVersion`, and what does it return? |
| 3 | 1 (component responsibility) | Which module exports `terminalReachesCommand`, and what does it decide? |
| 4 | 1 (component responsibility) | Which module exports `agreedRunMode`, and what does it agree on? |
| 5 | 2 (call relationships) | Which module calls `buildSandboxProfileChecks`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `envExec`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `ImportFromMr` import a merge request that has not been merged? |
| 8 | 4 (where data is stored) | Where does `stepEnvironment` get the environment it passes to a step? |
| 9 | 4 (where does data go) | Where does `AgentObservationSchema` store the observations it describes? |
| 10 | 5 (error or failure) | What does `exitLike` do with an exit code that is not a number? |
| 11 | 6 (knowledge boundary) | How long does `teamai import` take on a team with 2,000 learnings? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that an OpenCode install is the version the doctor reports? |
