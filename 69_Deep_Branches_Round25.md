# 69 Deep Branches, Round 25
<!-- search-anchor: Deep Branches, Round 25, src/codex-team-hooks.ts, src/hooks.ts, src/env-commands.ts, src/index.ts, src/doctor.ts, src/pkg/commands.ts, src/locate.ts, packages/shared/src/home.ts, src/pkg/manifest.ts, src/types.ts, pkgDoctorReport, releaseRemovedCheckoutHooks, envAdd, codexHomeHooksFile, editCodexHookFile, packageManifestPath, loadPackageManifest, allPassed, runMode, preAction, MIGRATION_TRIGGER_COMMANDS, queuesLearnings -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: doctor --json packages condition, env add --url refusal order, Codex hook index file and entries |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code: /Users/blackened-blue/Desktop/codespaces/teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (checked with `git rev-parse HEAD`). All paths are relative to that repository root. Read and grep only. No doctor, env or hooks command was run, and nothing was written to ~/.teamai, ~/.codex or the team repo.

| Item | Branch | Citations | Note |
|---|---|---|---|
| 1 | `doctor --json` `packages` field condition | 13 | 1 |
| 2 | `teamai env add --url` refusal and write order | 29 | 1 |
| 3 | Codex team-hook index file and `~/.codex/hooks.json` entries | 55 | 2 |
| Total | | 97 | 4 |

## 1. doctor --json: the condition for the `packages` field

**Rule.** `doctor --json` adds a `packages` field only when the package report is non-null. The report is null when the team repo has no package manifest, or when the manifest parses and declares no packages. An invalid manifest is non-null, so it produces the field even with no declarations.

**Conditions, in order.**
1. The manifest file must exist. `pkgDoctorReport` returns null when `pathExists(packageManifestPath(localConfig.repo.localPath))` is false (src/pkg/commands.ts:332). `packageManifestPath` is `path.join(repoPath, PACKAGE_MANIFEST_FILENAME)` (src/pkg/manifest.ts:24-26).
2. The manifest load is tried. If `loadPackageManifest` throws, the function returns `lines` with `Package manifest is invalid: <message>` and `allPassed: false` (src/pkg/commands.ts:335-346). This return comes before the declarations check (src/pkg/commands.ts:348), so an invalid manifest produces the field even when it declares nothing.
3. Otherwise `hasPackageDeclarations(manifest)` must be true, or the function returns null (src/pkg/commands.ts:348). The predicate is true when `packages.npm` has entries, or `packages.claude.marketplaces` has entries, or `packages.claude.plugins` has entries (src/pkg/manifest.ts:229-233).

**Where the field is set.**
- `doctor()` calls `pkgDoctorReport(localConfig, process.cwd())` after the checks run (src/doctor.ts:1253-1254).
- A non-null report with `allPassed` false makes the overall result false (src/doctor.ts:1256).
- Only in JSON mode, the field is written as `{ ok: packageReport.allPassed, lines: packageReport.lines }` (src/doctor.ts:1305-1309). The type comment says it is present only when the team repo declares packages, and that its lines are human text, not checks (src/doctor.ts:179-180).

**Result.** The field is absent when there is no manifest, or when the manifest declares nothing. It is present, with `ok` and `lines`, when the manifest declares at least one package or when the manifest is invalid.

**Earlier exit.** When the team context cannot be resolved, `doctor` emits a report with `ok`, `scope`, `runMode` and `checks` only, and returns false before the package step (src/doctor.ts:1195-1213, emit at :1203). The field cannot appear on that path.

**Read-only.** `pkgDoctorReport` reads the package lock with `readOnly: true` (src/pkg/commands.ts:352-353), with a comment that doctor never moves the lock.

**Not verified.**
- `doctor --fix` runs before this step and can write: it removes lock files, sweeps run leftovers and calls `releaseRemovedCheckoutHooks` (src/doctor.ts:1226-1245). `releaseRemovedCheckoutHooks` (`src/hooks.ts:1953`, called at `src/doctor.ts:1241`) is not read further; its writes are outside this note. Those writes do not change the field's conditions.
- No test was read that asserts the JSON `packages` field.

## 2. `teamai env add --url`: refusal and write order

**Rule.** `--url` is valid only with `--secret`. `envAdd` refuses `--url` without `--secret` before it reads scope, pulls the team repo, or writes any file. The refusal text ends with "Nothing was changed."

**Path, in order** (src/env-commands.ts:424-461 unless stated). `envAdd` itself runs from `:424` to `:554`; its writes are step 8.
1. The command is wired as `env add <key> [value]` with `--url <url>` (src/index.ts:819-823). The action calls `envAdd(key, value, { ...globalOpts, ...cmdOpts })` (src/index.ts:826-829).
2. The global `preAction` hook runs before the action (src/index.ts:133-206). For `env add` the subcommand name is `add`. That is not in `MIGRATION_TRIGGER_COMMANDS` = {`init`, `pull`, `push`} (src/index.ts:25), and `queuesLearnings` is false for it (src/index.ts:35-43). So `triggersMigration` is false (src/index.ts:58-60) and no migration runs. `needsQueueOutOfCheckout` is false too (src/index.ts:51-55), since it applies to `init` and to learning queues. The hook sets stderr-only output for `--json` (src/index.ts:138) and an in-process install home (src/index.ts:142-147, home resolved in packages/shared/src/home.ts:42-44). Neither writes files.
3. Key check: a key that is not a shell identifier is refused (src/env-commands.ts:434).
4. `--secret` with a value is refused (src/env-commands.ts:438-443).
5. **`--url` without `--secret` is refused** (src/env-commands.ts:445-447). The message is `--url says where a member gets a secret's value, so it needs --secret. Nothing was changed.` `fail` logs it and sets `process.exitCode = 1` (src/env-commands.ts:414-417).
6. The no-value refusal (src/env-commands.ts:449-454) comes after step 5. So `env add KEY --url x` gets the `--url` message, not the no-value message.
7. Only after all refusals: `requireScope` (src/env-commands.ts:456; defined at :291-295, which calls `scopeHere` at :255-288). Then `refreshTeamRepo` (src/env-commands.ts:461). That function returns at once in self mode (src/env-commands.ts:749). Otherwise it calls `pullRepo` (src/env-commands.ts:750-753), which runs `git pull --ff-only` on the team repo clone (src/utils/git.ts:819-825).
8. The writes:
   - Secret path: `declareSecret` (src/env-commands.ts:463-466). It sets `declaration.url = options.url` (src/env-commands.ts:582). Dry-run returns before the write (src/env-commands.ts:602-606). The write is `writeSecretsFile` (src/env-commands.ts:608), defined at src/resources/secrets.ts:131-134.
   - Plain variable path: `writeEnvYaml` at src/env-commands.ts:549, after the dry-run return at :542-546. A `--url` call never reaches it, because step 5 refuses first.

**Result.** `teamai env add KEY VALUE --url X` (no `--secret`) exits 1 and writes nothing: no env.yaml, no secrets file, no pull. The existing test asserts only that env.yaml is not created, that the error contains `--url`, and that the exit code is 1 (src/__tests__/env-commands.test.ts:1415-1420).

**Not verified.**
- The test does not assert that the team repo pull is skipped. The order comes from reading the code path (steps 5 and 7), not from the test.
- `dryRunRefusal` (src/dry-run-guard.ts:197-220) refuses the dry run for `import --from-iwiki` unless `--from-org`, `--from-repo` or `--from-repo-list` is given, and for `import --from-tools` and `--from-claude` only when neither `--from-mr` nor `--dir` is given either (`:208-215`), and otherwise accepts only the paths in `DRY_RUN_PREVIEW` (`:219`). It is a refusal check and does not write, so the `--url` order is not affected.

## 3. Codex team-hook index file and ~/.codex/hooks.json entries

**Index file path.** `codexTeamHookIndexPath()` returns `path.join(getTeamaiHomeDir(), 'codex-team-hooks.json')` (src/codex-team-hooks.ts:94-96). `getTeamaiHomeDir()` is `path.join(getUserHome(), '.teamai')` (src/types.ts:1975-1977). `getUserHome()` returns `installHome ?? memberHome()` (packages/shared/src/home.ts:42-44). `memberHome()` reads `HOME`, then `USERPROFILE`, then `os.homedir()` (packages/shared/src/home.ts:62-65). By default the index is `~/.teamai/codex-team-hooks.json`. Its lock is `<index>.lock` (src/codex-team-hooks.ts:143).

**Index shape.**
- Top level: `{ projects: { [key]: record } }` (src/codex-team-hooks.ts:52-55).
- A record holds either `hooks` (one list for the whole project) or `checkouts`. `checkouts` is a map from checkout path to hook list, or an older array of paths that share `hooks` (src/codex-team-hooks.ts:47-50, 58-64).
- A hook is `{ id, event, matcher?, command, timeout? }` (src/codex-team-hooks.ts:33-40).
- Reads are validated by `CodexTeamHookIndexSchema`. A file that is missing or fails the schema reads as `{ projects: {} }` (src/codex-team-hooks.ts:98-105). A later write then replaces it, because a write starts from `readIndex()` (src/codex-team-hooks.ts:153).
- A write happens only when the index changed (src/codex-team-hooks.ts:181-183). The file is removed when no project remains (src/codex-team-hooks.ts:182). Writes are atomic (`writeJsonAtomic`, src/codex-team-hooks.ts:183).
- Lock: a 3-second deadline to acquire `<index>.lock`, then the call returns false (src/codex-team-hooks.ts:143-150).

**File that receives the entries.** `~/.codex/hooks.json` is the Codex tool's `settings` path, `.codex/hooks.json` (src/types.ts:486-489). `codexHomeHooksFile` joins it under the canonical user home (src/hooks.ts:1558-1563). `toolPathUnder` keeps the path under the home and relocates it only when a recorded or environment tool home moves it (src/locate.ts:1493-1495). `underToolHome` makes that choice (src/locate.ts:577-584).

**Entries written, and which events.** `reconcileCodexDispatchers(hooksFile, codexTrust)` makes the file hold one dispatcher group per event that some recorded project has team hooks for (src/codex-team-hooks.ts:193-199).
- Events: each hook's event must match `/^[A-Za-z]+$/` (src/codex-team-hooks.ts:84, 212). Other events stay in the index, but get no entry.
- Timeout: the largest hook timeout for the event. Default 600 seconds, or 1 for `SessionEnd` (src/codex-team-hooks.ts:79-81, 213-214).
- Projects or checkouts whose directory is gone are skipped (src/codex-team-hooks.ts:202-204, 208).
- An event with no wanted slot is removed. The plan yields null when no slot is left and the event had groups (src/codex-team-hooks.ts:251). The editor deletes that event (src/hooks.ts:2775-2778).
- If no event needs an entry and the file is missing, nothing is written (src/codex-team-hooks.ts:218).

**Shape of each entry.** Each event is an array of groups. A dispatcher group has no `matcher` key:
```
hooks.<Event>: [ { hooks: [ { type: "command", command, statusMessage: "teamai-team-<Event>", commandWindows, timeout } ] } ]
```
- The group is built at src/codex-team-hooks.ts:227-242. The types are `CodexHookEntry` (src/hooks.ts:150-160), `CodexHookMatcher` (src/hooks.ts:162-165) and `CodexHooksJson` (src/hooks.ts:167-170).
- `command` on POSIX is `bash -lc "teamai hook-dispatch <Event> --tool codex --team-hooks"`. Codex always uses `bash` (src/builtin-hooks.ts:344-348; `isCodexTool` at src/utils/tool-names.ts:59-62).
- `commandWindows` is `teamai hook-dispatch <Event> --tool codex --team-hooks`, with no shell wrapper (src/builtin-hooks.ts:380-382).
- A group is recognized as the dispatcher by the regex `\bteamai hook-dispatch [A-Za-z]+ --tool codex --team-hooks\b` (src/codex-team-hooks.ts:86, 89-91), tested on the group's first handler command (src/hooks.ts:593-595).

**Placement.** An existing dispatcher group is rewritten in place. A missing one is appended. Other groups keep their slots, so only removing an entry moves the groups after it (src/codex-team-hooks.ts:244-251; the comment at :193-197). The write goes through `editCodexHookFile` (src/codex-team-hooks.ts:222-252; the function at src/hooks.ts:2748-2753). Other top-level keys are kept (src/hooks.ts:2801, `{ ...doc, hooks: next }`). Nothing is written when nothing changed (src/hooks.ts:2797).

**Who writes and who removes.**
- Pull: `codexProject` is resolved (src/hooks.ts:5365), `codexHome` comes from `codexHomeHooksFile` (src/hooks.ts:5366), and `reconcileCodexDispatchers` runs after the main reconcile (src/hooks.ts:5419-5421). Per-checkout registration calls `setCodexDispatcherHooks` (src/hooks.ts:1806). On a failed reconcile it rolls the index back (src/hooks.ts:1817-1822).
- Removal: `stopCodexTeamHookDispatch` clears the index first (src/hooks.ts:1595-1619), then reconciles the file (src/hooks.ts:1626-1629). If the reconcile throws, it restores the records (src/hooks.ts:1632-1639). `uninstall` calls it (src/uninstall.ts:4277-4281, and `stopCodexDispatch` at :4421-4423).

**Runtime.** `teamai hook-dispatch <event> --tool codex --team-hooks` calls `runCodexDispatcher` (src/index.ts:1492-1500). That function reads the index on every call and returns 0 when no project is recorded (src/codex-team-hooks.ts:300-305). It finds the project from the payload `cwd` (src/codex-team-hooks.ts:310-316), picks the checkout's hooks (src/codex-team-hooks.ts:318-319), runs the matching hooks in parallel (src/codex-team-hooks.ts:323), and returns 2 if any hook blocked (src/codex-team-hooks.ts:330).

**Not verified.**
- `toolHomeOf` (used at src/locate.ts:579) is not defined in `src/locate.ts` (grep). The exact rule for a recorded Codex home that relocates the file is outside this note.
- The trust-approval bookkeeping inside `editCodexHookFile` (src/hooks.ts:2804-2811 and the `codexHookKey` helper) was read to the branch that decides whether to write. The approval keys for dispatcher groups are outside this note.
