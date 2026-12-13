# teamai validation questions, run 152

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `packages/tool-core/src/stdout.ts` and `packages/tool-core/src/usage-limit.ts`, which function decides whether a finished tool run stopped on its usage limit when the tool's report carries an `errorKind`, and which function does that deciding when the report carries none? Describe how the two divide the decision. |
| 2 | 1 (component responsibility) | In `src/checkout-roles.ts`, which function removes the entries of copies that no longer exist from the roles file, at which points is it called, and does reading the roles file ever call it? |
| 3 | 1 (component responsibility) | In `src/autocompact-reconcile.ts`, which component decides whether the machine-wide autocompact record is rewritten during a locked reconcile, and what condition does it test before it calls the save function? |
| 4 | 2 (call relationships) | For a project-scope config with a `projectRoot`, list in order the functions that `withCheckoutRole` calls before it returns, and name the file that the read step opens. |
| 5 | 2 (call relationships) | In `packages/runtime-tools/src/headless.ts`, trace the call path from `runTool` down to the child process spawn. Which function calls `recordGroup`, and under which two conditions does it call it? |
| 6 | 3 (allowed or refused) | If a user-scope config (its `scope` is not `'project'`) carries a `stepRole` value and passes through `withCheckoutRole`, does the returned config still carry that `stepRole`? Explain from the code. |
| 7 | 3 (allowed or refused) | If `recordCheckoutRole` is called with a checkout path that does not exist on disk, is the call refused? If it is written, what happens to that entry on a later write to the roles file? |
| 8 | 4 (where data is stored) | For a project config, where does `recordCheckoutRole` store the copy-to-role mapping, what is the file's name, and what is the name of the lock file that serializes its writers? |
| 9 | 4 (where data is stored) | Where does the machine-wide autocompact record live, what is its file name, and which file does `reconcileAutoCompactLocked` lock while it reads and rewrites that record? |
| 10 | 5 (error or failure) | What does `stepUsage` return when the transcript file at `transcriptPath` is larger than the size limit that its `unreadable` helper checks? |
| 11 | 5 (error or failure) | `recordCheckoutRole` is called while the roles file holds a valid JSON object in which one entry's value is a number instead of a role string. What does the call return, and is the roles file rewritten? |
| 12 | 6 (knowledge boundary) | A symbolic link at a checkout path points to a target that has been deleted. When Node's `fs.promises.realpath` is called on that link, which error code does it raise, and what key does `checkoutKeyOf` return in that case? |
