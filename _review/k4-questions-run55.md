# Validation questions, run 55

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module validates the keys an `answer` workflow step may carry when a workflow file is parsed? |
| 2 | Type 1 (component responsibility) | What does `src/git-hook.ts` own for teamai's git hook, and which git events does it cover? |
| 3 | Type 1 (component responsibility) | Which module decides which of several copies of a teamai Copilot hook runs for an event? |
| 4 | Type 2 (call relationships) | Which handler answers `GET /api/scorers` in the dashboard server, and which dashboard client modules call that endpoint? |
| 5 | Type 2 (call relationships) | When `teamai contribute` checks a learning's `related:` frontmatter, which function builds the warnings, and which directories does it search for each target? |
| 6 | Type 2 (call relationships) | Which function computes the inactive skill namespaces, and which modules call it? |
| 7 | Type 3 (allowed or refused in a state) | Can a workflow `answer` step set `workspace` to a value other than `new`, and when is that refused? |
| 8 | Type 3 (allowed or refused in a state) | Does `teamai push` refuse to place a new resource into a namespace folder that already holds a marker file, and which exit code does it set? |
| 9 | Type 4 (where data is stored) | Where does a pushed session's `.meta.json` file live in the team repo, and which field holds its push time? |
| 10 | Type 4 (where data is stored) | With `teamai import --output <path>`, where are code knowledge pages written, and where is the codebase facts cache kept? |
| 11 | Type 5 (error or failure case) | What happens when `teamai uninstall --keep-shared-hooks` runs outside a workspace install? |
| 12 | Type 6 (knowledge boundary) | How does Python's standard library `json` module decide internally whether to emit NaN for float values? |
