# 48. Deep Branches, Round 4
<!-- search-anchor: Deep Branches, Round 4, src/init.ts, src/local-agent.ts, src/utils/pending-learnings.ts, src/update.ts, src/index.ts, src/utils/prompt.ts, src/projects.ts, src/dry-run-guard.ts, manifest/projects.yaml, src/utils/git.ts, bindCurrentProject, bind-project, askQuestion, resolveProjectsForInit, loadProjectsManifest, inheritWorktreeBinding, bindWorkspaceToProject, doUpdate, isInteractive, initHttp, initSelfMode, loadLocalAgentConfig -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Branches: init's project prompt, `--project` resolution, the local-agent bind path, the `--dry-run` refusal for bind-project, the queued-learning refusal, and the `teamai update` npm failure |
| **Architecture layer** | As in the detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Queue lock for item 5 only |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |

Read-only reference for six branches of the teamai CLI, traced at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Paths are relative to the repository root `/Users/blackened-blue/Desktop/codespaces/teamai-cli/`. Each rule states the condition and the result, and cites the lines read. Items that could not be fully traced say what was searched.

---

## 1. init's interactive project prompt

**Rule.** `resolveProjectsForInit` runs only when `--project` is absent (`src/init.ts:677`). It loads the manifest (`src/init.ts:679`). With no manifest or zero projects, it returns no projects and shows no prompt (`src/init.ts:681`).

**What is shown.** The numbered list is logged first, one line per project as `N. id (name)`; the `(name)` part appears only when the project has a name (`src/init.ts:683-687`). Then the question is asked: `Project(s) for this directory (comma-separated numbers; press Enter for none): ` with an empty default (`src/init.ts:689-692`).

**What input is accepted.**
- Blank input, after trim: logs `This team repo declares projects: <ids>. Run \`teamai projects set <id>\` to activate one.` and returns no projects (`src/init.ts:694-701`).
- Otherwise the answer goes to `parseSelection` (`src/init.ts:703`; `src/utils/prompt.ts:204-232`). It accepts single numbers and ranges such as `1-3`, comma-separated (`src/utils/prompt.ts:210-229`). The prompt text says only "comma-separated numbers", but ranges are accepted too. Out-of-range numbers, `0`, and non-numeric parts return null (`src/utils/prompt.ts:217-227`).
- A null result throws `Invalid project selection. Choose numbers between 1 and N, separated by commas, or press Enter for none.` (`src/init.ts:705-709`). On success the selected ids are returned in selection order after sorting by index (`src/init.ts:711`; `src/utils/prompt.ts:231`).

**Non-terminal run.** `askQuestion` returns the default `''` without reading input when `isInteractive()` is false (`src/utils/prompt.ts:95-97`). `isInteractive()` is false when stdin is not a TTY, when `CI` is set, or when `TEAMAI_NONINTERACTIVE` is set (`src/utils/prompt.ts:27-31`). So a non-terminal run:
1. still prints the numbered list (`src/init.ts:683-687`);
2. receives `''` from `askQuestion` (`src/init.ts:689-692`);
3. takes the blank-input branch and returns no projects, with the "declares projects" hint (`src/init.ts:694-701`).
It does not throw. The reject branch in `askQuestion` (`src/utils/prompt.ts:100-102`) is not reached because a default is passed.

**Callers.** `initHttp` (`src/init.ts:1095`), `initSelfMode` (`src/init.ts:1820`) and `init` (`src/init.ts:2681`). Only `init` catches a thrown selection error. It logs the message and exits 1 (`src/init.ts:2681-2685`). The other two callers have no try around the call (`src/init.ts:1095`, `src/init.ts:1820`), so an invalid selection there propagates from their own callers. How that propagated error is shown depends on the callers of `initHttp` and `initSelfMode`, which this note does not read.

**Manifest load.** `loadProjectsManifest` returns null for an absent `manifest/projects.yaml` (`src/projects.ts:146-154`). An unreadable or unparsable file throws (`src/projects.ts:148-149`, `src/projects.ts:159-163`). The throw is not caught in `resolveProjectsForInit`.

`question()` (`src/utils/prompt.ts:74-83`) resolves only through the `rl.question` callback. The close handler at `:50` only clears `_rl`, so if stdin closes before an answer, the promise is not resolved here.

---

## 2. resolveActiveProjects in init

**Rule.** `resolveActiveProjects(repoPath, projectFlag)` resolves a `--project` value to project ids (`src/init.ts:595-665`). The only caller in `src/init.ts` is `resolveProjectsForInit`, and it is reached only when the flag is not undefined (`src/init.ts:677`). An explicit `--project ""` therefore also reaches this function and returns no projects (`src/init.ts:677` with `src/init.ts:599-606`). The init path comments that it refreshes the clone before this call so `all` expands against the current remote manifest (`src/init.ts:2416-2419`).

**Steps.**
1. Split on commas, trim each part, drop empty parts (`src/init.ts:599-602`).
2. If nothing remains, return `{ projects: [] }` (`src/init.ts:604-606`).
3. Load the manifest with `loadProjectsManifest` (`src/init.ts:608`; `src/projects.ts:146`). If it is null, throw `--project given but no projects manifest (manifest/projects.yaml) exists in the team repo.` (`src/init.ts:610-614`).
4. Compute the declared ids with `listProjectIds` (`src/init.ts:616`; `src/projects.ts:191-193`).
5. If the list contains the reserved selector `all` (`ALL_PROJECTS_SELECTOR`, `src/init.ts:572`):
   a. If other ids are listed alongside it, throw `--project "all" already covers every declared project; drop the other ids (got: ...)` (`src/init.ts:621-626`).
   b. If the manifest declares no projects, log a warning and return no projects (`src/init.ts:628-635`).
   c. If a real project has the id `all`, log a warning that every project is activated, including that one (`src/init.ts:641-647`).
   d. Return every declared id in manifest order (`src/init.ts:651`).
6. Otherwise, check each requested id against the declared set. An unknown id throws `Unknown project "<id>". Available projects: <ids or (none)>` (`src/init.ts:654-661`).
7. Return the requested ids with duplicates removed in first-seen order (`src/init.ts:664`; `dedupeIds` at `src/init.ts:575-579`).

**Helpers called.** `loadProjectsManifest` internally calls `readManifestFile`, `parseManifestOnce` and `checkProjectsManifest` (`src/projects.ts:150`, `src/projects.ts:156`, `src/projects.ts:165`). Their bodies are outside this note; the names come from the lines cited.

`log.warn` prints through `writeInfoLine`: to stdout normally, to stderr in stderr mode (`packages/shared/src/log.ts:55-61`, `:74-77`).

---

## 3. local-agent bind path

**Entry.** The `bind-project` command is registered at `src/index.ts:1571-1581`. Its action dynamically imports `./local-agent.js` (`src/index.ts:1576`) and calls `bindCurrentProject` with the parsed `--project-id` and the `--skip` flag (`src/index.ts:1577-1580`).

**Hop chain from `bindCurrentProject`** (`src/local-agent.ts:7685-7727`):

| Hop | Function (file:line) | What it does in the bind path |
|---|---|---|
| 1 | `bindCurrentProject` (`src/local-agent.ts:7685`) | Resolves the workspace; branches on `skip`; enrolls; binds |
| 2 | `resolveWorkspacePath` (`src/local-agent.ts:2485-2503`) | Returns undefined for an ephemeral task dir or a home dir; otherwise `git rev-parse --show-toplevel` (`src/local-agent.ts:2494`) and canonicalizes |
| 2a | `isEphemeralTaskDir` (`src/local-agent.ts:2466-2473`) | Checks for a WorkBuddy dated path segment |
| 2b | `isUserHomeDir` (`src/local-agent.ts:2475-2477`) | Compares the canonical path with the user home |
| 2c | `canonicalizeWorkspacePath` (`src/local-agent.ts:933-936`, body not read) | Resolves the absolute path |
| 3 | `loadLocalAgentConfig` (`src/local-agent.ts:1032-1040`) | Reads the local-agent config; returns null when the file is marked `disabled` (`src/local-agent.ts:1038`); the rest of its body is outside this note |
| 4 | `persistWorkspaceBinding` (`src/local-agent.ts:2137-2164`) | Writes the binding to the repo anchor and the workspace root, then `saveLocalAgentConfig` |
| 4a | `resolveAnchors` (`src/utils/git.ts:1821`, body not read) | Computes the repo anchor and workspace root |
| 4b | `saveLocalAgentConfig` (`src/local-agent.ts:1131-1136`) | Writes the config atomically |
| 5 | `inheritWorktreeBinding` (`src/local-agent.ts:2173-2193`) | For a worktree whose main checkout is bound or skipped, copies that binding |
| 6 | `bindWorkspaceToProject` (`src/local-agent.ts:2225-2254`) | Loads config, fetches projects, picks one, persists |
| 6a | `fetchUserProjects` (`src/local-agent.ts:1618-1620`, body not read) | Lists the account's projects |
| 6b | `promptForProjectBinding` (`src/local-agent.ts:2081-2121`) | Chooses a project, or none |
| 6c | `askViaTty` (`src/local-agent.ts:2065-2079`) | Asks only when interactive; otherwise returns null |
| 6d | `askQuestion` (`src/utils/prompt.ts:94-106`) | The shared prompt |

**Branches in `bindCurrentProject`.**
- `--skip`: resolves the workspace, loads the config (throws `Local agent not initialized. Run \`teamai init --http\` first.` when absent, `src/local-agent.ts:7693-7697`), then persists a `__skipped__` binding with id 0 for the workspace and its worktrees (`src/local-agent.ts:7699-7704`). The bind step is not reached.
- Otherwise: loads the config and throws the same error when absent (`src/local-agent.ts:7709-7713`). If the workspace has no binding and `inheritWorktreeBinding` does not copy one, it records a pending binding and logs `Workspace enrolled for local-agent sync: <path>` (`src/local-agent.ts:7715-7720`).
- It then calls `bindWorkspaceToProject`. A null return logs `No project bound.` (`src/local-agent.ts:7722-7726`).

**Project choice inside `bindWorkspaceToProject`.** With `--project-id`, the project is found by id and no prompt is shown (`src/local-agent.ts:2237-2238`). Without it, `promptForProjectBinding` is used (`src/local-agent.ts:2239`). An id that is not among the account's projects yields null, so the result is `No project bound.` and not an error (`src/local-agent.ts:2237-2241`, `src/local-agent.ts:7724-7726`). Whether `fetchUserProjects` can throw before that lookup is outside this note.

**Prompt branch.** With no projects, it returns null (`src/local-agent.ts:2085`). Non-interactive, it logs the projects and returns null (`src/local-agent.ts:2090-2098`). Interactive, it asks `Bind to a project? [y/N] ` (`src/local-agent.ts:2101-2103`). With one project, a yes binds that project (`src/local-agent.ts:2105`). With several, it asks `Select a project number (1-N, 0 to skip): ` (`src/local-agent.ts:2113`). Blank, `0`, or out-of-range input returns null (`src/local-agent.ts:2115-2120`).

The `inheritWorktreeBinding` path is traced only to its early returns (`src/local-agent.ts:2180-2183`); the body of `resolveAnchors` (`src/utils/git.ts:1821`) is outside this note.

---

## 4. bind-project under dry run

**Condition.** The global `--dry-run` option is defined at `src/global-options.ts:7` and registered on the program at `src/index.ts:130`. The `preAction` hook reads `thisCommand.opts().dryRun` (`src/index.ts:133`, `src/index.ts:149`, `src/index.ts:155`). When it is set, `dryRunRefusal(actionCommand)` runs (`src/index.ts:156`). A non-empty refusal makes `thisCommand.error(refusal, { exitCode: 1 })` (`src/index.ts:158`).

**Decision.** `dryRunRefusal` builds the command path from the command up to, but excluding, the root (`src/dry-run-guard.ts:197-201`). For `bind-project`, the path is `bind-project`. It returns undefined only if the path is in `DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:14`, `src/dry-run-guard.ts:219`). `bind-project` is not in that set. It is listed under `NO_DRY_RUN_PREVIEW` with the reason `writes the local-agent binding` (`src/dry-run-guard.ts:119`), but that reason is not printed; the generic message below is printed.

**Text.** `noDryRunPreview` returns `teamai bind-project has no --dry-run preview, nothing was run` (`src/dry-run-guard.ts:191-193`). This is the refusal printed to stderr via commander's `error` with exit code 1 (`src/index.ts:158`).

**Effect on the handler.** The refusal is raised in `preAction`, so the `bind-project` action at `src/index.ts:1575-1580` and `bindCurrentProject` (`src/local-agent.ts:7685`) are not run. `bindCurrentProject` calls `loadLocalAgentConfig()` with no options (`src/local-agent.ts:7693`, `src/local-agent.ts:7709`), so the dry-run flag is not passed down.

Commander's stderr formatting of `error()` is outside this note. A program-level `--dry-run` placed after the subcommand name is still read (tested with the commander bundled in the local VS Code install), so the check at `src/index.ts:155` sees it.

---

## 5. The pending-learnings queue refusal

**Queue location.** The queue is `pending-learnings/` under the data home in self mode, and beside the checkout's repo path otherwise (`src/utils/pending-learnings.ts:27-33`). `queueHome` is the parent of that directory (`src/utils/pending-learnings.ts:52-54`).

**Lock.** `queueLockPath` hashes the real path of the home into `<teamai home>/locks/queue-<hash>.lock` (`src/utils/pending-learnings.ts:44-49`). `acquireQueueLock` retries up to `QUEUE_LOCK_ATTEMPTS` = 30 times at `QUEUE_LOCK_RETRY_MS` = 100 ms (`src/utils/pending-learnings.ts:58-59`, `src/utils/pending-learnings.ts:80-85`). The source comment says that covers about three seconds (`src/utils/pending-learnings.ts:57`). If still held, it returns `acquired: false` (`src/utils/pending-learnings.ts:83`). `withQueueLock` maps that to `status: 'busy'` (`src/utils/pending-learnings.ts:94-96`).

**Check order inside `savePendingLearning`** (`src/utils/pending-learnings.ts:176-191`):
1. **Queue lock.** `withQueueLock` on `queueHome(localConfig)` (`src/utils/pending-learnings.ts:183`). Busy after the wait: refusal A.
2. **Install-changed check**, run under the lock (`src/utils/pending-learnings.ts:184`, `src/utils/pending-learnings.ts:113-139`). It reads `<getDataHome>/config.yaml` (`src/utils/pending-learnings.ts:114`; `getDataHome` at `src/types.ts:3876-3883`):
   a. File absent: cause `is gone` (`src/utils/pending-learnings.ts:117`).
   b. YAML does not parse: cause `cannot be read` (`src/utils/pending-learnings.ts:120-124`).
   c. `LocalConfigSchema.safeParse` fails: cause `cannot be read` (`src/utils/pending-learnings.ts:126-128`; schema at `src/types.ts:1026`, body not read).
   d. The install kind differs: cause `now names a <kind> install, not <loaded kind>` (`src/utils/pending-learnings.ts:132`; `installKind` at `src/utils/pending-learnings.ts:299-301`).
   e. The owner differs by `sameQueueOwner` (same kind and remote, `src/utils/pending-learnings.ts:315-317`): cause `now names <remote>, not <remote>`, with credentials redacted (`src/utils/pending-learnings.ts:134-136`).
3. Only if no check fired: create the directory and write the file, return `saved` (`src/utils/pending-learnings.ts:187-191`).

**Messages** (`src/utils/pending-learnings.ts:152-165`):
- A (busy): `Another teamai command is moving this project's queued learnings (<lockPath> is held). Nothing was saved. Run this again when it finishes.`
- B (changed): `This project's teamai install changed while this command ran (<configPath> <cause>). Nothing was saved. Run this again.`

**Other readers with the same checks.** `listPendingForInstall` (`src/utils/pending-learnings.ts:214-217`) and `readPendingForInstall` (`src/utils/pending-learnings.ts:238-241`) run the same lock and install-changed check and return the same `changed` and `busy` statuses (`src/utils/pending-learnings.ts:206-212`, `src/utils/pending-learnings.ts:231-236`).

`remotesMatch` and `redactGitCredentials` are outside this note, so the exact remote equivalence and redaction rules are not stated here. Which command surfaces refusal A or B to the member is outside this note.

---

## 6. teamai update npm failure

**Npm command.** In `doUpdate`, the install runs inside a `try` (`src/update.ts:1395-1407`). It calls `execFileAsync` with `resolveNpmCommand()` (`src/update.ts:1396`, `src/update.ts:116-135`), arguments `install -g <pkg>@<latest> --prefix=<target> --registry=<registry>` (`src/update.ts:1398-1404`), `timeout: INSTALL_TIMEOUT` (60000 ms, `src/update-policy.ts:6`) and `maxBuffer: 16 MiB` (`src/update.ts:1405`).

**Gate before the install.** With policy `skip`, no install runs (`src/update.ts:1296-1306`). With policy `prompt` and no TTY, the install does not run; the message is `Update available: v<current> → v<latest>. Run "teamai update" to upgrade.` (`src/update.ts:1367-1372`). An install also needs the update lock; a held lock logs `Another update is in progress, skipping` (`src/update.ts:1265-1271`, `src/update.ts:1389-1391`).

**Failure branch** (`src/update.ts:1486-1520`). The first matching rule sets the message:
1. The error message or `errno` code contains `EACCES`: `Permission denied. Run "teamai update" manually with appropriate permissions.` (`src/update.ts:1491-1492`).
2. `isInterruptedInstall` is true (`src/update.ts:92-100`): `Update was interrupted. Try again later.` (`src/update.ts:1493-1494`). That helper is true for `ETIMEDOUT`, a stdio max-buffer error, a message containing `ETIMEDOUT`, or a killed child (`src/update.ts:95-99`).
3. Otherwise: `Update failed: <error message>. Run "teamai update" manually.` (`src/update.ts:1495-1496`).

Then the function tries to restore the previous install. If it restored one, the message adds `Put the previous install back from <name>` and the restored command names (`src/update.ts:1504-1511`). If it did not, and the CLI entry is missing from the package directory, the message adds `<dir> is missing: reinstall with "npm install -g <pkg>".` (`src/update.ts:1512-1514`).

The message is logged with `log.warn`, persisted with `log.persist`, and recorded as failed with `setInstallationUpdate` (`src/update.ts:1516-1518`). The function returns `failed` (`src/update.ts:1520`).

**Caller effects.** `teamai update` sets `process.exitCode = 1` on `failed` (`src/update.ts:1578-1580`). The automatic hook path calls `doUpdate` with `automatic: true` (`src/hook-handlers.ts:507-508`) and does not set an exit code.

**Registered-copy path.** A different branch updates another registered npm copy (`src/update.ts:1274-1281`, body at `src/update.ts:1116-1213`). Its npm failure uses the message `Updating the registered copy at <prefix> failed: <reason>.`, with the same restore clause appended when a previous install is restored (`src/update.ts:1164-1175`). It returns false, so `doUpdate` returns `failed` (`src/update.ts:1281`).

The `<reason>` and `<error message>` text is Node's `execFile` error message, produced outside this repo, so its exact layout is Node's. `restoreInterruptedInstall` (`src/update.ts:172`) is described in `34_Module_Detail_Root_C.md` (update.ts section); `restoreInterruptedBins` (`src/update.ts:237`) was located by name only and its body was not read.
