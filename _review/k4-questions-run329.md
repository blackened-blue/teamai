# teamai validation questions, run 329

Method: the candidate files were chosen with `random.Random(329).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. Seed 329 was computed for this run. The questions were written by a fresh `claude -p` process started outside the knowledge base, with read access only to the eight chosen files and grep within `src/` for callers. It did not read the knowledge base. The answer key was not given to the answering agent.

Chosen files: `src/doctor-scorers.ts`, `src/folder-markers.ts`, `src/hook-command.ts`, `src/hooks.ts`, `src/instruction-targets.ts`, `src/mr-hint.ts`, `src/package-info.ts`, `src/workflow-drive.ts`.

## Questions

1. Which module exports `scorerNotes`, and what does it do?
2. Which module exports `runHookCommand`, and what does it do?
3. Which module exports `codexTrustPolicy`, and what does it do?
4. Which module exports `driveRun`, and what does it do?
5. Which module calls `unsupportedDriver`, other than its own file?
6. Which module calls `takePendingMrHint`, other than its own file?
7. Which remote URLs does `parseRemoteToRepo` refuse, and what does it return for an allowed input such as `git@github.com:owner/repo.git`?
8. Where is `FOLDER_MARKERS` defined, and what does it hold?
9. What does `holdsMarker` return when the directory it reads does not exist?
10. What does `loadCache` return when the repository's cache file cannot be read or parsed?
11. Will `listGitHubMergedMRs` get its merged PRs from the gh CLI on a given developer's machine?
12. How long will `listTGitMergedMRs` take to return results from the live TGit API?

## Answer key (writer's key; not given to the answering agent)

=== ANSWER KEY ===
Q1: doctor-scorers.ts exports `scorerNotes`, a dry-run check that silences logging, runs `syncTeamDefinitions` with `dryRun: true`, and returns note lines for upvote aliases, scoring isolation and session judging (only when scorers are cached), invalid and unknown scorers, model notes and carried-over marks. Any thrown error becomes one "Scorers could not be checked" line, and the silent flag is restored in `finally`. | Sources: doctor-scorers.ts:98, doctor-scorers.ts:99-100, doctor-scorers.ts:103, doctor-scorers.ts:104-114, doctor-scorers.ts:115-119
Q2: hook-command.ts exports `runHookCommand`, which spawns the command through a shell in `cwd` and writes the stdin payload to the child. After `timeout * 1000` ms it kills the process group on non-Windows or runs `taskkill /T /F` on Windows, and it resolves with `{code, stdout, stderr, timedOut}`. | Sources: hook-command.ts:13-18, hook-command.ts:21, hook-command.ts:44-52, hook-command.ts:62-90, hook-command.ts:97
Q3: hooks.ts exports `codexTrustPolicy`, which returns `{ kind: 'disabled' }` when `localConfig.codexTrustEnabled === false`. Otherwise it returns `{ kind: 'enabled', codexHome }`, with `codexHome` resolved by `resolveToolRootDir(CODEX_TOOL_ID, DEFAULT_CODEX_ROOT, localConfig.toolRoots)`. | Sources: hooks.ts:281, hooks.ts:283-286
Q4: workflow-drive.ts exports `driveRun`. For an opened definition it calls `runLocalDriver` with that definition's drive options; for a named driver it calls `openDriver`, returns `{ error: opened.failure }` if that fails, and otherwise runs the local driver and calls `disposeDriver` in a `finally` block. | Sources: workflow-drive.ts:19, workflow-drive.ts:20, workflow-drive.ts:22, workflow-drive.ts:24, workflow-drive.ts:27, workflow-drive.ts:29
Q5: Only workflow-commands.ts calls `unsupportedDriver` outside its own file, importing it at line 28 and returning it at lines 1123, 1129 and 1134. The function itself, defined in workflow-drive.ts, builds a `WorkflowFailure` with code `unsupported_driver`. | Sources: workflow-commands.ts:28, workflow-commands.ts:1123, workflow-commands.ts:1129, workflow-commands.ts:1134, workflow-drive.ts:44-46
Q6: hook-handlers.ts calls `takePendingMrHint` at line 1055, passing the derived session id and the config. No other non-test module in src/ calls it. | Sources: hook-handlers.ts:1055, mr-hint.ts:620
Q7: `parseRemoteToRepo` refuses any remote URL that matches none of its four patterns (TGit HTTPS/SSH, GitHub HTTPS/SSH) and returns null, for example a gitlab.com URL. For `git@github.com:owner/repo.git` it returns `{ provider: 'github', owner: 'owner', repo: 'repo' }`. | Sources: mr-hint.ts:165, mr-hint.ts:190-193, mr-hint.ts:196
Q8: `FOLDER_MARKERS` is defined in folder-markers.ts as a constant object keyed by resource type, mapping each type to the marker filename that identifies a folder resource. For example, `rules` maps to `RULE.md` and `hooks` maps to `HOOK.yaml`, and the object is typed `as const satisfies` the `MarkedType` union. | Sources: folder-markers.ts:16, folder-markers.ts:19-32, folder-markers.ts:21, folder-markers.ts:22
Q9: `holdsMarker` returns false. Its `readdir` throws ENOENT, the catch at lines 43-50 logs only when the error code is neither ENOENT nor ENOTDIR, and then it returns false, so nothing is logged for a missing directory. | Sources: folder-markers.ts:38-39, folder-markers.ts:42, folder-markers.ts:43-50
Q10: `loadCache` returns an empty cache, `{ hintedMrIds: [], updatedAt: <now> }`. The catch at lines 114-116 covers any throw from reading or parsing the file, and a cache older than `CACHE_TTL_MS` also yields the empty cache at lines 109-111. | Sources: mr-hint.ts:103, mr-hint.ts:105-106, mr-hint.ts:109-111, mr-hint.ts:114-116
Q11: The code does not settle this. `listGitHubMergedMRs` uses the gh CLI result only when `spawnSync` returns status 0 with non-empty stdout, and otherwise falls back to the REST API. Whether gh is installed, on PATH and authenticated on a given machine is not shown in the source. | Sources: mr-hint.ts:350, mr-hint.ts:359-369, mr-hint.ts:371, mr-hint.ts:385, mr-hint.ts:391
Q12: The code does not settle this. The source caps the request at 8000 ms via `AbortSignal.timeout` and limits the page size with `per_page=${limit}`, but the actual latency depends on the network and the TGit server, which the source does not show. | Sources: mr-hint.ts:226, mr-hint.ts:243, mr-hint.ts:246-248
