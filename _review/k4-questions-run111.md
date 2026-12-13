# teamai validation questions, run 111

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In a workspace with child folders, which function turns the children into the list of configs whose selections the resolvers read one by one, and what happens to a child's selected project that the team's projects manifest does not declare? |
| 2 | 1 (component responsibility) | A team repo contains both `claudemd/note.md` and `agentsmd/note.md`. Which copy does pull deliver, and which function and rule decide that? |
| 3 | 1 (component responsibility) | In `src/utils/partition.ts`, `projectDataHome` and `resolvePartitionDir` both give a project's machine-data directory. Which one only computes a path without touching the disk, and which one may rename a legacy-named directory into place? |
| 4 | 2 (call relationships) | A child folder inside a workspace is a plain clone: it has a `.git` directory whose config has no `worktree =` line, it has no `.teamai` folder, and its partition holds no config. Does `readChildConfig` call `detectProjectConfig` for it, and what does it return? |
| 5 | 2 (call relationships) | A command action throws an Error with a message and a stack, and the command runs without `--verbose`. Trace what happens: which function in `src/index.ts` receives the rejection, which logger calls write the message and the stack, where each one goes, and what exit code is set. |
| 6 | 3 (allowed or refused) | Run `teamai import --from-iwiki some-space --dry-run`. Does the import run, what is printed, and what exit code results? |
| 7 | 3 (allowed or refused) | A workspace is a plain folder with no `.git`. It contains `svc/`, a git clone set up with teamai. Inside `svc/sub/` is a folder with its own `.teamai` config. Is `svc/sub` counted as a workspace child, and why or why not? |
| 8 | 4 (where data is stored) | Where does teamai append its debug messages, and what happens to that file once it grows past its size limit? |
| 9 | 4 (where data is stored) | In an ordinary (not self mode) workspace, what path, relative to the workspace's data home, holds the cached copy of benchmark suite `nightly`? |
| 10 | 5 (error or failure) | The file `benchmarks/cache/foo.json` in the data home holds a valid suite whose name is `bar`. What does `loadCachedSuite(config, 'foo')` return? |
| 11 | 5 (error or failure) | A team repo has a regular file named `claudemd` at its root and no `agentsmd` directory. What does `existingSharedInstructionDirs` return, or does it throw? If it throws, which error code is involved? |
| 12 | 6 (knowledge boundary) | On an Apple M-series Mac with Node 22, how many milliseconds does a cold `teamai --version` take from process start to exit, measured with `time` three times and averaged? |
