# 47. Deep Branches, Round 3
<!-- search-anchor: Deep Branches, Round 3, src/import-local.ts, src/import-iwiki.ts, src/review-branch.ts, src/config.ts, src/import.ts, src/ci/read-rejections.ts, src/hook-handlers.ts, src/workspace-children.ts, src/pull.ts, src/workflow/parse.ts, LearningsImport, autoDetectInit, share-session, post-checkout, watchCheckoutRemoval, pullForScope, TAI_PAT_TOKEN, runShortcut, TOKEN_MISSING, bootstrapSelfMode, readGitHubRejections, rejectedIds -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: GitHub reject reaction, unreadable config handling, review-branch parameters, checkout preparation order, iWiki import inputs, share-learnings steps, and the CLI token check order |
| **Architecture layer** | As in the detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Read-only reference for seven branches of the teamai CLI, traced at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Every citation below was opened with a read in this pass. Paths are relative to the repository root `/Users/blackened-blue/Desktop/codespaces/teamai-cli/`. Items that could not be fully traced say what search was done.

---

## 1. The GitHub reject reaction

**Rule.** On GitHub, a reviewer rejects a suggestion by adding the thumbs-down reaction. The code compares the reaction's API `content` field to the string `"-1"`, which is GitHub's name for the thumbs-down reaction. The header comment says "thumbs-down reaction = reject, no reaction = approve (written by default)".

**Code that reads it.**
- Header comment: `src/ci/read-rejections.ts:5` (GitHub) and `:6` (GitLab).
- Reaction schema, `content` is the raw name, `"+1"`, `"-1"`, `"laugh"` and so on: `src/ci/read-rejections.ts:63-65`.
- Per-comment read: `readGitHubRejections` at `src/ci/read-rejections.ts:82-127`. Pages reactions with `stopWhen: (reaction) => reaction.content === '-1'` at `:114`, then `const hasThumbsDown = reactions.some((r) => r.content === '-1')` at `:117`. A marker with a `-1` goes to `rejectedIds` (`:119-120`), otherwise to `approvedIds` (`:121-122`).
- Entry point: `readRejections` dispatches on provider at `src/ci/read-rejections.ts:274-281` (GitHub branch) and `:289-291` (TGit fallback).
- Decision: `shouldWrite` returns `!rejections.rejectedIds.has(markerId)` at `src/ci/read-rejections.ts:301-302`. It ignores its provider argument (`_provider`).
- Callers: `src/ci/extract-mr.ts:331-338` (marker `learning`, when `--individual` is set and not a dry run) and `src/ci/extract-mr.ts:349-355` (marker `codebase-graph`).

**Related reactions on the other two platforms.**
- GitLab: award emoji name `thumbsdown` or any `thumbsdown_tone*` (`src/ci/read-rejections.ts:25-30`). The check is at `:254-255`.
- TGit: emoji number 8 (the raised index finger), `TGIT_REJECT_EMOJI = 8` at `src/ci/read-rejections.ts:131-132`.

**Result.** The reject reaction on GitHub is the `-1` content. The code does not filter reactions by reviewer identity: `GitHubReactionSchema` (`:63-65`) reads only `content`, so any user's `-1` on the marker comment counts as a rejection.

**Not verified.**
- That the GitHub API's `content: "-1"` is the thumbs-down reaction is external API knowledge, not checked here (no network access in this pass). The repository's own comments at `src/ci/read-rejections.ts:5` and `:65` state the mapping, and the code agrees with them.
- Searched: `grep -rn "thumbs_down|thumbsdown|'-1'|\"-1\"|reaction" src --include='*.ts'`, excluding tests.

---

## 2. The unreadable-config left-out reason

Two surfaces produce a "left out" message for an unreadable config. Both come from the workspace child walk.

**Recorded reason (workspace child).** `src/workspace-children.ts:100-103`: when a child folder's read kind is `unreadable`, the child goes into `leftOut` with reason `` `its teamai config cannot be read (${read.reason})` ``. The `reason` is the first error the config reader reported (`src/workspace-children.ts:517-528`, where `onUnreadable` sets `unreadable ??= error`). `LeftOutChild` is `{ path, reason }` at `src/workspace-children.ts:53-57`.

**Exact text shown to the member.**
- `teamai doctor` (fix text): `src/doctor.ts:1034`, `` `${child.path} is left out: ${child.reason}` `` joined with `; `, followed by the sentence at `:1035-1036`: "Set each one up with this workspace's team repo (`teamai init <team repo>` there) to include it."
- Status line: `src/workspace-children.ts:317-318` gives `Workspace child ${child.path} is left out: ${child.reason}. Set it up with this workspace's team repo to include it.`

**Possible `read.reason` values (from the config reader).**
- File empty or unreadable: `src/config.ts:1342-1344`, `'the file is empty or could not be read'`.
- Parse or schema failure: `src/config.ts:1368-1369`, `describeConfigError(e)`. That function (`src/config.ts:1470-1478`) joins Zod issues as `path: message` with `; `, or uses `(root)` when the path is empty.
- Not `scope: workspace` inside a workspace: `src/config.ts:1358`, `` `it is scope: ${installScopeName(config.scope)}, but a config inside a workspace must be scope: workspace` ``.

**Top-level (non-workspace) form, for contrast.** `findUnreadableProjectConfig` returns `` `${configPath}: ${error}` `` (`src/config.ts:1492-1496`). `describeUnreadableConfig` (`src/config.ts:847-848`) keeps the first line, strips a trailing colon, and appends `BROKEN_CONFIG_ADVICE` (`src/config.ts:840`): "Fix the file, or move it aside and run `teamai init` to write a new one."

**Not verified.**
- I did not trace the other callers of `describeUnreadableConfig` (for example the pull and recall messages) because the question is about the left-out reason.
- Searched: `grep -rn "findUnreadableProjectConfig|describeUnreadableConfig|leftOut" src`, and `grep -rn "is left out|cannot be read|unreadable" src`.

---

## 3. The review-branch module

**Entry point.** `src/review-branch.ts:1785`:

`export async function reviewBranchDir(branch: string, repoDir: string, base: ReviewBase | null = null): Promise<BranchReview>`

The doc comment is at `:1784`: every check, in the reporter's order, and `base` is what the branch is compared with, when known.

**Options and ref.** `ReviewBranchOptions` (`src/review-branch.ts:1912`) is `{ branch, json? }` on top of `GlobalOptions`, and `reviewBranchCmd` (`:1945`) takes it. `resolveBranchRef(repoPath, branch)` (`src/review-branch.ts:1846`) returns `branch` when that ref resolves, else `origin/<branch>`, else `null`.

**Parameters.**
- `branch: string`, the branch name, returned in the result.
- `repoDir: string`, a materialized tree to scan.
- `base: ReviewBase | null`, default `null`. `ReviewBase` is `{ readonly ruleFolders: ReadonlySet<string> }` (`src/review-branch.ts:234-236`). It holds the rule folders at the fork commit.

**How `base` is built.** `reviewBase` at `src/review-branch.ts:1855-1861` finds the merge base of `HEAD` and `ref`. It returns `null` when the two share no commit (`:1858`). Otherwise it lists the rules tree at the fork and keeps each `RULE.md`'s folder with a trailing slash (`:1859-1861`).

**Caller.** `src/review-branch.ts:1966-1971` materializes the ref into a temporary directory, then calls `reviewBranchDir(options.branch, destDir, await reviewBase(repoPath, ref))`. The directory is removed in `finally` (`:1972-1973`).

**Return shape: `BranchReview`** (`src/review-branch.ts:98-104`):
- `branch: string`, line `:99`.
- `ok: boolean`, line `:101`. Documented as false when any `fail` finding exists.
- `counts: Record<FindingLevel, number>`, line `:102`. `FindingLevel` is `'fail' | 'warn' | 'info'` (`:82`).
- `findings: Finding[]`, line `:103`.

The function returns the object literal at `src/review-branch.ts:1828`: `{ branch, ok: counts.fail === 0, counts, findings }`. Counts are tallied at `:1824-1826`.

**Finding shape** (`src/review-branch.ts:88-95`): `level: FindingLevel`, `check: FindingCheck` (`:85`), `message: string` (one English sentence), and optional `path?: string`.

**Check families.** The `findings` array is the concatenation of check functions at `src/review-branch.ts:1804-1821`, starting with `ruleFindings(repoDir, base)` at `:1805`.

**Not verified.**
- I did not trace each check's logic. The question was the signature and the return shape only.

---

## 4. prepareCheckout: steps and order relative to the detached pull

**Definition.** `src/hook-handlers.ts:229-237`. Its doc comment at `:223-228` says: the tool roots, then the team's resources, then `scripts.postDeploy` on its first delivery.

**Steps inside `prepareCheckout`, in order.**
1. Import `createProjectToolRoots` and start creating the roots: `src/hook-handlers.ts:230-231`.
2. Wait for the roots. For `post-checkout` the wait is plain (`:233`). For every other trigger a failure is logged at debug and ignored (`:234`).
3. Run `pull({ silent: true, prepareCheckout: 'once', ...PREPARING_PULL[trigger] })` (`:236`). The trigger options are in `PREPARING_PULL` at `src/hook-handlers.ts:217-221`:
   - `post-checkout`: `inline: true, gitHook: 'post-checkout', gitExcludeAddOnly: true` (`:218`).
   - `session-start`: `sessionStart: true` (`:219`).
   - `tool-use`: `inline: true, localOnly: true` (`:220`).

**Order relative to the detached pull (post-checkout path).** `newWorktreeHandler` at `src/hook-handlers.ts:288-307`:
1. Awaits `prepareCheckout(cwd, 'post-checkout')` inside `recordingFailure` (`:299`). This is the inline preparation described above.
2. Only after that returns, `spawnDetachedPull(cwd, 'post-checkout', { prepareCheckout: 'once' })` (`:303`).

`spawnDetachedPull` (`src/hook-handlers.ts:417-424`) starts `teamai pull --silent` as a detached, unref'd child. Its env sets `TEAMAI_GIT_HOOK` and, through `prepare`, `TEAMAI_PREPARE_CHECKOUT=once` (`:420-422`).

In that child, `src/pull.ts:3804-3812` reads `TEAMAI_PREPARE_CHECKOUT`, deletes it (`:3807`), and sets `prepareCheckout: 'once'` when the option is not already set (`:3812`).

**Order inside a `pull` with `prepareCheckout: 'once'`.** `src/pull.ts`, `pull` at `:3777`:
1. Step 1, detect project scope (`:3916-3918`).
2. Step 2, user scope (`:3996`).
3. Step 3, project scope:
   - `watchCheckoutRemoval` is set up when `prepareCheckout === 'once'` (`:4046`).
   - A `prePull` team script runs only when not `inline` (`:4055`).
   - `undelivered` is computed from the delivering checkout record (`:4056`).
   - An inline pull that finds nothing undelivered returns early (`:4059`).
   - `pullForScope` delivers (`:4060`).
4. Step 6, checkout preparation: `scripts.postDeploy` runs only when `!dryRun`, the checkout was not removed, and either `prepareCheckout === 'always'` or `firstDelivery` (`:4436-4441`).

**Other entry points.**
- Session start: `src/hook-handlers.ts:152-153`. If `needsPreparation`, it calls `prepareCheckout(hintCwd, 'session-start')`. Otherwise it calls `pull({ silent: true, sessionStart: true })`.
- Tool use (an agent-created worktree): `src/hook-handlers.ts:316-325` calls `prepareCheckout(cwd, 'tool-use')` at `:322`. No detached pull is spawned here.

**Summary of the post-checkout order.** Roots, then the inline pull (with `postDeploy` only on the first delivery), then the detached `pull --silent` with `TEAMAI_PREPARE_CHECKOUT=once`. That detached pull re-runs as a retry and writes the first record if the inline one could not.

**Not verified.**
- I did not trace `pullForScope` internals or the body of `watchCheckoutRemoval` (defined in `src/pull.ts`, not read). I did not confirm the runtime order of concurrent triggers beyond the early return at `:4059`.

---

## 5. ImportFromIwiki.start: inputs

**Definition.** `src/import-iwiki.ts:209`:

`async function start(options: LearningsImport & { source: string; dual: boolean; requireReview: boolean }): Promise<ShortcutEnd | undefined>`

It is exported as `ImportFromIwiki = { fetch, publish, start }` at `src/import-iwiki.ts:224`. Its doc comment is at `:205-208`.

**Inputs, with types and where each is declared.**
- `source: string` (`src/import-iwiki.ts:209`). The space ID or page URL. Caller: `src/import.ts:223`, `opts.fromIwiki`.
- `dual: boolean` (`src/import-iwiki.ts:209`). Caller: `src/import.ts:224`, `opts.iwikiDual ?? false`.
- `requireReview: boolean` (`src/import-iwiki.ts:209`). Caller: `src/import.ts:225`, `opts.requireReview ?? false`.
- `all: boolean` from `LearningsImport` (`src/import-local.ts:304`). Caller: `src/import.ts:226`.
- `output?: string` from `LearningsImport` (`src/import-local.ts:306`). Caller: `src/import.ts:227`.
- `resume: boolean` from `LearningsImport` (`src/import-local.ts:307`). Caller: `src/import.ts:228`.
- `dryRun: boolean` from `LearningsImport` (`src/import-local.ts:312`). Caller: `src/import.ts:229`.
- `command: string` from `LearningsImport` (`src/import-local.ts:314`). Caller: `src/import.ts:230`, `'teamai import --from-iwiki'`.

`LearningsImport` is declared at `src/import-local.ts:302-315`.

**What `start` passes on.** `src/import-iwiki.ts:213-221` calls `ImportLearnings.start(WORKFLOW, inputs, options, ready)`:
- `WORKFLOW = 'teamai-import-from-iwiki'` (`src/import-iwiki.ts:22`).
- `inputs: Record<string, JsonValue>` (the parameter type at `src/import-local.ts:322`): `source`, `dual`, `sections_dir` (the resolved team codebase root, `src/import-iwiki.ts:216`), `review_dir` (the working directory, `:217`), `require_review` (`:218`).
- `ready`, a callback that throws if `TAI_PAT_TOKEN` is unset (`src/import-iwiki.ts:219-221`).

`ImportLearnings.start` then adds `dir`, `by_type`, and `all` to the inputs (`src/import-local.ts:340`) and passes `nobodyAnswers` (`:343`) to `runShortcut` (`:338-344`).

**Not verified.**
- The `ShortcutEnd` return type is not traced beyond its alias in `src/workflow-commands.ts` (grepped, not read).

---

## 6. Steps of workflows/teamai-share-learnings.yaml

The file is 25 lines. Its header (lines 1-5) declares `invoke: ask` and inputs `session`, `source`, `publish`, `scorers`. Steps are listed in file order, with the kind named by its key.

| Step id | Line | Kind (by key) | What it does |
|---|---|---|---|
| `learning` | 7-10 | Interactive prompt | Runs `teamai skill get share` with the person for the session. Writes each learning to its own file outside the repository and returns `learnings: [{ title, file, namespace }]` (line 10). |
| `approve` | 11-14 | Approval gate | Asks the person to share the learnings, only if the list is non-empty (line 13). Uses the `approve:` key (parsed at `src/workflow/parse.ts:583-585`). |
| `contribute` | 15-21 | Command, per item | Runs for each learning (`for_each`, line 18) when `approve` succeeded (line 17). Runs `teamai contribute --file "$FILE" --title "$TITLE" --namespace "$NS" --session-id "$SESSION"` (line 20). Requires a host (line 19). Each item's env comes from line 21. |
| `share-session` | 22-25 | Workflow | Runs `teamai-share-session` with `session`, `source`, `publish`, `scorers`, and `demand: named` (lines 24-25). |

Kind names come from `src/workflow/describe.ts:16-21`: `command`, `prompt`, `interactive`, and `workflow`. Approval is parsed separately (`src/workflow/parse.ts:583-586`). The step keys are listed at `src/workflow/parse.ts:49`.

**Observation.** `share-session` declares `needs: []` (line 23). Its inputs do not come from `learning`, `approve`, or `contribute`. It runs even when the person shares nothing. The YAML does not order it after the others.

**Not verified.**
- Whether the engine starts `share-session` at the beginning of the run or only after the earlier steps finish is open: the YAML declares no dependency, and the scheduler in `src/workflow/engine.ts` was not traced.
- Searched: the workflow engine's `needs` handling was not read.

---

## 7. The CLI token check

**Which check.** The only CLI token check on a workflow start path is for iWiki. The variable is `TAI_PAT_TOKEN`, and the message is `TOKEN_MISSING` (`src/import-iwiki.ts:25`). The `--from-iwiki` option text says it "requires TAI_PAT_TOKEN" (`src/index.ts:1675`).

**Condition.** The check fires when `process.env['TAI_PAT_TOKEN']` is empty or unset.
- On the start path (`teamai import --from-iwiki`): `src/import-iwiki.ts:219-221`, inside the `ready` callback. It throws `TOKEN_MISSING`.
- On the workflow step path (`teamai import fetch-iwiki`, a step of a run): `src/import-iwiki.ts:97-100`. It throws before the run directory check at `:101-103`.

**Order on the start path.** `teamai import --from-iwiki`:
1. The program-level `preAction` hook runs before any action: `src/index.ts:133-149`.
2. `importCmd` dispatches to `opts.fromIwiki` at `src/import.ts:219-231`, which calls `ImportFromIwiki.start`.
3. `ImportLearnings.start` refuses `--resume` (`src/import-local.ts:323-328`).
4. `autoDetectInit` loads the config (`src/import-local.ts:330-331`).
5. If `dryRun`, it returns before `ready` (`src/import-local.ts:333`). The token check is skipped for a dry run.
6. `ready()` runs the token check (`src/import-local.ts:334`, callback at `src/import-iwiki.ts:219-221`).
7. Only then `runShortcut` starts the workflow (`src/import-local.ts:335-344`).

So the token check runs before any workflow starts, and before any AI call, on this path.

**Self-mode auth gate (a different check).** `src/bootstrap.ts:134-145` skips the bootstrap unless `provider.isAuthenticated()` is true, and only when not a dry run. It does not print a token error on the iWiki path. `autoDetectInit` can reach `bootstrapSelfMode` through `src/config.ts:1302-1312` and `:1326-1330`.

**Not verified.**
- Open: under which configurations `autoDetectInit` (`src/import-local.ts:331`) reaches `bootstrapSelfMode` (`src/config.ts:1326-1330`) and so the self-mode `isAuthenticated` gate (`src/bootstrap.ts:138`). That gate runs before the iWiki token check if it runs at all. The call sites were read; the full `autoDetectInit` path was not traced.
- Searched: `grep -rn "token" src | grep -i "check|verif|valid|missing"` and `grep -rn "isAuthenticated" src`.
