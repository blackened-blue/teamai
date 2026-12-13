# teamai validation questions, run 112

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which file defines the list of commands that may run with `--dry-run`, and how does the guard turn the running command into the key it looks up in that list? |
| 2 | 1 (component responsibility) | `-v` / `--verbose` is a root-level option. Which file defines the flag, and which call in the root `preAction` hook turns verbose logging on for the command that runs? |
| 3 | 1 (component responsibility) | For the Codex tool, which tool-definition field says user-scope team rules are inlined into an instruction file instead of written as separate rule files, and which helper turns that field into the label doctor prints? |
| 4 | 2 (call relationships) | When a member runs `teamai --dry-run skill list`, which file sets the environment variable that a dry run leaves for child processes, and which function reads it to decide whether the running-installation record is written? |
| 5 | 2 (call relationships) | When a member runs `teamai skill list --json` in an initialized team checkout, which functions does the action call, and does the team listing (the `list` function in `status.ts`) run at all? |
| 6 | 3 (allowed or refused) | Does `teamai init --dry-run` run? If it is refused, what exit code does the process return, and what text does the member get? |
| 7 | 3 (allowed or refused) | Does `teamai hooks remove --dry-run` run? If it is refused, what message is printed, and which map in the code holds the reason the command has no preview? |
| 8 | 4 (where data is stored) | In a process where `useInstallHome` was called with `/work/clone-home` before the first log line was written, which file does `log.debug` append to? |
| 9 | 4 (where data is stored) | Does the self-mode `.teamai/.gitignore` ignore `.teamai/env/`, and what reason does the code give for its choice? |
| 10 | 5 (error or failure) | When a git hook's sync fails and the failure record cannot be written to its file, what does the member see on the console, and what does the code do with the write error instead of throwing it? |
| 11 | 5 (error or failure) | A member's `manifest/members.yaml` assigns that member two roles, but `manifest/roles.yaml` in the team repo exists and cannot be parsed. Which roles does the member hold for resource delivery, and which file does the warning name? |
| 12 | 6 (knowledge boundary) | What is the median wall-clock time, in milliseconds, of `teamai status` on a team repo with 200 skills, measured on macOS with the current release? |
