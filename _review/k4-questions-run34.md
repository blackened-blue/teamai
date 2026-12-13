# teamai knowledge base validation questions, run 34

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module decides what `teamai doctor --fix` removes, and which kinds of leftover state does it leave alone? |
| 2 | 1 (component responsibility) | What does `teamai hooks list` report for built-in hooks versus team hooks, and which module renders that listing? |
| 3 | 1 (component responsibility) | What is the job of `scripts/agent-wait-budget.ts` in the agent wait budget, and which part of the verify world does it depend on? |
| 4 | 2 (call relationships between modules) | When `teamai workflow start --timeout` is given alongside a workflow's own timeout, which code takes the shorter one and how does the engine learn it? |
| 5 | 2 (call relationships between modules) | How does a request to `teamai dashboard` get from the HTTP listener to a route handler, and where is the fallback response for an unmatched path produced? |
| 6 | 2 (call relationships between modules) | How does `teamai pull` hand off to its post-pull work after team resources are delivered, and which module makes that call? |
| 7 | 3 (what is allowed or refused in a given state) | Does `teamai push --dry-run` create a branch or commit in the team repo, and which of its steps still run under a dry run? |
| 8 | 3 (what is allowed or refused in a given state) | Which option combinations does `teamai push --file` refuse, and which check rejects them? |
| 9 | 4 (where data is stored or written) | Where does the team docs folder land by default, and does the workspace path differ from the single-checkout path? |
| 10 | 4 (where data is stored or written) | Where in the team repo does a learning pushed with `--project <id>` get written, and which config decides the folder? |
| 11 | 5 (error or failure case and how it is reported) | What does `teamai pull` report when a team config file is unreadable or empty, and which function in the config loader makes that decision? |
| 12 | 6 (knowledge boundary) | How does the `zod` library's `safeParse` internally order union branch evaluation for lazy schemas? |
