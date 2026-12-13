# teamai validation questions, run 338

Method: the candidate files were chosen with `random.Random(338).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. The sample matches the file list in the writer prompt, which was checked with the same Python call. The questions were written by a fresh `claude -p` process with read access to `src/` (Read, Grep and Glob) and no knowledge-base access. The answer key was not given to the answering agent.

Runner note: the same runner as runs 335 to 337. The writer prompt is the run 332 template with its file list replaced. The steps were the same: a fresh writer, a split into questions and key, a copy of the knowledge base without `_review/` taken at the start of the run, and a fresh answering `claude -p` process limited to Read, Grep and Glob.

Chosen files: `src/codebase-wiki-lint.ts`, `src/launch-registry.ts`, `src/git-exclude-delivered.ts`, `src/migrate.ts`, `src/openclaw-hooks.ts`, `src/digest.ts`, `src/workflow-drive.ts`, `src/skill-command.ts`. All eight produced questions.

## Questions

1. Which module exports `lintTeamwiki`, and what does it do?
2. Which module exports `applyDeliveredGitExclude`, and what does it do?
3. Which module exports `driveRun`, and what does it do?
4. Which module exports `generateDigest`, and what does it do?
5. Which module calls `deliveredUnion`, other than its own file?
6. Which module calls `maybeMigrate`, other than its own file?
7. Which download URLs does `assertAllowedDownloadHost` refuse, and what does it return for an allowed URL?
8. Where is `SELF_A1_ENTRIES` defined, and what does it hold?
9. What does `installSkillZip` throw when a skill ZIP contains no SKILL.md, and has it changed the target skills directory by then?
10. What does `toolCommandEnv` return for a delivered tool whose recorded home directory no longer exists?
11. How long does `executeSkillCommand` take to install a skill from its `download_url`, and will the download finish within 30 seconds?
12. Once `updateOpenClawPluginConfig` writes the team-hooks plugin into openclaw.json, will OpenClaw load that plugin on its next start?

## Answer key (writer's key; not given to the answering agent)

Q1: `codebase-wiki-lint.ts` exports `lintTeamwiki`. It checks a teamwiki root for `graph-index.json`, the `evidence/code` directory, the `router.md`/`index.md`/`hot.md` navigation files and `source-manifest.json`, and adds a severity-tagged issue for each problem. It computes graph health (nodes, edges, orphans, connectivity), leaves `graphHealth` null when the graph is missing or corrupt, and returns a `WikiLintReport`. | Sources: codebase-wiki-lint.ts:54-58, 72-94, 97-141, 144-153, 156-190, 194-244

Q2: `git-exclude-delivered.ts` exports `applyDeliveredGitExclude`. When `enabled`, it splits the paths by owning repository and syncs teamai's `delivered` and `delivered/<id>` exclude blocks, collecting failures and notices in the outcome. When disabled, it removes those blocks, and `dryRun` writes nothing but logs what it would change. | Sources: git-exclude-delivered.ts:363-366, 370, 386-391, 405-407, 421-427

Q3: `workflow-drive.ts` exports `driveRun`. For an opened definition it runs `runLocalDriver` with the caller's definition. For a named driver it calls `openDriver`, runs the local loop in a `try`, and disposes the driver in `finally`. It returns `{ error }` when the driver fails to open, otherwise the `WorkflowEnvelope`. | Sources: workflow-drive.ts:19-31

Q4: `digest.ts` exports `generateDigest`. It prints the weekly team digest from the reports root, and when there are no team stats it prints "No team usage data available yet." and returns. Otherwise it prints the trend, skill, workflow, session, learning, skill-change, intervention, outcome and token sections. Any thrown error is logged and sets `process.exitCode` to 1. | Sources: digest.ts:495, 514-521, 540-706, 710-713

Q5: Two modules outside `git-exclude-delivered.ts` call `deliveredUnion`: `pull.ts` at lines 4499 and 4615, and `doctor-git-exclude.ts` at line 73. Test files under `__tests__` also call it, but they are not counted. | Sources: pull.ts:4499, pull.ts:4615, doctor-git-exclude.ts:73, git-exclude-delivered.ts:232

Q6: `index.ts` calls `maybeMigrate` at line 182, as `maybeMigrate({ dryRun: !!opts.dryRun })`. Test files also call it, but they are not counted. | Sources: index.ts:182, migrate.ts:578

Q7: It refuses only when `TEAMAI_SKILL_DOWNLOAD_HOSTS` is set to a non-empty comma-separated list. An unparseable URL throws "Invalid download_url", and a URL whose host is not in the list throws "download_url host ... is not in TEAMAI_SKILL_DOWNLOAD_HOSTS allowlist". When the variable is unset or empty every URL is allowed, and an allowed URL makes it return nothing (void) without throwing. | Sources: skill-command.ts:41-47, 49-64

Q8: `SELF_A1_ENTRIES` is a `const` tuple in `migrate.ts` at lines 125-132. It holds six names: `state.json`, `env.local`, `env.sh`, `managed-mcp.json`, `workspaces` and `config.yaml`. These are the class-A1 machine-data entries of a self install's `.teamai/` that `migrateSelfA1` moves to the partition, and `config.yaml` is listed last because `planMigration` keys on it. | Sources: migrate.ts:113-132, 934

Q9: It throws "skill package missing <slug>/SKILL.md ... malformed package" when `resolveSkillPrefix` returns null. That check runs before `remove(destRoot)` and `ensureDir(destRoot)`, so the target skills directory is unchanged. An unreadable ZIP fails earlier at the unzip step with a different error. | Sources: skill-command.ts:110-124, 172-191, 194-195

Q10: It returns `{ kind: 'home_gone', message }` instead of an env when the delivered home is one a record names (`at.recorded`) and `host.existsNow(at.dir)` is false. The message says teamai did not start the tool there and tells the member to point the variable at the right home and re-run `teamai init`, or clear the record. A home that no record names is not blocked: the env is returned with the missing directory. | Sources: launch-registry.ts:178-197, 220-228

Q11: The code does not settle this. `executeSkillCommand` calls `fetch` with no timeout or abort signal and reads the whole body into memory, but the source does not show network speed, server behaviour or typical package size. Whether a download finishes within 30 seconds depends on the runtime environment, which the code does not show. | Sources: skill-command.ts:70-73, 91-97, 259

Q12: The code does not settle this. `updateOpenClawPluginConfig` writes the plugin path into `plugins.load.paths` and its entry into `plugins.entries`, and `teamHookPluginBlocker` lists the settings it expects OpenClaw to honour. Whether OpenClaw's runtime actually loads the plugin on its next start is OpenClaw behaviour the source does not show. | Sources: openclaw-hooks.ts:608-624, 639, 705-757

Key notes: no writer-key errors were found on re-reading. The Q9 key's ordering claim matches the code (the throw at `skill-command.ts:190` comes before `remove(destRoot)` at `:195`). The Q7 key states the allowlist condition that the answer omitted.
