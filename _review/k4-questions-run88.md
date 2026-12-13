# teamai validation questions, run 88

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module decides which AI tools `teamai mcp list` reports under "MCP-capable tools detected", and which function in that module does it? Give the module path and the function name. |
| 2 | 1 (component responsibility) | When `teamai projects remove <id>` runs, which function handles the command, which function does it hand the edit to, and which function in which module writes the changed manifest to the team repo checkout? |
| 3 | 1 (component responsibility) | When a waiting workflow step is answered with `teamai workflow respond <run> <step> <choice> --note <text>`, which function records the note on the step's answer, and which module exposes that note to later steps as `steps.<id>.note`? |
| 4 | 2 (call relationships) | Trace what runs when `teamai digest --json --scorer <name> --proposal <branch>` is invoked. Name each module the call passes through, in order, until the one that reads the proposal branch from origin. |
| 5 | 2 (call relationships) | How does `teamai mcp list` decide whether a team MCP server counts as installed in a given AI tool? Name the two kinds of data it combines and where each one is read from. |
| 6 | 3 (allowed or refused) | Can `teamai digest --proposal <branch>` be run without `--json`? Say what the command prints, which exit status it leaves, and in which file the refusal is written. |
| 7 | 3 (allowed or refused) | Can `teamai projects remove <id>` remove a project that directories on this machine still have active? What does the command tell the user about those directories, and does it delete that project's namespace content from the team repo? |
| 8 | 4 (where data is stored) | When `teamai projects add <id>` runs against a git-mode team repo, which path inside the local team repo checkout receives the new project entry, and which function writes it? |
| 9 | 4 (where data is stored) | For a user-scope install, which function gives the path of the file where teamai records the MCP servers it has installed into AI tools? Name the function, the path it returns, and what decides the data directory it starts from. |
| 10 | 5 (error or failure case) | A team MCP server's environment reference names a variable that no member has set. What does `teamai mcp list` print for that server, does the exit status change because of it, and which function prints that line? |
| 11 | 5 (error or failure case) | A member runs `teamai digest --json --proposal <branch>` and leaves out `--scorer`. Does the command report an error, what does it print, and which module writes that output? |
| 12 | 6 (knowledge boundary) | How many milliseconds does `teamai digest --json --scorer <name> --proposal <branch>` take to finish on a team repo with 10,000 commits and an open proposal branch? |
