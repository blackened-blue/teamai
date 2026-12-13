# K4 validation questions, run 8

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module decides that `teamai remove` runs its removal in an isolated knowledge worktree in self mode, and what does the `remove` entry function itself keep responsible for? |
| 2 | Type 1 (component responsibility) | What does `src/skill-content.ts` own for `teamai skill get` and `teamai skill path`, as opposed to the command wiring in `src/index.ts`? |
| 3 | Type 1 (component responsibility) | In the dashboard's `/api/context` route, what does the route itself own (caching, concurrency, error response), and what does it delegate to another module? |
| 4 | Type 2 (call relationships between components) | When `teamai score --drain` runs, through which module does it start the `teamai-finished-sessions` run, and which module publishes the pending labels and run records? |
| 5 | Type 2 (call relationships between components) | When git fires `post-checkout` in a repository teamai hooked, which command line does the git hook execute, and which module handles that dispatch? |
| 6 | Type 2 (call relationships between components) | Starting from the `teamai bind-project --skip` action, which functions does the call chain pass through before the workspace binding is persisted? |
| 7 | Type 3 (what is allowed or refused in a given state) | Is `teamai remove rules <name> --role <ns>` allowed, and what happens when it is run? |
| 8 | Type 3 (what is allowed or refused in a given state) | Can a member change a team-declared model profile with `teamai models configure`, and what does the command refuse for a team profile? |
| 9 | Type 4 (where data is stored or written) | Where does `teamai models add` persist a new local model profile, and where are the values of its inputs such as the API key written? |
| 10 | Type 4 (where data is stored or written) | Where does `teamai bind-project --skip` record that a workspace should not be prompted again, and which file or structure holds that entry? |
| 11 | Type 5 (error or failure case and how it is reported, including the exit code) | What does `teamai skill get <unknown-name>` print and which exit code does it return when the name is not a built-in skill? |
| 12 | Type 6 (knowledge boundary) | How does Commander.js resolve conflicting option definitions internally, and which of its parser code paths handles a repeated flag? |
