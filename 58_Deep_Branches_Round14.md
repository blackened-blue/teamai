# 58 Deep Branches, Round 14
<!-- search-anchor: Deep Branches, Round 14, src/workflow/parse.ts, src/pull.ts, src/workflow/cache.ts, src/push.ts, src/scorers/cache.ts, src/utils/pending-push.ts, src/contribute.ts, src/workflow/types.ts, src/utils/git.ts, src/scorers/pin.ts, readCache, STEP_KEYS, prunePendingPushes, missing_needs, dropClosedPendingPushes, parseWorkflow, checkKept, checkReferences, ACTIONLESS_KEYS, previousRev, lastPullRev, awaitingFullSync -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: pending push pruning, scorer cache re-parse, ACTIONLESS keys, markContributed, forced sync revisions, missing_needs diagnostic |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f, read only. Paths are relative to the repository root. Each item gives the rule, the code path, and the file:line of each line read. A claim not traced says so, with the search that was run.

## 1. Pending push pruning

**Rule.** Two independent checks drop a pending push record (an open-PR record in push state).

- Branch gone. `remoteBranchExists` runs `git ls-remote --heads origin refs/heads/<branch>` (src/utils/git.ts:1171). It returns true when the output is non-empty, false when it is empty, and null when the command fails (src/utils/git.ts:1172-1178; the null return is at :1177). A record is dropped only when the answer is strictly `false`: `=== false` at src/utils/pending-push.ts:91 (in `dropClosedPendingPushes`) and at :134 (in `prunePendingPushes`). The doc comment at src/utils/pending-push.ts:108-109 says a record is kept when the remote cannot be reached.
- Resources no longer pending. `prunePendingPushes` builds the set of scanned keys at src/utils/pending-push.ts:119, then keeps a record only if some item of the record is in that set (:125). A record that fails this test is dropped and logged as "resources no longer pending" (:127-130). A record with an empty `items` list fails the `some` test too, so it is dropped by this rule.

**Trigger.** The skill push path in src/push.ts runs the branch-gone check before the scan: `dropClosedPendingPushes` at src/push.ts:2183. The comment at src/push.ts:2178-2180 says the scan reads the open PRs to decide each copy's destination. The resources check runs after the scan: `prunePendingPushes(localPath, openPushes, fullScan)` at src/push.ts:2535-2539, followed by `pushState.pendingPushes = pruned.pending` at :2541.

**Result.** The surviving list replaces the state's pending list. State is saved only when the count changed: src/push.ts:2543-2545 compares `pruned.pending.length` with `recordedPushes.length`. So a drop made by the branch-gone check also triggers a save, because `pruned.pending` is built from `openPushes`. The `changed` field returned at src/utils/pending-push.ts:142 is not read in the lines I read.

**Not verified.** I did not read `saveStateForScope`, the PendingPush type, or the other callers of `prunePendingPushes` (`src/push.ts:2535` is one). I grepped `dropClosedPendingPushes|remoteBranchExists|openPushes` in src and found only the call sites above.

## 2. Cache re-parse on load

**Premise check.** Only the scorer cache parses its text again on load. The workflow cache stores its parsed definition and does not parse YAML when it loads. The workflow cache re-parses cached text only during sync checks.

**Scorer cache (re-parses on load).**
- The comment says the cache stores the file's text and parses it again on load: src/scorers/cache.ts:46. The schema stores `content` as text (:47-55).
- Load path: `loadCachedScorer` (src/scorers/cache.ts:122) calls `readCache` (:107), which parses JSON and validates it with the zod schema (:113). Then `parseScorer(entry.relativePath, entry.content)` runs at src/scorers/cache.ts:125. The scorer is returned only when `parsed.ok` and the name matches (:127). The text `content` is dropped from the result (:128).
- Pinned runs parse their stored text the same way: src/scorers/pin.ts:7 (the comment), and `pinnedDefinition` at src/scorers/pin.ts:32-37, which calls `parseScorer(file, pin.content)` at :35.
- Default rubrics are checked with `DefaultScorers.problems` rather than parsed: src/scorers/cache.ts:102.
- Reason, from the comment: a stored record is text, so the parser of the running teamai decides what it means, and an older parsed structure is never trusted.

**Workflow cache (no parse on load).**
- Write: src/workflow/cache.ts:617-624 writes `relativePath`, `sourceHash`, `content`, `definition`, and `validatedAt`.
- Load path: `loadCachedWorkflow` (src/workflow/cache.ts:173) calls `readCache` (:175). `readCache` parses the JSON (src/workflow/cache.ts:126) and checks the shape with `isCachedWorkflow` (:114-117), which uses `CacheFileSchema` (:109-112). That schema checks only `schemaVersion`, `name`, and `files`. The stored definition is returned without a `parseWorkflow` call. `listTeamWorkflows` (src/workflow/cache.ts:251-259) uses the same `readCache`.
- The four `parseWorkflow` calls in src/workflow/cache.ts are at :474 (source parse during sync), :670 (shipped defaults), :1171 (check), and :1199 (kept copies). None is on the load path (:173-259).
- Re-parse during sync, for kept copies: `checkKept` (src/workflow/cache.ts:1192) returns no problems when the copy runs no other workflow (:1193). Otherwise it calls `parseWorkflow(cached.relativePath, cached.content)` at :1199. The comment at :1191 says: "A kept copy was checked against the workflows it ran then. Those may have changed since, so it is checked again." `checkKept` is reached from `problemsAt` (:1213), which runs inside `checkReferences` (defined at :1101). `checkReferences` is called from `syncWorkflowDefinitions` at src/workflow/cache.ts:553.
- Shipped defaults are parsed during sync when no team version settles them: src/workflow/cache.ts:668-670.

**Not verified.** The scorer cache's write path is outside this note, so how `content` is produced is not stated here. I grepped `writeJson|writeFile|JSON.stringify` in src/scorers/cache.ts only at the call sites I read.

## 3. ACTIONLESS_KEYS in the workflow parser

**The set.** `ACTIONLESS_KEYS = new Set(['id', 'needs', 'if', 'end', 'approve', 'choose', 'loop', 'break'])` at src/workflow/parse.ts:56. It has one use, at src/workflow/parse.ts:624.

**Related sets.** Action keys are `Object.keys(STEP_ACTIONS)` (src/workflow/parse.ts:48). `STEP_ACTIONS` maps `command, prompt, prompt_file, answer, answer_file, workflow` (src/workflow/types.ts:241). `STEP_KEYS` is every key a step may carry, which includes the action keys and `writes, env, with, agent, tool, model, output, for_each, interactive, workspace, role, session, scorers, requires, timeout, budget, max_turns, on_limit, permissions, deliver, continue_on_failure` (src/workflow/parse.ts:49).

**The rule.** A step is classified by `actions`, the action keys it contains (src/workflow/parse.ts:608).
1. A `choose` step with an action is refused: src/workflow/parse.ts:610.
2. If the step has `end`, `approve`, or `choose` and no action (src/workflow/parse.ts:620), each other key in the step is checked (:621-626). A key is refused when it is in `STEP_KEYS`, is not in `ACTIONLESS_KEYS`, and is not `interactive: false` (:624). The message at :625 lists the allowed keys. A key that is not in `STEP_KEYS` is skipped here, because the unknown-key check reports it earlier (src/workflow/parse.ts:489-490).
3. A step with no action and none of `end`, `approve`, or `choose` is refused with "exactly one action ... or no action with end, approve, or choose" (src/workflow/parse.ts:629-630).

**Consequence.** Because `timeout` and `with` are in `STEP_KEYS` but not in `ACTIONLESS_KEYS`, an action-less `approve` step that carries `timeout` is refused. This follows from reading :621-626 and was not run.

## 4. markContributed

**The function.** `markContributed(sessionId)` at src/contribute-check.ts:911-914 reads the session's contribute state, sets `contributed: true`, and writes the state back. Its doc comment at src/contribute-check.ts:907-910 says "Called after a successful contribute push." That comment is out of date; see the caller below.

**Callers.** `grep -rn markContributed src` finds one production caller, src/contribute.ts:499. The other hits are tests (src/__tests__/contribute-check.test.ts:875, src/__tests__/finished-sessions.test.ts:312 and :483).

**Steps in the caller, `contribute()`** (src/contribute.ts:334):
1. The session is resolved by `contributedSession` at src/contribute.ts:445. It returns undefined when there is no session id (:158).
2. The learning is saved to the durable queue by `savePendingLearning` at :448. If the status is not `saved`, the command fails and returns at :452-456, and nothing is marked.
3. The outcome is recorded when there is a session (:459), and an attempt marker is written (:460).
4. Any throw in this block goes to the catch at :463, which returns at :467, so nothing is marked.
5. The index is rebuilt before publishing (comment at :470). `publishQueuedLearnings` runs at :478. Its report lists `published`, which holds only the files confirmed on origin (src/utils/learnings-publish.ts:7 and :34).
6. A second index rebuild runs when `report.published.length > 0` (:486-489).
7. The marking runs at :498-499: `if (session) await markContributed(session.sessionId)`. The comment at :494-497 says the session counts as contributed once the note is durably queued, not once it reaches origin, because the queue retries.

**When.** After the queue write succeeds, and regardless of whether origin confirmed the publish, because the code never reads `report.published` before the mark. It runs only when a session id is known.

**Conflict in the docs.** The data-flow comment at src/contribute.ts:110 says "confirmed on origin -> drop the queue entry, markContributed()". The code at :494-499 marks on queueing. Trust the code.

**Not verified.** A confirmed publish drops its queue entry through `dropPendingLearning` (`src/utils/learnings-publish.ts:155`). The drop code itself is outside this note.

## 5. Forced full sync and other checkouts' revisions

**The sentinel.** `FORCED_FULL_SYNC_REV = ''` (src/pull.ts:1139). The comment at src/pull.ts:1132-1138 says it is the `rev` a forced full sync leaves on every other checkout's entry, so each of those checkouts misses the fast path and does its own full sync.

**The condition.** `previousRev` is read as `state[revisionField]` at src/pull.ts:3188, before this pull writes the new revision. `previousRev === null` means the shared `lastPullRev` was cleared. Setters found by `grep -rn "lastPullRev = null" src`: src/exclude.ts:29, src/tags.ts:44, src/init.ts:1141, :2010, and :2971, src/scope-selection.ts:24, src/bootstrap.ts:295, src/recall-toggle.ts:172, and src/dashboard/resources-skills.ts:309. The comment at src/pull.ts:2328-2330 names exclude, tags, roles, projects, init, and bootstrap as the forcing commands. The code I read sets it in exclude, tags, init, scope-selection, bootstrap, recall-toggle, and dashboard; I did not find a roles or projects setter.

**The reset.** It runs in the branch that is taken when this checkout completes with a delivered revision (src/pull.ts:3252, `else if (recordKey && deliveredRev)`). The completeness flag is at src/pull.ts:3216, and the other branch at :3218 handles incomplete or inherited pulls. There:
- `live` is the other checkouts' records from `liveCheckoutRecords` (src/pull.ts:3260-3262). That function keeps a record only when its root is a live checkout of the same git common directory and its key matches (src/pull.ts:1085-1106). Records of removed worktrees are dropped (comment at :3258).
- `others = previousRev === null && live ? awaitingFullSync(live) : live` (src/pull.ts:3264).
- The new state is `{ ...others, [recordKey]: record }` (src/pull.ts:3294-3295).
- The user scope has no other checkout, so `live` is undefined there (comment at :3259, with the `live` condition at :3260-3262).

**What the reset writes.** `awaitingFullSync` (src/pull.ts:1815-1841) builds, for each record:
- `pushBaseRevs`: `checkoutBaseRevs(record).slice(0, MAX_PUSH_BASE_REVS)` (:1817; `MAX_PUSH_BASE_REVS = 20` at :1147).
- `rev: FORCED_FULL_SYNC_REV` and `targets` (:1820).
- Copies of `teamRef`, `root`, `delivered`, `agentModels`, `gitExcludePaths`, `places`, `rootsSeeded`, `claudeMdExcludes`, and `ruleFolderGrants` (:1821-1837).
- `pushBaseRevs` is attached only when non-empty (:1840).
Fields not in that list are absent from the reset record.

**Other caller.** A collision that holds a project checkout also calls `awaitingFullSync` for that one record: src/pull.ts:1765-1766. That path resets only this checkout.

**Own checkout.** When `membersFilesKept` is true, the pull's own record is reset too: `record.rev = FORCED_FULL_SYNC_REV` for a workspace (src/pull.ts:3247), or `state[revisionField] = null` otherwise (:3248-3249, from reading the block at :3243-3249).

**`--force` does not trigger it.** `pull --force` skips only the fast path (src/pull.ts:2324, `if (!options.force && ...)`; the option is at src/index.ts:272). It does not write `lastPullRev`, so `previousRev` at :3188 keeps the stored value and :3264 is not reached by `--force` alone.
**Not verified.** The runtime effect of `--force` on other checkouts was not run; the code reading above is the only evidence. `src/pull.ts` mentions `force` only in comments and the fast-path guard.

## 6. The missing_needs diagnostic

**Rule.** A step after the first in its list must declare `needs`. Otherwise the parser emits `missing_needs` at src/workflow/parse.ts:525-530. The `else if (index > 0)` is at :525. The code is set at :528, and the message is at :527: "must declare needs; use needs: [] for another root". The diagnostic code is in the union at src/workflow/types.ts:434. The reason for the code is in src/workflow/types.ts:407: a copy cached under the old linear rules must not run as a graph, so the code invalidates it.

**Accepted forms.** A present `needs` must be a list of step ids. A malformed one is a different error (src/workflow/parse.ts:519). `needs: []` is accepted and gives `needs = []` (:521). That is how a second root is declared.

**The exemption.** `index` comes from `stepsNode.items.forEach((item, index)` at src/workflow/parse.ts:477. The first step, `index === 0`, never gets `missing_needs`. The exemption is per list:
- The steps list and the `finally` list are parsed separately (src/workflow/parse.ts:356-357, where `finally` passes `list: 'finally'`), so the first `finally` step is also exempt.
- The step list is looked up per body at src/workflow/parse.ts:459, so an inline body (parsed at src/workflow/parse.ts:1227 through `parseBody`) has its own index and its own first-step exemption.
- The graph uses the same exemption: `inGraph` is true for `index === 0` even without `needs` (src/workflow/parse.ts:533). The first step therefore joins the graph as a root.

**Test.** src/__tests__/workflow-cache.test.ts:872 asserts `missing_needs` at `steps[1].needs`.

**Not verified.** `list` defaults to `'steps'` (`src/workflow/parse.ts:437`) unless `options` sets it. The inline call at `:1227` passes `options` through, and the caller that sets them is outside this note.
