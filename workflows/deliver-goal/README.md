# deliver-goal

Agree on a goal and its success criteria, then work until every criterion passes.

| Step | Done by | Result |
|---|---|---|
| `define` | The main session with the user | **Question 1:** the user confirms the goal or stops. Then the criteria are drafted |
| `advise` | `technical-advisor` | Gaps in the criteria, an approach, and risks |
| `agree` | The main session with the user | **Question 2:** the user confirms the criteria or stops |
| `plan` | `session-coordinator` | Tasks and their order |
| `build` | `code-worker`, one task each | Code on separate branches |
| `deliver` | A command, `session-coordinator`, and `code-worker` | The work is combined, every check runs, the result is reviewed, and problems are fixed in up to 3 rounds |
| `settle` | The main session with the user | Only when the work is right but a check command is wrong: accept or reject |

Inputs: `request` (what you want) and `max_workers` (3 by default).

The run succeeds when every criterion is `met`, or when the user accepts the work in `settle`. It leaves the work on a branch for the user to merge. If the criteria still fail after 3 rounds of fixes, the run fails and keeps its branches.

If the repo has an `origin`, TeamAI also pushes the `teamai/<run>/…` branches to it.
