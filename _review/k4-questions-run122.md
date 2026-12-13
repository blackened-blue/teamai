# teamai validation questions, run 122

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/workflow/runtimes/layers.ts`, name the three values of the `Layer` type, and say which directory the `'teamai'` layer reads a kind's definitions from. |
| 2 | 1 (component responsibility) | In `packages/shared/src/log.ts`, when stderr-only mode is on and the environment variable `TEAMAI_PROGRESS_STREAMS` is not set to `'1'`, which stream does `writeInfoLine` write a line to, and does that line get any prefix? |
| 3 | 1 (component responsibility) | In `src/types.ts`, for a team repo whose `repo.kind` is `'self'`, what does the comment say `repo.localPath` points at, and how is `repo.businessRepoRoot` related to it? |
| 4 | 2 (call relationships) | Which non-test source modules under `src/` call `assertNotReadOnly` directly, and which operation string does the `teamai remove` path pass to it? |
| 5 | 2 (call relationships) | When `lockTeamwiki` in `src/utils/teamwiki-root.ts` receives a teamwiki that belongs to a team repo, which function runs before `acquireImportLock` is called, and what path is passed to `acquireImportLock` as the holder? |
| 6 | 3 (allowed or refused) | A member's team repo has `kind: 'http'`. Which of `teamai pull`, `teamai contribute` and `teamai remove <type> <names...>` are refused by `assertNotReadOnly`? For each refused command, give the first sentence of the refusal message. |
| 7 | 3 (allowed or refused) | A team repo is checked out at a fixed commit, so its HEAD is detached. Is a write into that team repo's `teamwiki/` directory allowed, and is a write to a teamwiki passed with `--output` allowed? |
| 8 | 4 (where data is stored) | Relative to the member's home directory, which file does `getUserConfigPath()` in `src/types.ts` name, and which environment variables can change the home directory it starts from? |
| 9 | 4 (where data is stored) | Where is the import lock file of a teamwiki stored, and what determines its file name? |
| 10 | 5 (error or failure) | In `src/utils/git.ts`, a repo has no `origin/HEAD` ref, and neither `origin/main` nor `origin/master` resolves. What does `getDefaultBranch` return, and does a later call for the same path in the same process reuse that answer? |
| 11 | 5 (error or failure) | An import lock file was written by a process on a different machine 30 minutes ago. A new import on this machine calls `acquireImportLock`. Does it get the lock, and if not, which error class does it throw? |
| 12 | 6 (knowledge boundary) | On a macOS laptop, how many seconds does `teamai pull` take end to end against a team repo with 500 skills, measured in a real run? |
