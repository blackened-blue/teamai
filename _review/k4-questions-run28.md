# K4 validation questions, run 28

| No. | Type | Question |
|-----|------|----------|
| 1 | 1 (component responsibility) | Which module decides the freshness state (`current`, `stale`, `missing`, `unknown`) of a codebase source anchor, and which function attaches that state to the source anchors of a result? |
| 2 | 1 (component responsibility) | Which module decides where a workflow file's `defaults.role` and step `role` reach a copy of a step, and which module checks a role id against `manifest/roles.yaml`? |
| 3 | 1 (component responsibility) | When `teamai doctor` reports why a cached scorer that names a `model` cannot run on this machine, which function produces that note, and which helper picks the judge model? |
| 4 | 2 (call relationships between modules) | How does the `--keep-shared-hooks` option on `teamai uninstall` travel from the command definition to the decision that keeps machine-wide hooks? |
| 5 | 2 (call relationships between modules) | When `teamai pull --dry-run` runs, how does the dry-run flag reach the MCP reconcile step, and which code path runs instead of the locked reconcile? |
| 6 | 2 (call relationships between modules) | How does a built-in hook entry with `event: 'SessionStart'` in the built-in hook table end up invoking the `session-start` dispatch, and which module owns the Claude Code event-name mapping it uses? |
| 7 | 3 (what is allowed or refused in a given state) | Which role values does the workflow parser refuse outright, and which role problems are deliberately left for pull to report at the point a copy takes the role? |
| 8 | 3 (what is allowed or refused in a given state) | Under what install state does `teamai uninstall --keep-shared-hooks` fail, and what error message does it give? |
| 9 | 4 (where data is stored or written) | Where does teamai keep the cached scorer definitions that `doctor` and `teamai score` read, and which module reads and writes that cache? |
| 10 | 4 (where data is stored or written) | Where does teamai write a recall event record, and which module owns the record shape and the write? |
| 11 | 5 (error or failure case and how it is reported) | When the dashboard's `/api/context` handler fails, what HTTP status and response body does the client receive, and where is the underlying error logged? |
| 12 | 6 (knowledge boundary) | How does Claude Code itself decide to run a `SessionStart` hook, and how does it enforce the hook timeout? |
