# 81. Deep Branches Round 37
<!-- search-anchor: Deep Branches Round 37, src/push.ts, src/builtin-hooks.ts, src/review-cmd.ts, src/review-store.ts, src/hooks.ts, src/git-hook.ts, src/workflow/worktree.ts, src/hermes-hooks.ts, src/tool-registry.ts, src/hook-fast-path.ts, isShellDependentTool, getDispatchCommand, toolUsesPwshShell, decidePendingReview, scriptBlock, getWrapperDispatchCommand, commandWindows, buildCommand, getHookShellCommand, post-checkout, BUILTIN_DISPATCH_COMMAND_RE, LOGIN_DEFERRED_COMMAND_RE -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: installed hook command and fallback, refusal and warning texts, review-store path constant |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code reference: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (verified with `git rev-parse HEAD`). Read and grep only. Line numbers are from the files at that commit.

## 1. Installed hook command and fallback

**Rule.** Every hook command teamai installs ends in a shell fallback that makes the whole command exit 0. The host never sees a failing hook, and a failing `teamai` binary does not block the agent or git.

**Result.** Four families of fallback are installed, one per host shape:

| Installed form | Fallback | Where it is built |
|---|---|---|
| Default POSIX dispatch: `<shell> -lc "teamai hook-dispatch <event> --tool <tool>[ --matcher <m>] 2>/dev/null" \|\| true` | `\|\| true` | `getDispatchCommand`, `src/builtin-hooks.ts:291-296` |
| Shell-dependent tools (`isShellDependentTool`) and `dsh`: `PATH="$HOME/.teamai/bin:$PATH" teamai hook-dispatch ... 2>/dev/null \|\| true` | `\|\| true` | `getWrapperDispatchCommand`, `src/builtin-hooks.ts:405-414` (line 414) |
| Login-deferred variant: `if [ -x "$HOME/.teamai/bin/<wrapper>" ]; then TEAMAI_HOOK_LOGIN=deferred ...; else <default>; fi \|\| true` | `\|\| true` | `getLoginDeferredDispatchCommand`, `src/builtin-hooks.ts:303-307` |
| Git hooks (config form, installed on Git >= 2.54): `teamai_git_hook() { PATH=... teamai hook-dispatch <event> --tool git "$@" >/dev/null 2>&1 \|\| :; }; teamai_git_hook` | `\|\| :` | `gitHookCommand`, `src/git-hook.ts:52-54` (line 53) |
| Git hooks (older Git, script block in `.git/hooks/<event>`) | `\|\| :` | `scriptBlock`, `src/git-hook.ts:69-70` (line 70) |

Other fallbacks, for the shells that need a different tail:

- PowerShell tools (`toolUsesPwshShell`, Windows only): `teamai hook-dispatch ... 2>$null; exit 0` at `src/builtin-hooks.ts:436` (builder at 433-436; selection at 612-613 and 332-334).
- CodeBuddy on Windows: `<shell> "<wrapper>" hook-dispatch ... || exit 0` at `src/builtin-hooks.ts:411` (inside `getWrapperDispatchCommand`, 405-411).
- Codex on Windows (`commandWindows`): `cmd.exe /d /s /c "<dispatch> 2>nul & exit /b 0"` at `src/hooks.ts:2149`.
- Copilot on Windows (PowerShell form of a built-in POSIX command): `<dispatch> 2>$null; exit 0` or `& <launcher> -lc "<dispatch> 2>/dev/null"; exit 0` at `src/hooks.ts:2163-2164`.
- Git hook guard line for a team hook manager (not installed by teamai): `command -v teamai >/dev/null 2>&1 && teamai hook-dispatch ... >/dev/null 2>&1 || true` at `src/git-hook.ts:62`.
- Hermes plugin: `>/dev/null 2>&1 || true` at `src/hermes-hooks.ts:336` and the suffix table at `src/builtin-hooks.ts:689`.

Which form a tool gets is chosen at `src/builtin-hooks.ts:610-616` (`buildCommand`): `zcode` gets the raw builder, `toolUsesPwshShell` gets the PowerShell builder, `isShellDependentTool` (defined at `src/builtin-hooks.ts:50-52` as `channelsOf(tool).hooks.shell === 'bundled'`) or `dsh` gets the wrapper builder, and every other tool gets `getDispatchCommand`. The login-deferred form replaces the default only when `form.loginDeferred` is set and the builder is `getDispatchCommand` (`src/builtin-hooks.ts:635-636`).

The Codex/Windows bare `bash` rule: `getDispatchCommand` uses bare `bash` for Codex tools (`src/builtin-hooks.ts:294`). Elsewhere it uses `getHookShellCommand()`, which on Windows can be a quoted Git Bash path (comment at `src/hooks.ts:2111-2114`).

Why every form exits 0:

- Git: `src/git-hook.ts:14-16` states the hook ends in `|| :` "so the hook always exits 0 (a non-zero `post-checkout` becomes the exit status of `git worktree add`)."
- Host hooks: `src/builtin-hooks.ts:420-423` states that `; exit 0` in the PowerShell form is "the `|| true` fail-open so a hook that fails never reads as `allowed:false` to the host."
- `src/hooks.ts:2159` states the same mapping: "`|| true` maps to `; exit 0`."
- `2>/dev/null` (or `>/dev/null 2>&1`) suppresses only stderr. It does not change the exit status. The `|| ...` tail is what makes the status 0, including when the launcher itself is missing (`sh` reports 127, and `|| true` turns it into 0).

Recognition: `src/hooks.ts:2115` (`BUILTIN_DISPATCH_COMMAND_RE`) and `src/hooks.ts:2118` (`LOGIN_DEFERRED_COMMAND_RE`) parse only the built-in POSIX shape ending in `|| true`. A command that does not match gets no built-in rewrite (`builtinDispatchOf` returns undefined, `src/hooks.ts:2124-2129`), so it is passed through unchanged for Windows.

Git version gate: `MIN_GIT = [2, 54]` at `src/git-hook.ts:43` decides between the config form and the script-block form.

Not verified:
- Which tools have `channelsOf(tool).hooks.shell === 'bundled'`. I read `isShellDependentTool` (`src/builtin-hooks.ts:50-52`). `channelsOf` was not read, so this part is outside the note. The shell value `system` is one case of it (`src/tool-registry.ts:208`).
- How each host (Claude Code, Codex and others) reacts to a non-zero hook exit is host behaviour outside this repo. This note does not check it; the reasons above are the source comments only.
- `runLoginDeferredHook` in `src/hook-fast-path.ts`: the comments at `:46-57` describe the deferred login path (a hook that starts teamai through `~/.teamai/bin` instead of a login shell). Its body is outside this note; only the caller form at `src/builtin-hooks.ts:303-307` was read.

## 2. Refusal message texts (review and push paths)

**Premise check.** `src/review-store.ts` prints no refusal. Its only refusal-shaped field is `ReviewDecision.reason` (`src/review-store.ts:44-46`), and the `ok: false` values are created in `src/review-cmd.ts`. The one push-path message with a second sentence and suggested fixes is a warning that does not stop the push (item 2a below). The real push refusals are items 2b to 2f.

### 2a. Kept-copy warning (not a refusal; push continues)

Condition: for each modified skill, rule or agent item, each delivery target where `judgeCopy` returns `kind === 'keep'` and `teamChanged` (`src/push.ts:418`). The function returns void, and the push goes on after it (`src/push.ts:2789`).

Full text, quoted with its template holes:

> `[<type>] The version teamai would deploy at <target.dest> (<item.relativePath>) has changed since it delivered that copy; pushing replaces that change unless you merged it. Merge that version first, or delete your copy and run \`teamai pull --force\`.`

Source: `src/push.ts:419-422` (`log.warn(`, the three string parts, and `)`).

### 2b. Push to the team repo's default branch

Condition: `options.branch` is set and equals the default branch (`src/push.ts:1299-1300`, `src/push.ts:1237-1238`). Applies in every mode.

Text: `Refusing to push to "<branch>": it is the team repo's default branch. Choose a destination branch for review.`

Printed by `log.error` and sets `process.exitCode = 1` (`src/push.ts:1306-1308`).

### 2c. Self mode: branch existence could not be read

Condition: self mode (`src/push.ts:1241` returns null when not self mode), `show-ref --verify` did not answer (`said === 'nothing'`, `src/workflow/worktree.ts:110-113`).

Text: `Refusing to push to "<branch>": Could not tell whether it exists here: <git stderr>. Then try again.` The tail comes from `unansweredGit` (`src/workflow/worktree.ts:117-118`: `Could not tell ${question}: ${result.stderr.trim()}. Then try again.`), called at `src/push.ts:1248`.

### 2d. Self mode: show-ref failed for another reason

Condition: self mode, `show-ref` said `no` with an exit code other than 1 (exit 1 means the ref is absent, and that case returns null at `src/push.ts:1246`).

Text: `Refusing to push to "<branch>": could not tell whether it exists here, so whether it holds the member's commits is unknown. git said: <stderr, or exit N>. Choose another --branch.` (`src/push.ts:1251`).

### 2e. Self mode: could not count commits not on origin

Condition: self mode, branch exists, and `git rev-list --count <ref> --not --remotes=origin` did not give a number (`src/push.ts:1254-1258`).

Text: `Refusing to push to "<branch>": could not tell whether it holds commits origin does not. Choose another --branch.` (`src/push.ts:1258`).

### 2f. Self mode: branch holds the member's own commits

Condition: self mode, branch exists locally, and `ahead > 0` (`src/push.ts:1261-1262`).

Text: `Refusing to push to "<branch>": it has <N> commit(s) not on origin, which are the member's. Choose another --branch, or push them yourself first.` (`src/push.ts:1262`).

### 2g. Other push refusals with suggested fixes (for reference)

- Dirty team repo: `Cannot push: the team repo has uncommitted changes. Commit or stash them first. Paths: <list>` via `pullSpin.fail` and `process.exitCode = 1` (`src/push.ts:1853-1856`).
- New resource placed inside a folder that holds a scorer marker: `[<type>] <name> cannot be placed in <relativePath>: <folder.path> holds <marker>, so the file would be one of its files, not a resource of its own. Push it with --role <another namespace> or --shared.` Logged by `log.error` at `src/push.ts:2307`, sets `refused` and `process.exitCode = 2` (`src/push.ts:2311`), and returns `refused` (`:2313`). What the caller does with that return value is outside this note.

### 2h. Review path refusals (`ReviewDecision.reason`)

Source: `applyOne` in `src/review-cmd.ts:138-178`, with `applyReview` at `src/review-cmd.ts:180-185`.

Condition and text, each `{ ok: false, reason: ... }`:

- Kind is not `codebase-section` (`src/review-cmd.ts:143-144`): `kind <kind> does not support auto-apply; please handle manually`. This is the only review refusal that gives a suggested fix.
- No section (`src/review-cmd.ts:149-150`): `target.section is missing`.
- Target file absent (`src/review-cmd.ts:155-156`): `target file not found: <filePath>`.
- Empty payload content (`src/review-cmd.ts:162-163`): `payload.content is empty`.
- Patch threw (`src/review-cmd.ts:175-176`): the error message itself.
- Id not in store (`src/review-cmd.ts:183-184`): `not found: id="<id>"`.

Printed: batch rows as `✗ <id>: <reason>` at `src/review-cmd.ts:237`, and single apply as `[review] apply failed: <id> — <reason>` at `src/review-cmd.ts:307`. A refused item stays in `.teamai/pending-review.jsonl`, because `decidePendingReview` writes the store only when `result.ok` (`src/review-store.ts:287`, inside `decidePendingReview` at `src/review-store.ts:274-291`).

Not verified: the batch loop around `src/review-cmd.ts:212-217` collects `ok` and `reason` for each candidate (`results.push`, `:217`).

## 3. Review-store citation (`src/review-store.ts:51` and `:30`)

**Rule.** The review store path is a constant plus a function. Line 51 is the constant, not a function. Line 30 is an interface.

**Result.**

- `src/review-store.ts:51`: `export const PENDING_REVIEW_PATH = '.teamai/pending-review.jsonl';` (a constant, not a function).
- `src/review-store.ts:30`: `export interface PendingReviewItem {` (the start of the interface, not the path).
- The function that resolves the path is `getPendingReviewPath(cwd: string): string` at `src/review-store.ts:68-70`. Its body is `return path.join(cwd, PENDING_REVIEW_PATH);` at line 69. It is the only place that joins the constant with the working directory, and its callers are at lines 174, 219, 226 and 268.
- Existing documents: `20_CLI_Behaviour_Knowledge_and_Dashboard.md:494` cites `src/review-store.ts:51`, `:68-70`; `34_Module_Detail_Root_C.md:185` says the path is at line 51 and resolved by `getPendingReviewPath` at `:68-69`; `23_Module_Index_Root_C.md:42` cites line 30 for the module entry. The correct statement is: line 51 defines the path constant, lines 68-70 define the function that uses it, and line 30 is the item interface. No function is defined at line 51.

Not verified: `20_CLI_Behaviour_Knowledge_and_Dashboard.md:494` also cites `:218-221` and `:293-295`. `:293` is `removePendingReview` (`src/review-store.ts:293-294`). The block at `src/review-store.ts:218-222` writes the pending items as JSON lines with `writeFileAtomic`.
