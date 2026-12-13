# K4 validation questions, run 61

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 | Which module picks the provider for a bare `owner/repo` team reference, and what does it fall back to when `TEAMAI_DEFAULT_PROVIDER` is unset? |
| 2 | Type 1 | What does the doctor check for Cursor user-scope rules verify, and which limit constant does it measure the rules text against? |
| 3 | Type 1 | Which module decides whether a team's file may replace a default scorer such as `teamai-correctness`, and what does it refuse when the file reads a variable the default does not offer? |
| 4 | Type 2 | How does a workflow step's `timeout` become a `timeout` failure: which module computes the expiry, and which helper records the timed-out state? |
| 5 | Type 2 | When `teamai recall promote` publishes a learning, how does its PR body reach the pull request: which function builds the description, and which function opens the pull request? |
| 6 | Type 2 | How does the tool caller's `callForReply` decide whether to ask the AI tool again for a reply, and which launch adapter property gates that retry? |
| 7 | Type 3 | Can a learning be promoted from a workspace that follows a pinned team ref, and which check refuses it? |
| 8 | Type 3 | Can `teamai score --label` be combined with `--batch` or with a scorer file, and what does the CLI do with such a request? |
| 9 | Type 4 | Where does the team-hook bridge keep the Claude-shaped hook file for Kiro, and which function computes that path? |
| 10 | Type 4 | Where are the cached scorer definitions stored for a normal workspace and for a self-mode checkout, and which function decides the directory? |
| 11 | Type 5 | What exit status does `teamai doctor` set when a check fails, and which code sets it? |
| 12 | Type 6 | How does the Kiro IDE itself decide which hook events to fire, and how does it retry a hook that exits with code 2? |
