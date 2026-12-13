# teamai validation questions, run 327

Method: the candidate files were chosen with `random.Random(327).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. Seed 327 was computed for this run. The questions were written by a fresh `claude -p` process started outside the knowledge base, with read access only to the eight chosen files and grep within `src/` for callers. It did not read the knowledge base. The answer key was not given to the answering agent.

Chosen files: `src/cache-cmd.ts`, `src/hook-handlers.ts`, `src/mcp-git-exclude.ts`, `src/pi-hooks.ts`, `src/stats.ts`, `src/tags.ts`, `src/team-scripts.ts`, `src/workflow-published-runs.ts`.

## Questions

1. Which module exports `cacheCmd`, and what does it do?
2. Which module exports `buildPiExtensionSource`, and what does it do?
3. Which module exports `findMcpGitExcludes`, and what does it do?
4. Which module exports `showStats`, and what does it do?
5. Which module calls `runTeamScript`, other than its own file?
6. Which module calls `injectPiHooks`, other than its own file?
7. Given `activeScope` 'project', `adoptedDocIds` ['a','b'], and `recalledDocScopes` {a: 'user', b: 'project'}, what does `eligibleUpvotes` return, and is 'a' allowed?
8. Where is `POST_DEPLOY_BUDGET_SEC` defined, and what does it hold?
9. What does `resolveScript` return when a team script path is declared but the file does not exist on disk?
10. What does `tagsRemove` report and change when the team repo has no tags.yaml?
11. How long does `ensureExcludedFromGit` take to return on a repository with 50,000 tracked files?
12. Does the detached pull that `spawnDetachedPull` starts still run to completion if the host kills the process group after its hook returns?

## Answer key (writer's key; not given to the answering agent)

=== ANSWER KEY ===
Q1: `cacheCmd` is the entry point for the cache command. It calls `runGc` when `opts.gc` is true and otherwise calls `runStatus`. | Sources: cache-cmd.ts:72, cache-cmd.ts:75-79
Q2: `buildPiExtensionSource` returns the TypeScript source text of the generated Pi extension, which bridges Pi lifecycle events to the shared `hook-dispatch` entry point. It throws when the CLI entry cannot be resolved. | Sources: pi-hooks.ts:43-44, pi-hooks.ts:46-48
Q3: `findMcpGitExcludes` finds the `.git/info/exclude` files that hold teamai's MCP block, one per repository among the given directories. It reads each file's teamai patterns and maps each pattern to the absolute paths it protects in every checkout, including linked worktrees. | Sources: mcp-git-exclude.ts:182, mcp-git-exclude.ts:185-189, mcp-git-exclude.ts:194-197, mcp-git-exclude.ts:201-206
Q4: `showStats` prints the skill usage, recall, and session/token statistics report. It merges local unreported events with the team's reported totals. When there is no usage at all, it prints "No usage data yet." and returns. | Sources: stats.ts:253, stats.ts:259-262, stats.ts:298-302, stats.ts:319-321, stats.ts:327
Q5: `runTeamScript` is defined in team-scripts.ts and called from pull.ts, init.ts, and script-commands.ts. The pull.ts calls are at lines 4029, 4055, and 4440, the init.ts call is at line 1251, and the script-commands.ts call is at line 49. | Sources: team-scripts.ts:111, pull.ts:98, pull.ts:4029, pull.ts:4055, pull.ts:4440, init.ts:1250-1251, script-commands.ts:9, script-commands.ts:49
Q6: `injectPiHooks` is defined in pi-hooks.ts and is called only from hooks.ts, which imports it at line 4032 and calls it at line 4047. The function writes the single global Pi extension file, but only when the content changed. | Sources: pi-hooks.ts:268, pi-hooks.ts:278, hooks.ts:4032, hooks.ts:4047
Q7: `eligibleUpvotes` returns `['b']`. Because `activeScope` is 'project', 'a' is withheld since its recall scope is 'user', and 'b' passes the filter. With any non-project scope, every adopted id would be returned, so 'a' is not allowed in this case. | Sources: hook-handlers.ts:683, hook-handlers.ts:688, hook-handlers.ts:690
Q8: `POST_DEPLOY_BUDGET_SEC` is defined in team-scripts.ts and holds 15, the number of seconds checkout preparation waits for `scripts.postDeploy`. `runTeamScript` uses it as the default budget for the postDeploy event. | Sources: team-scripts.ts:30-36, team-scripts.ts:150
Q9: `resolveScript` logs a debug line and returns the string 'absent' when the declared file is not on disk. The check is `fs.existsSync`, and the code comments that a declared-but-missing file is a rollout state, not an error. | Sources: team-scripts.ts:219-223
Q10: `tagsRemove` logs the error "No tags.yaml found in team repo.", sets `process.exitCode` to 1, and returns without changing any file. This branch runs only when `loadTagsConfig` returns null and `tags.yaml` does not exist. | Sources: tags.ts:280-290
Q11: The code does not settle this. `ensureExcludedFromGit` delegates to `ensure` and returns the result, but the cost of that call is not shown in mcp-git-exclude.ts, and the timing depends on the repository size and the machine. | Sources: mcp-git-exclude.ts:143-158
Q12: The code does not settle this. `spawnDetachedPull` starts a child with `detached` set on non-Windows platforms and calls `.unref()`, and a comment says the host does not wait for the pass. Whether a host kill reaches the child, and how long the pull runs, depend on the OS and host runtime, which these files do not show. | Sources: hook-handlers.ts:417-424, hook-handlers.ts:161-163
