# teamai validation questions, run 134

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which string marks a generated Oh My Pi (OMP) hook extension as teamai's, and which function in `src/omp-hooks.ts` decides whether an existing extension file is teamai's? Name the helper that performs the check and the file it lives in. |
| 2 | 1 (component responsibility) | Where is the character limit of ZCode's project-scope session-hook instruction channel declared, which module copies it into the hook list that pull checks, and what does that module store when a channel declares no limit? |
| 3 | 1 (component responsibility) | In `src/hooks.ts`, which function decides whether OMP is installed before its extension is written, and which function performs the write? State what each one is responsible for and what happens to the write when the file content is already current. |
| 4 | 2 (call relationships) | When `teamai uninstall` removes OMP extensions, which directories does it scan, which function does it call for each one, and what directory argument does that call receive? Name the call site in `src/uninstall.ts`. |
| 5 | 2 (call relationships) | During `teamai pull`, which two conditions must a session-hook tool meet before pull adds it to the list of reached tools that decides which old instruction files are retired? Name the function in `src/pull.ts` that evaluates each condition. |
| 6 | 3 (allowed or refused) | Can `teamai pull` overwrite an OMP `teamai-hooks.ts` file that exists but lacks the teamai marker? Name the function that makes this decision and describe what it does instead of writing. |
| 7 | 3 (allowed or refused) | A ZCode member's project-scope instruction text is longer than the channel's character limit. Does pull count ZCode as reached, does teamai shorten the text, and does it write the text to `AGENTS.md` instead? Name the function that builds the explanation message. |
| 8 | 4 (where data is stored) | For the dsh hook adapter, under which directory does teamai write its adapter file, relative to the user's home directory and to the dsh home? Which file in the dsh home points dsh at it? |
| 9 | 4 (where data is stored) | Where does teamai read the Hermes context-file character cap from, which key in that file holds it, and which default applies when the file cannot be parsed? Name the file and the function. |
| 10 | 5 (error or failure) | During pull, a foreign `teamai-hooks.ts` file already sits in the OMP extensions directory. Does the pull's OMP path add OMP to the unwritten list, and what message does the user see? Name the function that emits the message and its log level. |
| 11 | 5 (error or failure) | During `teamai uninstall`, removing one OMP extension file throws an error. Does uninstall stop, and what message is logged? Name the call site and the log level. |
| 12 | 6 (knowledge boundary) | On your machine, how many milliseconds does one call to `injectOmpHooks` take when the OMP extension file is already current? Report the machine, the OMP version, and how you measured the time. |
