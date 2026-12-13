# K4 validation questions, run 5

| No. | Type | Question |
|-----|------|----------|
| 1 | Type 1 (component responsibility) | What does `teamai status` compare, and which two sides does the output describe as different? |
| 2 | Type 1 (component responsibility) | Which checks does `teamai doctor` run, and how does it report the run mode it found? |
| 3 | Type 1 (component responsibility) | What port does `teamai dashboard` listen on by default, and how is a `--port` value checked before the server starts? |
| 4 | Type 2 (call relationships) | When `teamai env exec -- <command>` runs, which functions pick the scope and the env values the child process receives? |
| 5 | Type 2 (call relationships) | When `teamai recall disable` runs, which helper removes the recall rule and agent files, and which other path reaches the same helper? |
| 6 | Type 2 (call relationships) | When a workspace is set up with `--inherit-user-scope`, which user-scope resources and env does the workspace pick up, and which parts of the user scope does it leave out? |
| 7 | Type 3 (allowed or refused in a state) | Can `teamai contribute --namespace <name>` write to a learnings namespace that is not active, and what happens when none is active? |
| 8 | Type 3 (allowed or refused in a state) | When an agent already has a working `sk-` token for an HTTP team repo, what does `teamai add-http --token <new>` do with the new token, and what does `--replace-token` change? |
| 9 | Type 4 (where data is stored) | Where does teamai keep the API token for an HTTP team repo, and what file mode is it written with? |
| 10 | Type 4 (where data is stored) | Where is the recall on/off setting written when a member runs `teamai recall enable` or `teamai recall disable`? |
| 11 | Type 5 (error or failure reporting) | When a `teamai doctor` check fails, what exit code does the process return, and how does `--json` change what a CI job sees? |
| 12 | Type 6 (knowledge boundary) | How does the tsup bundler decide which dependencies to inline into teamai's ESM build output? |
