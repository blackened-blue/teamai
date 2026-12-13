# teamai validation questions, run 140

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `packages/shared/src/redact.ts`, `redactJson` and `redact` both mask literal environment secrets. What part of a JSON value does `redactJson` mask beyond string values, and does it run the built-in secret-shape regexes? |
| 2 | 1 (component responsibility) | In `src/utils/path-safety.ts`, `assertSafePath` and `assertWithinRoot` both throw when a path lies outside a root. Which one resolves symlinks on both sides before comparing, and what does the other one compare instead? |
| 3 | 1 (component responsibility) | In `packages/shared/src/fs-failure.ts`, what does `cannotReadBecause` return for a failure whose code is `EACCES`, and which helper decides that branch? |
| 4 | 2 (call relationships) | When the teamwiki belongs to a team repo, what check does `lockTeamwiki` in `src/utils/teamwiki-root.ts` run before it calls `acquireImportLock`? Name the function in `src/utils/git.ts` that performs it and state what it throws for a detached HEAD. |
| 5 | 2 (call relationships) | When a workflow command prints its envelope with `process.stdout.write`, which function in `src/workflow-commands.ts` masks the secrets, and which function supplies the secret map it receives in the common case? |
| 6 | 3 (allowed or refused) | Does `assertSafeResourceName` in `src/utils/path-safety.ts` throw for each of these names: `...`, `skill%20one`, and `%2e%2e`? Give a verdict for each name and name the check that decides it. |
| 7 | 3 (allowed or refused) | A teamwiki lock file was written 10 minutes ago by a process on another machine and records no workflow run directory. Does `isImportInProgress` in `src/utils/import-lock.ts` report an import in progress? Then suppose a lock on this same machine names a process that has already exited, but the run directory it records still exists as a folder. What does `isImportInProgress` report for that case? |
| 8 | 4 (where data is stored) | Where does `acquireImportLock` write its lock file? State the folder under the member home, the file name pattern, and which input is hashed to form the name. |
| 9 | 4 (where data is stored) | Where does `warnOnce` in `src/utils/warn-once.ts` keep the record that a warning was already shown? Does a later, separate teamai invocation see that record, and which code clears it? |
| 10 | 5 (error or failure) | If creating the locks folder under the member home fails with `EACCES` during `acquireImportLock`, does the call reject? If not, what does the caller receive, and which error is the only one that still propagates? |
| 11 | 5 (error or failure) | A teamwiki lock file exists, its content is not valid JSON, and it was last modified 5 minutes ago on this machine. What does `isImportInProgress` report, and does it delete the file? |
| 12 | 6 (knowledge boundary) | What is the measured wall-clock time, in milliseconds, of one `redact` call on a 100 KB transcript that contains 50 secret values, on a real macOS machine with an SSD? |
