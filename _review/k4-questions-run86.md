# teamai validation questions, run 86

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When `teamai session list --finished` runs, which module and function print its output, and which module decides which finished sessions it lists? |
| 2 | 1 (component responsibility) | When `teamai doctor` checks the Antigravity hook file, which function builds that check, and which module gives the path it reads? |
| 3 | 1 (component responsibility) | When `teamai import --from-tools` runs, which function collects the rule files from each AI tool's rules directory, and which function starts the workflow that classifies them? |
| 4 | 2 (call relationships) | When `teamai score --team-session <name> --author <user>` runs, which modules carry the author from the command line to the function that looks up the pushed session, and which function performs that lookup? |
| 5 | 2 (call relationships) | When `teamai pull --team-ref <tag>` names a tag that exists in the team repo, which function in `pull.ts` hands the ref to the team repo transition, and which function in `team-ref.ts` turns the tag into a commit? |
| 6 | 3 (allowed or refused) | Can `teamai workflow start <name> --driver <name>` start a run when no driver definition with that name exists in the team repo, in the member's own drivers folder, or as a shipped teamai driver? If it cannot, which module refuses it, with what error code, and what exit code does the process return? |
| 7 | 3 (allowed or refused) | Can `teamai env add <key> <value> --secret` store the value in the team repo? What does the command do when a value is passed together with `--secret`, and what exit code does it return? |
| 8 | 4 (where data is stored) | A member runs `teamai env add <key> <value> --role ops` against a team repo. In which file in the team repo is the variable written, and which function decides that path? |
| 9 | 4 (where data is stored) | A member's Claude Code home folder (`~/.claude`) is a symlink to a folder in a dotfiles repository. When `teamai hooks inject` writes the hook settings for Claude Code, which file on disk receives the write, and which function performs it? |
| 10 | 5 (error or failure case) | A team has replaced teamai's default benchmark workflow with its own file, and that file does not declare a `fail_on_regression` input. What does `teamai benchmark run <suite> --fail-on-regression` print and return, and which function produces it? |
| 11 | 5 (error or failure case) | `teamai recall --check` finds that its top result is a codebase page whose score is below the cutoff for codebase pages. Which fields does the check line print for that verdict, and which function prints it? |
| 12 | 6 (knowledge boundary) | On a team repo with 500 finished sessions in one data home, how many seconds does `teamai session list --finished` take to print its list on this machine? Give a measured time, and the hardware and OS it ran on. |
