# teamai validation questions, run 130

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In packages/shared/src/home.ts, which exported function returns the home of the member who started the process, even after a clone's install home has been set? What does it read, in what order, and what does it do when none of those is set? |
| 2 | 1 (component responsibility) | In src/doctor-sandboxes.ts, for a sandbox profile that a driver in use declares but that cannot be located, what name text does buildSandboxProfileChecks give its check, what does that check return, and where does its fix text come from? |
| 3 | 1 (component responsibility) | How does runChecks in src/doctor.ts turn a check outcome of 'warn' into a CheckResult, and how does that differ from a plain false outcome? Give the ok, warning and fix values for each. |
| 4 | 2 (call relationships) | When a workflow attempt marker is set, the CLI's preAction hook may call useInstallHome. Name the module the hook imports attemptCloneHome from, the two arguments it passes, the first call attemptCloneHome makes after its clone-path check, and what that call returns for an attempt marker that does not parse. |
| 5 | 2 (call relationships) | Under teamai doctor --fix, which cleanup steps run before the first check is built, and in what order? Name the function that supplies the lock-file roots, and say which cleanup step is skipped when the team config is absent. |
| 6 | 3 (allowed or refused) | If teamai doctor --fix is run in a directory where TeamAI is not initialized, does any cleanup in the --fix branch run? What does doctor return, and what exit code does the CLI set? |
| 7 | 3 (allowed or refused) | While a clone's install home is active, does the host environment built by realHost() still contain the variables that move a tool's home, such as a tool's config-directory override, when the caller passes no env of its own? Explain the mechanism in one sentence. |
| 8 | 4 (where data is stored) | With TEAMAI_CACHE_DIR unset and a clone's install home active, from which directory does loadCacheIndex read the .cache-index.json file, and how is that directory derived? |
| 9 | 4 (where data is stored) | While a clone's install home is active, which directory does projectPartitions() scan for project partitions, and what must a partition's config.yaml contain for the partition to be returned? |
| 10 | 5 (error or failure) | If attemptCloneHome is called with an attempt marker that findAttemptRun rejects, what does attemptCloneHome return, does it print any message itself, and what does the CLI preAction hook do with that result? |
| 11 | 5 (error or failure) | Run teamai doctor --json in a directory where TeamAI is not initialized. What are the top-level keys of the JSON printed on stdout, what is the scope value, and what exit code does the process end with? |
| 12 | 6 (knowledge boundary) | What is the median wall-clock time, in milliseconds, that attemptCloneHome adds to a workflow step's CLI command on an Apple M3 Pro MacBook Pro, measured over 50 runs with a warm disk cache? |
