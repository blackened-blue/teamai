# teamai validation questions, run 126

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When `dropCheckoutIndexes(dataHome, keep)` is called with a `keep` path, which `search-index.json` files under the data home does it delete, and is the data home's shared `search-index.json` among them? |
| 2 | 1 (component responsibility) | `isCacheValid(lastCheck, ttlMs)` is given a `lastCheck` timestamp that is later than the current time. Does it report the cache as valid or invalid, and which branch of the function decides that? |
| 3 | 1 (component responsibility) | When the team repo has no `teamai.yaml`, `teamToolIds(repoPath, null)` still returns a list of tool names. Which two sources does it combine, and which of them reads the team repo? |
| 4 | 2 (call relationships) | `dropIndexesAfterRebuild(localConfig)` is called with a local config whose `stepRole` is set. Which function does it hand the work to, and which function does it call when `stepRole` is unset? |
| 5 | 2 (call relationships) | In the built-in hook handler registry, which Stop-event handlers are registered without `background: true`, so they run inline before the Stop hook returns? |
| 6 | 3 (allowed or refused) | The user config file `~/.teamai/config.yaml` exists but is not valid YAML. Does `machineWorkflowAllowProblem()` report a problem, and is a workflow command allowed to run on that machine? |
| 7 | 3 (allowed or refused) | `TEAMAI_NPM_REGISTRY` is set to a non-empty value, and the package name starts with `@tencent/`. Which registry does `resolveRegistryForPackage` return, and does the `@tencent/` scope rule still apply? |
| 8 | 4 (where data is stored) | In a self-mode data home, which path holds the search index that all checkouts share, and which path holds the search index of one checkout? |
| 9 | 4 (where data is stored) | The Claude Code tool definition sets `rootVariable` to `CLAUDE_CONFIG_DIR` and lists `.claude.json` as a state file. When `CLAUDE_CONFIG_DIR` is set, is `.claude.json` resolved under that directory or under the user's home directory? |
| 10 | 5 (error or failure) | The npm registry query in `fetchLatestVersion` fails or exceeds its timeout. Does the function throw to its caller, and what does it return? |
| 11 | 5 (error or failure) | The team repo's `teamai.yaml` exists but fails schema validation. Does `loadTeamConfig` throw to its caller, and what does the caller get back? |
| 12 | 6 (knowledge boundary) | What is the median wall-clock time of `teamai pull` on a 500-skill team repo, measured on a typical developer laptop over ten runs? |
