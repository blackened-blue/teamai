# teamai validation questions, run 20

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module reads reviewer reactions on the knowledge suggestions of an MR/PR, and what does a suggestion with no reaction mean on GitHub, GitLab and TGit? |
| 2 | 1 (component responsibility) | Which function builds the rows that `teamai hooks list` prints, and what decides whether a row describes a settings file that another tool's row already covers? |
| 3 | 1 (component responsibility) | What does the agent wait budget compare against main, and which measured values does it only display for reference? |
| 4 | 2 (call relationships) | When `teamai ci extract-mr` runs, which workflow does it start, and which `teamai ci` subcommands do that workflow's steps call? |
| 5 | 2 (call relationships) | What decides when the verify world's observer starts during a command, and which module judges the environment values the observer reads? |
| 6 | 2 (call relationships) | Trace `teamai remove skills <name>` in a git-mode team repo from the CLI entry to the deletion: which functions run, and where does the repo get refreshed before anything is removed? |
| 7 | 3 (allowed or refused) | A member runs `teamai remove agents reviewer`, and `reviewer` exists in two namespaces. What is removed, and what exit code does the command return? |
| 8 | 3 (allowed or refused) | A member runs `teamai models switch <profile> --dry-run` from a non-interactive shell for a profile that has no stored API key. Does the dry run prompt, write anything, or fail, and why? |
| 9 | 4 (data storage) | After `teamai source add-http <endpoint> --token <key>`, which files under the teamai home hold the endpoint and the token, and what file mode does the token file get? |
| 10 | 4 (data storage) | Where are a personal model profile's API key and a team model profile's API key stored, and what part of the team profile's file path depends on the team repo? |
| 11 | 5 (error or failure reporting) | What exit code does `teamai doctor` return when every check passes but one check only warns, when a check fails, and when TeamAI is not initialized in the current scope? |
| 12 | 6 (knowledge boundary) | How does Node's `child_process.spawnSync` allocate its stdio pipe buffers and enforce its `maxBuffer` limit internally? |
