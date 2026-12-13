# 44 Deep Branches: Workflow
<!-- search-anchor: Deep Branches: Workflow, child-brief.ts, tick.ts, worktree.ts, src/workflow/drivers/local/local-driver.ts, src/workflow/handoff.ts, src/workflow/place/created.ts, transitions.ts, created.ts, place.ts, src/workflow/drivers/skill/skill-runner.ts, past_cap, tryAt, usage_limited, usage-hit, limitedTools, forgetGoneWorktrees, parseSnapshot, readOrigin, gitPath, runSetup, runConfinedStep, workspaceMismatch -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches of workflow modules that the detail documents did not cover. |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Scope: six branches of the workflow code that the validation run could not answer.
Source: teamai-cli at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`, read-only.
Paths are relative to the repository root. Citations are `file:line`.
A part that was not traced says what was searched.

---

## 1. Child brief: "How to work" rule for each `changes` value

**Source.** `src/workflow/drivers/skill/child-brief.ts:57` (the four values), with their meaning in the JSDoc at `:53-56`. The "How to work" block is `:100-107`. The shell note is `:108-111`. The report-once line is `:112`. The `changed` note is `:83-85`. The result examples are `:73-81`.

**Who picks the value.** `src/workflow/drivers/skill/skill-runner.ts:316` reads the lease fields. `:345` sets:
`confined ? 'confined' : writes ? 'commit' : interactive && place === 'checkout' && !readOnly ? 'keep' : 'none'`.
So `confined` wins first, then `writes`, then an interactive step in the person's checkout, and everything else is `none`.

**Rule per value.**

- **`commit`** (`child-brief.ts:103`): work in `dir`. "Leave git to TeamAI. It commits the paths you list in `changed`, then pushes that branch." The done and failure examples include `changed` (`:76`, `:80`). The `changed` note (`:84`) asks for every created, edited, renamed or deleted path, relative to the place. A rename or copy lists both the old and new path. TeamAI commits only the listed paths.
- **`keep`** (`child-brief.ts:104`): work in the person's checkout. "What you change stays there; TeamAI commits nothing." "Leave git to the person." The examples omit `changed` (`:77`, `:81`), and the note is empty (`:85`).
- **`none`** (`child-brief.ts:105`): work in `dir` and read only. "Do not change files here: the step only reads them, and TeamAI fails a step that leaves a change." "Leave git to TeamAI." The examples omit `changed` (`:77`, `:81`).
- **`confined`** (`child-brief.ts:106`): "Read only the files in `dir`. Read nothing outside it, not the repository, nor anything from the session that started you: the step is answered from that directory alone." "Change nothing there." The shell note at `:108-111` is skipped for `confined` (`...changes === 'confined' ? [] : [...]`), so the child is not told about the run-dir or workflow-dir env. `skill-runner.ts:333` sets `workDir = confined ? confined.dir : dir`.

**Common to all values.** Run one teamai command, the report, once, at the end (`:112`). Write the result JSON to the attempt result path (`:116`), with `output` matching the declared schema (`:117`). A child (`by === 'child'`) ends with the report's reply (`:120`). Any other `by` reports and then goes on with the run (`:121`).

**Not verified.**
- **`confined` enforcement.** The brief text is the only rule traced here. Whether the launched child tool is actually sandboxed to `dir` is outside this note. `skill-runner.ts` runs a `confined` stage through `runConfinedStep` (`src/workflow/drivers/skill/skill-runner.ts:134`).
- **`none` enforcement.** The brief says "TeamAI fails a step that leaves a change". The engine check traced is `src/workflow/engine.ts:3247-3249` inside `workspaceMismatch` (`:3233`). It refuses a `changes` report only when `readOnly` is set or the branch or base differs from the contract. Read-only is set by `engine.ts:553` (`workspace: read-only`) and `engine.ts:3243` (`contract.mode`). Whether every `none` step leases a read-only contract is outside this note. A `none` step without one is not refused at `:3247` for a change on its own branch. `readOnly` is also a skill-side field (`transitions.ts:165`).

---

## 2. Usage limits: epoch input and the `past_cap` condition

**Source.** `src/workflow/usage-limits.ts`. The default cap is `WAIT_CAP_MS = 6 * 3_600_000` (`:17`), used as the default `capMs` in `open` (`:194`).

### (a) Epoch-number input and seconds versus milliseconds

- `resetOf(text, { now, zone })` at `:108`. Its doc is `:102-107`.
- The epoch regex is `:109`: `/limit reached\|(\d{9,13})\b/i`. It matches "limit reached|" followed by 9 to 13 digits, with a word boundary after.
- The unit rule is `:111`: `epoch[1].length > 10 ? Number(epoch[1]) : Number(epoch[1]) * 1000`.
  - 9 or 10 digits: seconds, multiplied by 1000.
  - 11 to 13 digits: already milliseconds, used as-is.
- The epoch branch is tried first (`:109-111`), before the "try again in" form (`:112`).
- A reset not after `now` is not a real reset. `hit` treats it like a missing reset: `:247-249`. The tries counter then spaces the retries.
- Test evidence: `src/__tests__/workflow-usage-limits.test.ts:19` pins `"Claude AI usage limit reached|1794150000"` (10 digits, seconds) to `2026-11-08T15:00:00Z`. `:18` shows the sibling weekly-limit case.

**Not verified.** A value of 14 or more digits does not match `:109` (`src/workflow/usage-limits.ts:109`), because the `\b` cannot follow a 13-digit prefix of a longer run. Tested with node. No test covers it. The branch would then fall through to the later forms.

### (b) `past_cap` condition

- `whenIdle(now, tools, { attended })` is at `:264-284`.
- Attended runs return before the `past_cap` check: `:271-277` return `ask` or `wait`.
- For an unattended run, `holding` is the limits whose tool is in `tools` (`:265`). If there are none, the result is undefined (`:269`).
- `holding` is sorted in place by `tryAt` (`:267`), so the earliest-reset limit is considered first.
- The condition is `holding.find(({ limit }) => isPastCap(limit, now))` at `:279`. `isPastCap` is `:228`:
  `now >= limit.since + capMs || limit.tryAt > limit.since + capMs`.
- `since` is the first hit in a row (`:251`: `earlier?.since ?? now`). `ran` clears a limit whose launch started after the hit (`:253-257`).

**Result.**
- If a limit meets the condition, `:281` returns `{ kind: 'past_cap', tool, reason }`. The reason comes from `pastCapReason` (`:220-226`). There is no `until`.
- Otherwise `:283` returns `{ kind: 'wait', tool, until, reason }` for the first limit, which has the earliest `tryAt`.

**Consumers.**
- `src/workflow/drivers/skill/transitions.ts:881`: `past_cap` in unattended mode gives row `D37` with `offer`. Read at `:878-882`.
- `src/workflow/drivers/local/local-driver.ts:1736`: offers the run on teamai-reports. Read at `:1735-1743`.

**Test evidence.** `src/__tests__/workflow-usage-limits.test.ts:71-77`. A codex limit that says "Try again in 2 days 3 hours 4 minutes" gives `past_cap` at `:77`. A claude limit resetting in about one hour gives `wait` at `:76`.

**Not verified.** `offerOnLimit` (`src/workflow/drivers/local/local-driver.ts:1693-1701`) returns `usage_limited` when the run cannot be offered elsewhere. Otherwise it logs the resume command and returns a handoff with it. Its callers at `:1713` and `:1739` are outside this note.

---

## 3. `tick.ts`: calls to `UsageLimits.open` and which driver passes kept limits

**Answer.** Only the skill driver passes kept limits. Its file is `src/workflow/drivers/skill/tick.ts`. The local driver opens an empty book.

- **`usage-hit` effect** (`tick.ts:89-94`, inside `applyEffects` at `:62`). It runs `UsageLimits.open({ kept: applied.state.usage })`, then `book.hit({ tool, message: effect.said, now })`, then stores `book.kept()` in `applied.state.usage`.
  - Produced by `transitions.ts:1314-1318`. The condition is a `usage_limited` failure, a known tool, and not `unavailable` (`:1306`). Row `P12`, with effects `usage-hit` then `send`.
- **`usage-ran` effect** (`tick.ts:96-101`). It runs `open({ kept })` and `book.ran(effect.tool, effect.spawnedAt)`, then stores `kept()`.
  - Produced by `transitions.ts:1340` (row `P5`), when `tool` is defined and `spawnedAt` is not NaN. Otherwise only `send`.
- **Step tick** (`tick.ts:294-299`, inside `stepTick` at `:248`). It runs `UsageLimits.open({ kept: state.usage })` at `:294`. `held(now)` at `:296` gives `limitedTools`. These go to `context.client.next` at `:298-299` as `limitedTools` and `toolFor`, so the engine holds steps on those tools instead of leasing them to fail again.
- **Field.** `src/workflow/drivers/skill/skill-state.ts:250` declares `usage: z.array(KeptLimitSchema).default([])`. It starts empty at `:282` and `:294`.
- **Local driver.** `src/workflow/drivers/local/local-driver.ts:1188` calls `UsageLimits.open()` with no `kept`, so the book starts empty on each drive. The comment at `:1184-1187` says a limit met here holds the tool on each runtime and on the fleet.

**Not verified.** `usage` is a field of the skill-state record (`src/workflow/drivers/skill/skill-state.ts:249-250`), so it is kept wherever that record is saved. The save path is outside this note.

---

## 4. `forgetGoneWorktrees` and the gone-directory fallback

**Definition.** `src/workflow/worktree.ts:1925-1930`. It runs `git worktree prune` (`:1926`) and succeeds only when exit code is 0 and stderr is empty (`:1929`). The comment at `:1928` says prune can exit 0 while failing to delete a record, and reports that only on stderr.

**What it removes or records.** Only git's administrative records of worktrees whose directory is gone. It does not delete any directory or branch. Because it runs `git worktree prune`, it acts on every gone record of the repository, not only the one named by the caller. The doc at `:1924` says a locked record stays.

**The fallback.** `removeRunWorktree` at `worktree.ts:854-864`.
- `:858` finds the git-listed entry whose `dir` equals `worktree.dir`.
- `:859` sets `now` to `runWorktreeAt(entry)` when an entry exists.
- `:861` returns `{ ok: false }` when `now` is `kept`.
- `:863`: `now !== undefined && await pathExists(worktree.dir) ? removeWorktree(checkout, worktree.dir) : forgetGoneWorktrees(checkout)`.

So the fallback runs when the worktree is absent from git's list (`now` undefined), or when its directory no longer exists. It removes nothing on disk and forgets only git's record. The doc at `:849-852` says: "One whose directory is gone loses only git's record."

**Related.** `removeWorktree` (`:1908-1922`) calls `forgetGoneWorktrees` before listing (`:1910`) and after the remove (`:1919`).

**Callers (grep).** `worktree.ts:674`, `:863`, `:899`, `:1910`, `:1919`.

**Not verified.**
- The callers at `:674` and `:899` are outside this note.
- Git's own prune rules, such as locked records, are outside this note. Only the repository's comment at `:1924` was traced. No git command was run.

---

## 5. `snapshot.ts`: `parseSnapshot`, its callers, return shape, and the hint

**Definition.** `src/workflow/snapshot.ts:178-208`.

Checks, in order:
1. `JSON.parse` fails: `:181-185`, "is not JSON".
2. Not a record, or `snapshot !== 1`: `:187`, "has a format version this teamai cannot read".
3. `SnapshotSchema.safeParse` fails: `:188-199`. The field is the first issue's path (`fieldPath`), with the hint at `:197`.
4. A field this version does not know, found by `droppedField` at `:201` and reported at `:203`.
5. `parsed.data.run !== runId`: `:205`, "names run X".
6. Otherwise `:207` returns `{ ok: true, value }`.

**Return shape.** `Parsed<RunSnapshot>` (`:148`) is `{ ok: true; value: RunSnapshot } | { ok: false; error: SnapshotError }`. `SnapshotError` (`:143-146`) has the codes `snapshot_unsupported`, `secret_detected` and `local_path_detected`. `parseSnapshot` returns only `snapshot_unsupported` on failure. Its fields are `code`, `field` and `message`.

**Hint text.**
- `:197`: "Update teamai, or publish the run again from the machine that owns it: teamai workflow publish <runId>". Only step 3 uses it.
- The default `next` at `:210` is "Update teamai and try again." It is used by steps 1, 2, 4 and 5.
- The message is built at `:216`: `The snapshot of run <runId> on teamai-reports cannot be read: "<field>" <problem>. <next>`.
- The command exists: `src/index.ts:971` (`workflowCmd.command('publish <run>')`, with `workflowCmd` at `:878`).
- The publish side also returns `snapshot_unsupported` at `:415` and `:422`, with different messages and no hint.

**Callers (grep).**
- `src/workflow-published-runs.ts:152` (`readSnapshot`, `:148-160`). On failure, `:154` logs at debug and returns undefined. The run is left out silently.
- `src/workflow/leftovers.ts:546`. On failure, `:547-549` calls `warnNotRemoved` and returns `{ kind: 'unsettled' }`.
- `src/workflow/handoff.ts:227` (in `readOrigin`, `:216`). The `found` case returns the parse result.
- `src/workflow/handoff.ts:968` (in `leaseRefusal`, `:939`). `:970` returns undefined when `snapshot?.ok` is false.

**Not verified.** `readOrigin`'s caller maps a failed read to `reports_unreachable` (`src/workflow/handoff.ts:225`) and a found snapshot to `parseSnapshot` (`:227`).

---

## 6. The marker `teamai-setup-unfinished`

**Name and purpose.** `src/workflow/worktree.ts:933`. The comment at `:932` says it lives in the worktree's own git dir from creation until setup finishes, so a worktree whose setup never finished is made again.

**Path.** `gitPath(dir, 'teamai-setup-unfinished')` (`worktree.ts:935-936`). `gitPath` (`:619-624`) runs `git rev-parse --git-path <name>` and resolves it against `dir`. Its comment (`:618`) notes that a linked worktree's `.git` is a file. The marker is therefore in the worktree's git dir, not in the checkout, and does not appear in `git status`.

**Not verified.** The exact resolved location for a linked worktree depends on git's `--git-path` rules, which are outside this note. No git command was run (read-only mandate).

**Write.** `markSetup` (`worktree.ts:941-948`).
- `'unfinished'` writes an empty file (`:946`).
- `'finished'` removes it, forced (`:947`).
- No marker is written when `gitPath` is undefined (`:943-944`). `setupUnfinished` then reads false, so the guard is off in that case.

**Writers.**
- `src/workflow/place/created.ts:65`: `if (setup && opened.created) await markSetup(opened.dir, 'unfinished')`. This runs when `openWorktree` (`created.ts:19`) creates a new worktree and the step has setup (`created.ts:24`).
- `src/workflow/place/place.ts:714`: in `runPlaceSetup` (`place.ts:702`), only when the record is `staged` (`:707`) and the setup env scope resolved (`:712`). It runs before `runSetup` (`:720`).
- `place.ts:723` writes `'finished'` after `runSetup` returns no failure. A setup failure returns at `:722` and leaves the marker in place.

**Readers.**
- `src/workflow/place/created.ts:54`: `if (setup && await setupUnfinished(place))`. It removes the worktree (`:55`). If removal fails, the step fails with `workspace_base` (`:58`). Otherwise it creates the worktree again (`:61`) and sets the marker again if it was created (`:65`).
- `src/workflow/place/adopted.ts:76-77`: `setupUnfinished(dir)` refuses adoption. The message tells the person to remove the worktree with `git worktree remove --force` and make it again.

**Condition.** The marker exists exactly when a setup started and did not reach `finished`, whether by crash, kill or failure. A failed setup keeps it (`place.ts:722` returns before `:723`). The next open of the place removes and recreates it (`created.ts:54-65`), or adoption refuses it (`adopted.ts:76`).

**Not verified.** `openWorktree` (`src/workflow/place/created.ts:19`) gets `setup` from `src/workflow/place/place.ts:488`, as `lease.setup !== undefined`.
