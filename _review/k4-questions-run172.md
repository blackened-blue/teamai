# teamai validation questions, run 172

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/env-reserved.ts`, `reservedTeamEnvWarning` prints the folder-path names in their own sentence. Which constant supplies the `TEAMAI_WORKFLOW_DIR` name, which constant supplies the other folder names, and in which file is the first one defined? |
| 2 | 1 (component responsibility) | What does `packages/tool-pi/src/facts.ts` take from `definitions.ts`, and which keys does its exported `facts` object carry? |
| 3 | 1 (component responsibility) | In `src/workflow-offers.ts`, what does `contractInputs` do with an input whose name matches the contract but whose declared type differs? How does it compare enum values? |
| 4 | 2 (call relationships) | `teamai env list` calls `reportMissingSecrets` at its end. Which advisory kinds does `reportMissingSecrets` print, and what does it pass as the `teamConfig` argument of `envAdvisories`? |
| 5 | 2 (call relationships) | When the offers code is asked for proposals for a workflow named `teamai-import-from-mr`, which file and which exported object produce those proposals? |
| 6 | 3 (allowed or refused) | A member runs `teamai env set KEY --global` where KEY is an env variable the team sets but does not declare as a secret. What does the command print, and does it write anything before it stops? |
| 7 | 3 (allowed or refused) | Does the env.sh a pull writes export a team variable named `zdotdir` in lowercase? Name the function that decides it and the comparison it uses for reserved names. |
| 8 | 4 (where data is stored) | For a scope in self mode and a scope outside self mode, what file name does the machine-local env backup get, and which function gives the directory it sits in? |
| 9 | 4 (where data is stored) | For a member whose user home is `H`, in which directory does the paseo runtime keep its journal, and which package defines the function that builds that root? |
| 10 | 5 (error or failure) | When a pull's env.sh write fails and putting the files back also fails, the thrown message says shells load no team env or may load what was written. What call's result decides which one it says? |
| 11 | 5 (error or failure) | A team sub-workflow that replaces a default with other inputs fails to load its tree. What does `offerable` return for that workflow, and what reason does its doc comment give for returning that? |
| 12 | 6 (knowledge boundary) | On a real macOS laptop with a cold disk cache, how many milliseconds does `teamai env list` take for a scope with 300 team variables? |
