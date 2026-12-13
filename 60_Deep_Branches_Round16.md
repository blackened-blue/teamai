# Deep branches, round 16
<!-- search-anchor: Deep branches, round 16, src/config.ts, src/push.ts, src/workflow/limits.ts, teamai.yaml, src/init.ts, src/resources/docs.ts, src/utils/reports-branch.ts, src/workflow/cache.ts, src/pull.ts, src/types.ts, dryRun, parseYaml, throwTeamConfigMissingOrInvalid, autoDetectInit, withKnowledgeWorktree, getUserHome, runDeadline, for_each, end_turn, maybeMigrate, pullRepo, dropUnsettled -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Four branches: which timeout a workflow run or step obeys, whether a dry-run writes anything, the user-scope docs default, and how an empty `teamai.yaml` is handled |
| **Architecture layer** | As in the module detail documents for `workflow`, `push`, `init` and `config` |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Lock behaviour under dry run, stated in item 2 |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |

Code: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f. Read and grep only. Paths are relative to the repository root unless shown as absolute. Every `file:line` below was opened with a read in this round. Where a line was only matched by grep and not opened, the claim names the search.

Items: 1 run and workflow timeout rule, 2 dry-run side effects of push and sync, 3 user-scope default for docs, 4 empty `teamai.yaml` treated as absent.

## 1. The run and workflow timeout rule

**Rule.** The run deadline and the step deadline are two separate limits. Neither overrides the other. Each one takes the shortest of the values that apply to it.

- **Run deadline.** `runDeadline` takes the minimum of the workflow's own `timeout` (`run.definition.timeout`) and the `--timeout` given to `workflow start` (`run.timeout`), counted from `limitsFrom(run, topScope(run)).at`. The code is `src/workflow/limits.ts:156-161`: `const limits = [run.definition.timeout, run.timeout]` (line 158), then `Math.min(...limits)` (line 160). The doc comment at `src/workflow/limits.ts:153-154` says the same: "the shorter of its workflow's `timeout` and `workflow start --timeout`".
- **Run deadline while `finally` steps run.** If `run.finalizing` is set, `runDeadline` returns `run.finalizing.until` instead (`src/workflow/limits.ts:157`).
- **Step deadline.** `ownDeadline` takes the minimum of two values (`src/workflow/limits.ts:32-37`):
  - `step.timeout`, unless the instance is a `for_each` item or the step has `on_limit: end_turn` (`src/workflow/limits.ts:36`, the `item || step.onLimit === 'end_turn'` test).
  - The timeout of the workflow file the step runs, `runs.timeout`, when `isWorkflowFile(runs)` holds (`src/workflow/limits.ts:35`).
  - The doc comment at `src/workflow/limits.ts:27-31` says a `for_each` step's `timeout` bounds the whole fan-out for its own instance only, and that under `on_limit: end_turn` the step's `timeout` is not a deadline.

**Where each value comes from.**
- The workflow's `timeout` is parsed from the root of the workflow file (`src/workflow/parse.ts:338-339`).
- `workflow start --timeout` becomes `input.timeout`, which the engine stores as the run's `timeout` (`src/workflow/engine.ts:1624`). The state field is documented at `src/workflow/types.ts:513`.

**Which deadline fires first.** `expire` (`src/workflow/limits.ts:179-186`) checks the run deadline first. If it has passed, every step is stopped and the run fails with `timeout`. Only if the run deadline has not passed does it check each step. A step whose deadline has passed fails with `timeout`, and a running step is cancelled along with the steps under it (`src/workflow/limits.ts:189-197`). The comment at `src/workflow/limits.ts:189` says that outer deadlines apply first.

**Lease deadline.** `leaseDeadline` returns the earliest of: the lease's own expiry, the run deadline, and the `expiresAt` of each running step the lease sits under (`src/workflow/limits.ts:163-171`).

**Condition summary.**
- A run with neither a workflow `timeout` nor `--timeout` has no run deadline (`src/workflow/limits.ts:160`, the `limits.length === 0` branch).
- A step with no `timeout` and no workflow-file timeout has no step deadline (`src/workflow/limits.ts:38`, the `limits.length > 0` test).

**Not verified.**
- The `on_limit: end_turn` path takes its limits from `turnLimits` (`src/workflow/limits.ts:261-279`). The step's own `timeout`, `max_turns` and `budget` apply only under `end_turn`, each lowered to what its allowances have left. The statements above about `end_turn` rest on line 36 and the comment at lines 27-31, and on this function.
- `parseTimeout` (`src/workflow/parse.ts:1956-1963`) reads the scalar with `durationMs` (`src/utils/duration.ts:5-10`): a whole number followed by `ms`, `s`, `m`, `h` or `d`, with a positive safe-integer result. Anything else is a diagnostic.
- No run was started, so the runtime order of the two deadlines was checked by reading code only.

## 2. The sync dry-run side effects

**Result.** A dry run creates no branch, makes no commit, and pushes nothing. It does perform some writes or reads that a reader would not expect. Those are listed below. The lock is read only under dry run.

**Entry point.** `push()` reads the local config with `autoDetectInit(..., { dryRun: options.dryRun })` (`src/push.ts:1287`). The migration entry point `maybeMigrate`, when called with `dryRun`, previews the plan and skips `settleOrphanQueue` (`src/migrate.ts:578-583`, the `if (!opts.dryRun)` test on line 583). Whether `autoDetectInit` reaches `maybeMigrate` was not traced.

**Lock.** `acquireLock` under dry run returns whether the lock is free and does not take it (`src/update.ts:746`, `if (options.dryRun) return (await lockState(...)) !== 'live'`). It is called with `dryRun` at `src/push.ts:1364` (self mode) and `src/push.ts:1433` (other modes).

**Self mode (`repo.kind === 'self'`).**
- The gitignore self-heal is skipped under dry run (`src/push.ts:1380`, `if (!options.dryRun)`, with the comment at lines 1374-1379 explaining why).
- The knowledge worktree is still created. `push.ts:1398` calls `withKnowledgeWorktree` with no dry-run check.
- `withKnowledgeWorktree` runs `git fetch` of the default branch (`src/utils/reports-branch.ts:367`), creates a detached worktree (`src/utils/reports-branch.ts:378`, and the fallback at `:383`), and removes it in `finally` (`src/utils/reports-branch.ts:395`). The worktree is detached, so no branch is created.
- The fetch writes remote-tracking refs and, outside self mode, `FETCH_HEAD`. This follows from git's fetch semantics and was not run.

**Non-self modes (git and http).**
- The block that refreshes the team clone is not gated on `dryRun`. It starts at `src/push.ts:1764` (`if (!selfMode)`) and calls `resetToCleanMaster` (`src/push.ts:1864`) and `pullRepo` (`src/push.ts:1865`). `pullRepo` runs `git pull --ff-only` (`src/utils/git.ts:819-825`). A dry run therefore fast-forwards the team clone and resets its working tree. It does not create a branch or a commit.

**Validation step.** `validateWorkflows(localConfig, dryRun)` calls `syncTeamDefinitions` with `dryRun` (`src/push.ts:1216-1219`). The sync writes nothing when `dryRun` is set:
- Scorer cache: `src/scorers/cache.ts:350` skips the override write, and `src/scorers/cache.ts:395` skips `dropUnsettled` and the override removal.
- Workflow cache: `src/workflow/cache.ts:548` skips the rewrite of a cache entry without a team revision, `src/workflow/cache.ts:578` skips the conflict entry write, `src/workflow/cache.ts:607` skips the per-file write, and `src/workflow/cache.ts:628` skips `dropUnsettled`.
- Suite cache: `src/benchmark/suite-cache.ts:313` skips the cache write, and `src/benchmark/suite-cache.ts:328` returns before the removal pass.
- The team sync passes `dryRun` through to the workflow sync (`src/scorers/team-sync.ts:122`).

**Where the dry run exits.**
- Resource push: `src/push.ts:2837-2848`. The dry run exits after placement, before `pushGroup` (defined at `src/push.ts:996`, called at `src/push.ts:2923`), so no branch name is generated (`unusedBranchName` is called inside `pushGroup`, `src/push.ts:1071`).
- Team-config-only push: `src/push.ts:3057-3058` exits before `unusedBranchName` (`src/push.ts:3064`) and before `pushRepoBranch` (`src/push.ts:3073`).

**Pull dry run.** `pull` runs `syncTeamDefinitions(localConfig, { dryRun, scopeLabel })` (`src/pull.ts:3745-3746`) and returns when `dryRun` is set (`src/pull.ts:3748`).

**Not verified.**
- The git-mode reset in `pushCore` (`src/push.ts:1864`) runs before the pending edits are put back. Member edits come back in a `finally` (`:1888-1890`), so they survive. Nothing between `pushCore` (`:1704`) and the reset tests `options.dryRun`, so a `--dry-run` push also resets the team clone. `DRY_RUN_PREVIEW` lists `push` as honoring the flag (`src/dry-run-guard.ts:16`).
- `withKnowledgeWorktree` (`src/utils/reports-branch.ts`) runs its callback in a temporary worktree and removes it in a `finally`: `git worktree remove --force`, falling back to deleting the directory and pruning (`:393-400`). A failing callback, such as the one at `src/push.ts:1398`, still leaves no worktree behind.

## 3. The user-scope default for docs

**Rule.** A user-scope install that creates a new team writes `sharing.docs.localDir: '~/.teamai/docs'` into the new `teamai.yaml`. A project-scope install writes `./.teamai/docs`.

**Condition and location.**
- The config is written only when the team repo has no `teamai.yaml` (`src/init.ts:2604`, `if (!teamConfig)`, followed by the warning at `src/init.ts:2605`).
- The value is `scope === 'project' ? './.teamai/docs' : '~/.teamai/docs'` (`src/init.ts:2624`). So any scope other than `project` gets the `~/` form.
- `scope` is declared at `src/init.ts:2126`. Its resolution is commented at `src/init.ts:2125`: the default is project, and user scope is chosen only by an explicit `--scope user`.
- The enclosing function is `init` (`src/init.ts:2073`). The self-mode initializer is `initSelfMode` (`src/init.ts:1565`), which writes `./.teamai/docs` regardless of scope (`src/init.ts:1751`).

**Schema default.** If a `teamai.yaml` has no `sharing.docs.localDir`, the schema default is `~/.teamai/docs` (`src/types.ts:135`, `z.string().default('~/.teamai/docs')`, inside a `prefault({})` at `src/types.ts:136`).

**Resolution at pull time.** `resolveDocsDestination` (`src/resources/docs.ts:24`):
- In project scope, a `~/`-prefixed value is resolved against the project root, not HOME (`src/resources/docs.ts:27-28`).
- Otherwise the value goes through `expandHome` (`src/resources/docs.ts:31`). `expandHome` maps a leading `~/` to `getUserHome()` (`packages/shared/src/home.ts:114-115`).
- A relative result is resolved against `resolveBaseDir(localConfig)` (`src/resources/docs.ts:33`).
- `pull` calls it at `src/pull.ts:2693`.

**Result.** For a user-scope install with the default, the docs folder is `$HOME/.teamai/docs`, where `$HOME` is what `getUserHome()` returns. For a project install it is `<project root>/.teamai/docs`.

**Not verified.**
- `init` (`src/init.ts:2073`) reaches the `if (!teamConfig)` branch (`:2604`) whenever the repo has no `teamai.yaml`, for either scope. The user scope is set only by an explicit `--scope user` (`:2125-2127`), so the default install is project scope.
- `getUserHome()` (`packages/shared/src/home.ts:42-44`) returns the install home when one is set, else `memberHome()`, which reads `HOME`, then `USERPROFILE`, then `os.homedir()` (`:62-70`). So the environment does override it.
- That an existing team's `localDir` is used unchanged at pull time: `resolveDocsDestination` (`src/resources/docs.ts:24-34`) returns it as given when it is absolute, or relative to the base directory. A real install was not run to confirm it.

## 4. The empty `teamai.yaml` treated as absent

**Check.** `loadTeamConfig` reads the file with `readFileSafe` (`src/config.ts:310`). `readFileSafe` returns `null` on any read error (`src/utils/fs.ts:198-204`). It returns the file's text otherwise, which is `''` for an empty file, because `readRegularFile` with an encoding returns the decoded string (`packages/shared/src/regular-file.ts:75-79`). The test `if (!content)` (`src/config.ts:312`) therefore treats an empty file as absent, and so it treats an unreadable file as absent too.

**What the loader does.** It logs a debug line, `teamai.yaml not found in repo` (`src/config.ts:313`), and returns `null` (`src/config.ts:315`). Parse and validation errors are caught separately: `parseYaml` (`src/config.ts:319`) and `TeamaiConfigSchema.parse` (`src/config.ts:321`) are inside a `try` whose `catch` logs `Invalid teamai.yaml` (`src/config.ts:323`) and returns `null` (`src/config.ts:325`).

**What the callers do.** Callers cannot tell absence from failure from the return value, so they check the file themselves:
- `requireInit` calls `throwTeamConfigMissingOrInvalid` when the loader returns `null` (`src/config.ts:881`).
- `requireInitForScope` does the same (`src/config.ts:1520`).
- `autoDetectInit` does the same for the project config (`src/config.ts:1545-1547`, the line with `throwTeamConfigMissingOrInvalid(projectConfig.repo.localPath)`).
- `throwTeamConfigMissingOrInvalid` (`src/config.ts:913`) checks `pathExists`. If the file is absent, it throws `TeamConfigNotFoundError` with "Team config (teamai.yaml) not found. Check your repo path." (`src/config.ts:916-917`).
- If the file exists, it reads it again (`src/config.ts:920`). If the content is empty or whitespace, it sets the reason to `it is empty` (`src/config.ts:923`), and it throws a generic error with "could not be read: it is empty" (`src/config.ts:926`).
- `loadTeamConfigIfPresent` returns `null` only when the file is absent (`src/config.ts:936`). Any other failure goes to `throwTeamConfigMissingOrInvalid` (`src/config.ts:938`).

**Result.** The loader treats an empty `teamai.yaml` as absent, but the callers do not. They report it as present and broken, with the message "could not be read: it is empty", and they do not send the member to "Check your repo path". The only absent-file message is for a file that does not exist (`src/config.ts:917`).

**Whitespace-only content.** A file holding only spaces or newlines is not empty for the test at `src/config.ts:312`, so it is parsed. `parseYaml` (`packages/shared/src/yaml.ts:16`) and the schema then decide the outcome. The schema is `z.object` (`src/types.ts:761`), so a `null` document should fail validation and go to the `Invalid teamai.yaml` branch. The callers then report it as `it is empty`, because `content.trim() === ''` (`src/config.ts:923`). `parseYaml` returns null for whitespace, as checked above.

**Contrast.** The local-config reader treats an empty file as unreadable and passes a reason to an `onUnreadable` callback (`src/config.ts:1342-1346`). That is a different file (the member's local config) and was not traced further.

**Not verified.**
- `parseYaml` on whitespace-only input returns null: the document has no contents, so `toJS()` gives null (`packages/shared/src/yaml.ts:16-25`). The schema rejects null, and the load logs `Invalid teamai.yaml` (`src/config.ts:318-326`). Checked with the `yaml` package from the npm cache.
- `requireInit` (`src/config.ts:875`) and `autoDetectInit` (`:1520`, `:1547`) report a missing or invalid team config through `throwTeamConfigMissingOrInvalid` (`:913`). It throws rather than returns, so the command's error boundary prints the message (`src/index.ts:91-97`).
- The generic message at `src/config.ts:926` is built in one place, `throwTeamConfigMissingOrInvalid` (`:913`). Its callers (`:881`, `:938`, `:1520`, `:1547`) all use it, so none formats it differently.

Count for this round: 10 claims (item 1: 2, item 2: 2, item 3: 3, item 4: 4, including the whitespace `parseYaml` claim). Each names what was read or searched.
