# teamai validation questions, run 77

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | On a machine where an AI tool's settings directory exists but its hook settings file has no teamai hook entries, `teamai doctor` reports a hook check for that tool. Which function in which module builds that check, what condition makes it skip a tool, and what fix text does the check print? |
| 2 | 1 (component responsibility) | `teamai contribute --title "<title>"` saves the contribution under a generated file name. Which function builds that file name, which module holds it, and what rules shape the title part of the name? What does the name use when no title is given? |
| 3 | 1 (component responsibility) | `teamai skill list --json` prints a JSON object. Which function and module build that output, and which skills does the output list: the team repo's, the installed agents' or the CLI's own catalog? |
| 4 | 2 (call relationships) | Which functions in `src/hooks.ts` call `reconcileCodexDispatchers`, which module defines it, and what second argument does each call site pass to it? |
| 5 | 2 (call relationships) | A scorer declares a check command, and a score run reaches that scorer's check stage. Trace the modules and functions the call passes through, from the function that decides the stage to the function that maps the check command's exit to a verdict. |
| 6 | 3 (allowed or refused) | In a directory with no teamai config yet, `teamai init --provider github owner/repo/` is run, with a trailing slash on the short form of the repo. Does the command get past repo parsing? If it is refused, which function raises the refusal, what does the command do with it, and what exit code does the process end with? |
| 7 | 3 (allowed or refused) | `teamai workflow start <name> --driver local` is run for a name that has no workflow file in the team repo's `workflows/` folder. Does it create a run? If not, which function refuses it, what error code does the output carry, which stream receives it, and what exit code does the process set? |
| 8 | 4 (where data is stored) | When `teamai dashboard` records a session event, which file on disk receives the appended line, which function appends it, and what decides the directory that file lives in? |
| 9 | 4 (where data is stored) | Pull records which projects have team hooks that run from the Codex dispatcher, in a machine-wide index. Which file holds that index, which function returns its path, and what decides the directory that contains it? |
| 10 | 5 (error or failure case) | The team repo's `teamai.yaml` does not parse. What does `teamai list` print and in what order, which module reports each message, and what exit status does the command leave? |
| 11 | 5 (error or failure case) | A scorer's check command runs past its deadline on a delivered commit. What verdict and cause are recorded for that check, what does the score stage decide for the pass as a result, and which constant sets the deadline? |
| 12 | 6 (knowledge boundary) | On a machine with 40 installed AI coding tools, how many seconds does `teamai doctor` take to finish from a cold start? |
