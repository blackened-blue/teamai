# Validation questions, run 43

| No. | Type | Question |
|-----|------|----------|
| 1 | 1 (component responsibility) | How many lapses close a scorer mark, what counts as a lapse, and which constant sets that number? |
| 2 | 1 (component responsibility) | With `publish` set to true and an empty `scorers` list, which steps of the `teamai-share-session` default workflow run? If its score step fails, does the session stay published? |
| 3 | 1 (component responsibility) | What does the dashboard `/events` endpoint send to a newly connected browser first, and what does the server drop when that browser disconnects? |
| 4 | 2 (call relationships between modules) | When a member runs `teamai import-from-mr`, which function starts the default workflow, and which driver does the run use? |
| 5 | 2 (call relationships between modules) | After `teamai skill exclude add` saves a change, which pull-side state does the code clear, and why does the next pull need it cleared? |
| 6 | 2 (call relationships between modules) | How does the `score` step of the `teamai-share-session` workflow start judging, and which workflow file does it name? |
| 7 | 3 (what is allowed or refused in a given state) | A workflow step changes `CLAUDE.md`, a CI file or a hook file on its branch. What does PR delivery do with the pull request, and where is the work kept? |
| 8 | 3 (what is allowed or refused in a given state) | Can `teamai init` create a workspace-scope config when the current directory is the home directory and the member passes `--scope workspace`? What does it print? |
| 9 | 4 (where data is stored or written) | Where does `teamai contribute` write a new learning in the team repo when the member has exactly one active learnings namespace, and where when it has several and passes no `--namespace`? |
| 10 | 4 (where data is stored or written) | Under which directory of the team wiki does hidden `deep-enrich` write a project's component docs and `architecture.md`? |
| 11 | 5 (error or failure case and how it is reported) | What exit code does `teamai doctor` return when one of its checks fails, and which function decides that result? |
| 12 | 6 (knowledge boundary) | How does the web-tree-sitter WASM parser implement incremental re-parsing internally, and why does it sometimes miss an edit? |
