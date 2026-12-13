# teamai validation questions, run 123

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | On Windows, which module supplies the Git Bash path that `runHookCommand` uses, and what does `runHookCommand` spawn instead when no Git Bash is found? |
| 2 | 1 (component responsibility) | Which module combines the stdout of several Codex team hook runs into one output, and which runs does it receive (judged by exit code and stdout content)? |
| 3 | 1 (component responsibility) | When a CodeBuddy team hook's stdin never reaches end-of-file, which function and module decide how long to wait for it, and what does the team hook command receive on stdin after that wait? |
| 4 | 2 (call relationships) | Starting from the `hook-dispatch` action in `src/index.ts`, name in call order the functions and modules that run a CodeBuddy team hook command, down to the call that spawns the process. |
| 5 | 2 (call relationships) | Which source modules read the `GLOBAL_OPTIONS` list, and what does each one do with its entries? |
| 6 | 3 (allowed or refused) | A workflow step's run record reports `tool: "hermes"` for that step. Is `tool` kept on the recorded step entry? Name the code rule that decides it. |
| 7 | 3 (allowed or refused) | A CodeBuddy team hook is invoked with its working directory inside one of the child scopes listed in its project gate. Does the team hook command run, and what exit status does the `hook-dispatch` process return? |
| 8 | 4 (where data is stored) | Where does the dashboard keep the language a reader chose, under what key, and what does it do when the stored value is neither `en` nor `zh-CN`? |
| 9 | 4 (where data is stored) | Where does the dashboard keep the workspace a reader last selected, and what does the page do on its next load if the saved workspace id is not in the server's workspace list? |
| 10 | 5 (error or failure) | Run `teamai hook-dispatch` for a CodeBuddy team hook with `--tool codebuddy --team-hooks`, a gate and a command present, and `--team-hook-timeout 0`. What is written to stderr, and what exit code does the process return? |
| 11 | 5 (error or failure) | A Codex team hook started by `hook-dispatch --tool codex --team-hooks` runs past its timeout, and no team hook for that event returns exit code 2. What does the process write to stderr, and what exit code does it return? |
| 12 | 6 (knowledge boundary) | What is the measured extra latency, in milliseconds, that a team hook adds on Windows when it starts through Git Bash instead of cmd.exe, as recorded in teamai's CI or verify-world runs on Windows? |
