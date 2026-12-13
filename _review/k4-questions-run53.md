# teamai validation questions, run 53

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 | Which module builds the listing that `teamai env list` prints, and what does it mask by default? |
| 2 | Type 1 | Which module produces the output of `teamai skill show <name>`, and which pieces of metadata does that output cover? |
| 3 | Type 1 | Which module fills in a default scorer's rubric and checks that it parses, and what does the CLI keep when a team replaces that rubric file? |
| 4 | Type 2 | When a member runs `teamai codebase --lint`, which module does the command hand the consistency check to, and what does that module return to the command? |
| 5 | Type 2 | When git fires a post-merge hook, which `teamai` entry point receives the event, and which handler does it route to before the team pull runs? |
| 6 | Type 2 | How does the adoption scorer get its rubric text, and through which modules does the rubric pass before it is parsed? |
| 7 | Type 3 | Can a workflow prompt step carry a `budget` without `on_limit: end_turn`, and what does the workflow parser do when it does not? |
| 8 | Type 3 | What does `teamai members` do when its reports checkout is refused as belonging to another repository, and which exit code does it leave? |
| 9 | Type 4 | Where is the timestamp of the last full team repo fetch stored, and which pull path reads it to skip a refresh? |
| 10 | Type 4 | In the team repo's session archive, where is a repo's session index written, and how is its directory name derived? |
| 11 | Type 5 | What does `teamai dashboard` print, and what exit code does it leave, when its port is already in use? |
| 12 | Type 6 | How does commander.js decide internally whether a token is an option value or a subcommand name? |
</content>
