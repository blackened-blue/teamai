# teamai validation questions, run 75

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When `teamai recall <query>` prints its results, which function in which file builds the text of each result block, and which function does the top-level command call before it? |
| 2 | 1 (component responsibility) | When `teamai mcp remove` runs, how does it decide which server entries in each AI tool's MCP config to take out? Name the function it calls with the remove-all option, and the file that records which entries teamai wrote. |
| 3 | 1 (component responsibility) | Run `teamai init .` from a subfolder of a git checkout. Which directory does the code record as the business repo root, and which function makes that choice? |
| 4 | 2 (call relationships) | Trace the contribute check that runs when a session stops: which module holds the Stop-hook handler, which gate function does the handler call before the check runs, and which function computes the hint the check may print? |
| 5 | 2 (call relationships) | Trace `teamai list --json`: which function in which module does the command action call, which function prints each resource section, and does the output include env entries? |
| 6 | 3 (allowed or refused) | A teamai process is driving a workflow run on this machine. Does `teamai uninstall --dry-run` refuse, or does it still print a preview? What does a plain `teamai uninstall` with no `--agent` flag do in the same state, and what exit status does it leave? |
| 7 | 3 (allowed or refused) | When `teamai dashboard` starts, does it open a browser window by itself? If not, what does it print at start, and which function prints it? |
| 8 | 4 (where data is stored) | After `teamai env set --global KEY`, in which file on disk is the value kept, and which function decides that file's path? Say whether the file lives inside the team repo. |
| 9 | 4 (where data is stored) | On this machine, where is the record kept of which scope owns each AI tool session, and is that record published to teamai-reports? Name the file path and the function that appends to it. |
| 10 | 5 (error or failure case) | What does `teamai skill exclude remove <name>` do when that name is not on the exclude list? Say what is printed, whether the exit status changes, and whether any file is written. |
| 11 | 5 (error or failure case) | What happens when `teamai tags add` is given a type other than `skills` or `rules`? Which code reports it, and with what exit status? |
| 12 | 6 (knowledge boundary) | Claude Code reads hook definitions from both its user-level and its project-level settings file. Does Claude Code merge the hook lists from the two files, or does the project file replace the user file? Answer from Claude Code's own documented behaviour, not from teamai's code. |
