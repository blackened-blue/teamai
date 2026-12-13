# teamai validation questions, run 133

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | The dashboard distribution module gives each page a revision token that a save must send back. Which fields of the workspace config go into that token, and does a change to the team's roles manifest version alone change the token? |
| 2 | 1 (component responsibility) | When a team repo is a git clone with a fetched default branch, from which git ref does teamai read a member's role assignments from `manifest/members.yaml`? Where does it read the file from when the team repo is an HTTP source? |
| 3 | 1 (component responsibility) | On Windows, when Git Bash cannot be found, how does the hook command runner start a team hook command? Give the spawn arguments and the shell option it passes. |
| 4 | 2 (call relationships) | When the dashboard receives a save request on the roles route, which functions run, in what order, from the route handler in `src/dashboard.ts` down to the point where the selection is written? |
| 5 | 2 (call relationships) | During a pull, if collecting the shared-instruction (claudemd) files throws, what happens to the claudemd block in each target file, what is logged, and does the block value get assigned before or after the collect call? |
| 6 | 3 (allowed or refused) | A member's role is assigned by `manifest/members.yaml` in the team repo, and the member runs `teamai roles set <role>`. What does the command print, what exit code does it leave, and does it write any local selection? |
| 7 | 3 (allowed or refused) | Can a dashboard save send a project id that contains a slash, or the id `..`? Which check refuses it, what HTTP status does it return, and does that check need the team's projects manifest to be present? |
| 8 | 4 (where data is stored) | After `teamai projects remove <id>` succeeds for a project whose namespace content lives in the team repo, which file in the team repo holds the change, and is the project's namespace content deleted in the same change? |
| 9 | 4 (where data is stored) | What two marker strings bound the team culture block that pull writes into an instruction file? What does a pull do to an existing culture block when `culture.md` does not exist in the team repo? |
| 10 | 5 (error or failure) | A team's `culture.md` has a prose body, but its frontmatter sets `company` without a `name`. After the next pull, what happens to the culture block already in a member's instruction file, and which warning is printed? |
| 11 | 5 (error or failure) | A team hook command runs past its timeout on macOS through the hook command runner. Does the returned promise reject, and what does it resolve with: the exit code, a timeout flag, and the output captured so far? |
| 12 | 6 (knowledge boundary) | What is the median wall-clock time in milliseconds that `teamai roles list --json` takes to return on a team repo with 500 roles, on a MacBook with an SSD, measured over 20 runs? |
