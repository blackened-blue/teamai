# teamai validation questions, run 85

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | After `teamai score --session <id> --scorer <name>` finishes its teamai-score run on the local driver and prints its JSON envelope, which module builds that envelope, and which keys does the success `data` hold when one scorer gets a label? |
| 2 | 1 (component responsibility) | Which module builds the text that `teamai skill get <name> --full` prints, and which directories inside the skill does its output append after the SKILL.md text? |
| 3 | 1 (component responsibility) | Which function decides the install method of the teamai copy that is running, and in which module is that function? |
| 4 | 2 (call relationships) | The `env exec` action in `src/index.ts` declares no parameters for the words that follow `exec`. How do those words reach `envExec`, and in which module is `envExec`? |
| 5 | 2 (call relationships) | The `digest` action in `src/index.ts` hands its work to one of two modules depending on its flags. Which module handles the plain `teamai digest` form, and which module handles `teamai digest --json`? |
| 6 | 3 (allowed or refused) | Can `teamai score --team-session <name> --session <id> --scorer <name>` start a teamai-score run? If it is refused, which function refuses it, and what error code and exit code does the command end with? |
| 7 | 3 (allowed or refused) | When `teamai pull --team-ref <name>` names a ref that the team repo does not hold as a branch, tag or commit containing teamai.yaml, does the team checkout move, and which function raises the refusal? |
| 8 | 4 (where data is stored) | Where does teamai keep the machine-wide record of the teamai copies it has run, and what decides the directory that record is in? |
| 9 | 4 (where data is stored) | `teamai import --cache-status` reports on a repo cache. Which file holds the index it reads, and what decides the directory that file lives in? |
| 10 | 5 (error or failure case) | A member's Claude Code settings file contains text that is not valid JSON, and the member runs `teamai hooks inject`. Which module reports the failure, what happens to that settings file, and what exit code does the command end with? |
| 11 | 5 (error or failure case) | The teamai copy that `teamai update` reaches runs from a Volta package image. What does `teamai update` do with that copy, what does it record about the outcome, and which module prints the message? |
| 12 | 6 (knowledge boundary) | Running `teamai env exec` with nothing after it: which component prints the error text the user sees, and what exit code does the process end with? |
