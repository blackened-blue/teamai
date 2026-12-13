# teamai validation questions, run 105

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In src/team-ref.ts, what does resolveTeamRef do with the remote branches teamai-reports and teamai-learnings when it resolves a --team-ref value, and what must a commit contain before it is accepted as a pin? |
| 2 | 1 (component responsibility) | When `teamai score report` runs with --labels and --control, which inputs does it read to build its answer, and does it write any file or store any label? |
| 3 | 1 (component responsibility) | Of the two commands `teamai ci write` and `teamai ci artifacts`, which one commits and pushes to a team repo, and what does the other one write to disk, under what file name? |
| 4 | 2 (call relationships) | When `teamai score --session <id> --scorer ./draft.md` runs, which function in src/score-commands.ts decides that the file path goes to a try run, and which function starts the teamai-try-scorer workflow? |
| 5 | 2 (call relationships) | When a workspace has a team ref pinned, which two git lookups feed the pinned-ref line that `teamai status` prints, and where does that line sit relative to the "Team repo status:" header? |
| 6 | 3 (allowed or refused) | A member runs `teamai pull --team-ref v1 --dry-run`. Is the pinned revision previewed, or is the command refused, and which check in the pull entry point decides it? |
| 7 | 3 (allowed or refused) | A workspace's project config has repo kind `self` and inheritUserScope turned on. What does `teamai pull --team-ref main` refuse with, and which branch of teamRefBlocker decides it before the self-mode check? |
| 8 | 4 (where data is stored) | Where does `teamai ci write` put the drafted learning, how is its file name built, and does a run with --preview true create that file? |
| 9 | 4 (where data is stored) | After a successful `teamai pull --team-ref v1` in a workspace, which file holds the pin, and which field of that file's config records it? |
| 10 | 5 (error or failure) | If `teamai score --run <id> --scorer ./rubrics/tone.md` names a file that does not exist, which check refuses the request, and does the command ever try to read that file? |
| 11 | 5 (error or failure) | A workspace pinned to team ref v1 runs `teamai pull --team-ref nope`, where nope is neither a branch, a tag nor a commit. Does the checkout's HEAD move, and which module raises the error and what does its message list? |
| 12 | 6 (knowledge boundary) | How many seconds does `teamai status` take to print its first line on a team repo with 10,000 commits and a cold OS file cache? |
