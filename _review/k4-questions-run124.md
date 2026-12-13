# teamai validation questions, run 124

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In src/recall-adoption.ts, what does `rootOptionWords` return for a word that is not one of the root program's options, and how does `invokesRecall` use the count that `rootOptionWords` returns? |
| 2 | 1 (component responsibility) | In packages/shared/src/process-group.ts, what does `isSignallable` check, and which pid values would `process.kill` treat specially if it were called without that check? |
| 3 | 1 (component responsibility) | In src/bundled-runtime.ts, what does `bundledShellFor(tool)` return for a tool whose `hooks.shell` is `'system'`, and which tools have a bundled shell resolver? |
| 4 | 2 (call relationships) | Starting from `creditAdoptedDocs` in src/recall-adoption.ts, which function in that module does the credit work, and which function in src/votes.ts does that function call to write the credits? |
| 5 | 2 (call relationships) | In src/launch-registry.ts, how does `launchExecutableOf` choose between `resolvePathCommand` and `resolveCliPath` for a tool? |
| 6 | 3 (allowed or refused) | According to src/recall-adoption.ts, does a shell command such as `codex exec "run teamai recall now"` count as a call to `teamai recall` for the adoption log? Name the function that decides this. |
| 7 | 3 (allowed or refused) | According to packages/tool-hermes/src/definitions.ts, can teamai deliver a Hermes project-scope rule, and which field decides this? |
| 8 | 4 (where data is stored) | Where does `ensureTeamaiWrapper` in src/builtin-hooks.ts write the POSIX `teamai` wrapper, and what other files does it write into that directory on Windows? |
| 9 | 4 (where data is stored) | When `recordGroup` in packages/shared/src/process-group.ts records a process group started in a directory, what file names does it write there, and which file name does a teamai from before #1523 read? |
| 10 | 5 (error or failure) | If `creditRecallAdoptions` returns null inside `creditRoot` (src/recall-adoption.ts) because the votes file is busy, does the evidence get marked consumed, and what `credited` value does `creditAdoptedDocs` return? |
| 11 | 5 (error or failure) | In packages/shared/src/process-group.ts, what does `stopRecordedGroup` return, and what happens to the record file of a group it cannot confirm has ended? |
| 12 | 6 (knowledge boundary) | How many milliseconds does the process-table read (`ps`) inside `recordGroup` take on a typical macOS machine running teamai? |
