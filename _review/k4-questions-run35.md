# teamai knowledge base validation questions, run 35

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module builds the response of the dashboard's `/api/scorers` route, and does that response carry a scorer's rubric text or only a source hash and the hand-label values for it? |
| 2 | 1 (component responsibility) | Which module handles `teamai recall feedback --positive <docId>`, and what does it do when the member's config cannot be read? |
| 3 | 1 (component responsibility) | With `teamai codebase --deep-enrich --project <name> --dry-run`, which module prints the preview, and what does it print with `--json` and without it? |
| 4 | 2 (call relationships) | Which functions does `scoreCommand` route a `teamai score` call through before a `teamai-score` run starts, a scorer file is tried, or the JSON envelope is written? |
| 5 | 2 (call relationships) | What decides whether `teamai codebase --deep-enrich` publishes its docs, and through which function does that decision reach the `teamai-codebase-deep-enrich` workflow run? |
| 6 | 2 (call relationships) | When `teamai push` includes skills, where in its sequence is `.codebuddy-plugin/marketplace.json` refreshed relative to the team-repo push and the pull request step, and which module performs the refresh? |
| 7 | 3 (allowed or refused in a state) | Does `teamai push` offer a flag that skips the marketplace refresh, and if not, what condition decides whether the refresh runs? |
| 8 | 3 (allowed or refused in a state) | What does `teamai uninstall` do without `--force` when the shell is not interactive, and which function produces that answer? |
| 9 | 4 (where data is stored or written) | For a project-scope install that is not in self mode, does `teamai hooks` write Claude's hook settings into the project or under the user's home directory, and which function makes that decision? |
| 10 | 4 (where data is stored or written) | Where does a hand label from `teamai score --label` sit on this machine before `teamai score --push` publishes it, and which path on teamai-reports does the pushed record go to? |
| 11 | 5 (error or failure case) | When a workflow step needs an env variable its scope provides but this machine has no value for, what failure code does the step report, and what does the message tell the member to do? |
| 12 | 6 (knowledge boundary) | How does Claude Code itself merge `settings.json` files from the managed, user and project scopes at startup, and which file wins when they set the same key? |
