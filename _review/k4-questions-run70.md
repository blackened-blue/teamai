# teamai validation questions, run 70

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When `teamai doctor --fix` runs, which module and function remove the lock files that dead processes left behind, and does that step run before or after the health checks? |
| 2 | 1 (component responsibility) | Which function starts the fleet guardian as a separate process for a fleet step, and which module does the guardian's loaded CLI bundle hand control to for its stop work? |
| 3 | 1 (component responsibility) | A sandbox profile names a provider. Which function in the runtime-sandbox package turns that provider name into a provider implementation, and what does the same function return when the host is Windows, including the error code? |
| 4 | 2 (call relationships) | When a member runs `teamai tags subscribe`, which function writes the new subscriptions and what does it clear afterwards, and which function on the pull path reads the stored subscriptions to decide which skills to deliver? |
| 5 | 2 (call relationships) | When `teamai recall` merges codebase-graph hits with learnings hits, which function computes the ordering key for each result, and does that ordering key change the score that is printed for the result? |
| 6 | 3 (allowed or refused) | A team assigns roles to a member through the team repo. The member then runs `teamai roles set` with a role id. Is the local selection saved, and if the command is refused, what exit code does it set and which function refuses it? |
| 7 | 3 (allowed or refused) | A run is owned by another install, its status is running, its last write was ten minutes ago, and no one offers it on teamai-reports. A member runs `teamai workflow resume` with `--claim` in attended mode, without `--confirmed`. Is the claim granted? If not, what error code does it return and which function decides it? |
| 8 | 4 (where data is stored) | Where does `teamai exclude add` write the exclude list, and what decides between the two candidate files, the user config or a project-scope config? |
| 9 | 4 (where data is stored) | Where does the friction reminder keep its per-session state for a Stop hook session, what decides that directory, and where does the state go after the sweep removes the live file? |
| 10 | 5 (error or failure case) | If the package hint cannot write its once-per-session claim file for a reason other than the file already existing, does the hint still reach the session? Which function makes that decision and what does it log? |
| 11 | 5 (error or failure case) | If `teamai status` cannot read the git status of the team repo, what does it print and at which log level, does the rest of the status output still print, and which module prints it? |
| 12 | 6 (knowledge boundary) | On a laptop with a real GitLab team repo that holds about 200 merged MRs, how many milliseconds does the MR-hint SessionStart hook take to print its output, and which part of the hook spends most of that time? |
