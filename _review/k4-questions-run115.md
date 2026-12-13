# teamai validation questions, run 115

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When `teamai list workflows` labels a workflow name as team, default or not runnable, which module decides that label, and which module only turns the result into the printed line? |
| 2 | 1 (component responsibility) | With `-v`, `teamai list workflows` prints indented detail lines under each item. Which function prints them, and which setting decides whether they appear? |
| 3 | 1 (component responsibility) | When `teamai models switch <profile>` changes agent settings, which module writes the agent's own settings files, and which module resolves the profile and asks for a missing API key before that write happens? |
| 4 | 2 (call relationships) | Does `teamai models restore --dry-run` take the models manifest lock? Name the function that takes it and the condition that decides whether the call takes it. |
| 5 | 2 (call relationships) | For `teamai models switch <profile> --agent claude,codex` compared with `teamai models switch <profile>` without `--agent`, which agent list does the command pass to `switchModelProfile` in each case, and where is that list built? |
| 6 | 3 (allowed or refused) | In an initialized workspace, `teamai models add my-profile --dry-run`: is the command allowed to run, which check decides that, what exit code results, and is a personal profile written? |
| 7 | 3 (allowed or refused) | In an initialized workspace, `teamai list workflows --agent claude`: does it list the workflows with the agent filter applied, or is it refused? If refused, which check refuses it and what exit code results? |
| 8 | 4 (where data is stored) | In user scope, with Hermes among the team's tools, where does teamai deliver the team rules meant for Hermes? Give the path relative to HOME and say whether the rules get their own file or are written into an existing file. |
| 9 | 4 (where data is stored) | After `teamai models switch` changes an agent's model settings, where is the record of the settings captured before the first switch kept (path relative to HOME), and what is the name of the lock file that guards it? |
| 10 | 5 (error or failure) | In a directory and HOME where TeamAI has never been initialized, what does `teamai doctor --json` write to stdout, and what exit code does it return? |
| 11 | 5 (error or failure) | What does `teamai models remove team:<id>` do: what message does it log, and what exit code does it set? |
| 12 | 6 (knowledge boundary) | What is the median wall-clock time, in milliseconds, of `teamai list --json` on a team repo with 500 resources, measured on a maintainer's laptop? |
