# teamai validation questions, run 164

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `packages/shared/src/redact.ts`, `redact()` accepts a `patterns` option. If a caller passes `patterns: false`, which masking layer is skipped, and does the literal env-value layer still run? |
| 2 | 1 (component responsibility) | In `src/secret-store.ts`, what does `readSecretStore` return when the store file does not exist, and which error code does it treat as "no file"? |
| 3 | 1 (component responsibility) | In `src/tool-home-record.ts`, which function computes the next tool-home record from the host environment without writing anything, and which function writes that record to disk under the record's lock? |
| 4 | 2 (call relationships) | In `packages/shared/src/redact.ts`, when `redactJson` masks a string inside a JSON value, which function does it delegate that string to, and are the built-in secret-shape patterns applied on that path? |
| 5 | 2 (call relationships) | Before it takes the tool-homes file lock, what does `recordToolHomes` call first, and what does it return without locking when that call reports no changes? |
| 6 | 3 (allowed or refused) | Does `findOnPath` in `packages/shared/src/lookpath.ts` search PATH for a `bin` value that contains a path separator, such as `bin/node`? Say what it returns and whether it reaches the file system for that name. |
| 7 | 3 (allowed or refused) | In `collectEnvSecrets` (`packages/shared/src/redact.ts`), an environment variable named `DEPLOY_TOKEN` has a 40-character value that is the absolute path of an existing file. Is that variable included in the returned secrets map, and which line decides it? |
| 8 | 4 (where data is stored) | For a team repo, which file holds a member's secret values, and what input determines its file name? Does renaming the `team:` key in `teamai.yaml` change that file name? |
| 9 | 4 (where data is stored) | A secret store entry is written as `{"env": "VAR"}` and is used during a run. Is its value written to disk anywhere, and where does `storedSecretValue` read it from? |
| 10 | 5 (error or failure) | A PEM private key block starts with `-----BEGIN RSA PRIVATE KEY-----` and its key body follows, but the text has no matching END line. Does `redact` mask the key body? Name the regex group that decides it. |
| 11 | 5 (error or failure) | Another process holds the lock file for the secret store for the entire time `updateSecretStore` runs. What does it return, and after how many lock attempts does it stop trying? |
| 12 | 6 (knowledge boundary) | On a Mac running Darwin 25 with Node 22, suppose the secret store lock is held by a live process for the whole call to `updateSecretStore`. Roughly how many milliseconds of wall-clock time pass before it returns? Give a figure from an actual run, not an estimate from the code. |
