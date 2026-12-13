# teamai validation questions, run 121

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Within one run, `warnOnce("Roles are missing")` is called first, and later `errorOnce("Roles are missing")` is called with the same text. Does the `errorOnce` call write anything to the log, and which piece of state in the warn-once module decides that? |
| 2 | 1 (component responsibility) | A member asks for a resource named `foo` through the runtime layers lookup. The member has a personal file `~/.teamai/<kind>/foo.yaml`, the team repo has a valid folder `<kind>/teamai-foo/` with its marker, and teamai ships `teamai-foo`. Which definition does `findInLayers` return, and in what order are the names `foo` and `teamai-foo` tried against the personal, team and teamai layers? |
| 3 | 1 (component responsibility) | An exclude owner named `example/one` writes its block into a repository's exclude file. What exact two lines open and close that owner's block, and which module builds them? |
| 4 | 2 (call relationships) | When `src/bin.ts` starts, which functions does it call before the CLI bundle is loaded, and what does the process do when the hook fast path returns `'done'`? |
| 5 | 2 (call relationships) | `sync` in the git exclude module is given a path that git reports as tracked. Which helpers decide that the path is tracked, and does `sync` add that path's line to the owner's block? |
| 6 | 3 (allowed or refused) | A team repo is configured with `repo.kind: http`. A member runs `teamai remove skills my-skill`. Is the removal refused, and at what point in `remove` relative to the removal logic (`removeCore`) does the refusal happen? |
| 7 | 3 (allowed or refused) | A member has a git repository with a writable `.git/info/exclude`. The `ensure` function is called for the path `notes.txt ` (the name ends in a space), and the file does not exist yet. Is the path added to the exclude block, and what result kind does `ensure` return for it? |
| 8 | 4 (where data is stored) | The process runs with `HOME=/home/dev` and no install home set. At what absolute path does teamai read the team-hook file that the Kiro bridge uses? |
| 9 | 4 (where data is stored) | A repository's git exclude file is `.git/info/exclude`. What path does teamai use for the lock that serializes writes to that exclude file? |
| 10 | 5 (error or failure) | `.git/info/exclude` exists but cannot be read because of an `EACCES` error. `sync` is called for an owner whose paths would add new lines. Does teamai write anything to that file, and what write outcome does `sync` report for it? |
| 11 | 5 (error or failure) | The Kiro team-hook file exists but is not a valid hook file, for example because its `hooks` value is a string. `runBridgedTeamHooks('kiro', 'PreToolUse', '{}')` is called. What exit code, stdout and stderr does it return, and is the tool call blocked? |
| 12 | 6 (knowledge boundary) | On the most recent CI run on `main` of the agent wait budget job, how many milliseconds did the first `teamai pull` of a fresh clone take on the Linux runner? |
