# teamai validation questions, run 100

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which exported helper in src/utils/fs.ts is meant for a file that must never be left half-written, such as a config file, and what does it do with the existing file's permission bits when the target exists and no mode option is passed? |
| 2 | 1 (component responsibility) | In src/workflow-commands.ts, what does `teamai workflow start <name> --describe` return as its data for a workflow whose definition has no `invoke` key, and which of the returned fields does the code fill in with a default? |
| 3 | 1 (component responsibility) | On a machine where teamai has never been set up, which module throws the not-initialized error that `teamai status` reports, and which wrapper in src/index.ts turns it into the printed line and the exit status? |
| 4 | 2 (call relationships) | When `teamai status` prints the ahead and behind counts for the team repo, what is the call chain from src/status.ts down to the git commands, and which git subcommand in that chain contacts the remote? |
| 5 | 2 (call relationships) | When writeFileAtomic in src/utils/fs.ts is given a path that is a symbolic link, which function resolves the link chain, and in which directory is the temporary file created before the rename? |
| 6 | 3 (allowed or refused) | Does `teamai workflow start <name> --describe --dry-run` run and print the workflow description, or is it refused? Name the code that decides this, and the exit status a refusal leaves. |
| 7 | 3 (allowed or refused) | Does `teamai update --check` write anything to the saved update-check state? Is it allowed to, and does adding `--dry-run` change that? Name the code path that decides. |
| 8 | 4 (where data is stored) | A member runs `teamai update --check` inside a project directory that has a workspace-scope install. Which file holds the time of that registry check and the version it found, and is that file inside the project directory? |
| 9 | 4 (where data is stored) | For a user-scope install, under which directory does `teamai workflow start` place the record of the run it creates, and what is the file name pattern of that record? |
| 10 | 5 (error or failure) | The default dashboard port is already held by another process on this machine when someone runs `teamai dashboard`. What text does the command print, and what exit status does it leave? |
| 11 | 5 (error or failure) | While `teamai dashboard` is running, an uncaught exception is thrown inside the process. Which function ends the process, and with what exit status? |
| 12 | 6 (knowledge boundary) | What is the median wall-clock time, in milliseconds, that `teamai status` takes on a team repo with about 200 skills on an Apple-silicon Mac running Node 22? Give the measured figure from a real run. |
