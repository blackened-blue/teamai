# Deep Branches, Round 2: Guardian Stops, Place Keys, Workflow Markers, Codex Trust, Conformance Profiles, Hook Filter, Command Acceptance, Benchmark Output, Cancel Retry Pointer
<!-- search-anchor: Deep Branches, Round 2: Guardian Stops, Place Keys, Workflow Markers, Codex Trust, Conformance Profiles, Hook Filter, Command Acceptance, Benchmark Output, Cancel Retry Pointer, src/workflow-commands.ts, src/tool-instances.ts, src/workflow/conformance-interpreter.ts, src/hooks.ts, place.ts, src/workflow/fleet/guardian-stop.ts, src/workflow/runtimes/cancelled.ts, src/resources/resolver.ts, src/init.ts, src/workflow/place/place.ts, runtime_lost, teamItems, trustCodexHooks, acceptToolCommand, confirmStop, stopLeftOfClaim, stopLeftOperationOnRuntime, sessionHostPlace -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference

| Dimension | Key information |
|---|---|
| **Purpose** | Branch-level reference for nine conditions a validation run must answer. |
| **Repository root** | `/Users/blackened-blue/Desktop/codespaces/teamai-cli` (all paths below are relative to it) |
| **Commit** | `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Line numbers refer to this commit. |
| **Method** | Read and grep only. Cited lines were displayed with `cat -n`, `awk`, `sed -n` or `grep -n` at the pinned commit. Nothing was run, built, committed, started or written to `~/.teamai` or the team repo. |
| **Citation form** | `path:line` or `path:start-end`. Each claim cites the lines it rests on. |
| **Unverified marks** | A part that could not be traced says what was searched. Each section ends with a "Not verified" note. |

**Corrections to the brief, found while tracing:**

- Item 1: the guardian header comment runs from `src/workflow/fleet/guardian-stop.ts:30` to `:39`, not only `:30` to `:33`.
- Item 6: no "tool command gate" uses the phrase "hard security gate". The only occurrence is on `filterHandlersForConfig`, which filters hook handler registrations, not tool commands. The command acceptance check is `acceptToolCommand` (item 7).
- Item 7: `tools.json` holds two kinds of command acceptance (`tool` and `runtime`). `runtimes.json` is a separate store for folder runtime copies, not commands.
- Item 5: `src/workflow/conformance/` holds scenario sets only. The profile choice is in `src/workflow/conformance-interpreter.ts` and in the test runner.
- Item 9: the cancel command's own output does not point to a retry. The retry pointer is in `src/workflow/runtimes/cancelled.ts`. The pointer at `src/workflow-commands.ts:260` and `:266` belongs to the start and resume failure report.

---

## 1. Guardian first stop is unlocked

**Rule.** `runFleetGuardian` stops what a claim left, once the claim's fence has passed (`src/workflow/fleet/guardian-stop.ts:30-40`). It runs in this order:

1. **First stop, no lock.** `stopLeftOperationOnRuntime(config, { run, attempt, checkout: root })` runs before the loop and takes no run lock (`guardian-stop.ts:56`). Its result sets `isUnwritten` (`:59`). That flag is true when the stop landed and the claim is not a `workflow` kind. A stop that did not land is written later.
2. **Loop while the fence is held** (`:61`). While `isFenceHeld(fence, owner)` holds:
   - If the first stop is still unwritten, `confirmStop` writes it (`:62`).
   - `takeRunLock(config, run, ...)` runs `stopLeftOfClaim` under the run lock, with `waitMs: 0` (`:64-68`). If it wrote a stop that left nothing running, it calls `confirmStop` (`:67`).
   - If the lock is busy (`taken.kind === 'busy'`), it waits `LOCK_RETRY_MS` and tries again (`:70-71`).

**Why the first stop is unlocked.** The header states it: the first stop is "without the run's lock: a live member may be stopping it too, and a runtime's stop of what already stopped answers so" (`:31-34`). The lock constant comment says a live member holds the run's lock "for the whole step" (`:27`). A locked first stop would therefore wait out the whole step. The locked stop runs only after the member holding the lock is gone (`:64-71`).

**Result.** The first stop runs once, before any lock, and only the locked stop waits for the member. The order is: runtime stop (unlocked), then the locked `stopLeftOfClaim` in a retry loop while the fence is held.

**Citations.**
- `src/workflow/fleet/guardian-stop.ts:16` (the `kind` field, why a `workflow` claim is not written by the first stop)
- `src/workflow/fleet/guardian-stop.ts:27-28` (lock retry constant and its comment)
- `src/workflow/fleet/guardian-stop.ts:30-39` (header comment)
- `src/workflow/fleet/guardian-stop.ts:31-34` (why the first stop has no lock)
- `src/workflow/fleet/guardian-stop.ts:40`, `:53-56` (entry, config read, first stop)
- `src/workflow/fleet/guardian-stop.ts:57-59` (`isUnwritten`)
- `src/workflow/fleet/guardian-stop.ts:61-72` (loop, confirm, locked stop, retry)
- `src/workflow/runtimes/cancelled.ts:421` (signature of `stopLeftOperationOnRuntime`, the function the first stop calls)

**Not verified.**
- The claim that a runtime's stop "of what already stopped answers so" (`guardian-stop.ts:34`) is taken from the comment. The runtime stop is `stopLeftOperationOnRuntime` (`src/workflow/runtimes/cancelled.ts:421-440`): it returns `none` for a placement that is not external or is closed, asks the placed operation to stop, and returns `running` with the reason when it has not stopped.
- The claim that a live member holds the run lock for the whole step (`:27`) is taken from the comment. Member code was not read.

---

## 2. placeOf and placeHeldBy

**Key formats (placeOf).** `placeOf(lease, root)` returns a place key (`src/workflow/place/place.ts:58-64`):

- A `new` or `continue` workspace with a `clone` returns `cloneKeyOf(branch)` (`place.ts:59`). That is `clone:<branch>` (`src/workflow/place/clone.ts:99-100`).
- A `team` workspace returns `teamKeyOf(branch)` (`place.ts:61`). That is `team:<branch>` (`src/workflow/place/team.ts:49-50`).
- Anything else returns `lease.cwd ?? stepCheckout(root, branch)` (`place.ts:63`). That is a directory path, from `stepCheckout` (`src/workflow/worktree.ts:604`).

**How a key is built from a branch.** A string template: `clone:${branch}` and `team:${branch}`. The branch name is inserted as-is, with no escaping. The comment on `placeOf` says the key is what two attempts of one driver must not share, and that a clone keeps its key once prepared, because its directory is not known before (`place.ts:54-57`). The clone key comment says the key is "not a path" (`clone.ts:95-98`).

**What placeHeldBy returns.** `placeHeldBy(input)` returns `{ behind: AttemptId; dir: string } | undefined` (`place.ts:72`). Steps:

1. `sessionHostPlace` is `adoptedPlaceOf(config, run, branch)` for the lease's branch, if the lease has a workspace (`place.ts:74`). That function is at `place.ts:93-108`.
2. `places` is a set of `placeOf(lease, resolved root)`, plus `sessionHostPlace` if defined, plus the resolved `adopt` path if given (`place.ts:75`).
3. For each other attempt in `input.others`, it reads its place record (`place.ts:78`). It skips a record that is missing or in phase `finished`, `abandoned`, `retired` or `kept` (`place.ts:81`). If `places.has(recorded.dir)`, it returns `{ behind: other, dir: recorded.dir }` (`place.ts:83`).
4. Otherwise it returns `undefined` (`place.ts:86`).

The caller turns a result into a busy answer: `protocol.ts:584-586` returns `{ kind: 'busy', ...held }`.

**Observed mismatch (reading only, not run).** The set in step 2 can contain a key such as `clone:<branch>`, but step 3 compares it with `recorded.dir`. `recorded.dir` is a path: the place record's `dir` is `z.string()` (`src/workflow/place/record.ts:94`), and `openClone` returns `path.join(found.root, 'r')` (`clone.ts:188`) or a path from `scratchCloneRoot()` (`clone.ts:192`). As read, a `clone:` key can never equal a recorded clone directory, so the clone branch of `placeHeldBy` does not appear to match a clone that another attempt recorded. The same question applies to `team:` keys, which were not traced. Other code compares keys with keys: `src/workflow/drivers/local/local-driver.ts:1478` and `:1491-1492` compare `placeOfLease` values from in-flight leases, and `:1560` uses `placesBusy()`. A maintainer should confirm this with a test before relying on it.

**Citations.**
- `src/workflow/place/place.ts:54-57` (placeOf comment)
- `src/workflow/place/place.ts:58-64` (placeOf body)
- `src/workflow/place/place.ts:66-71` (placeHeldBy comment)
- `src/workflow/place/place.ts:72-87` (placeHeldBy body)
- `src/workflow/place/place.ts:74`, `:75`, `:78`, `:81`, `:83`, `:86`
- `src/workflow/place/place.ts:89-108` (adoptedPlaceOf comment and body, `:93` signature)
- `src/workflow/place/clone.ts:95-101` (cloneKeyOf comment and body, `:99-100`)
- `src/workflow/place/clone.ts:180` and `:188` (openClone signature and returned directory)
- `src/workflow/place/team.ts:46-51` (team key, `:49-50`)
- `src/workflow/place/record.ts:94` (the `dir` field, read by grep)
- `src/workflow/protocol.ts:577-589` (placeLeased, which calls placeHeldBy at `:584`)
- `src/workflow/worktree.ts:604` (stepCheckout signature, read by grep)
- `src/workflow/drivers/local/local-driver.ts:1478`, `:1491-1492`, `:1560` (key comparisons, read by grep)

**Not verified.**
- `teamKeyOf` (`src/workflow/place/team.ts:49-51`) returns `team:<branch>`. The match against a recorded team directory is outside this note. 
- Whether any caller converts a key into a directory before `placeHeldBy` sees the records: not traced.
- The mismatch is from reading only. No test was run.

---

## 3. Markers under workflows/: the depth limit

**Rule.** A workflow is a `.yaml` file, or a folder that holds `WORKFLOW.yaml`. The folder sits at one of two places:

- at the root of `workflows/`, as `workflows/<name>/WORKFLOW.yaml` (depth 1), or
- one namespace down, as `workflows/<ns>/<name>/WORKFLOW.yaml` (depth 2).

**The limit.** `folderPlacesOf(file)` returns the one- and two-segment prefixes of a `/`-separated path under the type's directory: `[1, 2].flatMap(...)` (`src/resources/resolver.ts:150-154`). `markerFolderOf` accepts a marker only when its folder is one of those places (`resolver.ts:161-167`). The workflow handler uses the same list: `folderOf` loops over `folderPlacesOf(item.name)` and checks `holdsMarker(dir, WORKFLOW_MARKER)` (`src/resources/workflows.ts:12-22`).

**The walker.** The team scan is `teamItems` (`resolver.ts:454-469`):

- It reads the root layer, with `readLayer(layout, team.root, dir, inheriting)` (`:457`).
- It then reads each namespace in `root.plain` (`:461-466`). A namespace directory that holds a folder marker, or is a symlink, is not a namespace and gives nothing (doc comment at `:480`).
- A subdirectory is a folder when `readFolderMarker` finds the marker (`:232-238`).
- `teamItems` is called at `:530`.

`Resources.walk` (`resolver.ts:621-660`) walks at any depth, but its callers are rules (`src/resources/rules.ts:84`, `:1692`) and uninstall (`src/uninstall.ts:412`). Workflows do not use it.

**Result.** Given `workflows/a/WORKFLOW.yaml` and `workflows/a/b/WORKFLOW.yaml`, both are read as folder workflows. Given `workflows/a/b/c/WORKFLOW.yaml`, the marker is not read as a folder workflow, because the namespace layer ignores its own `plain` entries.

**Citations.**
- `src/folder-markers.ts:20` (`workflows: { marker: 'WORKFLOW.yaml' }`)
- `src/resources/resolver.ts:121` (workflows layout)
- `src/resources/resolver.ts:150-154` (folderPlacesOf, the depth limit)
- `src/resources/resolver.ts:161-167` (markerFolderOf)
- `src/resources/resolver.ts:232-238` (readFolderMarker, read by grep)
- `src/resources/resolver.ts:454-469` (teamItems)
- `src/resources/resolver.ts:480` (namespace doc comment)
- `src/resources/resolver.ts:530` (teamItems call, read by grep)
- `src/resources/resolver.ts:621-660` (walk, any depth)
- `src/resources/workflows.ts:4`, `:12-22` (import of WORKFLOW_MARKER, folderOf)
- `src/resources/rules.ts:84`, `:1692` and `src/uninstall.ts:412` (the only `Resources.walk` callers, read by grep)

**Not verified.**
- `WORKFLOW_MARKER`'s value (imported from `src/workflow/folder.ts`). `WORKFLOW_MARKER` is `FOLDER_MARKERS.workflows.marker` (`src/workflow/folder.ts:22`), which is `WORKFLOW.yaml` (`src/folder-markers.ts:20`).
- `WorkflowsHandler.scanTeamForPull` is at `src/resources/repo-resource.ts:287`. Whether it reaches `teamItems` for workflows is outside this note.
- The default layer's workflows, which use the same scan. Not traced.

---

## 4. init's Codex trust path (src/init.ts 1212 to 1214)

**Code.** `reconcileHooksForInit` (`src/init.ts:1196-1215`) runs reconcile in a `try` (`:1203-1205`), logs and returns from a `catch` (`:1206-1211`), and then runs this in a `finally` (`:1212-1214`):

```
} finally {
    // Git-hook installation can fail after the Codex hooks were written.
    reportCodexTrust(await trustCodexForScope(teamConfig, localConfig, { filterAgents, force: true }), 'all');
}
```

**Condition.** The `finally` block runs after the `try` completes, after the `catch` returns early, and after a throw is logged. Codex trust is therefore attempted on every `reconcileHooksForInit` call, whatever the reconcile result. `force: true` skips the fingerprint cache check (`src/hooks.ts:5012`: `if (!opts.force && last.codexTrustFingerprint === ...)`), so the trust pass always runs.

**What trustCodexForScope does** (`src/hooks.ts:4999` onward):

- It returns `undefined` when there are no targets (`hooks.ts:5006`).
- It returns `{ kind: 'disabled' }` when `localConfig.codexTrustEnabled === false` (`hooks.ts:5008`).
- Otherwise, for each target it either returns `{ kind: 'unaccepted' }` for an unaccepted target, or calls `trustCodexHooks` (`hooks.ts:5025-5029`). When the target has a project, it records project trust in state (`hooks.ts:5029-5037`).
- It combines the passes (`hooks.ts:5042`). It saves the fingerprint only when the result is cacheable (`hooks.ts:5044-5050`).

The init call passes no `ask`, so an unaccepted target is not asked about: `opts.ask` is undefined, which makes the `acceptedCodexTarget` branch at `hooks.ts:5027` unreachable from init. This is an inference from the code as read.

**Result.** `reportCodexTrust(..., 'all')` prints the outcome. The `'all'` argument and the report body were not read.

**Citations.**
- `src/init.ts:9` (import of `reportCodexTrust` and `trustCodexForScope`)
- `src/init.ts:1196-1200` (reconcileHooksForInit signature)
- `src/init.ts:1203-1205` (try block)
- `src/init.ts:1206-1211` (catch block)
- `src/init.ts:1212-1214` (finally block, the Codex trust call)
- `src/hooks.ts:4985-4998` (trustCodexForScope comment)
- `src/hooks.ts:4999-5003` (signature)
- `src/hooks.ts:5004`, `:5006` (targets, no-targets return)
- `src/hooks.ts:5008` (disabled return)
- `src/hooks.ts:5012` (force check on the fingerprint cache)
- `src/hooks.ts:5025-5029` (per-target loop, unaccepted branch, `trustCodexHooks` call)
- `src/hooks.ts:5027` (acceptedCodexTarget gated on opts.ask)
- `src/hooks.ts:5029-5037` (onProjectTrusted, state write)
- `src/hooks.ts:5039-5040`, `:5042` (pass collection, combined result)
- `src/hooks.ts:5044-5050` (cacheable fingerprint and state write)

**Not verified.**
- `trustCodexHooks` is at `src/codex-trust.ts:586` and `reportCodexTrust` at `src/hooks.ts:306`. Their bodies are outside this note.
- The claim that init never passes `ask` is from the call at `src/init.ts:1214`, which passes `{ filterAgents, force: true }` only.

---

## 5. Conformance profile selection

**Where it lives.** `src/workflow/conformance/` holds scenario sets: `run.ts`, `git.ts`, `place.ts`, `confined.ts`, `primitives.ts`, `delivery.ts`. The profile list, its selection and its skip rule are in `src/workflow/conformance-interpreter.ts`, and the runner loop is in the test file.

**Profiles.** `DRIVER_PROFILES` (`conformance-interpreter.ts:117-161`) has eight keys: `local`, `session`, `external`, `skill`, `skill-bare`, `t3`, `paseo` and `sandbox`. Each has a `kind` and a `can` object.

- `DRIVERS_UNDER_TEST` = `local`, `skill`, `skill-bare` (`:166`).
- `PROFILES_UNDER_TEST` = the drivers under test, plus `t3`, `paseo` and `sandbox` (`:173`).

**How a profile is chosen.** Each scenario operation has an `as` field. `local` stands for the driver under test when `as` is omitted (`:183-185`). `profileDriver` gives the identity from `DRIVER_PROFILES[profile].kind` (`:176-178`). In `runConformanceScenario`, `speaker` maps an `as` that stands for the driver under test to the runner's `profile` argument, and leaves any other `as` as given (`:399`).

**What it checks.** `profileLacks(profile, scenario)` (`:351-359`) returns a reason, or undefined:

- If the profile can run commands (`can.exec !== false`), it returns undefined.
- If the profile has `exec: false` and the scenario's workflow YAML runs a command (`runsCommands`), it returns the reason "exec for its command or setup step".
- Otherwise it returns undefined.

`speaksAsDriverUnderTest` (`:365-390`) decides whether a scenario's answers differ by profile. It is true when `refusedBy` is set, or when an operation's `as` stands for the driver under test.

**Runner.** `workflow-conformance.test.ts:24` runs `describe.each(PROFILES_UNDER_TEST)`. At `:26-29`, each scenario with a `profileLacks` reason is skipped with `it.skip`. At `:50-73`, the "makes the same calls under every profile" check runs only the profiles for which `profileLacks` is undefined (`:52`).

**Citations.**
- `src/workflow/conformance-interpreter.ts:80` (`refusedBy`)
- `src/workflow/conformance-interpreter.ts:111-116` (DRIVER_PROFILES comment)
- `src/workflow/conformance-interpreter.ts:117-161` (DRIVER_PROFILES)
- `src/workflow/conformance-interpreter.ts:165-166` (DRIVERS_UNDER_TEST and comment)
- `src/workflow/conformance-interpreter.ts:168-173` (PROFILES_UNDER_TEST and comment)
- `src/workflow/conformance-interpreter.ts:175-178` (profileDriver)
- `src/workflow/conformance-interpreter.ts:180-185` (`as` and local comment)
- `src/workflow/conformance-interpreter.ts:346-359` (profileLacks comment and body)
- `src/workflow/conformance-interpreter.ts:361-390` (speaksAsDriverUnderTest)
- `src/workflow/conformance-interpreter.ts:397-399` (runConformanceScenario, speaker)
- `src/__tests__/workflow-conformance.test.ts:6` (import), `:24`, `:26-29`, `:50-52`, `:73`
- `src/workflow/conformance/run.ts:1-8` (imports, read to confirm no profile list is defined there)

**Not verified.**
- `runsCommands` walks the parsed YAML (`src/workflow/conformance-interpreter.ts:339-343`). `standsForDriverUnderTest` is outside this note.
- The CLI-level runners in `src/__tests__/e2e/workflow-conformance*.test.ts` were not read. They import the same profile list, per the grep.

---

## 6. The filter function and "not a hard security gate"

**The function.** `filterHandlersForConfig(registry, localConfig)` (`src/hook-handlers.ts:1472-1485`). It filters the hook handler registry. It does not gate tool commands.

- With no config, it keeps handlers whose `requiresConfig` is not `true` (`:1476-1478`).
- With `localConfig.repo.kind === 'http'`, it drops handlers with `gitOnly === true` (`:1480-1482`).
- Otherwise it returns the whole registry (`:1484`).

**Callers.** `src/hook-dispatch-cli.ts:627` calls it with `buildHandlerRegistry()`. `src/hook-handlers.ts:42` and `:49` refer to it in comments.

**What the comment says.** The comment on the function (`hook-handlers.ts:1466-1470`) says the gate is keyed on teamai's configured source, not on the working directory's git remote. It then says the gate is "intentionally NOT a hard security gate". The reason given: "HTTP write ops are still enforced at execution time by assertNotReadOnly()" (`:1469-1470`). The guard is at `src/read-only.ts:10-14`. It throws for an `http` repo with a read-only message.

**Correction to the brief.** The phrase "tool command gate" does not match this code. The check that decides whether a team tool's command may run is `acceptToolCommand` (`src/tool-instances.ts:802-810`), which is an acceptance check, not a filter. A grep for "tool command", "toolCommand" and "commandGate" in `src/` found no gate with those names.

**Citations.**
- `src/hook-handlers.ts:42`, `:49` (references to filterHandlersForConfig in comments)
- `src/hook-handlers.ts:1466-1471` (comment; `:1469` holds "hard security gate")
- `src/hook-handlers.ts:1472-1485` (function)
- `src/hook-handlers.ts:1476-1478`, `:1480-1482`, `:1484` (branches)
- `src/hook-dispatch-cli.ts:627` (caller, read by grep)
- `src/read-only.ts:8-14` (assertNotReadOnly comment and body)
- `src/tool-instances.ts:802-810` (acceptToolCommand, for the correction)

**Not verified.**
- `assertNotReadOnly` has 8 non-test call sites in `src/` (grep), plus a comment at `src/hook-handlers.ts:1470`. Whether they cover every HTTP write path is outside this note.
- That no other gate filters tool commands: searched for "tool command", "toolCommand" and "commandGate" in `src/`. No other match was opened.

---

## 7. Command acceptance: tools.json and its accepted list

**The file.** The path is `trustFile()` = `path.join(getTrustDir(), 'tools.json')` (`src/tool-instances.ts:648-650`). The key that lists accepted commands is `accepted`. The schema is `TrustFileSchema` (`:644-646`): an array of `{ kind?: 'runtime', name, revision, acceptedAt }`. An entry with no `kind` is a tool.

**The reader.** `readTrust()` (`tool-instances.ts:751-753`) reads the file and passes the text to `trustOf` (`:655-661`). `trustOf` returns `{ accepted: [] }` when the file is missing or does not parse.

**How the list is checked.**

- The subject is a `TeamCommand` (`src/tool-instances.ts:669-671`): a `tool` or `runtime` command with its `name`, `command`, `file` and `revision` (the content hash); a `tool` also has `extends`. `toolCommandOf` (`:756-758`) builds it from an instance.
- `accepts(entry, subject)` (`:695-697`) matches when `(entry.kind ?? 'tool') === subject.kind` and the names are equal.
- `acceptTeamCommand` (`:705-741`) returns ok when `trust.accepted.some((entry) => accepts(entry, subject) && entry.revision === subject.revision)` (`:711`). `revision` is the file content hash.
- If the answer is not in the list and an `ask` is given, a yes writes a new entry under `${trustFile()}.lock` (`:723-733`). Any other answer is refused as `declined`, and an `ask` that returns nothing as `unanswered` (`:740`). Without an `ask`, the result is refused as unattended (`:743-745`).
- `acceptedCommandOf` (`:765-778`) does the same check synchronously, without asking (`:777`).

**Runtime-kind commands.** `workflow/runtimes/locate.ts:515-518` calls `acceptTeamCommand` with `kind: 'runtime'`. The `kind: 'runtime'` entry is written to the same `tools.json` (`tool-instances.ts:724`).

**runtimes.json (separate store).** `src/workflow/runtimes/locate.ts:343-347` defines a different schema: `accepted` of `{ dir, revision, acceptedAt }`, at `getTrustDir()/runtimes.json` (`:346`). It is written at `:553`. It holds folder-runtime copies, not command acceptances.

**Citations.**
- `src/tool-instances.ts:644-646` (TrustFileSchema)
- `src/tool-instances.ts:648-650` (trustFile path)
- `src/tool-instances.ts:655-661` (trustOf)
- `src/tool-instances.ts:695-697` (accepts)
- `src/tool-instances.ts:705-711` (acceptTeamCommand, check at `:711`)
- `src/tool-instances.ts:712-733` (ask, write under lock; entry at `:724`)
- `src/tool-instances.ts:743-745` (unattended refusal)
- `src/tool-instances.ts:751-753` (readTrust)
- `src/tool-instances.ts:765-778` (acceptedCommandOf, check at `:777`)
- `src/tool-instances.ts:802-810` (acceptToolCommand)
- `src/workflow/runtimes/locate.ts:343-347` (runtimes.json schema and path)
- `src/workflow/runtimes/locate.ts:515-518` (runtime-kind acceptance call)
- `src/workflow/runtimes/locate.ts:553` (runtimes.json write, read by grep)

**Not verified.**
- `revision` is `sha256(text)` of the declared file's text (`src/tool-instances.ts:228`).
- `getTrustDir()` and `withFileLock` (`src/update.js`): not read.
- `uninstall.test.ts:805` and `:819` read both files by name. The uninstall code that removes them was not traced.

---

## 8. writeStepOutput: benchmark-only use

**Definition.** `writeStepOutput(answer)` (`src/workflow-commands.ts:1960-1970`). On a failure it logs `code: message` with `log.error` and sets `process.exitCode = 1` (`:1962-1966`). Otherwise it writes `JSON.stringify(answer.output)` to stdout (`:1969`). Its comment says it is "a benchmark verb that runs as a step" (`:1960`).

**Callers.** The grep over `src/` and `scripts/` found only these uses, all in `src/workflow-commands.ts`:

- `benchmarkPlan(suite, options)` (`:1972-2001`), with failure calls at `:1978`, `:1986`, `:1994` and the final call at `:2000`. Its comment says it is "the step that plans a benchmark run" (`:1972`).
- `benchmarkReport()` (`:2012-2017`), with the call at `:2016`. Its comment says it is "the `finally` step that reports a benchmark run" (`:2012`).

Both set `setStderrOnly(true)` (`:1974`, `:2014`), so stdout carries only the JSON answer.

**Result.** The two benchmark verbs, `teamai benchmark plan <suite>` and `teamai benchmark report`, are the only users. The failure path exits with 1.

**Citations.**
- `src/workflow-commands.ts:1960-1970` (writeStepOutput)
- `src/workflow-commands.ts:1961-1967` (failure branch)
- `src/workflow-commands.ts:1969` (stdout branch)
- `src/workflow-commands.ts:1972-1974` (benchmarkPlan comment and start)
- `src/workflow-commands.ts:1978`, `:1986`, `:1994` (failure calls)
- `src/workflow-commands.ts:2000` (plan output call)
- `src/workflow-commands.ts:2012-2016` (benchmarkReport comment, `:2014` stderr, `:2016` output)

**Not verified.**
- The benchmark suite workflow calls `teamai benchmark plan` as its step (`workflows/teamai-benchmark.yaml:9`).

---

## 9. The cancel path's retry pointer

**The cancel command.** `workflowCancel` (`src/workflow-commands.ts:1360-1395`) runs through `workflowControl` (`:1267-1280`), which writes only `writeEnvelope(await operation(...))` (`:1279`). Without a live driver it calls `cancelRun` (`src/workflow/run-controls.ts:289-296`). The default failure there is `'Cancelled by teamai workflow cancel'` (`run-controls.ts:294`). Neither path prints a retry command.

**The retry pointer on the cancel path.** `stopCancelledAttempts` (`src/workflow/runtimes/cancelled.ts:49`) calls `stopAttempt` (`:343`) for each attempt left running. Within it:

- `:96`: `lost` is a step with `status === 'failed'`, `step.attempt === attempt`, and failure code `runtime_lost` or `CANCEL_FAILED`. `CANCEL_FAILED` is the string `'cancel_failed'` (`packages/runtime-protocol/src/protocol.ts:161`).
- `:97`: `retry: { run, step: lost.id }` is passed only when `lost` exists.
- `:381`: if the close did not fail (`!notClosed`), it builds `then` at `:384`: `` ` Then run: ${retryCommand(retry)}` `` when `retry` is set.
- `:386-387`: it logs with `log.info`, adding `then` to the message whether the place was closed fresh or was an earlier kept close.

`retryCommand` (`src/workflow/runtimes/retry-command.ts:9-11`) returns `` `teamai workflow retry ${run} ${stepArgument(step)}` ``.

**Condition.** The pointer is printed only when a failed step of that attempt has failure code `runtime_lost` or `cancel_failed`, and the stop closed the place. If the close failed, the path at `:392` prints a release hint instead: `run teamai workflow cancel <run> --release <attempt>`.

**Not the cancel path.**

- `src/workflow-commands.ts:260` and `:266` print "Retry it with ... then continue the run with teamai workflow resume". They sit in `explainFailedSteps` (`:223-224`), which `writeDriven` calls at `:88` and the shortcut calls at `:959`. These run on start, resume and drive, not on cancel.
- `src/workflow/run-controls.ts:651` sets `'Cancelled by teamai workflow retry'` on attempts that a retry cancels. That is the reverse direction.
- `src/workflow/drivers/local/local-driver.ts:356`, `:406` and `:416` are refusals from the local driver. They name `teamai workflow retry` and, at `:406`, `teamai workflow cancel ... --release`. They are not output of the cancel command.

**Citations.**
- `src/workflow-commands.ts:88` (writeDriven calls explainFailedSteps)
- `src/workflow-commands.ts:223-224` (explainFailedSteps comment and signature)
- `src/workflow-commands.ts:260`, `:266` (failure report retry pointers)
- `src/workflow-commands.ts:959` (shortcut call)
- `src/workflow-commands.ts:1267-1280` (workflowControl)
- `src/workflow-commands.ts:1360-1395` (workflowCancel)
- `src/workflow/run-controls.ts:289-296` (cancelRun signature)
- `src/workflow/run-controls.ts:294` (default cancel failure text)
- `src/workflow/run-controls.ts:651` (retry-side failure text)
- `src/workflow/runtimes/cancelled.ts:49` (stopCancelledAttempts)
- `src/workflow/runtimes/cancelled.ts:95-97` (lost step condition and retry argument)
- `src/workflow/runtimes/cancelled.ts:343` (stopAttempt signature)
- `src/workflow/runtimes/cancelled.ts:381-387` (close check and pointer text)
- `src/workflow/runtimes/cancelled.ts:392` (release hint on a failed close)
- `src/workflow/runtimes/retry-command.ts:9-11` (retryCommand)
- `packages/runtime-protocol/src/protocol.ts:161` (CANCEL_FAILED value)
- `src/workflow/drivers/local/local-driver.ts:356`, `:406`, `:416` (driver refusals that name retry)

**Not verified.**
- `log.info` prints through `writeInfoLine` (`packages/shared/src/log.ts:55-61`, `:66-69`): stdout normally, stderr in stderr mode, and nothing in silent mode.
- That `step.attempt` is set on every `runtime_lost` step: not traced. The writer of `runtime_lost` at `src/workflow/confined-step.ts:293` was read by grep only.
- No command was run to observe the output.
