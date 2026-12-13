# teamai validation questions, run 336

Method: the candidate files were chosen with `random.Random(336).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. The sample matches the file list in the writer prompt, which was checked with the same Python call. The questions were written by a fresh `claude -p` process with read access to `src/` (Read, Grep and Glob) and no knowledge-base access. The answer key was not given to the answering agent.

Runner note: the same runner as run 335. The writer prompt is the run 332 template with its file list replaced. The split script and the answer-prompt head are the rebuilt versions from the session transcript. The steps were the same: a fresh writer, a split into questions and key, a copy of the knowledge base without `_review/` taken after the run 335 fixes, and a fresh answering `claude -p` process.

Chosen files: `src/agent-skills.ts`, `src/tool-registry.ts`, `src/team-ref.ts`, `src/project-agent-root.ts`, `src/default-workflows.ts`, `src/contribute-check.ts`, `src/projects.ts`, `src/import-repo-list.ts`. All eight produced questions.

## Questions

1. Which module exports `resolveTeamRef`, and what does it do?
2. Which module exports `sanitizeSessionId`, and what does it do?
3. Which module exports `homeVariables`, and what does it do?
4. Which module exports `scanInstalledAgents`, and what does it do?
5. Which module calls `teamRefBlocker`, other than its own file?
6. Which module calls `seedProjectAgentRoot`, other than its own file?
7. Which project ids does `isSafeProjectId` refuse, and what does it return for the allowed id "billing.v2"?
8. Where is `REMINDER_RECORD_DAYS` defined, and what does it hold?
9. What does `readContributeState` return for a session that has neither a state file nor a swept record?
10. What does `loadProjectsManifest` return when the team repo has no `manifest/projects.yaml`?
11. How many milliseconds does `contributeCheckForSession` take end to end when `events.jsonl` holds 500,000 events?
12. Will a batch of 50 repositories given to `importFromRepoList` finish sooner on a 1 Gbps network link than on a 100 Mbps link?

## Answer key (writer's key; not given to the answering agent)

Q1: `resolveTeamRef` is in `team-ref.ts`, which resolves a ref (remote branch, tag, or commit hash) of the team repo to a commit that holds teamai.yaml, and throws TeamRefError otherwise. Branches come from refs/remotes/origin and tags from refs/tags, and a 7-64 character hex string must be a commit that a remote branch contains. | Sources: team-ref.ts:37, 39-42, 46-52, 55-70, 72

Q2: `contribute-check.ts` exports `sanitizeSessionId`, which replaces every character outside [a-zA-Z0-9._-] with an underscore so a session id is safe as a filename. | Sources: contribute-check.ts:76-77

Q3: `tool-registry.ts` exports `homeVariables`, which returns the env variable names that move a tool's home, mapped from the tool's Home.moves.by entries. An env move gives its own name, and kinds such as qoder-home or xdg give several names, and with no moves the list is empty. | Sources: tool-registry.ts:129, 132-135, 141

Q4: `agent-skills.ts` exports `scanInstalledAgents`, which detects the installed agents, builds the classification context once, and returns one AgentSkillsView per installed agent. Agents that are not installed are dropped and so appear in no output. | Sources: agent-skills.ts:218-232, 222-223, 227

Q5: Two modules outside team-ref.ts call teamRefBlocker: pull.ts at line 3968 and benchmark/trial.ts at line 125. | Sources: pull.ts:3968, benchmark/trial.ts:125

Q6: Only hook-handlers.ts calls seedProjectAgentRoot outside its own file, dynamically importing it and calling it with the tool and cwd. | Sources: hook-handlers.ts:142-143

Q7: isSafeProjectId refuses any id with a character outside letters, digits, '.', '_' and '-', and refuses exactly '.' and '..'. For "billing.v2" it returns true, because the id matches the allowlist and is neither '.' nor '..'. | Sources: projects.ts:43, 45-47

Q8: REMINDER_RECORD_DAYS is defined at contribute-check.ts:205 and holds 30, the number of days a swept session's reminder record is kept. The sweep deletes swept records whose mtime is older than SWEPT_RECORD_MS, which is this value converted to milliseconds. | Sources: contribute-check.ts:205-206, 297

Q9: readContributeState returns defaultState(), which is { contributed: false } with no other fields. A missing state file falls through to a read of the swept record, and when that is also absent the function returns the default. | Sources: contribute-check.ts:146-155, 136-140

Q10: It returns null. loadProjectsManifest reads manifest/projects.yaml, and when that read comes back null it returns null, so a team without projects.yaml has no projects. An unreadable or empty file throws instead, as the comment says. | Sources: projects.ts:147, 148-149, 150, 152-154

Q11: The code does not settle this. contributeCheckForSession reads every event with readEvents and filters by session id, but no timing or per-event cost appears in these files, so the duration depends on readEvents and the machine, which the code does not show. | Sources: contribute-check.ts:8, 719-720

Q12: The code does not settle this. importFromRepoList defaults concurrency to 3 and passes it to ImportFromRepo.start, but clone speed depends on the network link, which these files do not show. | Sources: import-from-repo-list.ts:62, 107

Key notes (writer's key errors, which do not change a grade): the Q3 key says `xdg` gives several names, but the code gives one (`XDG_CONFIG_HOME`, `src/tool-registry.ts:140-141`). The Q12 key cites `import-from-repo-list.ts`; the file is `src/import-repo-list.ts`.
