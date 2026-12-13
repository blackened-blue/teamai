# teamai knowledge base validation questions, run 37

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module decides whether a learning is ready to promote, and which parameters file supplies its gates? |
| 2 | Type 1 (component responsibility) | Which function prints the JSON report for `teamai codebase --lint --json`, and which function formats the plain-text report? |
| 3 | Type 1 (component responsibility) | When a directory in the team repo's skills folder has no SKILL.md, how does teamai classify it, and which function makes that decision? |
| 4 | Type 2 (call relationships between modules) | When a member runs `teamai skill exclude remove`, which module resolves the config scope and which one writes the updated exclude list? |
| 5 | Type 2 (call relationships between modules) | Which function does `teamai recall disable` call to remove the recall rule and agent, and which other path reuses it? |
| 6 | Type 2 (call relationships between modules) | When git fires a post-merge hook, which handler does teamai route it to, and which config gate drops that handler in a directory without teamai config? |
| 7 | Type 3 (what is allowed or refused in a state) | What does the dashboard return for a GET to `/api/distribution/preview`, and for a POST to an unknown path under `/api/distribution`? |
| 8 | Type 3 (what is allowed or refused in a state) | When a workflow step sets `on_limit: end_turn`, can its `budget` fail the step, and where is that decided? |
| 9 | Type 4 (where data is stored or written) | Where does a scorer label go on a member's machine, and where is the judge's reasoning for it kept? |
| 10 | Type 4 (where data is stored or written) | Which file holds the default gates for the `teamai-promote-learning` workflow, and which code loads them? |
| 11 | Type 5 (error or failure case and how it is reported) | What does teamai report when a workflow header's `timeout` is not a positive duration, and which field name does the message cite? |
| 12 | Type 6 (knowledge boundary) | How does Node.js's libuv event loop order I/O callbacks relative to timers internally? |
