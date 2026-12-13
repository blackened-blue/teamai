# teamai validation questions, run 326

Method: the candidate files were chosen with `random.Random(326).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. Seeds 325 and 326 reproduce the chosen files of their runs (re-checked for run 326). The questions were written by a fresh `claude -p` process started outside the knowledge base, with read access only to the eight chosen files and grep within `src/` for callers. It did not read the knowledge base. The answer key was not given to the answering agent.

Chosen files: `src/builtin-agents.ts`, `src/cli-skill-names.ts`, `src/codebase-freshness.ts`, `src/hook-command.ts`, `src/known-agents.ts`, `src/migrate.ts`, `src/mr-hint.ts`, `src/version.ts`.

## Questions

1. Which module exports `shippedAgentRender`, and what does it do?
2. Which module exports `seedSelfModeToolDirs`, and what does it do?
3. Which module exports `isCliOwnedSkillName`, and what does it do?
4. Which module exports `annotateCodebaseSourceFreshness`, and what does it do?
5. Which module calls `maybeMigrate`, other than its own file?
6. Which module calls `takePendingMrHint`, other than its own file?
7. Which inputs does `parseRemoteToRepo` refuse, and what does it return for an allowed input?
8. Where is `BUILTIN_AGENT_NAMES` defined, and what does it hold?
9. What does `loadCache` return when the cache file is missing?
10. What does `retireLegacy` do when its legacy directory holds self-mode team knowledge?
11. On Windows, how many milliseconds pass between the timeout firing in `runHookCommand` and its promise resolving when `taskkill.exe` is slow?
12. How many merged pull requests does one call to `listGitHubMergedMRsViaREST` return for a repository with 50,000 merges, when no token is set?

## Answer key (writer's key; not given to the answering agent)

=== ANSWER KEY ===
Q1: `builtin-agents.ts` exports `shippedAgentRender`. It returns undefined for a stem that is not in `BUILTIN_AGENT_NAMES` and when the bundled `agents/<stem>.md` cannot be read. It throws if the shipped file does not parse, and otherwise returns `renderForTool(...)` for the given tool and scope. | Sources: builtin-agents.ts:160, 161, 162, 166, 167-169, 171, 173, 175
Q2: `known-agents.ts` exports `seedSelfModeToolDirs`. It creates the skills, rules, agents, and settings roots for each agent in `localConfig.enabledAgents`, skipping explicitly disabled agents. Outside self mode it skips built-in tools and seeds only custom ones. It returns the list of agent ids it ensured. | Sources: known-agents.ts:187, 208, 210, 217, 232
Q3: `cli-skill-names.ts` exports `isCliOwnedSkillName`. It returns true when the name is in `BUILTIN_SKILL_NAMES` (`teamai`) or `LEGACY_BUILTIN_SKILL_NAMES` (`teamai-share-learnings`, `team-wiki-codebase`), and false otherwise. | Sources: cli-skill-names.ts:7, 19-22, 36-38
Q4: `codebase-freshness.ts` exports `annotateCodebaseSourceFreshness`. For visible codebase results with sources, it sets each source's `freshness` in place, using the `SourceFreshness` values current, stale, missing, or unknown. If the wiki root cannot be resolved, it marks every visible source unknown. | Sources: codebase-freshness.ts:17, 342, 347, 351-355, 373, 390
Q5: The only caller outside `migrate.ts` is `index.ts`. It loads `maybeMigrate` by dynamic import and calls it with `dryRun` set from the command options. | Sources: migrate.ts:578; index.ts:178, 182
Q6: The only caller outside `mr-hint.ts` is `hook-handlers.ts`. It loads `takePendingMrHint` by dynamic import and calls it with the session id derived from stdin. | Sources: mr-hint.ts:620; hook-handlers.ts:1053, 1055
Q7: `parseRemoteToRepo` refuses any URL that matches none of the four patterns (TGit HTTPS/SSH on git.woa.com, GitHub HTTPS/SSH), and returns null for it. For an allowed input such as `https://github.com/owner/repo.git` it returns `{ provider: 'github', owner: 'owner', repo: 'repo' }`. For `https://gitlab.com/owner/repo.git` no pattern matches, so it returns null. | Sources: mr-hint.ts:165, 169, 176, 183-187, 190, 196
Q8: `BUILTIN_AGENT_NAMES` is a `Set<string>` defined in `builtin-agents.ts`, initialized with `RECALL_AGENT`, which is the string `'teamai-recall'`. Its doc comment says a push leaves a copy of one of these agents out unless a team agent of that name replaces it. | Sources: builtin-agents.ts:42, 44-49
Q9: It returns an empty cache, `{ hintedMrIds: [], updatedAt: <now as ISO> }`, when the file cannot be read. The same empty result applies to a malformed file and to one older than `CACHE_TTL_MS`. | Sources: mr-hint.ts:40, 103, 105, 109-111, 114-116
Q10: `retireLegacy` throws an Error and does not rename the directory. The guard holds when `holdsSelfKnowledge` finds a `teamai.yaml` with `mode: self`, and the rename at line 809 is reached only after that check passes. | Sources: migrate.ts:790, 791-798, 809, 888-898
Q11: The code does not settle this. `runHookCommand` starts a `taskkill.exe /T /F` process after the timeout and resolves only when that process emits `error` or `close`, with no time bound on that wait. How long `taskkill` takes depends on the Windows host and the process tree, which this file does not show. | Sources: hook-command.ts:62-79, 74-75
Q12: The code does not settle this. The request uses `per_page=${limit}`, where `limit` comes from `hook.params.max_mrs`, but the value of that parameter is defined outside these files. GitHub's own page-size cap and any rate limit are not in the code, so the count is not settled. | Sources: mr-hint.ts:301, 307-308, 310, 530
