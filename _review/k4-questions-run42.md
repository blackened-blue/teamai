# teamai knowledge base validation questions, run 42

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module defines the score label schema, and which fields does a workflow label carry that a session label does not? |
| 2 | Type 1 (component responsibility) | What does `src/bridged-team-hooks.ts` own for the tools whose hosts cannot run a Claude hook file, and which reply formats does its bridge support? |
| 3 | Type 1 (component responsibility) | What does `teamai skill get` write to stdout and what does it write to stderr, and what does `--full` add to the printed output? |
| 4 | Type 2 (call relationships between modules) | When `teamai contribute --file` succeeds, which functions handle the queue write, the index rebuild, the publish, and the session's contributed mark, and in what order do they run? |
| 5 | Type 2 (call relationships between modules) | After the session-start pull hook finishes, which function starts `teamai-finished-sessions`, and which of that workflow's steps start `teamai-share-session` and `teamai-score` for each item? |
| 6 | Type 2 (call relationships between modules) | When `teamai init` receives a `--http` URL, a `--self` flag, or a plain repo argument, which function handles each, and what decides the repo kind otherwise? |
| 7 | Type 3 (what is allowed or refused in a given state) | A web page on another origin sends a POST with a JSON body to the local dashboard's API. What does the dashboard answer, and which rule decides it? |
| 8 | Type 3 (what is allowed or refused in a given state) | A workflow file has no `timeout` key and `teamai workflow start` is run without `--timeout`. Does the run get a deadline, and which code decides that? |
| 9 | Type 4 (where data is stored or written) | Where does a contributed learning wait before it is published, in git mode and in self mode? |
| 10 | Type 4 (where data is stored or written) | Where are a bridged tool's team hooks written, and what does `teamai uninstall` do to that file at user scope and at project scope? |
| 11 | Type 5 (error or failure case and how it is reported) | When `teamai pull` run by a person cannot fetch the team repo, what does the CLI print, what exit code does it return, and does it still deliver the resources the last pull installed? |
| 12 | Type 6 (knowledge boundary) | How does the OpenCode host serialize hook payloads on its internal event bus? |
