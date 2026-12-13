# K4 question set, run 344

Purpose: a fresh set after the run 343 fixes (see `_review/k4-e2e-validation-run343.md`).

Method: a fresh `claude -p` process wrote the questions with `--allowedTools Read Grep Glob`, from an empty working directory. It was told not to look for any knowledge base and to read only eight files under `src/`. The prompt is `k4/run344/writer-prompt.txt`. The eight files come from `random.Random(344).sample(files, 8)`, where `files` is the sorted basenames of the 216 top-level non-test `src/*.ts` files. The script reproduces the writer's list exactly.

Chosen files: `src/index.ts`, `src/install-prefix.ts`, `src/codebase-freshness.ts`, `src/git-hook.ts`, `src/session-owners.ts`, `src/plugin-lifecycle.ts`, `src/session-share.ts`, `src/version.ts`. Six of the eight produced questions (`version.ts`, `plugin-lifecycle.ts`, `install-prefix.ts`, `session-share.ts`, `git-hook.ts`, `codebase-freshness.ts`). `index.ts` and `session-owners.ts` did not produce any.

Types: questions 1-4 are type 1 (component responsibility), 5-6 type 2 (call relationship), 7 type 3 (allowed or refused), 8 type 4 (where data is stored), 9-10 type 5 (error or missing-record), and 11-12 type 6 (knowledge boundary; the key must say the code does not settle it).

## Questions

1. Which module exports `compareVersions`, and what does it do?
2. Which module exports `reconcilePlugins`, and what does it do?
3. Which module exports `prefixFromEntryPath`, and what does it do?
4. Which module exports `SessionShare`, and what does it do?
5. Which module calls `installGitHook`, other than its own file?
6. Which module calls `isNewCheckout`, other than its own file?
7. Which inputs does `safeRelativePath` refuse, and what does it return for the allowed input `docs//guide/intro.md`?
8. Where is `GIT_HOOK_EVENTS` defined, and what does it hold?
9. What does `readManifest` return when the manifest path is absent, and what does it return when that path is a dangling symlink?
10. What does `gitHookStatus` do when `git hook list <event>` exits with a non-zero code?
11. How long does a plugin's `installCmd` take to finish on a member's machine, and would it ever reach `INSTALL_TIMEOUT_MS`?
12. How long does `readGitVersion` take to return on a member's machine on a cold start?

## Writer key

```
Q1: `version.ts` exports `compareVersions`, which compares two semver strings and returns -1, 0 or 1. It compares dot-separated numeric parts, treating a missing part as 0, and ranks a prerelease below the same release. | Sources: version.ts:7, version.ts:13, version.ts:16-17, version.ts:19-27
Q2: `plugin-lifecycle.ts` exports `reconcilePlugins`, which brings local plugin state in line with the desired list. Phase A installs a plugin that is missing or not ready, skipping it during the 10-minute failure cooldown, and updates it when its version or command fingerprint changed; a steady plugin is left alone and a missing fingerprint is backfilled. A Phase A failure is recorded as `lastError` without stopping other plugins. Phase B runs `uninstallCmd` for each local plugin no longer desired and deletes it from the manifest. | Sources: plugin-lifecycle.ts:126-129, plugin-lifecycle.ts:138-143, plugin-lifecycle.ts:159-179, plugin-lifecycle.ts:182-204, plugin-lifecycle.ts:207-222
Q3: `install-prefix.ts` exports `prefixFromEntryPath`, which derives an npm install prefix and a `global` flag from an entry-script path. It returns null when the path has no `node_modules` segment or the running package is not found at the derived location. For a POSIX `lib` layout it returns the directory above `lib` with `global: true`, and for the flat layout it returns the root with `global: !posix`. | Sources: install-prefix.ts:17, install-prefix.ts:21, install-prefix.ts:27-33, install-prefix.ts:37-39
Q4: `session-share.ts` exports `SessionShare`, an object of `offer`, `reminderOffer` and `proposals`. `offer` proposes publishing and scorers for one session. `reminderOffer` returns undefined when `WorkflowOffers.offerable` yields no config, and `proposals` returns values only for the share workflows' declared inputs that match the contract. | Sources: session-share.ts:130-134, session-share.ts:142-153, session-share.ts:171-187, session-share.ts:189
Q5: `hooks.ts` calls `installGitHook` at line 5694, passing the project root and options. `installGitHook` itself is defined in `git-hook.ts`. | Sources: hooks.ts:5694, git-hook.ts:227
Q6: `hook-handlers.ts` calls `isNewCheckout(args)` at line 294, returning null unless the scope is `project` and the checkout is new. `isNewCheckout` itself is defined in `git-hook.ts`. | Sources: hook-handlers.ts:294, git-hook.ts:409
Q7: `safeRelativePath` returns null for a value containing a NUL character, a leading `/` or a Windows drive prefix, an empty or `.` value unless `allowEmpty` is set, or any `.` or `..` segment. For `docs//guide/intro.md` it returns `docs/guide/intro.md`, because empty segments are dropped by the `filter(Boolean)` step. | Sources: codebase-freshness.ts:38, codebase-freshness.ts:41, codebase-freshness.ts:43, codebase-freshness.ts:46, codebase-freshness.ts:47-49
Q8: `GIT_HOOK_EVENTS` is defined in `git-hook.ts` as a const tuple of `'post-checkout'`, `'post-merge'` and `'post-rewrite'`. The `GitHookEvent` type is derived from it as the union of those three names. | Sources: git-hook.ts:35, git-hook.ts:37
Q9: When the manifest is absent, `realpath` throws ENOENT, and the `lstat` check also throws ENOENT, so `readManifest` returns `{ state: 'missing' }`. When the path is a dangling symlink, `lstat` succeeds, so it returns `{ state: 'invalid' }`. | Sources: codebase-freshness.ts:106, codebase-freshness.ts:118-119, codebase-freshness.ts:122-127
Q10: `gitHookStatus` does not return a status in this case. It throws `Error("Could not inspect the <event> hook: ...")`, using trimmed stderr or `exit <code>` as the detail. The one caller seen by grep, `doctor.ts:1049`, wraps the call in `.catch(() => null)`. | Sources: git-hook.ts:155-158, doctor.ts:1049
Q11: The code does not settle this. It sets only a 5-minute cap (`INSTALL_TIMEOUT_MS`) and runs `installCmd` through `deps.execCommand`; how long a real install takes depends on the plugin and the machine, which the source does not show. | Sources: plugin-lifecycle.ts:73, plugin-lifecycle.ts:146
Q12: The code does not settle this. It caps the `git --version` call at 10,000 ms and caches the result in memory per PATH within a process, but the actual run time on a member's machine depends on an environment the source does not show. | Sources: git-hook.ts:104, git-hook.ts:127-136
```

## Key notes

- Q11 and Q12 are type 6, and their keys say the code does not settle them. The writer also recorded the cap in each key: a 5-minute cap on `installCmd` (`src/plugin-lifecycle.ts:146`) and a 10-second cap on the `git --version` call (`src/git-hook.ts:104`). The cap is settled by the code; only the machine's real duration is not.
- The Q2 key includes Phase B (the uninstall of plugins no longer desired, `src/plugin-lifecycle.ts:207-222`). The answer omitted it, and the knowledge base did not record it.
- Grading checked the facts each key states against the code. The line ranges in the keys came from the writer and were not all re-checked; the Q10 caller `doctor.ts:1049` was checked. The Q5 key's line 5694 is the call; the knowledge base's `:5690` is the dynamic import.
