# teamai validation questions, run 163

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/plugin-lifecycle.ts`, which exported function removes every tracked plugin when teamai itself is uninstalled, and does it compare anything against the desired plugin list before running each plugin's uninstall command? |
| 2 | 1 (component responsibility) | In `packages/runtime-tools/src/confined.ts`, which function refuses a confined run before its tool starts when the tool cannot reach the requested level, and which function turns a finished tool run into the `ConfinedEnd` the caller receives? |
| 3 | 1 (component responsibility) | In `src/post-pull.ts`, why does `runDeclaredPostPull` run the containment check (`assertSafePath`) after the `fs.existsSync` check rather than before it? |
| 4 | 2 (call relationships) | In `src/post-pull.ts`, a team's `teamai.yaml` declares a `scripts.postPull` path that resolves to an existing file outside the repo clone. List, in order, the calls made from `runDeclaredPostPull` until the script is refused, and state whether `runPostPull` is ever reached. |
| 5 | 2 (call relationships) | In `src/plugin-lifecycle.ts`, a plugin is in the local manifest but absent from the desired list. Name, in order, every dependency method `reconcilePlugins` calls for that plugin, from the uninstall attempt to the manifest write that removes it. |
| 6 | 3 (allowed or refused) | A get-config response has a top-level section `mylab` whose `install_cmd`, `run_cmd` and `uninstall_cmd` are non-empty strings, plus the fields `region` = `42`, `update_cmd` = `'x'`, `api-key` = `'y'` and `token` = `''`. Which of these fields become substitution vars in the parsed result, and with what values? |
| 7 | 3 (allowed or refused) | A confined run requests level `verified` for a tool whose version probe returns an empty string. Does `runConfined` launch the tool, and if not, which failure code does it return? |
| 8 | 4 (where data is stored) | In `src/plugin-lifecycle.ts`, where does a successfully reconciled plugin's install, update and run command record live after reconcile, what exact inputs feed its fingerprint field and in what order, and which command is left out of it? |
| 9 | 4 (where data is stored) | In `packages/runtime-tools/src/confined.ts`, where does `runConfined` create its scratch directory, what name prefix does it use, and when is that directory deleted, including when the run fails? |
| 10 | 5 (error or failure) | A confined run's tool exits with a valid reply, but the launch's `release()` returns a failure. What does `runConfined` return to its caller, and does the caller still receive the tool's reply? |
| 11 | 5 (error or failure) | A team's declared post-pull script runs past its budget during a human-triggered pull. Is the script killed, does the pull report failure, and what log line is written? |
| 12 | 6 (knowledge boundary) | On a real Windows machine running WorkBuddy, how many milliseconds pass between a hook's direct child exiting and a detached grandchild being killed by the host's job object? Give the measured figure. |
