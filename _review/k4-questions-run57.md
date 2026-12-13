# teamai validation questions, run 57

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which handler shuts down `teamai dashboard` on SIGINT, SIGTERM and uncaught errors, and which resources does it release before the process exits? |
| 2 | Type 1 (component responsibility) | Which module and function build the status table that `teamai hooks list` prints, and what columns does that table have? |
| 3 | Type 1 (component responsibility) | Which module parses a workflow's `inputs` and `defaults` headers, and which function checks the values given in `defaults.inputs`? |
| 4 | Type 2 (call relationships) | When `teamai codebase --lint` runs and no teamwiki directory exists, which function does it call instead of `lintTeamwiki`? |
| 5 | Type 2 (call relationships) | During `teamai push --dry-run`, which function decides where each new root-level resource would go, and at what point does the dry run return? |
| 6 | Type 2 (call relationships) | For a Cursor session, which function decides whether the sessionStart hook adds the user-scope rules text, and what does it check before adding them? |
| 7 | Type 3 (allowed or refused in a given state) | Which check refuses a `defaults.inputs` entry that names an input the workflow does not declare in `inputs`? |
| 8 | Type 3 (allowed or refused in a given state) | What does `teamai env add <key> <value> --url <url>` do when `--secret` is not given, and does it write anything? |
| 9 | Type 4 (where data is stored or written) | Which file in the team repo checkout does `teamai env add <key> <value>` write when neither `--role` nor `--project` is given? |
| 10 | Type 4 (where data is stored or written) | Where does `teamai skill exclude` persist the excluded list for user scope, and where does it persist it for project scope? |
| 11 | Type 5 (error or failure case and how it is reported) | What does `teamai env add <key> <value>` do when the env file it would edit cannot be parsed, and how does it report that? |
| 12 | Type 6 (knowledge boundary) | How does Cursor's own internal rule loader rank and merge conflicting rule files when it applies them to a prompt? |
