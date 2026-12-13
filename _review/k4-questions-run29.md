# teamai knowledge base validation questions, run 29

| No. | Type | Question |
| --- | --- | --- |
| 1 | Type 4: where data is stored | Where does `teamai init --http --token` keep the API key it saves, and in what order does teamai resolve the key when it pulls from an HTTP team repo? |
| 2 | Type 4: where data is stored | In a self-mode checkout, under which directory does teamai keep the cached rubric of each default scorer, and how does that path differ for a non-self checkout? |
| 3 | Type 1: component responsibility | Which file writes teamai's git hook for a linked worktree, and what does a team that sets `core.hooksPath` (a hook manager) get from teamai instead? |
| 4 | Type 1: component responsibility | What does `teamai score subjects --calibration` list, and which setting decides which benchmark trials appear in it? |
| 5 | Type 1: component responsibility | Which module answers the dashboard's `/` and `/index.html` requests, and which module supplies the HTML it serves? |
| 6 | Type 2: call relationship | Which module does the dashboard server import to answer `/api/workflows` requests, and does it load that module at startup or on demand? |
| 7 | Type 2: call relationship | Which module pins the cached rubric text of a default scorer, and which module fills in the variables of a default scorer's rubric? |
| 8 | Type 2: call relationship | Which module calls `installGitHook`, and does it import the git hook module when the file loads or only when the install runs? |
| 9 | Type 3: what is allowed or refused | Which variables may a team's replacement `scorers/teamai-correctness.md` read, and what does pull refuse in such a file? |
| 10 | Type 3: what is allowed or refused | Does teamai trust the hooks it writes for the `codex-internal` or `tcodex` tool ids, and why or why not? |
| 11 | Type 5: error or failure case | What does `teamai pull` do when the team repo is HTTP and no API key is configured, and which code path reports that failure? |
| 12 | Type 6: knowledge boundary | How does the Codex app-server compute the hash it uses to mark a hook as trusted, and which Codex release introduced that hash? |
