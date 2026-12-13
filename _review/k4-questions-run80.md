# teamai validation questions, run 80

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | `teamai status --all` lists the project data partitions under the teamai home and flags some as orphans. Which module and function decide that a partition is an orphan, and which file on disk does that decision rest on? |
| 2 | 1 (component responsibility) | When `teamai session save` runs without `--push` and without `--session-id`, which module decides which session is recorded, and what sources does it try, in what order? |
| 3 | 1 (component responsibility) | Trace a plain `teamai workflow next <run>` (no `--driver skill`, no `--prepare`) for a run on the default local driver. Which command-level function receives the call, and which function in the workflow engine issues the lease? |
| 4 | 2 (call relationships) | A driver reports the exit code of a benchmark check step with `teamai workflow report <run>`. Through which modules does the report reach the code that turns the exit code into the check's verdict, and which module holds that code? |
| 5 | 2 (call relationships) | The default `teamai-benchmark` workflow ends with a `finally` step that runs a CLI verb. Which verb is it, which command-level function serves it, and which module builds the report text it prints? |
| 6 | 3 (allowed or refused) | A benchmark task's check passes at its `startingCommit` with no changes. Does `teamai benchmark try` on that task file accept it? If it refuses, which error code does it report, and what process exit status does the command give? |
| 7 | 3 (allowed or refused) | A benchmark run finished on this machine. Can `teamai workflow publish <run>` put it on teamai-reports? If it is refused, which module refuses it, and under which failure code? |
| 8 | 4 (where data is stored) | On Windows under Git Bash, `HOME` is set to a POSIX-style path such as `/c/Users/alice`. Where on disk does teamai keep its `.teamai` home, and which function or functions perform the path conversion? |
| 9 | 4 (where data is stored) | A member wants a personal model alias that differs from the team's for one tool. Where on the member's machine does that override file live, and what decides whether an entry in it takes effect? |
| 10 | 5 (error or failure case) | A team repo is cloned locally but has no `teamai.yaml` at its root. Run `teamai doctor`. Which check reports the team config, which function loads the file for that check, and what exit status does the command end with? |
| 11 | 5 (error or failure case) | Run `teamai ci artifacts` with `--learnings '[]'` and a valid `--dir`. Which module raises the failure, which function reports it to the person running the command, and what exit status does the process end with? |
| 12 | 6 (knowledge boundary) | On Windows, when neither `HOME` nor `USERPROFILE` is set, where does Node.js's `os.homedir()` look for the user's home directory, according to Node.js's own documentation for the version this repository runs on? |
