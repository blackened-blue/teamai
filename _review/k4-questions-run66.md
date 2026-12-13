# teamai validation questions, run 66

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When a member runs `teamai pull` in a terminal, the CLI entry file hands the work to a function in another module. Name that module and function, and state the condition under which the post-pull webhook is sent. |
| 2 | 1 (component responsibility) | Which function decides the driver that `teamai score` and the finished-sessions hook start their runs on when no `--driver` flag is given? List the configuration levels it checks, in order, before it falls back to the built-in default. |
| 3 | 1 (component responsibility) | A repository URL has a host that is not a known git host, and no self-hosted GitLab instance is configured. Which function turns that URL into a provider name, and which provider name does it return? |
| 4 | 2 (call relationships) | A feature command such as `teamai import-from-mr` starts AI work. Which function on its path starts a workflow run instead of launching an AI tool itself, and which lint rule rejects an import of the AI tool launcher from outside the workflow folder? |
| 5 | 2 (call relationships) | The skill-routing scorer builds the question for a team skill from a rubric. Which function in the scorers folder supplies the rubric text it fills in, and how does that function choose between the team's rubric file and the one teamai ships? |
| 6 | 3 (allowed or refused) | A web page on another origin sends a JSON POST request to the local teamai dashboard. Is the request served or refused? State the status code and body the server returns, and name the function that makes the decision. |
| 7 | 3 (allowed or refused) | A member runs `teamai uninstall --agent <tool>` in a checkout where that tool has teamai resources and another tool still has teamai resources too. Are the shared resources removed? Name the condition in the uninstall code that decides it. |
| 8 | 4 (where data is stored) | On disk, where is the record of one workflow run written? Which part of that path depends on the scope (user or workspace) the run belongs to, and how is that part chosen? |
| 9 | 4 (where data is stored) | On disk, where are score labels appended, and where is the judge's reasoning for a single label written? Name both paths relative to the scores data directory. |
| 10 | 5 (error or failure) | A team puts a scorer file named like teamai's default routing scorer into its scorers folder, and the file reads a template variable that the default does not offer. Which module reports the refusal, under what diagnostic code, and does the default scorer still run? |
| 11 | 5 (error or failure) | A hook handler registered for a session event throws an error, or runs past its timeout. Do the other handlers for the same event still run, and where does the failure end up? Name the module that records it. |
| 12 | 6 (knowledge boundary) | Inside the commander library, when a global option is given before a subcommand name, which internal method stores that option value, and in what order does commander run its preAction hooks relative to parsing the subcommand's own options? |
