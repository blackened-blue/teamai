# teamai validation questions, run 108

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | `teamai env list` prints each team env variable's value in masked form. Which function produces that masked text, and what does it print for a value of `abc` and for a value of `abcd`? |
| 2 | 1 (component responsibility) | The dashboard serves an `/events` endpoint that streams updates to the open web page. Which code writes the data frames to those connections, and what does the endpoint handler write when a client first connects? Does the server send any periodic keepalive message on an idle stream? |
| 3 | 1 (component responsibility) | When `teamai doctor --fix` looks for lock files left by dead processes, which function in `src/update.ts` decides that a lock's owner is gone? Which kind of lock file does it never treat as stale? |
| 4 | 2 (call relationships) | `teamai status` prints a skill count and a rule count under "Team resources". Which two functions does it call to get these counts, and what argument is the rule count called with? |
| 5 | 2 (call relationships) | When `teamai doctor --fix` removes zombie locks, which function does the doctor action call to do the removal? Inside that function, which two lock functions are called for each candidate, and in what order? |
| 6 | 3 (allowed or refused) | `teamai recall promote <learning-id>` is run without `--dry-run`. Does the command check, by itself, that the learning is a promotion candidate before it starts a workflow? If not, where is the candidate check made? |
| 7 | 3 (allowed or refused) | `teamai mcp inject` finds a team MCP server whose name matches a server the member wrote by hand, with different contents, and `--force` is not given. Does the command exit with status 1, and what change action does that server get? |
| 8 | 4 (where data is stored) | In a team repo that is not an HTTP repo, from which file does `teamai stats` read the team-reported totals for the current member? Give the path of that file relative to the root of the reports worktree. |
| 9 | 4 (where data is stored) | For a user-scope install, which file records which team MCP servers teamai wrote into each AI tool's config? Which function builds that file's path, and what is its path in the member's home directory? |
| 10 | 5 (error or failure) | When `teamai mcp list` cannot resolve the team's MCP entries, does it print the "Team MCP servers" heading? What exit code does it set? |
| 11 | 5 (error or failure) | When the sync state holds an auto-report pending since a given time, what line does `teamai status` print for it, and which command does that line tell the member to run? |
| 12 | 6 (knowledge boundary) | Measured in seconds on a typical developer laptop, how long does `teamai status` take to finish when the team repo holds 500 skills? |
