# teamai validation questions, run 79

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When a person answers a waiting approval through `teamai workflow respond`, which module owns the state change that records the answer, which function in that module makes the change, and which function in the command's own module hands the request to it? |
| 2 | 1 (component responsibility) | In `teamai score`, which function decides whether a call judges a workflow pass, a finished agent session, or pending pushes, and which function starts the judging workflow once that is decided? |
| 3 | 1 (component responsibility) | Which module decides whether `teamai workflow retry <run> <step>` may reopen a step, and which function holds the refusal rules that run before the reopen is recorded? |
| 4 | 2 (call relationships) | The `--caller` option of `teamai recall` is hidden and is set by the recall subagent. Trace how its value reaches the recall log file on disk: name each function, in order, from the command's option to the function that writes the line. |
| 5 | 2 (call relationships) | When `teamai hooks inject` runs on a machine that has Hermes installed, trace the chain of calls from the command's action to the function that writes the Hermes status-report script, naming the module of each function. |
| 6 | 3 (allowed or refused) | A workflow run is waiting for an answer to a required approval step. An agent session, one whose environment marks it as running inside an agent, runs `teamai workflow respond` for that step without `--driver`. Is the answer recorded, what error code does the output carry, and what is the process exit status? |
| 7 | 3 (allowed or refused) | An agent session runs `teamai score --session <id> --scorer <name>` for a finished session on this machine. Does the judging run start? If it is refused, which error code does the output carry, which module builds the refusal, and what is the process exit status? |
| 8 | 4 (where data is stored) | When a member accepts a team step runtime at a given revision, in which file on disk is that acceptance recorded, what decides the directory that holds the file, and which function writes it? |
| 9 | 4 (where data is stored) | On macOS, with no Hermes-related environment variables set and no Hermes profile in use, in which directory does teamai write the Hermes status-report script, and which environment variable moves that directory? |
| 10 | 5 (error or failure case) | A workflow run has a private step that is still open. Someone runs `teamai workflow publish <run>` on that run. What does the command print and exit with, and which module builds the refusal? |
| 11 | 5 (error or failure case) | A self-mode checkout holds a learnings side branch with commits that origin does not have. `teamai uninstall` runs without `--agent`. What happens to that branch, and which function in which module decides it? |
| 12 | 6 (knowledge boundary) | On a Linux laptop with Node 22 and a warm npm cache, how many milliseconds pass between starting `teamai status` and its first printed line? |
