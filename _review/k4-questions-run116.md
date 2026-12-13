# teamai validation questions, run 116

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In an initialized team checkout whose team repo defines no agent files, `teamai list agents` prints a `REPO AGENTS` section. Which function prints that section, which resource handler supplies its items, and what line does the section print in place of any items? |
| 2 | 1 (component responsibility) | `teamai pull --silent` switches a mode on in the shared log module. Which module owns that mode, which log methods stay quiet while it is on, and does `log.error` stay quiet too? |
| 3 | 1 (component responsibility) | When a command action rejects with an error, one function turns the rejection into a single stderr line and sets the exit code. Which function is it, and does it print the error's stack trace to the console by default? |
| 4 | 2 (call relationships) | A user runs `teamai status` in a checkout that still holds a legacy `<repo>/.teamai/` directory. Does the root `preAction` hook call `maybeMigrate` before the status action runs? Name the condition in the code that decides it. |
| 5 | 2 (call relationships) | Run `teamai list --json` in an initialized checkout. Does this path call `printLocalAgentsSection`? At which point inside `list()` does the JSON path stop? |
| 6 | 3 (allowed or refused) | Is `teamai list env --json` refused or allowed? If it is allowed, what exact text does it print on stdout for a team repo that defines env entries? |
| 7 | 3 (allowed or refused) | Run `teamai hooks remove --dry-run` in an initialized checkout. Does the removal run? Give the message printed, the exit code, and whether any AI tool settings file is edited. |
| 8 | 4 (where data is stored) | When neither `TEAMAI_API_TOKEN` nor `TEAMAI_API_KEY` is set, from which file does the CLI read the HTTP API key? Give the path relative to the user home directory, and the file permission mode the code uses when it writes that file. |
| 9 | 4 (where data is stored) | Every `log.error` line is also kept in a file under the user home directory. Give that file's path relative to the home directory, and say whether `log.info` lines are written to the same file. |
| 10 | 5 (error or failure) | Run `teamai status --stderr-only` in an initialized checkout. Does the status action run? What message is printed, what exit code results, and which code decides this outcome? |
| 11 | 5 (error or failure) | `teamai ci comment` runs with valid flags, and `CiExtractMr.comment` throws an error that is not an input-validation error. What is written to stdout, what is written to stderr, and what exit code results? |
| 12 | 6 (knowledge boundary) | In the commander version pinned by `package-lock.json`, when `Command.error()` is called and no `exitOverride` is configured, does it throw an exception to its caller or write its message and end the process? Does this repository configure `exitOverride` or `configureOutput` anywhere outside its tests? |
