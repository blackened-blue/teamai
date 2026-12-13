# teamai knowledge base validation questions, run 62

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Where does the root page of `teamai dashboard` come from, and does the dashboard server read any static asset files from disk to serve it? |
| 2 | 1 (component responsibility) | What is the job of the hook fast path, which hook events may it take, and what happens to a hook it cannot take? |
| 3 | 1 (component responsibility) | What does `teamai score --scorer <file>` do when the file is a scorer file rather than a scorer name, and which default workflow does it start? |
| 4 | 2 (call relationships) | When `teamai hooks inject` finishes, how does its Codex trust report get produced, and which modules does the call pass through? |
| 5 | 2 (call relationships) | What does `teamai workflow resume` with no run id call before it prints the runs this checkout can resume, and which modules supply those rows? |
| 6 | 2 (call relationships) | Which command paths call `refreshMarketplace`, and under what conditions does each one skip the refresh? |
| 7 | 3 (allowed or refused in a state) | What does an automatic SessionStart pull do when the team repo was fetched less than 60 seconds earlier, and which kinds of pull bypass that window? |
| 8 | 3 (allowed or refused in a state) | Which steps does `teamai push --dry-run` still run before it stops, and what final line does it print? |
| 9 | 4 (where data is stored) | Where does a learning queued by `teamai contribute` wait until it is published, and how does that location differ between self mode and a team checkout? |
| 10 | 4 (where data is stored) | Which file in the team repo does the marketplace refresh rewrite, and which parts of that file does it keep as the team wrote them? |
| 11 | 5 (error or failure case) | When the `codex` binary is not on PATH, what does `teamai hooks inject` report about Codex trust, and does the command exit with an error? |
| 12 | 6 (knowledge boundary) | How does the Codex app-server validate a hook trust request internally, and which Codex release changed that validation? |
