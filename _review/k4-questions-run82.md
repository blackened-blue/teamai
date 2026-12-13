# teamai validation questions, run 82

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When `teamai hooks inject --silent` runs, which function prints the success line that the flag suppresses, and in which file is it? Also say where the `--silent` value is passed on to the hook reconcile step. |
| 2 | 1 (component responsibility) | Which function builds the data that `teamai digest --json` prints for failing score labels, and in which file is it? Which window of past days does that data cover? |
| 3 | 1 (component responsibility) | When `teamai models add <id>` succeeds, which function appends the new personal profile to the list, and which function writes that list to disk? Name both files. |
| 4 | 2 (call relationships) | In the workflow `teamai-import-rules`, the publish step runs `teamai import publish-rules`. Which function, in which file, does that verb hand its work to? Which earlier step's output does the verb read for its counts? |
| 5 | 2 (call relationships) | Which modules call `runTeamScript`? For each caller file, name the script events it runs through that function. |
| 6 | 3 (allowed or refused) | Can `teamai source add-http <endpoint> --token <key>` run when the team repo is already configured as an HTTP backend? If it is refused, which module refuses it, and what exit status does the process end with? |
| 7 | 3 (allowed or refused) | Can `teamai uninstall --agent <name>` run from a workspace with a valid teamai configuration when `<name>` is not one of that workspace's tools? What refuses it, and what exit status does the process end with? |
| 8 | 4 (where data is stored) | For a user-scope install whose data home is the shared `~/.teamai` directory, where does `teamai stats` read the local usage events from? What rule picks that file name, and how does it differ for a workspace install? |
| 9 | 4 (where data is stored) | After `teamai source add-http <endpoint> --token <key>` succeeds, where on disk is the token file written? Which function returns that path, and what decides the directory it sits under? |
| 10 | 5 (error or failure case) | If `teamai source add-http` is given an endpoint that is not an http or https URL, which function detects it, and what exit status does the command end with? |
| 11 | 5 (error or failure case) | A team declares `scripts.postPull`, and that script exits with a non-zero status. Compare the failure handling of `teamai pull` with that of `teamai script run postPull`: which module reports the failure in each path, and what exit status does each command end with? |
| 12 | 6 (knowledge boundary) | The HTTP local agent's token file is written with Node file mode 0o600. On Windows, does that mode keep other local user accounts from reading the file? Answer from Windows and Node behaviour, not from the repository. |
