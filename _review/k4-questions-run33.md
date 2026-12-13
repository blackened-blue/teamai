# teamai knowledge base validation questions, run 33

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does `teamai remove rules <names...>` do for a rule file, and which module carries out the removal from the team repo and the local AI tools? |
| 2 | Type 1 (component responsibility) | Which module decides which judge model a scorer's `model` field resolves to, and what does a judge use when the scorer leaves `model` unset? |
| 3 | Type 1 (component responsibility) | What is the split of responsibility between the Codex project-trust module and the Codex hook-trust module: which one only reads trust state, and which one grants it? |
| 4 | Type 2 (call relationships between modules) | When a git hook triggers a team repo pull, how does the fetch time cap reach the pull code, and which function does the hook call before pull runs? |
| 5 | Type 2 (call relationships between modules) | When `teamai skill get <name>` runs, which functions locate the skill and detect installed agents, and in what order do they run before a miss is reported? |
| 6 | Type 2 (call relationships between modules) | How does `teamai source list` gather git sources and HTTP sources, and which of its calls is read-only? |
| 7 | Type 3 (what is allowed or refused in a given state) | When a workflow is started with an input key that the workflow does not declare, is the start refused, and which check produces the refusal? |
| 8 | Type 3 (what is allowed or refused in a given state) | What does `teamai init` do on a repeated run against an existing config when `--force` is not passed, and what does `--force` keep? |
| 9 | Type 4 (where data is stored or written) | Where does teamai record the trust of the hooks it wrote for Codex, and which file does it read to decide that a project is trusted? |
| 10 | Type 4 (where data is stored or written) | Where does the API key from `teamai init --http --token` end up on disk, which environment variables take precedence over it, and is the key ever written to the team config? |
| 11 | Type 5 (error or failure case and how it is reported) | When a git-hook pull's team repo fetch exceeds its time cap, what error name does it carry, and does the failure reach the agent as an error exit or as a silent skip? |
| 12 | Type 6 (knowledge boundary) | How does Vitest's worker pool isolate test files internally, and why does the project's test runner configuration choose that pool over thread workers? |
