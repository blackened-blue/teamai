# Validation questions, run 45

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | When `teamai session list --finished` runs without `--idle`, which module supplies the idle duration it uses, and which file holds the value? |
| 2 | Type 1 (component responsibility) | What does `teamai members` print for each registered member, and what does the global `--verbose` option add? |
| 3 | Type 1 (component responsibility) | Which module owns the `teamai source` command, what does bare `teamai source` do, and which subcommands does it register? |
| 4 | Type 2 (call relationships) | The default `teamai-finished-sessions` workflow passes each finished session to which workflow, and which later steps re-score the sessions whose judgment lapsed? |
| 5 | Type 2 (call relationships) | When `teamai uninstall --dry-run` is run, which function decides whether the `--dry-run` flag is accepted before the uninstall action starts, and where is the list it checks? |
| 6 | Type 2 (call relationships) | How is a workflow run's deadline derived from the workflow's `timeout` header and from `teamai workflow start --timeout`, and which function computes it? |
| 7 | Type 3 (allowed or refused in a state) | When the team repo clone has uncommitted changes, which dirty paths does `teamai push` tolerate, and which does it refuse? |
| 8 | Type 3 (allowed or refused in a state) | If a team replaces the default `teamai-adoption` scorer with its own file of the same name, which variables may that file read, and what does pull refuse? |
| 9 | Type 4 (where data is stored) | Where does `teamai recall` keep its search index in user scope and in project scope? |
| 10 | Type 4 (where data is stored) | Under which directory of the data home are workflow run records written, and which function resolves that directory? |
| 11 | Type 5 (error or failure case) | What message does the workflow parser produce when a prompt step sets `on_limit` but gives it no `timeout`, `max_turns` or `budget`? |
| 12 | Type 6 (knowledge boundary) | How does the Codex CLI itself merge its project-level and user-level configuration when both set the same key? |
