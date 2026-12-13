# teamai validation questions, run 52

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does `teamai recall promote` do when it is run without a learning id, and what does it start when a learning id is given? |
| 2 | Type 1 (component responsibility) | What does `teamai doctor --fix` remove, and when in the doctor run does that cleanup happen relative to the checks? |
| 3 | Type 1 (component responsibility) | Which step of a teamai-score run decides a scorer's label, and in what order do the deciding stages (check, ci, protected) take precedence over the judge's answer? |
| 4 | Type 2 (call relationships between modules) | Which verbs do the steps of a teamai-score run call, where are they registered in the CLI, and which module implements them? |
| 5 | Type 2 (call relationships between modules) | When a bridged tool such as OpenCode or Hermes runs a team hook, which CLI entry point does the bridge call, and which function runs the hooks listed in the team hook file? |
| 6 | Type 2 (call relationships between modules) | Which option starts the deep-enrich workflow for `teamai codebase`, which option must accompany it, and which hidden deep-enrich verbs does the command register? |
| 7 | Type 3 (what is allowed or refused in a given state) | When does the Cursor sessionStart hook add the user-scope rules to a session, and when does it add nothing? |
| 8 | Type 3 (what is allowed or refused in a given state) | Which file declares a team's resource namespaces, and what does push refuse when a declared namespace breaks the namespace rule? |
| 9 | Type 4 (where data is stored or written) | Where does teamai keep the team hook file for a bridged tool such as OpenCode, and which teamai operation writes it? |
| 10 | Type 4 (where data is stored or written) | Where is a scorer's label written on this machine, and which labels stay out of the publish outbox? |
| 11 | Type 5 (error or failure case and how it is reported) | What happens when code asks for a git provider by a name that is not registered, and what does the error message list? |
| 12 | Type 6 (knowledge boundary) | How does the web-tree-sitter library decide which syntax nodes it can reuse during incremental re-parsing? |
