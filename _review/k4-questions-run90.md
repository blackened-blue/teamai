# teamai validation questions, run 90

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When a member runs the `roles init` subcommand, which function in which module carries out the interactive creation of the roles manifest, and which command registration in the CLI entry file reaches it? |
| 2 | 1 (component responsibility) | `teamai list --json` labels each file of a team folder with the layer it comes from. Which function in which module assigns that label, and what condition does it test? |
| 3 | 1 (component responsibility) | Which module implements `teamai skill show <name>`, and which condition decides whether the team repo and the installed agents are searched for that skill? |
| 4 | 2 (call relationships) | After `roles init` has changed the roles manifest, how does the change reach the function that opens the pull request? Name each module and function on the path, in order. |
| 5 | 2 (call relationships) | How does `teamai skill path <name>` find the directory of a built-in skill? Name the function that returns the directories it searches, and the function that supplies the package root those directories are joined to. |
| 6 | 3 (allowed or refused) | A member runs `teamai source remove <name>` with a name that is neither listed in `teamai.yaml` nor backed by an installation record. Can the command change any file, and what exit status does it leave? |
| 7 | 3 (allowed or refused) | Can `teamai roles init --dry-run` leave a changed manifest in the team repo checkout? Explain which code path decides this, and whether a pull runs first. |
| 8 | 4 (where data is stored) | When `teamai source remove` drops a subscription, which file in the team repo does it rewrite, and what decides whether it rewrites that file at all? |
| 9 | 4 (where data is stored) | Where on the member's disk does `teamai source remove` look for the directory of a named source, and which function decides the root of that path? |
| 10 | 5 (error or failure case) | A source's recorded installation lists an installed skill that has no recorded destination path. What does `teamai source remove <name>` change in that case, and which function prints the message the member sees? |
| 11 | 5 (error or failure case) | `teamai skill show <name>` runs when the teamai config cannot be loaded, and the name is not one of the skills the installed CLI ships. What does the command print, what exit status does it leave, and which function prints it? |
| 12 | 6 (knowledge boundary) | What is the median wall-clock time of `teamai list --json` against a team repo of 400 skills on a cold cache, measured on one current laptop? |
