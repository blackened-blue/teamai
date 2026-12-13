# teamai validation questions, run 332

Method: the candidate files were chosen with `random.Random(332).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. The sample matches the file list in the writer prompt. The questions were written by a fresh `claude -p` process with read access to `src/` (Read, Grep and Glob) and no knowledge-base access. The answer key was not given to the answering agent.

Chosen files: `src/env-commands.ts`, `src/local-agent.ts`, `src/pid-monitor.ts`, `src/post-pull.ts`, `src/recall-provenance.ts`, `src/recall.ts`, `src/skill-command.ts`, `src/tool-home-record.ts`. Seven of the eight produced questions; `src/local-agent.ts` produced none.

## Questions

1. Which module exports `resolveMonitorPid`, and what does it do?
2. Which module exports `runDeclaredPostPull`, and what does it do?
3. Which module exports `mergeRecallObservations`, and what does it do?
4. Which module exports `recordToolHomes`, and what does it do?
5. Which module calls `recordRecallIndexes`, other than its own file?
6. Which module calls `isProcessAlive`, other than its own file?
7. Which inputs does `assertAllowedDownloadHost` refuse, and what does it return for an allowed input?
8. Where is `RECALL_TRACE_ENV` defined, and what does it hold?
9. What does `executeSkillCommand` do when an `uninstall_skill` command names a skill whose directory and slug-map entry are both missing?
10. What does `envUnset` report when the member has no stored value for the key?
11. How many milliseconds does one `ps -A` query made by `queryPsProcessTable` take on a macOS machine?
12. How many milliseconds does one `recall` call take with a 3,000-page teamwiki on a developer's laptop?

## Answer key (writer's key; not given to the answering agent)

=== ANSWER KEY ===
Q1: `resolveMonitorPid` walks up from the hook's parent PID through `walkToNonShell`, using `getProcessComm` and `getParentPid`, and returns the first ancestor whose name is not a shell, checking up to five levels. If no non-shell ancestor is found, it returns `best`, the furthest PID the loop moved to, which can be above the hook's parent PID even though the comment at pid-monitor.ts:223-224 says it falls back to the hook's parent PID. | Sources: pid-monitor.ts:191-216, pid-monitor.ts:223-228
Q2: `runDeclaredPostPull` loads the team config and returns silently when there is no config or no `scripts.postPull` path. It also returns silently when the resolved script file does not exist, and it asserts that the script path stays inside the repo clone before running. It then runs the script through `runPostPull` with `POST_PULL_BUDGET_SEC`, and any exception is caught and logged at debug level, so it never throws. | Sources: post-pull.ts:81-86, post-pull.ts:90-94, post-pull.ts:99, post-pull.ts:104-111
Q3: `mergeRecallObservations` concatenates the `indexes` of every observation and keeps one entry per key built from `teamRevision` (null when absent) and `learningsRevision` (false when undefined). Its `queried` is `true` if any observation says true, otherwise `null` if any says null, otherwise `false`. Its `unavailable` is true if any observation is unavailable. | Sources: recall-provenance.ts:43-51
Q4: `recordToolHomes` returns an empty list without taking the lock when `nextToolHomes` finds no change. Otherwise it takes the file lock and calls `writeToolHomes`; a write failure is caught, warned about, and returned as an empty list, while any other error is rethrown. If another process holds the lock, it warns and returns an empty list. | Sources: tool-home-record.ts:123-124, tool-home-record.ts:129-131, tool-home-record.ts:136, tool-home-record.ts:139-142
Q5: `recall.ts` is the only other caller. It imports `recordRecallIndexes` at line 21 and calls it at line 1257 when not a dry run, with any failure swallowed into a debug log. A grep for the name under src/, excluding test files, finds no other caller. | Sources: recall.ts:21, recall.ts:1257, recall-provenance.ts:33
Q6: `dashboard-collector.ts` and `dashboard.ts` both call it. `dashboard-collector.ts` imports it at line 12 and calls `if (isProcessAlive(pid)) activeIds.add(sessionId)` at line 2423, and `dashboard.ts` imports it at line 9 and calls `if (!isProcessAlive(session.monitorPid))` at line 168. | Sources: dashboard-collector.ts:12, dashboard-collector.ts:2423, dashboard.ts:9, dashboard.ts:168, pid-monitor.ts:237
Q7: The allowlist comes from `TEAMAI_SKILL_DOWNLOAD_HOSTS`; when it is unset or empty the list is empty and every URL is allowed. When the list is non-empty, a URL that `new URL` cannot parse throws `Invalid download_url`, and a URL whose host is not in the list throws a "not in TEAMAI_SKILL_DOWNLOAD_HOSTS allowlist" error. For an allowed URL the function returns nothing, since it is typed `void` and reaches its end without a return. | Sources: skill-command.ts:41-46, skill-command.ts:49-64
Q8: `RECALL_TRACE_ENV` is defined at line 26 and holds the string `'TEAMAI_BENCHMARK_RECALL_TRACE'`, which is the name of an environment variable, not a value. `recordRecallIndexes` writes a trace only when that variable equals `'1'` and a run directory and attempt marker are present. The trace is appended to `<run dir>/recall-provenance/<attempt>.jsonl`. | Sources: recall-provenance.ts:26, recall-provenance.ts:28-30, recall-provenance.ts:34-38
Q9: No error is thrown. When neither the slug directory nor a mapped directory exists, both removals are skipped, `removeSlugMapEntry` returns without writing because the slug is not in the map, and the function logs at debug level and returns normally, which the doc comment describes as idempotent success. | Sources: skill-command.ts:244, skill-command.ts:266-288, skill-command.ts:153
Q10: `envUnset` logs `<key> has no <value>. Nothing was changed.` at info level and does not call `fail`, so `process.exitCode` stays unset. The dry-run path reports the same way when no stored key matches. The non-dry-run path reaches that message on the `'unchanged'` result, but the mapping from a null callback result to `'unchanged'` is in `secret-store.ts`, which I did not read. | Sources: env-commands.ts:206, env-commands.ts:212-214, env-commands.ts:221, env-commands.ts:226-227, env-commands.ts:414-417
Q11: The code does not settle this. `queryPsProcessTable` caps the `ps -A` call at a 2000 ms timeout, but the comments record a Windows timing and a macOS count of processes rather than a macOS time, and the actual duration depends on the machine and its process table, which the source does not show. | Sources: pid-monitor.ts:59-62, pid-monitor.ts:86-93, pid-monitor.ts:107
Q12: The code does not settle this. The only figure is a comment saying that skipping the code-page walk "saves ~65 ms per recall at 3,000 pages", a result the author recorded on an unstated machine, and `recall` contains no timer or benchmark that shows its total run time. | Sources: recall.ts:521-523, recall.ts:1094
