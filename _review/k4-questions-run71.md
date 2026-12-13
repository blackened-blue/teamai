# teamai validation questions, run 71

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When a member runs `teamai hooks inject` on a machine that has Antigravity installed, which function decides whether teamai writes its Antigravity hook entry, which function writes that entry to disk, and which top-level CLI subcommand reaches them? |
| 2 | 1 (component responsibility) | Which module binds the teamai dashboard's HTTP server, what address does it listen on, and which top-level CLI command starts it? |
| 3 | 1 (component responsibility) | A member wants a team MCP server to reach their AI tools. Which `teamai mcp` subcommands act on team MCP servers, and which module does the reconciling that writes them into each AI tool's own config file? |
| 4 | 2 (call relationships) | When a member runs `teamai roles add` with `--namespaces`, trace how the manifest change reaches the team repo. Name each function it passes through, in call order, with the file each one is in. |
| 5 | 2 (call relationships) | When `teamai session list` runs in a workspace of a git-hosted team, with no `--repo-root` given, which function resolves the session archive it reads, and which functions does that one call to find the archive root? Name them in call order with their files. |
| 6 | 3 (allowed or refused) | A script runs `teamai push` with no terminal, without `--silent`, to publish a new local skill, while two skill namespaces are active in the team repo. The member gives neither `--role` nor `--shared`. Does the push place the skill, what exit code results, and which function decides? |
| 7 | 3 (allowed or refused) | A script runs `teamai init` in a directory where teamai already holds an install, with no terminal and without `--force`. What happens to the existing config file, what does the member see printed, and which function decides this? |
| 8 | 4 (where data is stored) | After `teamai env unset` removes a member's team-scoped secret value, in which file on disk was that value stored, and what determines that file's name? |
| 9 | 4 (where data is stored) | Where does teamai write its debug log, what makes that file rotate, and what happens to the previous copy when it rotates? |
| 10 | 5 (error or failure case) | A member runs `teamai pull` in a checkout that still has a legacy `.teamai/` directory, and the staged copy of that directory fails its verification step. What does the member see, what happens to the legacy data, and which module reports the failure? |
| 11 | 5 (error or failure case) | In a workspace that teamai already set up, a member runs `teamai list learnings`. What is printed, what exit code results, and which module prints it? |
| 12 | 6 (knowledge boundary) | Does the bundled model price catalog that teamai's dashboard uses match LiteLLM's live price list as of today, and when did its most recent scheduled refresh run? |
