# teamai validation questions, run 118

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/tools.ts`, which package supplies the facts behind each entry of the `TOOLS` object, and which family supplies the `workbuddy` entry? What does the file say a team's custom tool named in `toolPaths` is typed as? |
| 2 | 1 (component responsibility) | In `src/installations.ts`, how does `describeInstallation` derive the record's `id`, and how does it decide whether the record's `method` is `volta`, `npm-global`, `vendored` or `local`? |
| 3 | 1 (component responsibility) | What does `ignoreTypeOfServiceRefusal` in `packages/shared/src/type-of-service.ts` change on the process? Which errors does its replacement method swallow, which does it rethrow, and what does it do on a Node version where `setTypeOfService` does not exist? |
| 4 | 2 (call relationships) | In the bottom section of `src/index.ts`, which calls run before `program.parseAsync()`, and in what order? Where does the `preAction` hook run relative to them? |
| 5 | 2 (call relationships) | When a member runs `teamai <command> --dry-run`, which function in `src/dry-run-guard.ts` decides the refusal, which hook calls it, and does that call come before or after the legacy `.teamai` auto-migration? |
| 6 | 3 (allowed or refused) | Is `teamai list --dry-run --json` refused by the dry-run guard? Name the list that decides it. |
| 7 | 3 (allowed or refused) | Is `teamai --dry-run self-improvement run <scorer>` refused? If so, what does the refusal say, and what exit code does it use? |
| 8 | 4 (where data is stored) | Where does TeamAI record the copy it has run? Give the full path under the home directory and the file name, and say what file mode the temporary file gets before it is renamed into place. |
| 9 | 4 (where data is stored) | Where does the version printed by `teamai --version` come from? Is the number written in `src/index.ts`, or is it read when the CLI starts, and from which file? |
| 10 | 5 (error or failure) | If writing `installations.json` fails with a permission error during a run of `teamai list`, does the command stop? Where does the error text appear, and when is it printed on the console? |
| 11 | 5 (error or failure) | What does `parseIntOption` in `src/cli-int.ts` throw for the value `1e3` with minimum 1? What does it return for the value ` 7 ` (with surrounding spaces) with minimum 1? |
| 12 | 6 (knowledge boundary) | On a machine where teamai-cli is installed globally from npm, what is the median wall-clock time in milliseconds over ten runs that `teamai --version` takes to print its version? |
