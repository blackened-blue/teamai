# teamai validation questions, run 87

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which exported function, in which file, parses a team repo's `benchmarks/<suite>/SUITE.yaml` and its task files into the suite value? Name the field of its result that carries the diagnostics. |
| 2 | 1 (component responsibility) | Which helper in the shared package opens a path for reading without blocking on a named pipe, and checks the opened handle is a regular file before any byte is read? Name its file, its exported function, and the error class it throws for a non-regular file. |
| 3 | 1 (component responsibility) | Which function, in which file, reads one file from origin's `teamai-reports` branch and makes a failed fetch come back as a distinct status instead of as a missing file? Name the status it returns on a failed fetch. |
| 4 | 2 (call relationships) | When `teamai workflow publish <run>` runs, name in order the functions it calls, from the command action down to the function that decides whether the run may be published, and the file of each. |
| 5 | 2 (call relationships) | When `teamai contribute --file <path>` runs inside a workflow attempt, which function in `src/contribute.ts` records the learning on that attempt, and which function in the workflow store does the recording? |
| 6 | 3 (allowed or refused) | Can `teamai workflow publish <run>` publish a run that has a step working in the team workspace, whose `deliver` is not `publish`? If it is refused, give the error code, the function that returns it and its file. |
| 7 | 3 (allowed or refused) | Run `teamai contribute --file <path> --scope global` with an existing, non-empty file. Is the command refused? If so, which function raises the error, and what exit status does the process end with? |
| 8 | 4 (where data is stored) | For a git-mode team repo (neither self mode nor HTTP), where on disk does the `teamai-reports` worktree directory sit relative to the team clone, and which function computes that path? |
| 9 | 4 (where data is stored) | When a benchmark plan step generates correctness scorers for a run, where on disk is each scorer file written, and which function builds that path? |
| 10 | 5 (error or failure) | Run `teamai contribute --file ./missing-notes.md`, where the file does not exist. Which module reports the failure, what text does it print, and what exit status does the process end with? |
| 11 | 5 (error or failure) | A benchmark suite directory has a SUITE.yaml and no valid task file, and a member has never received a valid version of it. After a pull, which function logs why it has no runnable version? Then, inside a workflow step, what failure code does `teamai benchmark plan <suite>` return for it, and from which function? |
| 12 | 6 (knowledge boundary) | How many seconds does `teamai benchmark plan <suite>` take on a 200-task suite, on a typical laptop, with the commit cache already warm? |
