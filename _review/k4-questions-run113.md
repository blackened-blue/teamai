# teamai validation questions, run 113

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In the team script environment builder, two variables are removed from the inherited environment before a team script runs. Name both, and say what reason the code gives for removing them. |
| 2 | 1 (component responsibility) | Under what condition does `applyNonInteractiveGitEnv` change nothing at all, and which git transport door does its module comment say it deliberately leaves open, and why? |
| 3 | 1 (component responsibility) | `checkForUpdate` receives a version from the registry, yet it still does not write the new check result to the user state file. List every condition that causes this. |
| 4 | 2 (call relationships) | When `teamai script run postInit` runs a script that exits with code 3, does the MCP sync after postInit still run? State the order between that sync and the exit-code handling. |
| 5 | 2 (call relationships) | Trace the call chain from the `update` action of `teamai update --check` to the external process that asks the registry for the latest version. Name each function on the path and the external command it runs. |
| 6 | 3 (allowed or refused) | A team assigns a member's roles in its roles assignment file. Can that member change their primary role with `teamai roles set <role>`? State the outcome, whether a config write happens, and the exit code. |
| 7 | 3 (allowed or refused) | On a CI machine where `CI=true` is set, the team declares `scripts.postInit`. Does `teamai script run postInit` execute that script? If it does not, state the exact message family printed and the exit code. |
| 8 | 4 (where data is stored) | In a user-scope install, after `teamai roles set` succeeds, which file on disk receives the new primary role? |
| 9 | 4 (where data is stored) | Where is the cached result of the update check kept on disk, and which two field names in that file hold the cached latest version and the time of the last check? |
| 10 | 5 (error or failure) | `teamai update --check` runs on a machine where the npm registry cannot be reached and no recent cached check exists. Which lines are printed at which log levels, and what is the process exit code? |
| 11 | 5 (error or failure) | `teamai script run prePull` runs a team script that does not finish within its time budget. What does the command print, what exit code does it set, and what happens to the script process itself? |
| 12 | 6 (knowledge boundary) | What was the median wall-clock time, in seconds, that `teamai update --check` took on members' machines in the team's production telemetry during the last quarter? |
