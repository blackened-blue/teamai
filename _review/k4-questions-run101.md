# teamai validation questions, run 101

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In the shared logger at `packages/shared/src/log.ts`, what does `log.success` do in stderr-only mode when the environment variable `TEAMAI_PROGRESS_STREAMS` is set to `1`, compared with when it is unset? Name the stream and any marker prefix on the line in each case. |
| 2 | 1 (component responsibility) | Which keys does the JSON object printed by `teamai doctor --json` always carry, and which keys appear only in some runs? Answer from the code that builds that object in `src/doctor.ts`. |
| 3 | 1 (component responsibility) | Which fields does the dashboard server's `GET /api/workspaces` route remove from each internal workspace record before it responds? Name the code that does the removal. |
| 4 | 2 (call relationship) | When `teamai remove skills <name> --dry-run` runs against a git-mode team repo, which function does `remove()` in `src/remove.ts` hand the checkout to for the dry run, and in which file is that function defined? |
| 5 | 2 (call relationship) | When `teamai push --file <local file> --path <team path>` runs, which function does the push command action in `src/index.ts` call, and is `push()` from `src/push.ts` reached on that path? Name the function and its file. |
| 6 | 3 (allowed or refused) | Does `teamai bind-project --dry-run` run as a preview? If the command refuses the flag, say what it prints and what exit status it leaves, and name the code that does the refusal. |
| 7 | 3 (allowed or refused) | Is `--role <ns>` accepted together with `teamai remove rules <name>`? Say what the command does with the flag, what exit status results, and which code decides it. |
| 8 | 4 (where data is stored) | After `teamai bind-project --skip` succeeds in a workspace, which file on disk records that decision? Give its path pattern and the keys the record is written under. |
| 9 | 4 (where data is stored) | Where does `teamai status --all` look for project data partitions, and which file inside each partition gives the project path that partition belongs to? |
| 10 | 5 (error or failure) | What does `teamai remove env FOO` print, and what exit code does it leave? Name the code path that produces the output. |
| 11 | 5 (error or failure) | On a machine where `teamai init --http` never ran, what does `teamai bind-project --skip` print, and what exit code does it leave? Name the path from the command action to the output. |
| 12 | 6 (knowledge boundary) | On the validation machine, how many seconds does `teamai doctor` take to finish with 50 installed skills? Give the median of five runs for the first run and for the second run. |
