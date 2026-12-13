# teamai validation questions, run 83

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When a member runs `teamai projects list`, which module and function build the "Contributes to" line that the command prints, and in which file is the `projects list` subcommand registered? |
| 2 | 1 (component responsibility) | Which module produces the HTTP source part of the output of `teamai source list`, which function in that module does the work, and in which file is the `source list` subcommand registered? |
| 3 | 1 (component responsibility) | Which module handles the `--from-iwiki` branch of `teamai import`, which object does it call to start the run, and which default workflow name does that object pass on? |
| 4 | 2 (call relationships) | Trace `teamai hooks inject --dry-run`: which function in `hooks-cmd.ts` receives the dry-run flag, which function in `hooks.ts` does it call next, and at what point inside that function does a dry run stop before any AI tool's settings file is written? |
| 5 | 2 (call relationships) | When `teamai import --dir <path>` runs for real, which function in `import-from-repo.ts` does the command hand the extraction to, and which helper decides the teamwiki output directory it writes into? |
| 6 | 3 (allowed or refused) | Can `teamai script run preInit` run in a session that has no terminal, for example a CI job, for a team that declares `scripts.preInit`? If it is refused, which check refuses it, and what exit code does the command set? |
| 7 | 3 (allowed or refused) | Can `teamai models remove <profile>` remove a profile that the team repo defines when it is referenced as `team:<id>`? If it is refused, what refuses it and what exit status does the command leave? |
| 8 | 4 (where data is stored) | When `teamai digest` runs in text mode for a team whose repo is in git mode (not http mode), from which location is the team usage data read, and which function decides that location? |
| 9 | 4 (where data is stored) | Where is the Codex trust result from the last `teamai pull` kept on disk so that a later pull can skip the Codex check, and does `teamai doctor`'s Codex hook check read that stored result or ask Codex directly? |
| 10 | 5 (error or failure case) | If another process holds the HTTP source lock while `teamai source remove-http` runs, and the wait for that lock gives up, what does the command remove, what does it print, and which module reports the failure? |
| 11 | 5 (error or failure case) | What happens when a member runs `teamai import --from-iwiki <space>` without the iWiki access token set in the environment, which module reports it, and what exit status does the command leave? |
| 12 | 6 (knowledge boundary) | How many seconds of wall-clock time does `teamai hooks inject` take on a laptop with eight AI coding tools installed and a team repo that ships 500 skills? |
