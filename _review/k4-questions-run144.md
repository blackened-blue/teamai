# teamai validation questions, run 144

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In packages/shared/src/redact.ts, under what conditions on an environment variable's name and value does collectEnvSecrets include that variable in its result? |
| 2 | 1 (component responsibility) | In src/workflow/retention.ts and src/workflow/kept-setting.ts, which config files does resolveRetention consult for workflows.retention, in what order, and which value does it use when none of them sets one? |
| 3 | 1 (component responsibility) | In src/workflow/pr-url.ts, how does PrUrlSchema differ from sanitizePrUrl when the reported value is not a string at all? |
| 4 | 2 (call relationships) | In sweepLeftovers in src/workflow/leftovers.ts, does the call to resolveRetention happen before or after the call to readRuns? Which function decides whether each run is due, and what does that function call in turn? |
| 5 | 2 (call relationships) | In reportAttempt in src/workflow/engine.ts, the URL that sanitizePrUrl produces from report.prUrl is passed to which function, and does that call happen before or after admitReported is called? |
| 6 | 3 (allowed or refused) | In src/workflow/pr-url.ts, which of these reported values does sanitizePrUrl keep and which does it refuse: (a) http://github.com/acme/app/pull/12, (b) https://github.com/acme/app/pull/12?tab=files#diff, (c) https://user:token@github.com/acme/app/pull/12? For each kept value, state the URL that is stored. |
| 7 | 3 (allowed or refused) | In packages/shared/src/lookpath.ts, for each of these bin names passed to findOnPath, does it scan the PATH directories or return null before scanning: node-18.2, ../node, .hidden? |
| 8 | 4 (where data is stored) | Under the teamai home directory, which file holds a member's values for a team's declared secrets? What determines its file name, and does editing the team: key in teamai.yaml change which file is used? |
| 9 | 4 (where data is stored) | In src/secret-store.ts, what does a stored entry that uses the env form keep on disk, what file mode does writeSecretStore give the file, and does the schema accept an entry that holds both a value and an env key? |
| 10 | 5 (error or failure) | In packages/shared/src/fs-failure.ts, what does canList return, or does it throw, for (a) a folder that exists but the user cannot enter, so the fs error code is EACCES, and (b) an error object that has no code property? |
| 11 | 5 (error or failure) | A member's own scope config sets workflows.retention to soon, the team's teamai.yaml sets 7d, and no other level sets it. What does resolveRetention return as its value and file, and what warning is logged? |
| 12 | 6 (knowledge boundary) | On macOS 15 with Node 22, what error code does fs.accessSync with R_OK plus X_OK throw for a folder on an SMB network share that the user cannot enter, and does isPermissionDenied in packages/shared/src/fs-failure.ts accept that code? |
