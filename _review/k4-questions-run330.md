# teamai validation questions, run 330

Method: the candidate files were chosen with `random.Random(330).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. Seed 330 was computed for this run. The questions were written by a fresh `claude -p` process started outside the knowledge base, with read access only to the eight chosen files and grep within `src/` for callers. It did not read the knowledge base. The answer key was not given to the answering agent.

Chosen files: `src/agy-hooks.ts`, `src/builtin-rules.ts`, `src/cli-int.ts`, `src/hooks.ts`, `src/kiro-hooks.ts`, `src/read-gates.ts`, `src/review-store.ts`, `src/role-assignments.ts`.

## Questions

1. Which module exports `loadRoleAssignments`, and what does it do?
2. Which module exports `deployBuiltinRules`, and what does it do?
3. Which module exports `reconcileKiroTeamHooks`, and what does it do?
4. Which module exports `loadPendingReview`, and what does it do?
5. Which module calls `readGateVerdict`, other than its own file?
6. Which module calls `isDeployedRecallRule`, other than its own file?
7. Which inputs does `parseIntOption` refuse, and what does it return for `' 8080 '` with min 0 and max 65535?
8. Where is `TEAMAI_COMMAND_MARKERS` defined, and what does it hold?
9. What does `decidePendingReview` return, and does it write anything, when no stored item matches the id it is given?
10. What does `reconcileAgyHooks` do when hooks.json is present but is not valid JSON, even when it is called with `removeAll`?
11. How long will a second teamai process wait in wall-clock time inside `withReviewLock` before it gives up, when another process holds the review lock?
12. Does Kiro CLI enforce the 30-second timeout that `buildKiroHooks` writes into the session-start entry, and what does Kiro do when that timeout passes?

## Answer key (writer's key; not given to the answering agent)

=== ANSWER KEY ===
Q1: `loadRoleAssignments` reads `manifest/members.yaml` from the fetched default branch (`origin/<default>`) rather than the working tree, except for HTTP sources. It parses that text as YAML and validates it. It throws `RoleAssignmentsNotFoundError` when no content exists at that commit, and it rejects a file that is empty after trimming. | Sources: role-assignments.ts:13, 112-121, 164-194
Q2: `deployBuiltinRules` writes the `teamai-recall` rule into each tool's rules directory, rendered in that tool's format, and returns the number of tool directories that received it. It skips a tool whose rules directory is missing or not installed, and on a dry run it only reports the paths. On a write failure it logs an error, adds the tool to `toolsMissingRules`, and moves on to the next tool. | Sources: builtin-rules.ts:66-76, 89-111, 113-127, 155-163
Q3: `reconcileKiroTeamHooks` writes `teamai-team.json` from the bridged team hook events, or removes that file when there are no events. It first throws if the file exists and is not teamai's, which it decides by checking that every entry name starts with `teamai-team-`. | Sources: kiro-hooks.ts:34-35, 39, 53-62, 65-76
Q4: `loadPendingReview` reads `.teamai/pending-review.jsonl` under `cwd`, and returns an empty array when that file does not exist. It throws when the file is larger than 10 MB. It skips lines that are not valid JSON or are not recognised, and it normalises older entries to the current schema. | Sources: review-store.ts:51, 61, 173-178, 182-184, 196-209
Q5: The only non-test caller of `readGateVerdict` is `doctor-delivery.ts`, which imports it at line 32 and calls it at line 258. | Sources: read-gates.ts:75, doctor-delivery.ts:32, 258
Q6: The only non-test caller of `isDeployedRecallRule` is `resources/rules.ts`, which imports it at line 12 and calls it at line 1490. The function hashes the content with SHA-256 and checks whether the hash is in `DEPLOYED_RECALL_RULE_HASHES`. | Sources: builtin-rules.ts:197-199, resources/rules.ts:12, 1490
Q7: `parseIntOption('--port', ' 8080 ', 0, 65535)` returns `8080`, because the value matches `/^\s*\d+\s*$/` and the parsed number is a safe integer inside the range. `'70000'` throws `--port must be an integer between 0 and 65535`. `'1.5'`, `'1e3'` and `'-1'` are also refused, since the regex rejects them and the value becomes NaN. | Sources: cli-int.ts:8, 10-12, 15
Q8: `TEAMAI_COMMAND_MARKERS` is defined at hooks.ts:346-349 and holds nine command substrings, from `'teamai pull'` through `'teamai hook-dispatch'`. `isMarkedTeamaiHookCommand` checks whether a hook command contains any of them, which is how teamai recognises its built-in and legacy hook entries. | Sources: hooks.ts:346-349, 358-360
Q9: `decidePendingReview` returns `undefined` and writes nothing when no stored item has the given id. It does this inside the review lock, and it returns before calling the decide callback or rewriting the file. `removePendingReview` turns that `undefined` into `false`. | Sources: review-store.ts:274-283, 287, 294
Q10: `reconcileAgyHooks` throws an `Error` that names the hooks.json path and says the file is not valid JSON, telling the member to fix it so teamai can add its hooks. The check runs before the `removeAll` branch, so the error is thrown even with `removeAll`, and the write at the end is never reached. | Sources: agy-hooks.ts:62-69, 76
Q11: The code does not settle this. `withReviewLock` asks `withFileLock` for 100 attempts with a 50 ms delay and throws if the lock is not held. The lock helper is imported from `./update.js`, which is outside the eight-file read set, so the real wall-clock wait, the sleep accuracy and the holder's run time are not shown. | Sources: review-store.ts:18, 225-232
Q12: The code does not settle this. `buildKiroHooks` writes the session-start entry with `timeout: 30`, and `buildKiroTeamHooks` writes per-event timeouts taken from the team's values. Nothing in these files shows whether Kiro CLI enforces those timeouts, or what it does when one expires. | Sources: kiro-hooks.ts:46-50, 78-82
