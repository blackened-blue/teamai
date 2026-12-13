# K4 question set, run 343

Purpose: a fresh set after the run 342 fixes (see `_review/k4-e2e-validation-run342.md`).

Method: a fresh `claude -p` process wrote the questions with `--allowedTools Read Grep Glob`, from an empty working directory. It was told not to look for any knowledge base and to read only eight files under `src/`. The prompt is `k4/run343/writer-prompt.txt`. The eight files come from `random.Random(343).sample(files, 8)`, where `files` is the sorted basenames of the 216 top-level non-test `src/*.ts` files. The script reproduces the writer's list exactly.

Chosen files: `src/default-scorers.ts`, `src/opencode-hooks.ts`, `src/todowrite-hint.ts`, `src/dashboard-collector.ts`, `src/member-env.ts`, `src/recall-adoption.ts`, `src/code-knowledge-recall.ts`, `src/pid-monitor.ts`. Seven of the eight produced questions; `dashboard-collector.ts` did not.

Types: questions 1-4 are type 1 (component responsibility), 5-6 type 2 (call relationship), 7 type 3 (allowed or refused), 8 type 4 (where data is stored), 9-10 type 5 (error or missing-record), and 11-12 type 6 (knowledge boundary; the key must say the code does not settle it).

## Questions

1. Which module exports `queryCodeKnowledge`, and what does it do?
2. Which module exports `resolveMonitorPid`, and what does it do?
3. Which module exports `DefaultScorers`, and what does it do?
4. Which module exports `recallSessions`, and what does it do?
5. Which module calls `memberEnvironment`, other than its own file?
6. Which module calls `shouldSkipTodoWriteHint`, other than its own file?
7. Which inputs does `assertSafeSlug` in `opencode-hooks.ts` refuse, and what does it return for an allowed input?
8. Where is `shippedTexts` defined, and what does it hold?
9. What does `readCache` in `todowrite-hint.ts` return when the cache file for a session does not exist?
10. What does `getParentPid` return on a non-Linux platform such as macOS when the pid is missing from the process table, or when the `ps` query fails?
11. How many seconds does `creditAdoptedDocs` wait for the votes-file lock before giving up?
12. How long does `readStdin` in `todowrite-hint.ts` wait for STDIN to close when the host keeps the pipe open?

## Writer key

```
Q1: `queryCodeKnowledge` is an exported async function that loads wiki pages for the requested depth, ranks them with BM25 plus a graph boost, and returns at most `limit` results (default 5). The `route` depth returns only the first router page, truncated to 800 characters, and an empty query token list yields no results. | Sources: code-knowledge-recall.ts:637-641, 643, 647-658, 661-663, 671-683
Q2: `resolveMonitorPid` is exported and calls `walkToNonShell` with `getProcessComm` and `getParentPid`, returning the first ancestor whose command name is not a shell. The walk checks at most five levels, and if none qualifies it returns the last PID it reached, which is the hook's parent PID if the walk never moved. | Sources: pid-monitor.ts:226-228, 191-216, 196-197, 199, 202-205, 211-215
Q3: `DefaultScorers` is an exported object that bundles the three default scorer names (`teamai-routing`, `teamai-adoption`, `teamai-correctness`) and the template variables each may read. It also provides `shipped`, which reads `scorers/<name>.md` from the package, `problems`, which checks a team file that would replace a default, and `fillIn`, which fills a rubric with values. | Sources: default-scorers.ts:156, 40, 23-27, 50-51, 57-65, 113-140, 146-154
Q4: `recallSessions` is exported and only reads the recall log. It takes each root session's newest settled run, sorts those newest first, keeps at most `limit`, and summarises each session's runs, recalled docs, adopted docs, and via-relation count, plus an agent family when a run named one. | Sources: recall-adoption.ts:633-634, 636-650, 653-660
Q5: `memberEnvironment` is defined in member-env.ts and called by env-resolution.ts, which imports it and passes the local config, the scope's secret keys and env.yaml values, and the process environment. The call is a single await that returns the member-environment lookup function. | Sources: member-env.ts:53-59; env-resolution.ts:12, 131
Q6: `hook-handlers.ts` calls `shouldSkipTodoWriteHint`, dynamically importing it from todowrite-hint.ts and calling it with the session derived from stdin. The function is defined in todowrite-hint.ts. | Sources: hook-handlers.ts:968, 970; todowrite-hint.ts:84
Q7: `assertSafeSlug` throws `Invalid agent-hook slug: <slug>` for an empty slug, or one containing `/`, `\`, `..`, or an absolute path. For an allowed slug such as `my-agent` it throws nothing and returns no value, since its declared return type is `void`. | Sources: opencode-hooks.ts:548-552 (check at 549, throw at 550)
Q8: `shippedTexts` is a module-level `Map<DefaultScorerName, string>` that caches the text of each shipped default rubric. `shipped()` reads `scorers/<name>.md` from the package root the first time and stores it in the map, and returns the cached text on later calls. | Sources: default-scorers.ts:54, 57-65, 50-51
Q9: `readCache` returns `null` when the cache file does not exist, so the caller finds no record and does not treat the session as hinted. It also returns `null` when the file cannot be read, fails the schema, or is older than the 24-hour TTL. | Sources: todowrite-hint.ts:28, 48-53, 56, 60-61, 63-65
Q10: On a non-Linux platform, `getParentPid` returns `undefined` for a pid missing from the process table, because no `ppid` is found. If the `ps` query fails, `queryPsProcessTable` returns `undefined`, the cached table is `undefined`, and the lookup again returns `undefined`; a `ppid` of zero or less also yields `undefined`. | Sources: pid-monitor.ts:137-142 (139, 141), 66-71, 86-98 (96-98)
Q11: The code does not settle this. The function shows that a busy votes file makes the write return `null`, after which `creditRoot` returns `credited: null` without marking anything consumed. The wait before that happens is inside the votes module, which is outside the eight files and whose timeout the code shown does not give. | Sources: recall-adoption.ts:346-348, 454-463, 487-489
Q12: The code does not settle this. `readStdin` reads chunks with `for await` until the stream ends, and no timeout appears in the function. How long a host holds STDIN open is a property of the host process, which the code does not show. | Sources: todowrite-hint.ts:98-105
```

## Key notes

- Q11 and Q12 are type 6 questions, and their keys say the code does not settle them. That is wrong for both, as the run 343 e2e record explains. Q11's wait is in `withVotesLock` (`src/votes.ts:45-71`), which the writer was told not to open. Q12's function has no timer (`src/todowrite-hint.ts:98-109`), so it waits as long as the host keeps STDIN open.
- The Q8 key gives the declaration line (`:54`) and the type. The answer gave neither.
- The Q4 key's sources cite `recall-adoption.ts:633-634` for the export. The answer cited the module index row's `:346`.
- On re-reading, the keys for Q1, Q2, Q5, Q6, Q7 and Q10 match the code.
