# teamai validation questions, run 146

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/utils/import-lock.ts`, which function decides whether an existing import lock file is still live or stale and removes it when it is stale, and which separate lock must its caller hold while doing so? |
| 2 | 1 (component responsibility) | In `packages/tool-codebuddy/src/ide-history.ts`, which function decides whether a cwd can be used to locate a CodeBuddy IDE workspace folder, and what does it return for a relative cwd such as `my-project`? |
| 3 | 1 (component responsibility) | In `packages/shared/src/redact.ts`, what does `redactJson` do to string values compared with `redact`, and which redaction layer does it skip? |
| 4 | 2 (call relationships) | In `src/workflow/leftovers.ts`, when `cleanUpSucceededRun` receives a `notPublished` error whose code is `not_owner`, which of these does it call: `settleSucceeded`, `deleteBranches`, `warnNotCleanedUp`? Say what it does after the lock check. |
| 5 | 2 (call relationships) | In `sweepLeftovers` in `src/workflow/leftovers.ts`, for a local run past its retention that is not yet cleaned, what checks run before `removeRun` is called, and what does the sweep do with that run when listing its attempts fails? |
| 6 | 3 (allowed or refused) | In `src/utils/import-lock.ts`, if a process has already acquired the import lock for a teamwiki and calls `acquireImportLock` again for the same holder without releasing the first hold, does the second call throw `ImportLockHeldError`, and does it rewrite the lock file? |
| 7 | 3 (allowed or refused) | In `packages/shared/src/redact.ts`, `collectEnvSecrets` is given an environment map that contains `DEPLOY_TOKEN` set to an absolute path of a file that exists on disk. Is that variable in the returned secrets map, and which line of logic decides it? |
| 8 | 4 (where data is stored) | Given a teamwiki holder path, where does `acquireImportLock` write its lock file? Name the directory, the file name pattern, and the input that determines the file name. |
| 9 | 4 (where data is stored) | After `writeIdeSession` writes a session into a CodeBuddy IDE history directory, where is the previous content of the conversation-level `index.json` kept, and which field of which file holds the message display order? |
| 10 | 5 (error or failure) | In `packages/tool-codebuddy/src/workbuddy-store.ts`, `registerWorkBuddySession` is called when `workbuddy.db` exists, a `connectors/<uuid>` directory exists, and `findSqlite3` finds no sqlite3 CLI. What does the function return, and which SQL step does it never reach? |
| 11 | 5 (error or failure) | In `packages/tool-codebuddy/src/ide-history.ts`, `writeIdeSession` is called for a cwd when no CodeBuddy IDE history root exists on the machine. What are the returned `synced`, `messageCount`, and `skipped` values? |
| 12 | 6 (knowledge boundary) | Does the CodeBuddy IDE client itself show a conversation whose `index.json` entry has `type: 'plan'`? Answer using only this repository, and say whether the repository alone can settle the question. |
