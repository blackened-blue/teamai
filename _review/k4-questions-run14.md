# teamai knowledge base validation questions, run 14

| No. | Type | Question |
| --- | --- | --- |
| 1 | Type 1 | When a hook event runs several handlers, which module merges their replies into one hook reply, and what does it return when one handler's output is not a JSON object? |
| 2 | Type 1 | Which function prints the "Team repo status" section of `teamai status`, and what does a member see when the team repo has no commits ahead or behind and no modified files? |
| 3 | Type 1 | Which oxlint rule rejects recursive folder listings, and which shared helper must code use instead? |
| 4 | Type 2 | When `teamai workflow report <run> --driver skill` runs, which functions does it pass through before the skill driver records the report? |
| 5 | Type 2 | How does `teamai workflow respond` with `--driver skill` hand the member's choice to the skill driver, and which check runs before that handoff? |
| 6 | Type 2 | How does codebase freshness check a source manifest's paths against the local checkout before it marks a codebase page current, stale, or missing? |
| 7 | Type 3 | Which `workflow next` options are refused unless `--driver skill` is given, and what message does each refusal carry? |
| 8 | Type 3 | Which settled workflow runs does `teamai doctor --fix` remove, and which retention value does it apply when the team config sets none? |
| 9 | Type 4 | Where is the evidence directory for a scored subject written, and what determines its directory name? |
| 10 | Type 4 | Where does `npm run verify:world` pack the checkout's build, and does that build rewrite the checkout's own `dist/` folder? |
| 11 | Type 5 | When a judgment or a publish fails during `teamai score --drain`, how does the failure affect the command's exit code, and what does the member see for the item left pending? |
| 12 | Type 6 | How does Claude Code decide the order in which hooks from several settings files run when a session starts? |
