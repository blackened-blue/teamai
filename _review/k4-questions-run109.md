# teamai validation questions, run 109

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `teamai session list` without flags, the team sessions print in a certain order. Which stored list supplies that order, and does the print path sort by update time before it prints? Name the file and function that build the list the command prints. |
| 2 | 1 (component responsibility) | Which module writes the `autoReportPendingSince` field of sync state, and which module only reads it to print a line for the person? Name the file and the function that performs the write. |
| 3 | 1 (component responsibility) | When `teamai ci extract-mr` runs without `--team-repo`, which module decides the `language` input its workflow receives, and what value does it use when no team repo is given? |
| 4 | 2 (call relationships) | Name the exported function in `src/utils/git.ts` that contains the call to `mergeTeamConfig`, and the function it calls in its `finally` block to put the working tree back. |
| 5 | 2 (call relationships) | When `teamai pull --silent` completes a sync, is the `pull` command-lifecycle webhook sent? Name the condition in `src/index.ts` that decides it. |
| 6 | 3 (allowed or refused) | A team repo has two workflow files that each declare `alias: review`, and teamai ships a default workflow named `review`. What does `teamai workflow start review --describe` return: the default workflow's description, a team workflow's description, or an error? If it is an error, name its code. |
| 7 | 3 (allowed or refused) | Run `teamai session list --finished --within 3d` without `--all`. Is the command accepted? If it is refused, state the error code printed with `--json` and the process exit code. |
| 8 | 4 (where data is stored) | Where does `teamai session save` (without `--push`) keep its summary on the machine, and after how many days does the code remove those monthly files? Name the directory and the number of days. |
| 9 | 4 (where data is stored) | In which file is the auto-report pending timestamp stored, and which function decides the directory that file sits in for a given config? Name the file and the function. |
| 10 | 5 (error or failure) | Run `teamai ci extract-mr --url <MR URL> --mode write` with no `--team-repo`. What line appears on stderr, what process exit code results, and does the workflow run start? |
| 11 | 5 (error or failure) | A `teamai push --branch <name>` carries a pending `teamai.yaml` edit onto an existing destination branch. The destination changed top-level key `k` away from its base value, and the member's edit changed `k` to a third value. Which function throws the conflict, and which ref is checked out again after the failure? |
| 12 | 6 (knowledge boundary) | `mergeTeamConfig` parses each `teamai.yaml` text with the `yaml` package pinned in the lockfile. If a text repeats a top-level key, under the library's default parse options does the parsed document carry an error for it? If so, what does `mergeTeamConfig` do with that error before any merge rule runs, and does it wrap the error? |
