# 51. Deep Branches, Round 7
<!-- search-anchor: Deep Branches, Round 7, scripts/agent-wait-budget.ts, src/resources/delivered-copies.ts, src/hooks-cmd.ts, scripts/verify/target.ts, scripts/verify/observer.ts, src/doctor.ts, src/models-cmd.ts, src/pull.ts, src/models/switch.ts, src/index.ts, waitedMs, allPassed, filesWritten, checkInvariants, classifyCopy, gitWaited, nodeWaited, ghWaited, otherWaited, fsWaited, fsAfter, dryRun -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: wait budget display values, verify observer start, models dry-run, doctor warning exit, hooks list dedupe, share and rescore gates, suite consumers, pull on an edited deployed skill |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code root: `/Users/blackened-blue/Desktop/codespaces/teamai-cli`, commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. All paths below are relative to that root. Read-only: no command was run that writes to `~/.teamai`, the team repo, or the repository. Line numbers were taken from `sed -n` and `grep -n` reads of the files at this commit.

## 1. Agent wait budget: display-only values and compared values

**Rule.** Each row has counts (`gitWaited`, `gitAfter`, `nodeWaited`, `nodeAfter`, `ghWaited`, `ghAfter`, `otherWaited`, `otherAfter`, `filesWritten`) and file-system fields (`fsWaited`, `fsAfter`), plus `waitedMs`. Only some values gate anything.

- **Compared against main (drives the "Agent wait grew" warning):** `WAITED` is `gitWaited`, `nodeWaited`, `ghWaited`, `otherWaited` (`scripts/agent-wait-budget.ts:69`). The change loop in `compareAgentWait` runs over `WAITED` only (`scripts/agent-wait-budget.ts:806-807`), and a row whose value rose is added to `grew` (`scripts/agent-wait-budget.ts:811`).
- **Displayed only, never compared against main:** the `*After` counts, `filesWritten`, `fsWaited`, `fsAfter`, and `waitedMs`. They appear in the table cells built from `COLUMNS` (`scripts/agent-wait-budget.ts:71`, `scripts/agent-wait-budget.ts:815-828`). `FILE_SYSTEM` (`scripts/agent-wait-budget.ts:70`) is shown but not in `WAITED`. The explanatory text states that file-system calls are "shown, not compared" and that the millisecond column "is not compared" (`scripts/agent-wait-budget.ts:839`). `waitedMs` is declared as "never compared" (`scripts/agent-wait-budget.ts:5`, `scripts/agent-wait-budget.ts:48-49`). A grep for `waitedMs`, `fsWaited` and `fsAfter` finds them only in the schema, measurement and display lines (`scripts/agent-wait-budget.ts:49-52`, `scripts/agent-wait-budget.ts:70`, `scripts/agent-wait-budget.ts:402-480`, `scripts/agent-wait-budget.ts:827`), never in `checkInvariants`.
- **Gating (exit code):** a growth in `grew` does not change the exit code. `--compare` prints the "Agent wait grew" line to stderr (`scripts/agent-wait-budget.ts:863`) and returns `reportFailures(head.failures)` (`scripts/agent-wait-budget.ts:865`). `reportFailures` returns 1 only when there are invariant failures (`scripts/agent-wait-budget.ts:874-878`).
- **Gating (invariants, in `checkInvariants`):**
  - A second run must not exceed its first run for any value in `COUNTS` (`scripts/agent-wait-budget.ts:68`, checked at `scripts/agent-wait-budget.ts:727-729`). `COUNTS` includes all the `*After` counts and `filesWritten`, but not the file-system fields or `waitedMs`.
  - Some row pairs must be equal across runs: `PROCESSES` for the pull pair (`scripts/agent-wait-budget.ts:72`, `scripts/agent-wait-budget.ts:733`); `WAITED` for the first-run PostToolUse pair (`scripts/agent-wait-budget.ts:734`); `COUNTS` for the second-run PostToolUse pair (`scripts/agent-wait-budget.ts:735`); `WAITED` for the SessionStart pair (`scripts/agent-wait-budget.ts:736`). Failures are pushed at `scripts/agent-wait-budget.ts:716`.
  - A run must take the fast path (`scripts/agent-wait-budget.ts:750`). `fastPath` is derived from the output lines (`scripts/agent-wait-budget.ts:469`), and `filesWritten` from the written list (`scripts/agent-wait-budget.ts:470`).
- **Entry point:** `main` prints the budget JSON for a measurement (`scripts/agent-wait-budget.ts:868-871`). `--compare` reads or measures the head, then compares it with main (`scripts/agent-wait-budget.ts:856-866`).

**Result.** Only `gitWaited`, `nodeWaited`, `ghWaited` and `otherWaited` decide a "grew" warning, and that warning never fails the run. The run fails only when an invariant in `checkInvariants` breaks.

**Not verified.** I did not read `scripts/agent-wait-budget.ts:740-785`, the rest of `checkInvariants`. I did not confirm whether any of those later lines compare a value I have not listed here.

## 2. Verify observer start: trigger, judging step, and order

**Trigger.** The observer starts only after the command has launched and only when a sandbox journal changes while the command runs.

1. The command is spawned (`scripts/verify/target.ts:125`). The watcher is constructed after the spawn (`scripts/verify/target.ts:127`).
2. `watchSandboxes` takes a baseline stamp of the journal directories (`scripts/verify/target.ts:213-214`). `sandboxJournalStamp` reads the `places` and `ops` subdirectories of every world home (`scripts/verify/target.ts:199-207`).
3. `look` starts the observer only when no observer exists yet and the stamp differs from the baseline (`scripts/verify/target.ts:217-219`, condition at line 218). `start` is `startWatching`, which imports `startObserver` (`scripts/verify/target.ts:186-190`) and, if the import or start throws, returns a stop that reports "NOT OBSERVED" (`scripts/verify/target.ts:191-194`).
4. A timer calls `look` every 1 second (`scripts/verify/target.ts:222`). `look` is also called once immediately (`scripts/verify/target.ts:224`). Because the stamp was taken synchronously just before, that first call starts nothing in practice.
5. A command that makes no sandbox never starts the observer (the doc comment at `scripts/verify/target.ts:209-212` states this).

**Order at stop.** After the child process exits and its output streams end (`scripts/verify/target.ts:150`, `scripts/verify/target.ts:158`), `watching.stop()` is awaited (`scripts/verify/target.ts:160`). `stop` clears the timer, takes one more `look` (so a journal change in the last second still starts the observer), then awaits the observer's `stop` if one was started (`scripts/verify/target.ts:227-231`).

**Observer polling.** `startObserver` (`scripts/verify/observer.ts:236`) polls every `POLL_MS`, which is 500 ms (`scripts/verify/observer.ts:34`, `scripts/verify/observer.ts:399`). Each poll is `look` (`scripts/verify/observer.ts:384-395`, `scripts/verify/observer.ts:397`). `look` runs `containers()` and `sbx()` in parallel, then the bwrap pass.

**Judging step.** The containers path judges each listed environment at `scripts/verify/observer.ts:304`. The sbx path judges at `scripts/verify/observer.ts:348`. Both call `judge` (`scripts/verify/observer.ts:264-267`), which calls `judgeEnvirons` (`scripts/verify/observer.ts:249`), which calls `judgeSandboxEnv` (`scripts/verify/observer.ts:255`).

`judgeSandboxEnv` (`scripts/verify/secrets.ts:102-117`) returns `leak` with the names of the variables that:
- hold the world's canary (`scripts/verify/secrets.ts:112`), or
- are not in the declared set and hold a host secret (`scripts/verify/secrets.ts:114`). `holdsSecret` checks that redaction would mask the value, or that the value is the secret's own short value under its own name (`scripts/verify/secrets.ts:104-109`).

Otherwise it returns `ok` (`scripts/verify/secrets.ts:117`).

**Stop of the observer.** `stop` clears its timer, waits for any running poll, polls once more, writes the records to `observed.jsonl` and returns the lines to show (`scripts/verify/observer.ts:401-405` for the start of `stop`, with the later lines of the same method following it).

**Not verified.** I did not confirm the exact order in which `containers()` and `sbx()` run inside the parallel `Promise.all` at `scripts/verify/observer.ts:386`, beyond the fact that both are awaited together. I did not read `scripts/verify/observer.ts:236-248` for the state set up before the first poll.

## 3. `teamai models switch --dry-run`: key prompt and output

**Key prompt.** Dry run suppresses the API key prompt. The prompt runs only when `!stored && !options.dryRun && isInteractive()` (`src/models-cmd.ts:659`). The `switch` command's own prompt for a missing key is therefore never shown in dry run.

**But dry run does not skip the error.** The next branch is `else if (!isApiKeyConfigured(stored) && !stored?.env)`, which throws `Profile <key> has no API key ... Run teamai models configure <key>` (`src/models-cmd.ts:680-681`). This branch does not check `dryRun`. So a dry run with no stored key and no environment variable name fails with an error and does not prompt. `isApiKeyConfigured` is `!!(stored?.value || (stored?.env && process.env[stored.env]))` (`src/models/profile.ts:866-868`).

`resolveProfile` (`src/models-cmd.ts:684`) throws the same kind of error when the key is not configured (`src/models/profile.ts:878-881`). This covers a stored env name whose variable is unset.

**Profile choice is not gated by dry run.** When no profile is named, `chooseProfile` builds its list and prompts with `askQuestion` (`src/models-cmd.ts:620`). Only the non-interactive check (`src/models-cmd.ts:605`) stops it. `dryRun` is passed to `teamContext`, not used to suppress this prompt (`src/models-cmd.ts:645`).

**Output.** The dry run reaches `switchModelProfile` with `dryRun` (`src/models-cmd.ts:687`). `switchModelProfile` in `src/models/switch.ts` skips the manifest lock and calls the unlocked function directly (`src/models/switch.ts:1520`). For each agent the success message is `"<agent> would switch to <profile>"` with status `switched` (`src/models/switch.ts:1708`). The same function skips writes when `dryRun` is set (`src/models/switch.ts:1662`, `src/models/switch.ts:1680`).

`printResults` prints each result as `status.padEnd(13)` followed by the message (`src/models-cmd.ts:329-340`). It sets `process.exitCode = 1` when a result is `failed` or `skipped`, and also `not-installed` or `unsupported` when agents were named explicitly (`src/models-cmd.ts:335-340`).

**Not verified.** I did not read the body of `switchModelProfileUnlocked` between `src/models/switch.ts:1530` and `src/models/switch.ts:1700` beyond the dry run lines above. Whether a dry run ever writes a file under a different gate is not confirmed.

## 4. `teamai doctor`: whether a warning counts as a pass, and the exit code

**Rule.** A warning is a pass. The outcome type is `boolean | 'warn'`, documented as "`'warn'` passes with something left for the member to do" (`src/doctor.ts:159-163`).

**Mapping.** A `'warn'` outcome becomes `{ ok: true, warning: true, fix }` (`src/doctor.ts:1128`). Only a `false` outcome becomes `ok: false`.

**Aggregation.** `allPassed` is `results.every((r) => r.ok)` (`src/doctor.ts:1251`). A warning has `ok: true`, so it does not clear `allPassed`. A package report that did not pass sets `allPassed` to false (`src/doctor.ts:1256`), but that is separate from warnings.

**Exit code.** `doctor` returns `allPassed` (`src/doctor.ts:1344` for the human path, `src/doctor.ts:1314` for the JSON path). The command sets `process.exitCode = 1` only when that value is false (`src/index.ts:438-440`).

**Result for a warn-only run.** `allPassed` is true, so the exit code is 0. The human output still shows the warning mark `⚠` for that check (`src/doctor.ts:1167-1170`), and the summary says "All checks passed!" (`src/doctor.ts:1338-1339`). With `--json`, the check has `ok: true` and `warning: true` (`src/doctor.ts:1306`, `src/doctor.ts:165-169`).

**Not verified.** I did not read each check to see which return `'warn'`. The rule above is the same for all of them because it is applied in `runChecks`.

## 5. `teamai hooks list` dedupe: which branches skip kiro, agy and pi

**Common filter.** Every tool in the scoped tool table is first filtered by `isAgentExcluded` (`src/hooks-cmd.ts:224`). This runs before the per-tool branches, so it applies to kiro, agy and pi too.

**kiro (`src/hooks-cmd.ts:226-229`).**
- Skipped when the user's `.kiro` directory does not exist (`src/hooks-cmd.ts:227`).
- Otherwise a row is pushed with `hasKiroHooks()` for the status (`src/hooks-cmd.ts:228`), then `continue` (`src/hooks-cmd.ts:229`).
- The branch never adds its file to `seenSettingsFiles` (the set is declared at `src/hooks-cmd.ts:221`), so no later tool is deduped against it.

**agy (`src/hooks-cmd.ts:232-236`).**
- Skipped when the `agy-hooks` adapter directory does not exist (`src/hooks-cmd.ts:233`).
- Otherwise a row is pushed with `hasAgyHooks()` for the status (`src/hooks-cmd.ts:235`), then `continue` (`src/hooks-cmd.ts:236`).

**pi (`src/hooks-cmd.ts:239-247`).**
- No existence check. A row is always pushed, with `hasPiHooks()` for the status (`src/hooks-cmd.ts:243`), then `continue` (`src/hooks-cmd.ts:247`).
- pi never reaches the dedupe below.

**Dedupe for all other tools (`src/hooks-cmd.ts:256-258`).** When the tool has a settings or hooks file path, that path is checked against `seenSettingsFiles`. If it is already there, the tool is skipped (`src/hooks-cmd.ts:257`). Otherwise the path is added (`src/hooks-cmd.ts:258`). The comment at `src/hooks-cmd.ts:209-220` explains that one settings file is listed once, for the enabled target that owns it, because Qoder CN shares Qoder's project file.

**Not verified.** I did not read the rest of `hooksList` after the rows are built (`src/hooks-cmd.ts:260-330`), so I cannot say how the rows are later rendered or whether a later pass removes duplicates again.

## 6. Workflow gating fields for share and rescore

Both gates are in `workflows/teamai-finished-sessions/WORKFLOW.yaml`, which is a folder workflow.

| Line | Step | Gate | Effect |
| --- | --- | --- | --- |
| `workflows/teamai-finished-sessions/WORKFLOW.yaml:23` | `share` | `if: length(steps.sessions.outputs.list) > 0` | Runs the `for_each` over the `sessions` list (`:24`), starting `teamai-share-session` for each finished session (`:25-26`), with `continue_on_failure: true` (`:27`). |
| `workflows/teamai-finished-sessions/WORKFLOW.yaml:31` | `lapsed` | `if: steps.sessions.outcome != 'cancelled' && steps.share.outcome != 'cancelled'` | Not a length gate. It runs `teamai score subjects --lapsed` (`:33`) unless the sessions step or the share step was cancelled. |
| `workflows/teamai-finished-sessions/WORKFLOW.yaml:39` | `rescore` | `if: length(steps.lapsed.outputs.list) > 0` | Runs the `for_each` over the `lapsed` list (`:40`), starting `teamai-score` for each subject with `label: ''`, `batch: false`, `demand: auto` (`:41-42`), `continue_on_failure: true` (`:43`). |

The `sessions` step lists finished sessions with `teamai session list --finished --publish ... --scorers ... --json` (`workflows/teamai-finished-sessions/WORKFLOW.yaml:17`).

A second gate in the share workflow is `workflows/teamai-share-session.yaml:15`, `if: length(inputs.scorers) > 0`. It controls only the `score` step (`:16-17`), which starts `teamai-score` for the session subject. The `publish` step is gated by `inputs.publish` (`workflows/teamai-share-session.yaml:9`).

**Not verified.** I did not confirm from the engine how a false `if` is recorded (skipped versus failed). The rule is quoted from the YAML only.

## 7. The suite consumer of `--suite`

**CLI option sites.**
- `teamai self-improvement run <scorer> --suite <dir>`, default `benchmarks/regressions` (`src/index.ts:995`). The description says the workflow must take inputs `scorer` and `suite` (`src/index.ts:994`).
- `teamai digest --scorer <scorer> --suite <dir>`, which covers failures (`src/index.ts:1427`).
- `teamai session list --suite <dir>`. It requires `--all` (`src/session-flow/session-cmd.ts:164`) and is documented at `src/session-flow/session-cmd.ts:789`.
- `teamai session show --team-session <name> --suite <dir>`. It requires `--team-session` (`src/session-flow/session-cmd.ts:264`) and is documented at `src/session-flow/session-cmd.ts:868`.
- `teamai benchmark run <suite>` takes the suite as a positional argument (`src/index.ts:1009-1010`).

**Workflows that read the suite.**

1. **`workflows/teamai-self-improvement.yaml`.** Input `suite` (`:5`). The `plan` step runs `teamai digest --json --scorer "$SCORER" --suite "$SUITE" --proposal teamai/self-improvement/$SCORER` (`:9`). The prompt tells the agent to write `<suite>/tasks/<id>.yaml` (`:32`). The default's regression tasks go in `benchmarks/regressions` (`src/self-improvement.ts:33`). In `src/digest-failures.ts`, the suite's tasks are read from origin's default branch with `git ls-tree -r --name-only <ref> -- <prefix><suite>/tasks/`, keeping only top-level `.yaml` files (`src/digest-failures.ts:196-197`, inside `tasksOnOrigin` which starts at `src/digest-failures.ts:179`). A suite that cannot be read produces an error envelope (`src/digest-failures.ts:47`).
2. **`workflows/teamai-sessions-to-tasks.yaml`.** Input `suite` is a directory such as `benchmarks/fix-auth` (`:6-7`). The `local` step runs `teamai session list --finished --all --within 30d --suite "$SUITE" --sizes "$SIZES" --json` (`:20-21`). The `pushed` step runs `teamai session list --all --suite "$SUITE" --sizes "$SIZES" --json` (`:29-30`). The `draft` step, gated on `length(steps.pick.outputs.picks) > 0` (`:50`), runs `teamai-session-to-task` for each pick with `suite: "{{ inputs.suite }}"` (`:53`, `:57`).
3. **`workflows/teamai-session-to-task.yaml`.** Input `suite` (`:8`). The `show` step runs `teamai session show ... --suite {{ inputs.suite }}` (`:24`). A shell step validates the value as `benchmarks/<suite>` or `benchmarks/<namespace>/<suite>` and fails otherwise (`:50-58`). The branch is `teamai/session-to-task/<suite>/<id>` (`:66`), and the proposed file is `<suite>/tasks/<id>.yaml` (`:69`).
4. **`workflows/teamai-benchmark.yaml`.** Input `suite` (`:5`). The `plan` step runs `teamai benchmark plan "$SUITE" ...` (`:9-10`). The suite is then run by the other steps in that workflow.

**Not verified.** I did not read the remaining steps of `teamai-benchmark.yaml` (after line 12) or the whole of `teamai-sessions-to-tasks.yaml` (after line 60), so I cannot say how the drafted tasks are counted or reported.

## 8. `pull` on an edited deployed SKILL.md, and what `--force` changes

**Where the decision is made.** `pullItem` in `src/resources/skills.ts` calls `keepsEditedCopy` for each target (`src/resources/skills.ts:1509`). If it returns true, the tool is marked as missing skills and the target is skipped (`src/resources/skills.ts:1510-1511`).

**`keepsEditedCopy` (`src/resources/delivered-copies.ts:679-704`).** It calls `judgeCopy` (`src/resources/delivered-copies.ts:680`) and branches on the verdict:
- `write` returns false, so the copy is written (`src/resources/delivered-copies.ts:682`).
- `keep` records the copy in `ledger.kept` (`src/resources/delivered-copies.ts:685`) and returns true (`src/resources/delivered-copies.ts:686`).
- `member` (anything else) returns true after recording it under `ledger.members`, or in `ledger.kept` when the copy has records in other checkouts (`src/resources/delivered-copies.ts:691-701`). The member branch is the one that names a link at the path, or a copy the member owns.

**`judgeCopy` (`src/resources/delivered-copies.ts:598-612`).**
- A copy that `isMembersCopy` says belongs to the member is `member` (`src/resources/delivered-copies.ts:599`, `isMembersCopy` starts at `src/resources/delivered-copies.ts:567`).
- No record for the copy (`previous` undefined) is `write` (`src/resources/delivered-copies.ts:601`).
- Otherwise the verdict comes from `classifyCopy` (`src/resources/delivered-copies.ts:605`). A `write` verdict becomes `keep` when a recorded skill gets a file at a path that the team now delivers, and that file is the member's (`src/resources/delivered-copies.ts:609-610`).

**`classifyCopy` (`src/resources/delivered-copies.ts:56-62`).**
- All files absent on disk: `write` (`src/resources/delivered-copies.ts:57`). Deleting the copy is how the member takes the team version back.
- A file is edited when it is recorded, its disk hash differs from the recorded hash, and the disk hash differs from what pull would write now (`src/resources/delivered-copies.ts:58`). If no file is edited: `write` (`src/resources/delivered-copies.ts:60`).
- Otherwise `keep`, with `teamChanged` set when the team's next hash differs from the record (`src/resources/delivered-copies.ts:62`).

A skill is one copy, kept whole. An edited `SKILL.md` therefore makes the whole skill `keep`.

**What happens after a keep.** `reportKept` names each kept copy (`src/resources/delivered-copies.ts:842`). Its comment says that the step for an edited copy is `pull --force` (`src/resources/delivered-copies.ts:836-838`). `reportKeptCopies` in `pull` calls it (`src/pull.ts:2528-2533`), and a non-zero count sets `membersFilesKept` (`src/pull.ts:2630`). When `membersFilesKept` is set, the checkout's revision is reset so the next pull does not take the fast path: `record.rev = FORCED_FULL_SYNC_REV` for a workspace, or `state[revisionField] = null` otherwise (`src/pull.ts:3246-3248`, with `FORCED_FULL_SYNC_REV` defined at `src/pull.ts:1139`).

**What `--force` changes.**
- The `--force` option is "Force full sync even if repo is unchanged" (`src/index.ts:272`).
- The fast path that skips a sync when the repo revision has not changed runs only when `!options.force` (`src/pull.ts:2324`).
- The session-start fetch cooldown is skipped when `force` is set (`src/pull.ts:240`).
- `--force` does not change the keep decision. `keepsEditedCopy`, `judgeCopy` and `classifyCopy` take no force input, and the `force` word appears in `src/resources/delivered-copies.ts` only in comments and messages (`src/resources/delivered-copies.ts:836`, `src/resources/delivered-copies.ts:862`, `src/resources/delivered-copies.ts:867`). A kept edited `SKILL.md` stays kept under `--force`. The way to take the team version is to delete the copy, so `classifyCopy` returns `write` (`src/resources/delivered-copies.ts:57`). The skill error message says the same: "delete it or run `teamai pull --force`" (`src/resources/skills.ts:1550`).

**Conflict between a comment and the code.** The comment at `src/resources/delivered-copies.ts:836-838` says "a plain pull after it would skip the sync". The code at `src/pull.ts:3246-3248` resets the revision after a kept copy, so a plain pull takes the full-sync path. The two statements do not match. Which one matches runtime behaviour is open: no pull was run, because this round is read-only. The code path is the evidence in this document.

**Not verified.** I did not read `src/pull.ts:2528-2630` in full to confirm which branch sets `membersFilesKept` through `ledger.failed` (`src/pull.ts:2614`). Only the 2630 call and the 2614 setter are read.

## Summary of marks
- Items covered: 8.
- Open: 1 (item 8, runtime behaviour of a plain pull after a kept copy).
- "Not verified" notes: 8, one per item.
- No run was made. Every runtime claim here comes from reading the code at the commit above.
