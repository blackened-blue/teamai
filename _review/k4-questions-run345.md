# K4 question set, run 345

Purpose: a fresh set after the run 344 fixes (see `_review/k4-e2e-validation-run344.md`).

Method: a fresh `claude -p` process wrote the questions with `--allowedTools Read Grep Glob`, from an empty working directory. It was told not to look for any knowledge base and to read only eight files under `src/`. The prompt is `k4/run345/writer-prompt.txt`. The eight files come from `random.Random(345).sample(files, 8)`, where `files` is the sorted basenames of the 216 top-level non-test `src/*.ts` files. The script reproduces the writer's list exactly.

Chosen files: `src/tool-instances.ts`, `src/git-exclude-notices.ts`, `src/agent-skills.ts`, `src/dashboard-scope.ts`, `src/launch-context.ts`, `src/codebase-freshness.ts`, `src/default-scorers.ts`, `src/import-repo.ts`. Seven of the eight produced questions. `default-scorers.ts` did not.

Types: questions 1-4 are type 1 (component responsibility), 5-6 type 2 (call relationship), 7 type 3 (allowed or refused), 8 type 4 (where data is stored), 9-10 type 5 (error or missing-record), and 11-12 type 6 (knowledge boundary; the key must say the code does not settle it).

## Questions

1. Which module exports `teamToolInstances`, and what does it do?
2. Which module exports `sayGitExcludeNotices`, and what does it do?
3. Which module exports `classifySkill`, and what does it do?
4. Which module exports `filterEventsByScope`, and what does it do?
5. Which module calls `annotateCodebaseSourceFreshness`, other than its own file?
6. Which module calls `launchHoldsCheckout`, other than its own file?
7. Which inputs does `acceptTeamCommand` refuse, and what does it return for a subject whose content a person has already accepted?
8. Where is `teamByRepo` defined, and what does it hold?
9. What does `readGitExcludeNotices` return for a home whose notices file holds text that is not JSON?
10. What does `scanAgentSkills` return for an agent that is not installed?
11. How many seconds does `fetchRepo` take to finish a first shallow clone of a multi-gigabyte repository, and is an incremental fetch of that repository faster?
12. Will the warning that `resolveRunMode` writes to stderr reach the user's terminal when the hook runs as a detached background child on Windows?

## Writer key

```
Q1: `teamToolInstances` is exported by tool-instances.ts. It reads a team tree's instances from `tools/<name>.yaml`, which a matching `tools/<namespace>/<name>.yaml` in an active namespace replaces. A name defined in two active namespaces is used by neither, and a `tools` folder that is a link yields none. | Sources: tool-instances.ts:305-311, tool-instances.ts:312-316, tool-instances.ts:322-327
Q2: `sayGitExcludeNotices` is exported by git-exclude-notices.ts. It reads the record for a home, logs the last background failure once if it has not been said, and warns each pending notice once. It then marks the failure as said and drops those notices, and returns whether any failure is on record, said or not. | Sources: git-exclude-notices.ts:164-166, git-exclude-notices.ts:168-170, git-exclude-notices.ts:172-178, git-exclude-notices.ts:180
Q3: `classifySkill` is exported by agent-skills.ts. It returns `builtin` for a CLI-owned name first, then `team` if the team repo has that name. Next it returns `source` if the skill path or the recorded name matches a source, and otherwise `local-only`. | Sources: agent-skills.ts:109-112, agent-skills.ts:114-116, agent-skills.ts:118-127, agent-skills.ts:129
Q4: `filterEventsByScope` is exported by dashboard-scope.ts. It splits the log into runs and decides each run's scope once, from its recorded owner, its transcript origin, its data-home key, or its cwd. It keeps the events of runs that belong to the requested scope, under each run's ID. | Sources: dashboard-scope.ts:53-58, dashboard-scope.ts:89-90, dashboard-scope.ts:107-120, dashboard-scope.ts:122-126
Q5: The only caller outside its own file is recall.ts. It imports `annotateCodebaseSourceFreshness` at line 17 and awaits it at line 1507, passing the top results and the wiki root. The function is defined at codebase-freshness.ts:342. | Sources: recall.ts:17, recall.ts:1507, codebase-freshness.ts:342 (found by Grep under src/, excluding test files)
Q6: The only caller outside its own file is hook-handlers.ts. It dynamically imports `launchHoldsCheckout` at line 338 and calls it at line 341 on the launch it read from the payload. The function is defined at launch-context.ts:210-215. | Sources: hook-handlers.ts:338, hook-handlers.ts:341, launch-context.ts:210-215 (found by Grep under src/, excluding test files)
Q7: With no `ask` function, an unaccepted subject is refused with reason `unattended`. With an `ask`, an answer that is not y or yes is refused as `declined`, or as `unanswered` when no answer comes back. A subject whose kind, name and revision are already in the trust file returns `{ ok: true }` without asking. | Sources: tool-instances.ts:705-708, tool-instances.ts:709-711, tool-instances.ts:715, tool-instances.ts:723, tool-instances.ts:740, tool-instances.ts:743-748
Q8: `teamByRepo` is a module-level Map declared at line 357 in tool-instances.ts and not exported. It is keyed by a team repo's real path and holds that repo's scope, its read instances, and whether it was read for a member. `withToolInstances` sets its entries at line 610. | Sources: tool-instances.ts:356-357, tool-instances.ts:610
Q9: `parseFile` catches the JSON parse error and returns `{}`. `parse` then finds no `lastFailure` and no `notices` array, so it gives `lastFailure: null` and `notices: []`. `readGitExcludeNotices` returns that value. | Sources: git-exclude-notices.ts:65-76, git-exclude-notices.ts:78-95, git-exclude-notices.ts:98-103
Q10: For an agent that is not installed, or whose skills path does not exist, `scanAgentSkills` returns the agent with an empty `skills` array. It returns before listing any directory. | Sources: agent-skills.ts:161-170
Q11: The code does not settle this. `fetchRepo` makes a shallow clone with a default depth of 1 (import-repo.ts:312, 327), and it fetches incrementally only when a cache and a last-sync record exist (import-repo.ts:317, 339). The clone duration depends on the remote host, repository size and network, and none of these are shown in these files. | Sources: import-repo.ts:310-318, import-repo.ts:327, import-repo.ts:339
Q12: The code does not settle this. `resolveRunMode` writes its warning with `process.stderr.write`, once per process (launch-context.ts:69-72). The file says a detached child does not inherit the environment on Windows (launch-context.ts:9-10), but nothing here shows whether a detached child's stderr reaches a terminal, which depends on how the hook is spawned and on the OS. | Sources: launch-context.ts:69-72, launch-context.ts:9-10
```

## Key notes

- Q11 and Q12 are type 6. Their keys say the code does not settle them.
- Q12 is wrong under the type 6 rule. The code settles it: the plain spawn in `src/hook-dispatch-cli.ts:77` gives the child `stdio: ['pipe', 'ignore', 'ignore']`, and the WMI child runs under `conhost --headless` (`:220-221`) with a console hidden at creation. The writer read only the eight files, so the key could not see the spawn code.
- Q11 is a boundary question. The code gives the depth-1 default and the incremental condition, but no timing, so the key's label holds for the duration.
- The Q1 key's `tool-instances.ts:305-311` range starts at the function's docstring; the namespace rule is in that docstring.
