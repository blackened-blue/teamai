# teamai validation questions, run 328

Method: the candidate files were chosen with `random.Random(328).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. Seed 328 was computed for this run. The questions were written by a fresh `claude -p` process started outside the knowledge base, with read access only to the eight chosen files and grep within `src/` for callers. It did not read the knowledge base. The answer key was not given to the answering agent.

Chosen files: `src/cli.ts`, `src/hook-handlers.ts`, `src/migrate.ts`, `src/namespaced-entries.ts`, `src/opencode-version.ts`, `src/score-drain.ts`, `src/team-scripts.ts`, `src/teamai-only-files.ts`.

## Questions

1. Which module exports `describeEntryFailure`, and what does it do?
2. Which module exports `Drain`, and what does it do?
3. Which module exports `judgeTeamaiOnlyFiles`, and what does it do?
4. Which module exports `filterHandlersForConfig`, and what does it do?
5. Which module calls `maybeMigrate`, other than its own file?
6. Which module calls `keptOutByMcpExclude`, other than its own file?
7. Which `activeScope` value makes `eligibleUpvotes` refuse some docs, and what does it return for an allowed input?
8. Where is `WEBHOOK_EVENT_BY_HOOK` defined, and what does it hold?
9. What does `runTeamScript` return when the event's script is declared in the team config but its file is not on disk?
10. What does `keepScopedEntry` return and report when an entry carries a key the schema does not know?
11. How long does `runMigration` take to finish when the legacy `.teamai/` directory holds several gigabytes?
12. Does `opencodeMajorVersion` return 1 or 2 on a given member's machine?

## Answer key (writer's key; not given to the answering agent)

=== ANSWER KEY ===
Q1: `describeEntryFailure` is exported from namespaced-entries.ts and turns an EntryFailure into one message. A broken file gets its reason, what was left unchanged, and a fix instruction; duplicate and two-namespace failures name the files involved; unresolved namespaces report the reason. | Sources: namespaced-entries.ts:714-742, namespaced-entries.ts:718-720, namespaced-entries.ts:721-733
Q2: `Drain` is an exported const object in score-drain.ts holding four functions. `run` drains each config in order in the given mode and returns a DrainResult, `print` logs what that result did, and `hasFailed` reports whether any judgment, publish, or usage report failed. `drainsUnattendedRun` says whether the local driver drains a scope at the end of an unattended run. | Sources: score-drain.ts:551, score-drain.ts:376-418, score-drain.ts:472-475, score-drain.ts:543-549, score-drain.ts:420-431
Q3: `judgeTeamaiOnlyFiles` is exported from teamai-only-files.ts and returns an empty list for any scope other than project. For project scope it merges the verdicts of four judges, and a file counts as teamai-only only when every judge that names it says so. Each file is then labelled `tracked`, `unknown` (when git cannot say and the file is inside a repo), `teamai-only`, or `mixed`. | Sources: teamai-only-files.ts:52-77
Q4: `filterHandlersForConfig` is exported from hook-handlers.ts and returns a filtered registry. A null config drops every handler with `requiresConfig`, and an HTTP-sourced config drops every `gitOnly` handler. Otherwise it returns the same registry array it was given. | Sources: hook-handlers.ts:1472-1485, hook-handlers.ts:1476-1478, hook-handlers.ts:1480-1484
Q5: index.ts is the only module outside migrate.ts that calls `maybeMigrate`. It imports it lazily and calls it with the `dryRun` option. | Sources: index.ts:178, index.ts:182, migrate.ts:578
Q6: pull.ts is the only module outside teamai-only-files.ts that calls `keptOutByMcpExclude`. It passes the files it is checking for exits to it. | Sources: pull.ts:4570, teamai-only-files.ts:98-103
Q7: Only `activeScope === 'project'` makes `eligibleUpvotes` drop anything. In that case it removes docs whose `recalledDocScopes` entry is `'user'`, and keeps `'unknown'` and docs with no entry. For any other value, such as `'user'` or undefined, it returns a copy of all adopted IDs, so `['a','b']` with `activeScope` `'user'` returns `['a','b']`. | Sources: hook-handlers.ts:683-691, hook-handlers.ts:688, hook-handlers.ts:690
Q8: `WEBHOOK_EVENT_BY_HOOK` is a module-private Map in hook-handlers.ts. It maps lowercased hook names to webhook event names: `sessionstart` to `session-start`, `stop` to `session-stop`, and `sessionend` to `session-stop`. `webhookHandler` looks up the lowercased `hook_event_name` in it. | Sources: hook-handlers.ts:1274-1278, hook-handlers.ts:1338
Q9: It returns `{ status: 'absent', code: null }` and starts no process. `resolveScript` returns `'absent'` when the declared file is missing on disk, after writing a debug line, and `runTeamScript` maps that value to the absent result. | Sources: team-scripts.ts:111-120, team-scripts.ts:209-224
Q10: It returns `false`, so the entry is not delivered, and it pushes an `unknown-key` notice naming each unknown key. `resolveEntries` supplies those keys from the parsed file. | Sources: namespaced-entries.ts:574-597, namespaced-entries.ts:587-597, namespaced-entries.ts:397
Q11: The code does not settle it. `runMigration` awaits a full copy of the legacy tree with `copyRegularTree` and sets no time limit, but the duration depends on the tree's size, the disk, and the machine, none of which the code measures or bounds. | Sources: migrate.ts:391-394, migrate.ts:518-527
Q12: The code does not settle it. `opencodeMajorVersion` returns whatever `probeVersion` reports for the `opencode` binary, parsed by `opencodeMajorOf`, and both come from other modules. Which binary is installed on a member's machine, and what it prints, is a runtime property the code does not show. The comment at lines 10-15 describes a fallback, but that behaviour lives in `opencodeMajorOf`, which these files do not show. | Sources: opencode-version.ts:5-6, opencode-version.ts:10-20
