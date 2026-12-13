# teamai validation questions, run 131

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | `saveScopeSelection` in src/scope-selection.ts saves a new config, then changes the state. Which state field does it change, does it run a pull or write to the team repo, and what happens if reading the state fails? |
| 2 | 1 (component responsibility) | In packages/shared/src/log.ts, compare `log.persist`, `log.warn` and `log.debug`. Which of them write to the debug file, which print to the console, and does `log.debug` print anything when `--verbose` is off? |
| 3 | 1 (component responsibility) | `teamai tags list` prints a line about untagged skills. Which function computes that count in src/tags.ts, which resolver does it use, and what does the command print when the count cannot be computed? |
| 4 | 2 (call relationships) | When `teamai mcp remove` runs without `--dry-run` and the reconcile step reports unparsed tool configs, are the git excludes released before the command reports that failure? Give the order of the calls in src/mcp-cmd.ts. |
| 5 | 2 (call relationships) | Trace, in order, the calls that persist a successful `teamai tags subscribe <tag>` in src/tags.ts, including scope resolution. Does the command run `teamai pull`? |
| 6 | 3 (allowed or refused) | `teamai tags add hooks my-hook infra` is run. What is printed, what is the exit code, and is `tagsAdd` called? |
| 7 | 3 (allowed or refused) | A member's tool MCP config holds a hand-written server with the same name as a team server, and no teamai record claims it. `teamai mcp inject --force` is run. Does teamai overwrite that entry, and which condition in src/mcp-reconcile.ts does `--force` switch off? |
| 8 | 4 (where data is stored) | Where is the MCP lock file, and does `teamai mcp inject --dry-run` take that lock? |
| 9 | 4 (where data is stored) | For a project-scope member, which file holds the MCP manifest records for the project's workspace, relative to the data home, and which file holds the local-scope records? |
| 10 | 5 (error or failure) | `teamai mcp inject` cannot get the MCP lock because another process holds it for the whole wait. What text does the member see, on which stream, and what is the exit code? |
| 11 | 5 (error or failure) | A `tags.yaml` in the team repo exists but is zero bytes. What does `teamai tags add skills my-skill infra` do to the file, what does it print, and what is the exit code? |
| 12 | 6 (knowledge boundary) | What is the median wall-clock time, in milliseconds, that `teamai mcp list` takes on a macOS laptop with a team repo of 20 MCP servers and a warm cache? |
