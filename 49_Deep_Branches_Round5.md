# 49. Deep Branches, Round 5
<!-- search-anchor: Deep Branches, Round 5, src/deep-enrich.ts, src/pull.ts, src/types.ts, src/env-resolution.ts, src/doctor.ts, src/git-hook.ts, src/env-listing.ts, src/recall.ts, src/index.ts, progress.json, teamai-recall, dataHome, dryRun, saveProgress, resolveTeamEnv, maskEnvValue, secretState, removeRecallAgentAndRule, removeRecallArtifacts, isRecallEnabled, recallEnabled, LEGACY_RECALL_SKILL_NAMES -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: secret display in env list, learnings publish after dry run, recall-off cleanup, hooksPath doctor advice, recall state file, progress file writer |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code base: teamai-cli at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f` (checked with `git rev-parse HEAD`).
All paths below are relative to the repository root. Every `file:line` was read in this pass. Read-only: nothing was run that writes to `~/.teamai`, the team repo, or the repository.

Each section states the rule, the path the code takes, the result, the citations, and a "Not verified" note where the trace stops.

---

## 1. Secret values in `teamai env list` (state-only display)

**Rule.** `teamai env list` never prints a declared secret's value. A declared secret is shown as its name, a state label, and its origin. Value masking applies only to env variables. The `--reveal` option changes variable lines only.

**Path.**

1. `envList` reads the flags and resolves the scope's env with `resolveTeamEnv` (`src/env-commands.ts:34-39`, `src/env-resolution.ts:117-121`).
2. `resolveTeamEnv` reads the team and machine value stores only when there are declared keys or plain variables (`src/env-resolution.ts:132-133`). It resolves each declared key to a source label and a value in memory (`src/env-resolution.ts:314-345`). The source is `team` (`:332`, `:336`), `global` (`:333`, `:337`), or `environment` (`:338`). Unreadable stores return `store-unreadable` (`:327`, `:329`). With `inheritUserScope: true` on a project scope, the user scope's variables are also inherited, except keys the project declares or that are user secrets (`src/env-resolution.ts:143-167`).
3. `envListing` builds the display lines (`src/env-listing.ts:36-37`). Declared secret keys are removed from the variable section (`src/env-listing.ts:56`, `:61`).
4. Variable lines print the value through `maskEnvValue` unless `reveal` is set (`src/env-listing.ts:99`). `maskEnvValue` keeps the first two characters and replaces the rest with `****` (`src/resources/env.ts:147-151`).
5. Secret lines print the name, the state, and the origin (`src/env-listing.ts:110-119`). The state comes from `secretState` (`src/env-listing.ts:115`). The state line has no `reveal` branch, so a secret's value never reaches the output. `verbose` adds only the description and the URL (`src/env-listing.ts:117-118`, detail gate at `:64`).
6. `secretState` returns the source label, or `missing` or `unreadable` (`src/env-resolution.ts:420-422`). The type is at `src/env-resolution.ts:35`.

**Stored value (path pattern only).**

- Team values: `<home>/.teamai/secrets/teams/<sha256-hex>.json`. The name is the digest of the configured team repo identity (`src/secret-store.ts:63-72`, path join at `:71`).
- Machine values: `<home>/.teamai/secrets/machine.json` (`src/secret-store.ts:145-147`).
- `<home>` is `~/.teamai` through `getTeamaiHomeDir` (`src/types.ts:1975-1976`).
- An entry is either a literal `value` or an `env` reference that is read at use time (`src/secret-store.ts:31-34`, `storedSecretValue` at `:247-251`).
- Files are written with mode 0600 (`src/secret-store.ts:196-197`).

**Result.** The listing shows a state such as `team`, `global`, `environment`, `missing`, or `unreadable`, plus the origin. It never shows a secret's value.

**Not verified.**
- `reportMissingSecrets` (called at `src/env-commands.ts:68`) logs each `missing-secret` advisory as a warning (`src/env-advisories.ts:109-113`). Searched: the function name only.
- The member's own value is the `environment` source in `member(key)` (`src/env-resolution.ts:338`); this note does not read the rest of `memberEnvironment`.ad. Searched: none.
- Redaction of values written to files (`collectTeamSecrets`, `src/env-resolution.ts:377-381`) is a separate path and was only noted.

---

## 2. Dry-run to queued-learning publish hand-off

**Rule.** Pull hands queued learnings to the publisher at one call. That call is not gated on `dryRun`. In a dry run the publisher lists the queue and reports a count, and it returns before any publish step.

**Call and condition.**

- `src/pull.ts:1996`: the call runs only when `!options.inline`. Inline runs (the new-worktree hook) leave publishing to the detached pull that follows.
- `src/pull.ts:1997`: `publishQueuedLearnings(localConfig, localConfig.username, { holdsSyncLock: true, dryRun: options.dryRun })`.
- The comment at `src/pull.ts:1990-1995` gives the reasons: publishing runs here so that contribute's "the next pull will retry" holds in every mode, pull already holds the partition sync lock, and the lock is not reentrant. It must never block the pull.

**Publisher behavior in a dry run** (`src/utils/learnings-publish.ts`).

- `:78-79`: with `holdsSyncLock`, no lock is taken, and `locked` is true.
- `:82`: `publishUnderSyncLock(..., options.dryRun === true)`.
- `:96`: the queue import is skipped (`locked && !dryRun`).
- `:98-101`: the pending-queue listing is called with `dryRun`. The comment says a dry run must not create the empty `locks/` directory.
- `:103-117`: the `busy` and `changed` listing outcomes return without publishing, whatever the mode.
- `:126-131`: recorded maintenance is not published in a dry run.
- `:135-137`: an empty queue returns `{ published: [], remaining: 0 }`.
- `:139`: in a dry run the function returns `{ published: [], remaining: queued.length }`. It does not reach the publish steps that follow.

**Result in pull.**

- `src/pull.ts:1999-2000`: a dry run logs `[dry-run] Would publish N queued learning(s)` when `remaining > 0`.
- `src/pull.ts:2001-2002`: the success message is printed only outside a dry run.
- `src/pull.ts:2005-2014`: the "written locally but not published" warning is printed only outside a dry run.
- `src/pull.ts:2015-2017`: any error is caught and logged at debug level only.

**Not verified.**
- The code after `src/utils/learnings-publish.ts:140` (the commit and push steps) was not read. The claim that a dry run publishes nothing rests on the early return at `:139`.
- `listPendingForInstall` (`src/utils/pending-learnings.ts:206-217`) runs under `withQueueLock` and returns `changed` when the install changed. Whether it writes anything in a dry run is taken from the comment at `src/utils/learnings-publish.ts:98-100`. Searched: the call site at `:101` only.

---

## 3. Recall-off cleanup in pull

**Rule.** When recall is off, pull removes the `teamai-recall` rule and agent that an earlier pull wrote. It does this through the helper that `recall disable` also uses. Pull does not run the rest of `recall disable`.

**Helper reuse.**

- `src/pull.ts:1021-1025` documents the cleanup. The comment says it removes the rule and agent "as `recall disable` does".
- `src/pull.ts:1026-1037` defines `removeRecallFilesQuietly`. It returns at `:1027` when `dryRun` is set. It dynamically imports `removeRecallAgentAndRule` at `:1030-1031`, logs the count at `:1033`, and swallows errors at `:1035`.
- `src/recall-toggle.ts:22-29` documents that the helper is shared by `recall disable` and by a pull that finds recall off.
- `src/recall-toggle.ts:30-75` is `removeRecallAgentAndRule`. It loops over tools (`:34`), removes `teamai-recall` rule files, including the `.md` copy (`:36-51`), and removes `teamai-recall` agent files (`:54-71`). Both skip a copy the repo tracks (`keepsTrackedCopy`, `:46` and `:65`). It returns the count (`:74`).

**Call sites in pull.**

1. `src/pull.ts:2398-2409`, the "Already synced" fast path: `skipRecall = !isRecallEnabled(...)` (`:2398`), then `if (skipRecall) await removeRecallFilesQuietly(freshConfig, localConfig, scopeLabel);` (`:2409`). This call passes no `dryRun`. It sits inside the block that opens at `src/pull.ts:2324` with `if (!options.force && !options.dryRun && !submodulesChanged)`, and that block closes at `src/pull.ts:2513`. So the fast-path call is not reached in a dry run.
2. `src/pull.ts:3130`, the full sync: `if (!isRecallEnabled(localConfig, freshConfig)) await removeRecallFilesQuietly(freshConfig, localConfig, scopeLabel, dryRun);`. In a dry run the helper returns at `:1027`.

**Difference from `recall disable`.**

- `recallDisable` (`src/recall-toggle.ts:146-162`) sets `recallEnabled: false` (`:155-156`), resets the full-sync marker (`awaitFullSync`, `:157`, `:169-177`, with `lastPullRev = null` at `:172`), and then calls `removeRecallArtifacts` (`:159`).
- `removeRecallArtifacts` (`:77-96`) calls the same helper (`:78`), prunes the legacy recall skill (`:80-92`, the call at `:90`), and removes the recall instruction block with `writeRecallBlock(null)` (`:95`).
- Pull's cleanup does only the helper. The recall instruction block is handled by pull's instruction delivery. There, `recall` and `directRecall` are set to `null` when recall is off (`src/pull.ts:3495-3499`).

**Condition.** `isRecallEnabled` (`src/types.ts:318-327`) returns false when `TEAMAI_RECALL_DISABLED=1` (`:321-322`). Otherwise it uses the member's `recallEnabled` (`:327`), and otherwise the team's `sharing.recall.enabled`.

**Result.** With recall off, each pull that runs the sync or the fast path removes the `teamai-recall` rule and agent files, except copies the repo tracks. It logs `Removed the teamai-recall agent and rule: recall is off.` when it removes any.

**Not verified.**
- Pull reaches the legacy builtin skills through `pruneLegacyBuiltinSkills` (`src/builtin-skills.ts:390`), which uses its default name set (`:127`), not `LEGACY_RECALL_SKILL_NAMES` (that set is used only by the recall toggle, `src/recall-toggle.ts:90`). Whether pull reaches the recall set through another pather path. Searched: `grep pruneLegacyBuiltinSkills` and `LEGACY_RECALL_SKILL_NAMES` in `src/`. The only other call is `src/builtin-skills.ts:390`, which was not read.

---

## 4. `core.hooksPath` advice in doctor

**Rule.** The `core.hooksPath` advice appears only when all of these hold: the check runs in `doctor` (not pull), the scope is a project with a project root, the git version is older than 2.54, and `core.hooksPath` is set in the repository.

**Path.**

- `src/doctor.ts:1045-1046`: `buildGitHookChecks` runs only for project scope with a project root. It is called from `src/doctor.ts:981`.
- `src/doctor.ts:1049`: `gitHookStatus` runs only when `stage === 'doctor'`.
- `src/doctor.ts:1055-1064`: a hook row is added when the status is installed, or when the reason is not `not-a-repository`. The fix text is `describeMissingGitHook(status)` (`:1062`).
- `src/git-hook.ts:139-151` (`gitHookStatus`): the git version is read (`:141`). On git older than 2.54, `scriptsToWrite` runs (`:145-146`). It returns `reason: 'hooks-path'` (`:148`) when `core.hooksPath` is set (`src/git-hook.ts:260`).
- The version threshold is `MIN_GIT = [2, 54]` (`src/git-hook.ts:43`), compared in `supportsConfigHooks` (`src/git-hook.ts:395-401`).
- On git 2.54 or later, the config-hook path (`src/git-hook.ts:153-174`) does not check `core.hooksPath`. The `hooks-path` reason is therefore never returned there.

**Advice text.** `describeMissingGitHook` for `hooks-path` (`src/git-hook.ts:198-213`):

- The `where` phrase is `core.hooksPath is set, so teamai leaves the hook manager's files alone` (`:200-201`).
- The `owner` phrase is `your hook manager defines` (`:204`).
- The full text is: `{git version, or "This git"} has no config-based hooks (Git 2.54 or later) and {where}: new worktrees and git pull get the team's resources only at the next session. Either: 1. Upgrade Git to 2.54 or later, then run teamai pull. 2. If the team agrees to commit it, run this line from the post-checkout hook {owner}, {guarded line}, and this one from the post-merge hook, {guarded line}, and this one from the post-rewrite hook, {guarded line}; wrap each in sh -c '...' when the hook config is not a shell script. All do nothing on a machine without teamai.` (`:206-213`).
- The guarded line is `command -v teamai >/dev/null 2>&1 && teamai hook-dispatch <event> --tool <tool> "$@" >/dev/null 2>&1 || true` (`src/git-hook.ts:61-62`).

**Result.** Doctor shows the check `Git hook syncs new worktrees and git pull` as failed, with the advice above as its fix.

**Not verified.**
- `src/__tests__/git-hook.test.ts:325-337` was not read.
- `buildChecks` defaults to stage `doctor` (`src/doctor.ts:857`), and `doctor` calls it with that default (`src/doctor.ts:1250`). `pull` calls it with stage `pull` (`src/pull.ts:4722`). Searched: `grep buildGitHookChecks src/doctor.ts`, which finds only the call at `src/doctor.ts:981`.

---

## 5. Recall per-scope state file

**Interpretation.** The repository holds several recall state files. The per-scope one is the votes file. `src/recall.ts:284-285` names it as `getVotesDir(config)/<user>.yaml`, "local, per scope". The other candidates are listed at the end of this section and are not the answer.

**Path pattern.**

- Project and workspace scope: `<dataHome>/votes/<username>.yaml`. `getVotesDir` returns `path.join(dataHome, 'votes')` when `dataHome` is not the teamai home (`src/types.ts:2925-2931`, the join at `:2929`).
- User scope (`dataHome` equal to `~/.teamai`): `~/.teamai/user-votes/<username>.yaml`, from `getUserVotesDir` (`src/types.ts:2914-2915`) and the fallback at `:2931`.
- The file name is built at `src/recall.ts:849` as `path.join(votesDir, `${config.username}.yaml`)`.

**What it stores.** A `UserVotesV2` document (`src/types.ts:2879-2884`). Its `votes` table is keyed by doc id. Each entry has `recalled_count`, `upvoted_count`, and `last_recalled_at`, with optional `last_upvoted_at`, `judge_upvoted_count`, `judged_count`, and `recalled_session_count` (`src/types.ts:2788-2797`). The document also has `deltas` and an `upvotedSessions` ledger (`src/types.ts:2880-2884`).

**Writer.** `autoUpvote` (`src/recall.ts:840-861`) increments recall counts through `incrementRecalled` (`src/votes.ts:242-256`) under a per-file lock. When the lock is busy it logs `votes file busy` and skips (`src/recall.ts:858-861`).

**Reader.** `readUserVotes` (`src/votes.ts:203-205`) parses without writing, as the comment at `:199-202` states. It is called by `durableCredits` (`src/recall-adoption.ts:306-308`), which reads the credits a session already holds. `src/recall-adoption.ts:460-461` and `:741` build the same path for writes.

**Other recall state files (not the per-scope one).**

- Per-session cache: `<session state dir>/<sid>-recall-cache.json` (`src/recall-quality.ts:46`, header at `src/recall.ts:277`).
- Run log: `<dataHome>/dashboard/recall.jsonl` (`src/recall.ts:281`, `src/recall-log.ts:175`).
- Member override: `recallEnabled` in the local config (`src/types.ts:942`), read by `isRecallEnabled` (`src/types.ts:318-327`).

**Not verified.**
- `getDataHome` (`src/types.ts:3876-3884`) returns `dataHome` when it is set, else `getTeamaiHome(scope, projectRoot)`, so `dataHome` is resolved per scope scope is not traced. Searched: its definition line only, by grep.
- The schema fields after `upvotedSessions` (`src/types.ts:2884` onward) were not read.
- The callers of `durableCredits` at `src/recall-adoption.ts:463`, `:543`, and `:567` were seen only in grep output.

---

## 6. Sole writer of `progress.json` (wiki progress)

**Rule (code).** Only `saveProgress` writes the CLI's `_review/progress.json`. The module says so (`src/deep-enrich.ts:15`). Within `src/` and `scripts/`, no other production code writes that file name. Tests write fixtures with it (`src/__tests__/codebase-deep-enrich.test.ts:459`, `src/__tests__/import-codebase.test.ts:141`).

**Path.** `<wikiRoot>/evidence/code/<project>/_review/progress.json`. Built by `evidenceDirOf` (`src/deep-enrich.ts:1106-1108`) and `progressPath` (`src/deep-enrich.ts:177-182`).

**Writer.** `saveProgress` (`src/deep-enrich.ts:206-209`). It stamps `updatedAt` and calls `writeGeneratedFile` (`src/deep-enrich.ts:122-129`, which writes a temp file and renames it) with `PROGRESS_FILENAME` (`src/deep-enrich.ts:208`).

**Reader.** `loadProgress` (`src/deep-enrich.ts:184-204`). It parses with `ProgressStateSchema` (`src/deep-enrich.ts:16-23`). It returns the file's state only when the project matches (`:189-191`). Otherwise it returns a fresh `pending` state (`:196-203`).

**Callers of `saveProgress`.**

| Step | Line | Purpose |
| --- | --- | --- |
| `plan` (`src/deep-enrich.ts:1147`) | `:1188` | reset after a stale progress is found |
| `plan` | `:1207` | phase `components` or `architecture` |
| `graph` (`src/deep-enrich.ts:1235`) | `:1242` | phase `graph` |
| `graph` | `:1245` | phase `ai-graph` |
| `finish` (`src/deep-enrich.ts:1260`) | `:1276` | phase `index-enhance` |
| `finish` | `:1285` | phase `done`, `components`, or `architecture` |

`write` (`src/deep-enrich.ts:1216-1232`) does not save progress.

**Entry points.** The `DeepEnrich` object exports `plan`, `write`, `graph`, `finish`, and `publish` (`src/deep-enrich.ts:1337`). The CLI verbs call them:

- `deep-enrich-plan`: `src/index.ts:1986`, calls `DeepEnrich.plan` at `:1998`.
- `deep-enrich-write`: `src/index.ts:2010`, calls `DeepEnrich.write` at `:2034` (seen in grep output only).
- `deep-enrich-graph`: `src/index.ts:2039`, calls `DeepEnrich.graph` at `:2051`.
- `deep-enrich-finish`: `src/index.ts:2055`, calls `DeepEnrich.finish` at `:2069`.

**Other writes into `_review/`.** `writeQualityReports` creates `_review/` (`src/deep-enrich.ts:865-866`) and writes other files, such as `k3-consistency-check.md` and `k4-quality-report.md` (`src/deep-enrich.ts:874`, `:885`). It does not write `progress.json`.

**Conflict found in the skill data.** The wiki skill describes a different writer of a `progress.json` in the same folder.

- `skill-data/wiki/SKILL.md:48` makes "progress.json maintenance" a main-agent duty.
- `skill-data/wiki/SKILL.md:122` gives the path `<output_dir>/../_review/progress.json`.
- `skill-data/wiki/references/phases/phase0-init.md:111` writes an initial file with `current_phase: "phase0_done"`.
- `skill-data/wiki/references/agents/kb-doc-generator.md:115` merges into `kb_progress.components_done` in that file.

These are agent instructions, not code. Their schema (`version`, `repos`, `current_phase`, `kb_progress`) differs from the CLI schema (`project`, `phase`, `componentsDone`, `componentsPending`, `startedAt`, `updatedAt`). If both wrote the same file, `loadProgress` would read the skill's file as absent and replace it (`src/deep-enrich.ts:189-203`). The code-only rule does not cover these skill instructions.

**Not verified.**
- The skill's `output_dir` is set in its own SKILL file (`skill-data/wiki/SKILL.md`, the `output_dir` example at line 131). Whether it resolves to the CLI's `evidence/code/<project>` folder is outside this note. Searched: `grep output_dir skill-data/wiki/SKILL.md`. The skill's example value is `/absolute/path/to/knowledge` (`skill-data/wiki/SKILL.md:131`), which does not name the CLI path.
- The body of the write verb (`src/index.ts:2010-2036`) was checked only through grep output.
- No lint rule names `progress.json` (grep over `oxlint-plugin-teamai` and `src`). in `oxlint-plugin-teamai/`.
