# Validation questions, run 19

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does the first step of the `teamai-finished-sessions` default workflow do, and which fields of its output decide whether the later share and rescore steps run? |
| 2 | Type 1 (component responsibility) | Which module is the one allowed to start processes under the lint rule that bans direct process spawns, and what does the rule reject in its place? |
| 3 | Type 1 (component responsibility) | Which module builds the rows that `teamai hooks list` prints, and what status can a row show for a tool that has no hook entry? |
| 4 | Type 2 (call relationships between modules) | How does the `rescore` step of `teamai-finished-sessions` obtain the subjects it re-judges, and which workflow does it run for each one? |
| 5 | Type 2 (call relationships between modules) | Which modules does the JoyCode rule renderer depend on, and which shared helper does it hand the team rule body to? |
| 6 | Type 2 (call relationships between modules) | Which workflow consumes the output of `teamai session list --suite`, and which workflow does it run for each task it drafts? |
| 7 | Type 3 (what is allowed or refused in a given state) | Which option combinations does `teamai session list` refuse when `--finished` is given, and which error code does each refusal carry? |
| 8 | Type 3 (what is allowed or refused in a given state) | What does `teamai pull` do with a deployed skill whose `SKILL.md` has local edits, with and without `--force`? |
| 9 | Type 4 (where data is stored or written) | Which `skill-data/` directories reach a tool's skill folder on pull, and which are only printed on demand by `teamai skill get`? |
| 10 | Type 4 (where data is stored or written) | Where do run records and labels that could not reach teamai-reports wait between drains, and which functions read and publish them? |
| 11 | Type 5 (error or failure case and how it is reported) | When a scorer judgment fails during a score drain, is it retried, and what message does the drain give the person about it? |
| 12 | Type 6 (knowledge boundary) | How does the cross-spawn package escape arguments for Windows `.cmd` shims internally, and why does its escaping differ from cmd.exe's own parsing rules? |
