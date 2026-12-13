# teamai validation questions, run 129

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which value does the Stop-hook timeout for the automatic update handler get, which file computes that value, and what are its components? |
| 2 | 1 (component responsibility) | In `src/status.ts`, which function decides whether a project data partition is an orphan, and which evidence does that verdict rest on? |
| 3 | 1 (component responsibility) | Which function in `src/update-policy.ts` returns a copy of a LocalConfig with its `updatePolicy` removed, and does any non-test file under `src/` call it? |
| 4 | 2 (call relationships) | When an automatic update runs in the normal path (the running copy is the one being checked), which two config loaders run before the policy resolver is called, and what fallback is used for the local config? |
| 5 | 2 (call relationships) | When the version check runs without a registry argument, which function supplies the registry, and which function calls it? |
| 6 | 3 (allowed or refused) | A team sets `autoUpdate: false` in `teamai.yaml`, and a member's local config sets `updatePolicy: auto`. Does the policy resolver return `skip` for this member? |
| 7 | 3 (allowed or refused) | Can `teamai status` migrate a legacy role config or adopt a pre-#546 partition? Which argument in the code prevents this? |
| 8 | 4 (where data is stored) | For a project-scope install on the partitioned layout, which file holds the "last push" and "last pull" values that `teamai status` prints, and which function builds its path? |
| 9 | 4 (where data is stored) | Where does `teamai status --all` enumerate project data partitions from, and what identifies each partition: the directory name alone, or a file inside it? |
| 10 | 5 (error or failure) | If the npm version query times out and there is no valid cached check, what `source` does `checkForUpdate` return, and what message does the unreachable-registry path show? |
| 11 | 5 (error or failure) | If `git status` fails for the team repo while `teamai status` runs, does the command exit with an error, and which later sections still print? |
| 12 | 6 (knowledge boundary) | When the timeout of Node.js `child_process.execFile` expires, which signal does Node send to the child process by default, and how can a caller change it? |
