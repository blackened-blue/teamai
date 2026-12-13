# Validation questions, run 6 (teamai CLI)

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does `teamai list --json` print, which resource types does it cover, and why does it refuse when `--source local` or `--agent` is also given? |
| 2 | Type 1 (component responsibility) | What does `teamai codebase --lint` report when no teamwiki exists yet, and under what condition does it exit with a non-zero code? |
| 3 | Type 1 (component responsibility) | What does `teamai models list` show for team and personal model profiles, and does it write anything to disk? |
| 4 | Type 2 (call relationships) | When `teamai push --file <file> --path <team path>` runs, which functions take the call instead of the normal push scan, and when does the push webhook fire? |
| 5 | Type 2 (call relationships) | When `teamai contribute --file <path>` runs, what steps does it take, and in what order, before the learning reaches the team repo? |
| 6 | Type 2 (call relationships) | When `teamai benchmark run <suite>` starts, what does it call before it starts the teamai-benchmark workflow, and what happens to the run if that preflight refuses? |
| 7 | Type 3 (allowed or refused in a given state) | A required approval is waiting in a workflow run. What does `teamai workflow respond` return when the call comes from inside an agent session, and who may answer it? |
| 8 | Type 3 (allowed or refused in a given state) | Under what condition does `teamai roles set <primary>` refuse to change the primary role, and what exit code does it return? |
| 9 | Type 4 (where data is stored or written) | Where does `teamai contribute --file` keep a learning before it is published, in a git-mode install and in self mode? |
| 10 | Type 4 (where data is stored or written) | Where does `teamai projects set` record the active projects for a directory, and what else does it reset as a side effect? |
| 11 | Type 5 (error or failure case and how it is reported) | What does `teamai webhook test --url <url>` print and what exit code does it return when the URL matches none of the configured endpoints? |
| 12 | Type 6 (knowledge boundary) | How does the commander.js parser decide whether an option value that starts with a dash is accepted, and which commander version does teamai pin? |
