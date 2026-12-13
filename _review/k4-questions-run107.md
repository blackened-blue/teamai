# teamai validation questions, run 107

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | A new linked worktree runs `teamai bind-project` while its repo's main checkout already has a project binding. Which function in src/local-agent.ts copies that binding to the worktree, which key of the workspace bindings map does it read, and what does it return when the repo anchor equals the workspace root? |
| 2 | 1 (component responsibility) | Which single function produces the provenance object that `teamai workflow respond` passes to the HITL answer recorder, and which two language features stop a plain object literal of the same shape from being accepted in its place? |
| 3 | 1 (component responsibility) | Which function reads the agent evidence from the environment for a workflow answer? When both the attempt marker and an agent session variable are set, which evidence does it return, and when several session variables are set, which one does it report? |
| 4 | 2 (call relationships) | When `teamai workflow respond` is given `--json`, which calls run after the payload is parsed into a declared answer and before the answer is recorded? Name them in order, including the wrapper around the final call. |
| 5 | 2 (call relationships) | Trace `teamai bind-project --skip` from the command action to the file write. Name the functions in call order, and say which of them loads the local-agent config and which writes it. |
| 6 | 3 (allowed or refused) | A required approval step is waiting. A process runs `teamai workflow respond <run> <step> yes` with CLAUDE_CODE_SESSION_ID set in its environment. What error code does the envelope carry, and does the step's state change? |
| 7 | 3 (allowed or refused) | `teamai workflow respond` accepts `--pass` values that are digits. Does `--pass 01` get accepted, and what does `--pass 0` produce? Give the error code if there is one. |
| 8 | 4 (where data is stored) | Where, on disk and under which key in which map, does `teamai bind-project --skip` record the workspace decision? Give the file path relative to the user's home directory and name the keys written for that one workspace. |
| 9 | 4 (where data is stored) | When `teamai workflow respond` is given `--note`, in which file is the note kept, and at which path inside that file's JSON is it stored? Give the file path relative to the data home directory. |
| 10 | 5 (error or failure) | A hook handler exceeds its per-handler timeout. What exact text does its rejection message carry (give the placeholders), what outcome word appears in the per-handler timing entry, and does the dispatcher cancel the handler's own work? |
| 11 | 5 (error or failure) | `teamai bind-project --project-id 999` names a project that the account's project list does not contain. After the command, which binding does the workspace keep, which message is printed, and does the process set a non-zero exit code? |
| 12 | 6 (knowledge boundary) | Run `npm run build` on a fresh checkout of this commit. What is the size in bytes of the file tsup writes for the `index` entry? |
