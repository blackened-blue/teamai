# Validation questions, run 25

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module generates the HTML that the dashboard's `/kb-report` route returns, and what status code and body does the route send when that generation throws? |
| 2 | Type 1 (component responsibility) | Which function handles `teamai workflow respond`, and which option marks an answer as one a driver UI gave rather than one the agent chose? |
| 3 | Type 1 (component responsibility) | What does the dashboard's `/api/kb-summary` route cache, and where is that cache held? |
| 4 | Type 2 (call relationships between modules) | When `teamai remove skills` finishes deleting files, which module refreshes `marketplace.json`, and what condition decides whether that refresh runs? |
| 5 | Type 2 (call relationships between modules) | Which default workflow does `teamai recall maintenance --update-quality` start, and which of its steps calls back into the CLI to list the stale entries? |
| 6 | Type 2 (call relationships between modules) | When `teamai env set <key>` runs, which function decides whether the key is a secret the team declares, and what does it read from the local config first? |
| 7 | Type 3 (what is allowed or refused in a given state) | Which scorer inputs does `teamai score` refuse to combine in one invocation, and how is the label of a scorer file treated? |
| 8 | Type 3 (what is allowed or refused in a given state) | What does `teamai push --file` refuse when a directory in the `--path` value is a symlink in the team repo, and with what exit code? |
| 9 | Type 4 (where data is stored or written) | In a workspace, where does `teamai bind-project` record the binding, and how is a workspace recorded when it is skipped without a project? |
| 10 | Type 4 (where data is stored or written) | Where does `teamai score --push` publish pending labels, and under which file path on which branch? |
| 11 | Type 5 (error or failure case and how it is reported) | What does `teamai env set` print and leave unchanged when it cannot read the team's secret declarations? |
| 12 | Type 6 (knowledge boundary) | How does oxlint's internal AST traversal decide which child nodes to visit for a JSX element? |
