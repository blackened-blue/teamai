# teamai validation questions, run 104

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In the workflow engine, which file under src/workflow/ decides which open steps have passed their deadline, and which file holds the function that turns a timed-out leased step into a failed one? |
| 2 | 1 (component responsibility) | `teamai benchmark try <task-file>` has a wrapper in src/workflow-commands.ts. Which file holds the logic that reads the suite and task files and decides whether the task has a check to try, and which file's wrapper sets stderr-only output and writes the envelope? |
| 3 | 1 (component responsibility) | In src/scorers/score-subjects.ts, what condition, in terms of the pass's `ended` field and the scoring module's `started` check, decides whether a pass is left to the `--lapsed` list? |
| 4 | 2 (call relationships) | In src/workflow/engine.ts, the function `reconcileRun` takes a run and a time. List the calls it makes, in order, and state what decides whether its second call runs. |
| 5 | 2 (call relationships) | Starting from `benchmarkTry` in src/workflow-commands.ts, list in order the functions the benchmark try path calls before the check first runs at the starting commit. Name each function and its file. |
| 6 | 3 (allowed or refused) | A benchmark task is judged by successCriteria, not a check, and its suite and task files parse. Does `teamai benchmark try <task-file>` refuse this task? If not, what does it print and which exit status does it leave? |
| 7 | 3 (allowed or refused) | A command step of a workflow attempt runs `teamai workflow next <run> --driver skill` in its own process, where the attempt marker environment variable is set. Is the call allowed? If it is refused, which error code does it print, and what exit status does it leave? |
| 8 | 4 (where data is stored) | When `teamai benchmark try` fetches the commits a task reads, where does it keep them? When does that location get removed, including when the check fails? |
| 9 | 4 (where data is stored) | Where, relative to the data home, does teamai append an attempt's outcome lines? What must already exist for a line to be appended, and what does the append return when that is missing? |
| 10 | 5 (error or failure) | A benchmark task's check exits 0 when run at its startingCommit with no changes. What does `teamai benchmark try <task-file>` print, which error code does it use, and what exit status does the process end with? |
| 11 | 5 (error or failure) | A workflow step is leased to an attempt. Its lease deadline passes while the driver is still working, and then the driver calls `teamai workflow next` for that run. What status and failure code does the step record, and is the attempt added to the run's stopped-attempts list? |
| 12 | 6 (knowledge boundary) | On a team checkout with about 200 passes, measured on a Linux CI runner, what is the median wall-clock time in seconds that `teamai score subjects --lapsed` takes to print its list? |
