# K4 validation questions, run 3

| No. | Type | Question |
| --- | --- | --- |
| 1 | Type 1 (component responsibility) | Which module decides whether a team scorer file may replace one of teamai's default scorers, and which variables a team rubric is allowed to read? |
| 2 | Type 1 (component responsibility) | What does the leftovers module in the workflow engine clean up after a run settles, and how long does `teamai doctor --fix` keep those leftovers before removing them? |
| 3 | Type 1 (component responsibility) | What does the checkout-roles module own, and how is the role it records applied to a team checkout's config? |
| 4 | Type 2 (call relationships between components) | When a workflow run starts, how is the team revision it pins computed, and which cache helper does that computation call into? |
| 5 | Type 2 (call relationships between components) | How does `teamai digest --json` get the failing scorer labels it reports, and which dashboard module does the reading? |
| 6 | Type 2 (call relationships between components) | How does the Codex project-trust check learn what gate a Codex resource declares, and which separate module is responsible for actually granting trust? |
| 7 | Type 3 (what is allowed or refused in a given state) | Can a team define its own workflow driver named `fleet` in a driver definition file, and what does teamai answer if it tries? |
| 8 | Type 3 (what is allowed or refused in a given state) | If a member adds `--dry-run` to a command that has no dry-run preview, does teamai run it or refuse it, and where is the list of commands that have a preview kept? |
| 9 | Type 4 (where data is stored or written) | Where on disk does a workflow run's state file go, and which function builds that path? |
| 10 | Type 4 (where data is stored or written) | Which file records a team checkout's selected role, what key does it use, and where does that file live? |
| 11 | Type 5 (error or failure case and how it is reported) | If a checkout's role file is corrupted, does a later role write overwrite it, and what does the write report back to its caller? |
| 12 | Type 6 (knowledge boundary) | What changed in the internal task scheduler of Claude Code between its early releases and today, and why did Anthropic make that change? |
