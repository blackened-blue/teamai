# Validation question set, run 40

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module does the work of `teamai score --drain`, and what does `score-commands.ts` keep for itself on that path? |
| 2 | Type 1 (component responsibility) | Which module decides whether a step's `on_limit` value is valid, and which module tracks the allowances a prompt turn spends under it? |
| 3 | Type 1 (component responsibility) | Which module defines the doctor check named "Codex trusts the teamai hooks", and which helper does it read Codex hook trust state through? |
| 4 | Type 2 (call relationships between modules) | How does `teamai score --drain` choose the scopes it drains and the run mode it passes to the drain? |
| 5 | Type 2 (call relationships between modules) | How does the dashboard decide which project workspace owns a hook event that carries a project anchor? |
| 6 | Type 2 (call relationships between modules) | When the dashboard pushes to its `/events` SSE clients, what does it compare to decide that the events file has changed? |
| 7 | Type 3 (what is allowed or refused in a given state) | What does `teamai score` refuse when `--drain` is passed together with other flags, and where is that check made? |
| 8 | Type 3 (what is allowed or refused in a given state) | Which step kinds may carry `on_limit`, and what does the workflow parser refuse when a step sets it on a `for_each` step? |
| 9 | Type 4 (where data is stored or written) | Where do the workflow run records, labels, and archived captured sessions that a drain publishes end up, and what is the destination called in its output? |
| 10 | Type 4 (where data is stored or written) | Where is the schema of a session label defined, and which fields identify the session subject it labels? |
| 11 | Type 5 (error or failure case and how it is reported) | When one drained pass fails, how does `teamai score --drain` report it to the member, and what exit code does the command return? |
| 12 | Type 6 (knowledge boundary) | How does the Codex CLI internally validate a hook trust hash in its `/hooks` review screen, and which data structure does it keep for that? |
