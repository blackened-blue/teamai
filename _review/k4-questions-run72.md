# teamai validation questions, run 72

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | `teamai members list` shows the team roster. Which module builds that roster, which folder inside the checkout holds the member files it reads, and which function picks the checkout it reads from when the team repo uses a branch worktree? |
| 2 | 1 (component responsibility) | `teamai env list` shows variable values masked unless `--reveal` is passed. Which function produces the masked text, in which module is it defined, and what does it return for a value shorter than four characters? |
| 3 | 1 (component responsibility) | `teamai packages install` installs the packages declared in the team's package manifest. Which module parses that manifest, which function in the package command module performs the install, and what line does the command print when no package is declared? |
| 4 | 2 (call relationships) | Trace `teamai models list` from its command action to the function that builds the listing. Name each module and function on that path, and the helper that loads the personal model profiles. |
| 5 | 2 (call relationships) | After codebase knowledge is imported, one function refreshes the teamwiki indexes. Name that function, the two index steps it runs in order, and what it does when one of those steps throws. |
| 6 | 3 (allowed or refused) | Can `teamai hooks remove --dry-run` run as a preview? If it is refused, name the code path that refuses it, the message it prints, and the exit code the process ends with. |
| 7 | 3 (allowed or refused) | While another process holds the lock of the teamai-reports checkout, may a reader such as `teamai members list` refresh or create that checkout from origin? Name the function that decides what the reader gets, and the status value the refresh returns while the lock is held. |
| 8 | 4 (where data is stored) | Run `teamai projects set` in a project-scope directory. Which function writes the active project list, which file does it write, and what decides that file's location? |
| 9 | 4 (where data is stored) | On which path does teamai write its Kiro session-start hook file, and which function or module decides the root directory of that path? Name the file's own name as well. |
| 10 | 5 (error or failure case) | `teamai tags list` runs in a team repo whose tags.yaml exists but cannot be parsed. What does the command print, which function prints it, and what exit code does the process end with? |
| 11 | 5 (error or failure case) | `teamai doctor` runs on a machine where teamai is initialized, but the local clone path of the team repo does not exist. Which check reports it, what fix line does it print, and does the command exit non-zero? |
| 12 | 6 (knowledge boundary) | On a team repo with about 500 skills over a slow network, how many seconds does `teamai push --dry-run` take to finish, and which of its steps takes the most time? |
