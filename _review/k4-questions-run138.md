# teamai validation questions, run 138

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In src/workflow/steps/runtime-steps.ts, what does runtimeStepEnv take from this process's environment, what does it never take from it, and which source wins when one name is both listed in the lease's envScope.provide and set in the lease's own env? |
| 2 | 1 (component responsibility) | What is the cleanup lock that withCleanupLock in src/workflow/store.ts takes for a run: the file's name, what it protects, what it explicitly does not hold, and what it does when another holder already has it? |
| 3 | 1 (component responsibility) | What does readAttemptOutcomes in src/workflow/store.ts do with each line of an attempt's outcome file that is not a valid outcome, and how does it decide which of two identical outcomes it keeps? |
| 4 | 2 (call relationships) | Which two call sites invoke keepAttemptStdout, and what condition must hold at each call site before it is called? |
| 5 | 2 (call relationships) | Which functions take a run's cleanup lock through withCleanupLock, and what operation does each of them perform while holding it? |
| 6 | 3 (allowed or refused) | Of the workflow timeout values 2h, 1.5h, 0s, "30 s", and a quoted " 30s " with surrounding spaces, which does a workflow file's timeout field accept, and what diagnostic text does a refused value get? |
| 7 | 3 (allowed or refused) | Which of the workflows.retention values never, Never, " 14d " (with surrounding spaces), 14D, and 0d does parseRetention in src/workflow/retention.ts accept, and what does it return for each refused one? |
| 8 | 4 (where data is stored) | Where on disk is the stdout that a command step prints, and that is not its outputs, kept, relative to the data home, and what file mode does that file get? |
| 9 | 4 (where data is stored) | Where is a learning that teamai contribute records on a workflow attempt stored, relative to the data home, in what format, and where is the run's own record kept relative to it? |
| 10 | 5 (error or failure) | A config.yaml in the workspace scope sets workflows.retention to 0d, the team's teamai.yaml sets 30d, and the machine config sets nothing. Which retention applies, which file does it name, and what does the resolver print about the 0d value? |
| 11 | 5 (error or failure) | teamai contribute runs inside a workflow attempt, but the scope it runs in holds no such run. Does the contribute command fail, what does it report, and is the learning recorded on the attempt's outcome file? |
| 12 | 6 (knowledge boundary) | On a MacBook with a warm npm cache, how many seconds does npm run verify:world take to finish, measured end to end from a clean terminal? |
