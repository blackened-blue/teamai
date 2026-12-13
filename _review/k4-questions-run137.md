# teamai validation questions, run 137

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/workflow/limits.ts`, `ownDeadline` returns the deadline that bounds one step instance. For a `for_each` item instance, which configured timeouts can bound it, and is the step's own `timeout` ever used for that item? |
| 2 | 1 (component responsibility) | In `src/workflow/limits.ts`, what does `runDeadline` return for a run whose `finalizing` field is set (its `finally` steps are running), and which configured timeouts does it ignore in that case? |
| 3 | 1 (component responsibility) | In `src/hooks-cmd.ts`, `hooksList` probes each tool's settings file. How does it avoid reporting one settings file twice when two tools map to it, and which tool's row is kept? |
| 4 | 2 (call relationships) | In `hooksInject` in `src/hooks-cmd.ts`, which function runs in the `finally` block, with which options, and under what condition is it skipped? |
| 5 | 2 (call relationships) | In `src/workflow/limits.ts`, `leaseDeadline` computes when a leased step's lease ends. Which other functions of that file does it call to get the deadlines it compares, and what does it return when no deadline applies? |
| 6 | 3 (allowed or refused) | `teamai --dry-run hooks remove` and `teamai --dry-run hooks inject` are both run. Which one is refused before any work starts, what message and exit code does the refusal produce, and in which file is the decision made? |
| 7 | 3 (allowed or refused) | In `src/workflow/steps/git-locks.ts`, `settleGitLocks` is called with `place` set to `member`. Does it delete any lock file in the member's checkout, and what does it return instead? |
| 8 | 4 (where data is stored) | Where does teamai record the managed hooks file for a project-scope install, and where for user scope? Give the folder and file name for each, as the path helpers in `src/types.ts` build them. |
| 9 | 4 (where data is stored) | Where do the path helpers in `src/workflow/store.ts` place a workflow run's state file and an attempt's `stdout.log`? Give both paths relative to the data home. |
| 10 | 5 (error or failure) | If `teamai hooks remove` cannot remove teamai hooks from one retired location (the file operation throws), what happens to the remaining tools, and what does the command print and set as its exit code at the end? |
| 11 | 5 (error or failure) | A run's own deadline passes while one step is running, and a later step is still pending in a run that is not finalizing. What outcome and failure does `expire` in `src/workflow/limits.ts` return, and what status and message does the pending step receive? |
| 12 | 6 (knowledge boundary) | On a 16 GB MacBook with a team repo of 200 resources, what is the median wall-clock time, in milliseconds over 10 runs, for `teamai hooks list` to finish? Give the number and the conditions you measured under. |
