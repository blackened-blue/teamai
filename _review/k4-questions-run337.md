# teamai validation questions, run 337

Method: the candidate files were chosen with `random.Random(337).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. The sample matches the file list in the writer prompt, which was checked with the same Python call. The questions were written by a fresh `claude -p` process with read access to `src/` (Read, Grep and Glob) and no knowledge-base access. The answer key was not given to the answering agent.

Runner note: the same runner as run 335 and run 336. The writer prompt is the run 332 template with its file list replaced. The split script and the answer-prompt head are the rebuilt versions from the session transcript. The steps were the same: a fresh writer, a split into questions and key, a copy of the knowledge base without `_review/` taken after the run 336 fixes, and a fresh answering `claude -p` process.

Chosen files: `src/digest.ts`, `src/opencode-hooks.ts`, `src/workflow-published-runs.ts`, `src/pid-monitor.ts`, `src/import-org.ts`, `src/tags.ts`, `src/agy-hook-io.ts`, `src/packaged-skill-digests.ts`. All eight produced questions.

## Questions

1. Which module exports `buildPluginSource`, and what does it do?
2. Which module exports `importFromOrg`, and what does it do?
3. Which module exports `parseProcessTable`, and what does it do?
4. Which module exports `agyToolsFor`, and what does it do?
5. Which module calls `agyHookPayload`, other than its own file?
6. Which module calls `injectOpencodeHooks`, other than its own file?
7. Which slugs does `assertSafeSlug` refuse, and what does it return for an allowed slug?
8. Where is `pathLookups` defined, and what does it hold?
9. When `tagsList` finds no usable tags.yaml, what does it report and does it set the exit code, for a missing file versus a file that exists but cannot be read?
10. What does `readSnapshot` return for a run whose snapshot file is absent, and what does it return for one whose snapshot fails `parseSnapshot`?
11. How long does the `ps -A` query in `queryPsProcessTable` take on a busy macOS machine, and does it finish within its two-second timeout?
12. How long does `getRecentSkillChanges` take on a team repo with 10,000 commits, and does it finish in under one second?

## Answer key (writer's key; not given to the answering agent)

Q1: `opencode-hooks.ts` exports `buildPluginSource`, which returns the source text of teamai's generated OpenCode plugin as a string. It throws `Cannot resolve the teamai CLI entry` when the entry is falsy, and it embeds the Node exec path, the CLI entry, and the team hooks file path as JSON literals in the generated code. | Sources: opencode-hooks.ts:92, opencode-hooks.ts:93, opencode-hooks.ts:110-112

Q2: `import-org.ts` exports `importFromOrg`, which resolves the org input to a provider and org path, lists the org's repos through `provider.listOrgRepos`, and filters them by archived status and include/exclude patterns. It writes the surviving repos to `.teamai/repo-whitelist.draft.yaml` and, unless `skipImport` is set, runs `importFromRepoList` on that draft. | Sources: import-org.ts:24, import-org.ts:157, import-org.ts:163, import-org.ts:177, import-org.ts:185, import-org.ts:212-226, import-org.ts:229-242

Q3: `pid-monitor.ts` exports `parseProcessTable`, which parses `<pid> <ppid> <name>` rows from ps or PowerShell output into a Map keyed by pid. The name is the last column and may contain spaces, and lines that do not match the regex are skipped. It is exported so the Windows parsing path can be tested on a POSIX CI job, since CI has no Windows runner. | Sources: pid-monitor.ts:36-39, pid-monitor.ts:40-51, pid-monitor.ts:44, pid-monitor.ts:46, pid-monitor.ts:47

Q4: `agy-hook-io.ts` exports `agyToolsFor`, which maps an agent's Claude Code tool list to agy's tool names. The list is parsed by `AgentToolListSchema`, which accepts an array or one comma-separated string and yields an empty list otherwise. Names are looked up in `CLAUDE_TOOL`, unmapped tools are dropped, and duplicates are removed with a Set. | Sources: agy-hook-io.ts:27-40, agy-hook-io.ts:43-46, agy-hook-io.ts:53-59

Q5: The only caller outside agy-hook-io.ts is hook-dispatch-cli.ts, which at line 519 calls `agy.agyHookPayload(event, parsed)` and uses the result as the stdin payload when agy is set. The function itself is defined at agy-hook-io.ts:92. | Sources: hook-dispatch-cli.ts:519, agy-hook-io.ts:92

Q6: The only caller outside opencode-hooks.ts is hooks.ts, which dynamically imports `injectOpencodeHooks` at line 3855 and calls `injectOpencodeHooks(home, 'user')` at line 3868. The function is defined at opencode-hooks.ts:480. | Sources: hooks.ts:3855, hooks.ts:3868, opencode-hooks.ts:480

Q7: `assertSafeSlug` refuses a slug that is empty, contains `/`, `\`, or `..`, or is an absolute path, and throws `Invalid agent-hook slug: <slug>`. For an allowed slug it returns nothing (its declared return type is void), and `removeOpencodeAgentHook` then continues to build the file path. | Sources: opencode-hooks.ts:548-552, opencode-hooks.ts:560

Q8: `pathLookups` is a module-level Map declared at workflow-published-runs.ts:220. It is keyed by the launch target's name and holds `{ isFound, at }` for each PATH lookup, and `isOnPath` reuses an entry for `PATH_LOOKUP_MS` (60,000 ms) before looking up again. | Sources: workflow-published-runs.ts:219, workflow-published-runs.ts:220, workflow-published-runs.ts:226-234

Q9: For a missing tags.yaml, `tagsList` logs "No tags.yaml found in team repo. Tags are not configured yet." and returns without setting `process.exitCode`. For a tags.yaml that exists but does not parse, it logs an error saying the file could not be read, sets `process.exitCode = 1`, and returns. | Sources: tags.ts:55, tags.ts:63-66, tags.ts:70-72

Q10: `readSnapshot` returns undefined in both cases. For an absent file, the `.catch` yields undefined and the function returns undefined at line 151. When `parseSnapshot` fails, it logs a debug line naming the run and the error, then returns undefined at line 157. | Sources: workflow-published-runs.ts:148-157, workflow-published-runs.ts:149, workflow-published-runs.ts:151, workflow-published-runs.ts:154-157

Q11: The code does not settle it. The source sets a 2000 ms timeout on the `ps -A` call and returns undefined on any failure, but it contains no measured duration for ps on any machine. | Sources: pid-monitor.ts:86-98, pid-monitor.ts:90, pid-monitor.ts:96-98

Q12: The code does not settle it. `getRecentSkillChanges` runs up to two `git log` calls limited by `--since=7 days ago`, but the source gives no commit count, timing, or cost bound. | Sources: digest.ts:132, digest.ts:142-146, digest.ts:172-176

Key notes: no writer-key errors were found in this round. The Q4 key states that `AgentToolListSchema` yields an empty list for other input, which matches the code (`.catch([])`, `src/agy-hook-io.ts:46`).
