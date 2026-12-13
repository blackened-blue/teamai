# teamai validation questions, run 74

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When teamai writes a backend HTTP request (report, sync or ack) to its debug log, which module masks the values of credential-carrying headers before the line is written, and which function does the masking? Name the module, the function, and the module that calls it. |
| 2 | 1 (component responsibility) | When a browser requests the root address of `teamai dashboard`, which module answers with the HTML page, and which function builds that page string? Also name the function where the dashboard server starts. |
| 3 | 1 (component responsibility) | When teamai writes its team-hooks plugin for OpenClaw, which function decides whether that plugin file is written or removed? Name the module and the function, and the condition that makes it remove the file. |
| 4 | 2 (call relationships) | Trace what happens when `teamai hooks remove` runs on a machine that has a Pi tool path configured. Which module does the hooks command hand the Pi extension removal to, and what check does that module run before it deletes the file? |
| 5 | 2 (call relationships) | Trace how `teamai status` gets the child folder names it prints on its `workspace:` line. List the modules on the call path, from the command to the function that builds that line. |
| 6 | 3 (allowed or refused) | A user runs `teamai tags remove commands hai-deploy infra`, with a resource type other than skills or rules. Is the removal performed? Name the code that refuses it, and the exit code the process ends with. |
| 7 | 3 (allowed or refused) | Can a `teamai contribute --file <path>` run with no `--session-id`, no session variable in the environment, and no workflow attempt record a session outcome or mark a session as contributed? Name the function and the lines that decide this. |
| 8 | 4 (where data is stored) | In a git-mode team repo, on which branch does a member's `members/<name>.yaml` file live, and which module writes it when self-bootstrap registers a member? Name the branch and the module. |
| 9 | 4 (where data is stored) | The promotion gate `min_confidence` for `teamai-promote-learning` has a default value. Where on disk is that default stored, which module checks its keys and ranges, and what can a team change to override it? |
| 10 | 5 (error or failure case) | A user runs `teamai skill get` with a name the CLI does not serve. What is printed, on which output stream, what exit code does the process end with, and which module produces the message? |
| 11 | 5 (error or failure case) | In a git-mode team, the clone has no `origin` remote, so the session archive cannot be pushed. What does `teamai session push --session <id> --source <platform>` print and exit with, and which modules produce the failure text and pass it on to the CLI? |
| 12 | 6 (knowledge boundary) | When Pi loads a TypeScript extension file from its extensions folder and that file throws an error while it is being imported, does the Pi session still start, and what does Pi show the user? Answer from Pi's own runtime behavior, not from teamai's code. |
