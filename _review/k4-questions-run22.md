# teamai knowledge base validation questions, run 22

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which keys can one workflow step set in its YAML, and what internal name does the engine use for the `prompt_file` and `answer_file` keys? |
| 2 | 1 (component responsibility) | What does `teamai skill exclude` list, and which module builds that output? |
| 3 | 1 (component responsibility) | When `teamai members` registers a member who already exists, which stored fields does the roster merge keep and which does it overwrite? |
| 4 | 2 (call relationships) | When a batch `teamai import` finishes, which function rebuilds the teamwiki `router.md` and `index.md`, and why does it run once for the whole batch instead of once per item? |
| 5 | 2 (call relationships) | How does `teamai doctor --fix` choose which settled workflow runs to sweep, and which module resolves the `workflows.retention` value it reports? |
| 6 | 2 (call relationships) | When `teamai score` is given a scorer file path with `--session`, which default workflow does it start, and how is the driver for that run chosen? |
| 7 | 3 (allowed or refused in a state) | Can `teamai remove` confirm without a terminal, for example from a script, and what must be passed to skip its confirmation prompt? |
| 8 | 3 (allowed or refused in a state) | Can a `teamai score` run that judges a session be started from inside an agent session, and what does the command answer if it is? |
| 9 | 4 (where data is stored) | Where does `teamai init` write its local `config.yaml` for user scope and for project scope? |
| 10 | 4 (where data is stored) | Where does an iwiki import write `graph-index.json`, and what key does it use to remove duplicate edges? |
| 11 | 5 (error or failure case) | If `workflows.retention` holds a value such as `two weeks` in a config file, what does teamai report, and which retention does it then use? |
| 12 | 6 (knowledge boundary) | How does V8's Liftoff tier decide when to promote a WebAssembly function to TurboFan, and why does Node 24 ignore `--liftoff-only` when it is set at runtime? |
