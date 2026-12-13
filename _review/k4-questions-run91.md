# teamai validation questions, run 91

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | A member runs `teamai push --dry-run` after adding one new rule file to the team clone, without `--role`, `--project` or `--shared`. Which function in `src/push.ts` decides the namespace folder for that new rule, and does the dry run reach it too? |
| 2 | 1 (component responsibility) | `teamai env set <key>` takes its value from piped stdin, from a `--from-env` variable name, or from a hidden prompt. Which function in `src/env-commands.ts` turns that input into the entry that gets stored, and which utility module supplies the hidden prompt? |
| 3 | 1 (component responsibility) | `teamai roles update <id>` accepts `--add-namespaces` and `--remove-namespaces`. Which function applies these edits to a role in `src/roles-cmd.ts`, and which helper loads the roles manifest it edits? |
| 4 | 2 (call relationships) | When `teamai benchmark run <suite>` starts, which function does `benchmarkRun` in `src/workflow-commands.ts` call before it loads the workflow, in what order relative to that load, and in which file is that function defined? |
| 5 | 2 (call relationships) | Inside `teamai env set`, which secret-store read happens before the value is requested, which secret-store write happens after it, and which module provides both? |
| 6 | 3 (allowed or refused) | Can `teamai init` be given a plain `http://` team repo URL, such as `http://git.example.org/team/knowledge.git`, without `--http`? Which function refuses it, which code reports the refusal, and does init go on after it? |
| 7 | 3 (allowed or refused) | Can `teamai score --run <id>` run without `--scorer`? Which function in `src/score-commands.ts` refuses it, what error code does the refusal carry, and does a teamai-score run start? |
| 8 | 4 (where data is stored) | A workflow step needs a clone that teamai makes on this machine. Which function decides where that scratch clone is created, and which operating-system location holds it? |
| 9 | 4 (where data is stored) | A benchmark suite needs commits that no team repo holds, kept in a cache that is shared across runs. Which function decides that cache's directory, and what in the repository identity decides its folder name? |
| 10 | 5 (error or failure case) | A member runs `teamai contribute --file <path>` on a file that contains only whitespace. Which module prints the message, what does the message say, and does the command set a non-zero exit status? |
| 11 | 5 (error or failure case) | A member runs `teamai env set <key>` for a secret the team declares, from a shell with no terminal and no piped input. Which function produces the error, what does the error tell the member to do, and is the stored value changed? |
| 12 | 6 (knowledge boundary) | What is the median wall-clock time of `teamai pull` on a team repo with 2,000 skills, measured on Windows CI runners in the project's own CI history? |
