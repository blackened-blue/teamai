# teamai validation questions, run 65

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module decides whether a directory under a resource type's folder is a folder resource rather than a namespace, and which marker file names does it check? |
| 2 | 1 (component responsibility) | Which module finds the children of a workspace, and which module prints the workspace children summary line in `teamai status`? |
| 3 | 1 (component responsibility) | Which module builds the HTML page the dashboard server returns, and what does that page's `<title>` say? |
| 4 | 2 (call relationships) | When a git `post-merge` hook fires, which command does the hook block invoke, and which module handles the event? |
| 5 | 2 (call relationships) | When pull skips a same-name namespaced skill because no role receives it, which module decides the skip and which module words the printed message? |
| 6 | 2 (call relationships) | Which lint rule keeps the AI workflow launcher from being imported outside `src/workflow/`, and which file implements that rule? |
| 7 | 3 (allowed or refused) | Can a workflow that lives in a folder point an `answer` step's `answer_file` at a path that contains `..`? |
| 8 | 3 (allowed or refused) | Can `teamai uninstall` remove the TeamAI home while model restoration is still incomplete? |
| 9 | 4 (where data is stored) | Where does `teamai score` keep the labels it records on disk? |
| 10 | 4 (where data is stored) | Where does teamai keep the index of Codex team-hook dispatchers? |
| 11 | 5 (error or failure case) | What does `teamai uninstall` do when stopping the Codex team-hook dispatchers throws an error? |
| 12 | 6 (knowledge boundary) | How does the web-tree-sitter WASM runtime manage parser memory and incremental re-parsing internally? |
