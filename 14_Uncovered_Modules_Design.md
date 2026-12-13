# 14. Uncovered Modules Design
<!-- search-anchor: Uncovered Modules Design, leftovers.ts, checkout-roles.ts, codex-trust.ts, src/pull.ts, team-pin.ts, src/index.ts, codex-project-trust.ts, digest-failures.ts, dry-run-guard.ts, pull.ts, removeDelivered, withCheckoutRole, recordCheckoutRole, parseDriver, DRY_RUN_PREVIEW, editDeliveryRecord, sweepLeftovers, cleanUpSucceededRun, codexProjectTrust, dryRunRefusal, withCleanupLock, withFileLock -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Describes eight modules that documents 01 to 13 do not cover: workflow leftovers, checkout roles, team revision pin, `digest --json`, Codex project trust, dry-run allowlist, the reserved `fleet` driver name, and delivered-file removal (`removeDelivered`) |
| **Architecture layer** | Mixed: L2 orchestration (leftovers, team pin, digest) and L1 or L3 (checkout roles, Codex trust) per the architecture overview |
| **Upstream components** | See each section's entry points; the modules are called from the CLI core and the workflow engine |
| **Downstream components** | See each section's "Files read or written" list |
| **Code entry** | Entry functions are listed in the summary table at the top of this document |
| **Core mechanisms** | Each module section states its steps and refusal cases with file:line |
| **Mutual exclusion** | Not applicable as a summary; see each section |
| **Data flow** | Stated per module in the "Files read or written" lists |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |


Scope: eight teamai modules that documents 01 to 13 do not cover. Code read at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. All paths are relative to the repository root. Every line number was checked with grep at that commit. Anything that could not be traced is named in place, and each section ends with a "Not verified" list.

## Summary table

| # | Module | File | Primary entry function |
|---|--------|------|------------------------|
| 1 | Workflow leftovers | `src/workflow/leftovers.ts` | `sweepLeftovers` (:679), `cleanUpSucceededRun` (:248) |
| 2 | Checkout roles | `src/checkout-roles.ts` | `recordCheckoutRole` (:59), `withCheckoutRole` (:105) |
| 3 | Team revision pin | `src/workflow/team-pin.ts`, `src/workflow/types.ts` | `TeamPin.capture` (`team-pin.ts`:85) |
| 4 | `teamai digest --json` | `src/digest-failures.ts` | `DigestFailures.print` (:50), `DigestFailures.read` (:29) |
| 5 | Codex project trust | `src/codex-project-trust.ts`, `src/codex-trust.ts` | `codexProjectTrust` (`codex-project-trust.ts`:30), `trustCodexHooks` (`codex-trust.ts`:586) |
| 6 | Dry-run preview allowlist | `src/dry-run-guard.ts` | `dryRunRefusal` (:197) |
| 7 | Driver `fleet` refusal | `src/workflow/driver-name.ts`, `src/workflow/reserved-drivers.ts` | `parseDriver` (`driver-name.ts`:32) |
| 8 | Delivered-file removal | `src/resources/delivered-copies.ts` | `removeDelivered` (`delivered-copies.ts`:827) |

---

## 1. Workflow leftovers

**Purpose.** When a run settles, teamai removes the git state the run left behind: its `teamai/<run>/...` and `teamai/attempts/<run>/...` branches in the checkout and on origin, the worktrees it made for them, and the `refs/teamai/kept/<attempt>` refs that readers' copies kept (`src/workflow/leftovers.ts`:1-9). A succeeded run deletes, as it settles, each of its branches whose tip a branch that stays already holds. `teamai doctor --fix` retries deletions that failed. It also removes everything except pull-request branches of runs that settled longer ago than `workflows.retention`, including runs other machines started (leftovers.ts:5-8). Stored workflow folders that nothing references are pruned in the same sweep (leftovers.ts:772-778).

**Entry points.**
- `cleanUpSucceededRun` (`src/workflow/leftovers.ts`:248). Called from `src/workflow/engine.ts`:2831 (`if (done)`) and `src/workflow/run-controls.ts`:86 (`if (runSettled)`).
- `sweepLeftovers` (leftovers.ts:679). Its only caller is `sweepRunLeftovers` in `src/doctor.ts`:1137-1140.
- `sweepRunLeftovers` runs at `src/doctor.ts`:1237, inside the `if (options.fix)` block that opens at `src/doctor.ts`:1226. A plain `teamai doctor` never sweeps.
- `restoreRecordedBranches` (leftovers.ts:291). Called from `src/workflow/run-controls.ts`:834 before a retry reopens a succeeded run.
- `settledBranches` (leftovers.ts:355). Its caller in the dashboard is `src/dashboard/workflow-runs.ts`:485.
- `warnNotDeleted` (leftovers.ts:185) prints the warning for failed deletions. It is called from leftovers.ts:275 and `src/doctor.ts`:1151.

**Retention.**
- Default is `14d` (`src/workflow/retention.ts`:13). `never` keeps leftovers indefinitely (retention.ts:16 type, `kind: 'never'`).
- Levels are read in order: this scope's config, then `~/.teamai/config.yaml`, then the team's `teamai.yaml`, then the default (retention.ts:4-5). `resolveRetention` is at retention.ts:58, and the fallback parse is at retention.ts:67.
- A value that is not a duration or `never` is skipped with a warning, and the next level decides (retention.ts:62).
- When a run's leftovers become due: `ownRunSweptAt` (retention.ts:50) uses the run's `retainedUntil`, or its settle time plus the retention (retention.ts:34, 42).
- A run another install owns waits a grace of seven days (`OTHER_INSTALL_GRACE_MS`, leftovers.ts:565; `otherInstallSweepsAt`, leftovers.ts:568).

**Main steps: settle-time cleanup (`cleanUpSucceededRun`).**
1. `needsCleanup` (leftovers.ts:254-257). The run must be `succeeded`, have a `base` or `copies` (leftovers.ts:255), and not already be cleaned at its current revision with zero failures.
2. Take the per-run cleanup lock (`withCleanupLock`, leftovers.ts:260).
3. If the run's end was not published, delete nothing. Warn unless the reason is `not_owner` (leftovers.ts:265-269).
4. `settleSucceeded` (leftovers.ts:190) classifies each branch. Pull-request branches are kept with reason `pr`, and the final copy with reason `final` (leftovers.ts:202-205). A branch is removable when its tips sit at the run's base commit (leftovers.ts:224) or are contained in a kept branch (leftovers.ts:229). Anything else is kept as `unmerged` (leftovers.ts:230).
5. Delete through `deleteBranches` (leftovers.ts:117, called at leftovers.ts:233). Failures are warned about (leftovers.ts:275, `warnNotDeleted` at leftovers.ts:185-187).
6. Write the result onto the run as `leftovers` with `by: 'success'` (leftovers.ts:277-281).

**Main steps: `doctor --fix` sweep (`sweepLeftovers`).**
1. Resolve the retention (leftovers.ts:680). Then loop over runs that are not `running` (leftovers.ts:688).
2. A run that is not yet due gets only settle-time cleanup if it is still unclean (leftovers.ts:692-693).
3. A due run is skipped when it was already swept under `retention` or its publication is stale (leftovers.ts:699). It is also skipped when teamai-reports says the run is still unsettled (leftovers.ts:702).
4. A run another install owns is skipped until its grace ends (leftovers.ts:706).
5. Keep pull-request branches and branches recorded in the reports (leftovers.ts:707).
6. Under the lock, re-read the run. If its revision changed, stop (leftovers.ts:719). Otherwise `removeRun` (leftovers.ts:608) removes the run's refs and worktrees, and the result is written as `leftovers` with `by: 'retention'` (leftovers.ts:723-724).
7. Runs known only from teamai-reports are swept the same way (leftovers.ts:742-758).
8. Prune stored workflow folders that no cached workflow, held fleet folder or unswept run references (leftovers.ts:772-778). If the fleet hold file is unreadable, keep every folder and warn (leftovers.ts:776-780).

**Files read and written.**
- Git refs in the checkout and on origin: `teamai/<run>/...` and `teamai/attempts/<run>/...` branches, worktrees, and `refs/teamai/kept/<attempt>` (leftovers.ts:2-4; `keptRefs` at leftovers.ts:579).
- Run files, through `readRun`, `readRuns`, `updateRun` and `withCleanupLock` from `src/workflow/store.ts` (leftovers.ts:25).
- teamai-reports records, through `refreshReports` (leftovers.ts:424), `recordFiles` (leftovers.ts:467), `settledRecords` (leftovers.ts:506) and `publishedRun` (leftovers.ts:540).
- Workflow folders, through `WorkflowFolder.prune` (leftovers.ts:778).

**Failure and refusal cases.**
- Run not succeeded, or without a base or copies: nothing to clean (leftovers.ts:254-256).
- End not published: nothing deleted, and the owner is warned (leftovers.ts:265-269).
- Branches could not be listed: warn and keep the run (`warnNotCleanedUp`, leftovers.ts:180; `settleSucceeded`, leftovers.ts:190-195).
- A deletion failed: warn, and `doctor --fix` tries again (leftovers.ts:186; the failure is kept in `failed`).
- Attempts could not be listed: warn and skip the run (leftovers.ts:708-711).
- Lock busy, or run revision changed since it was read: skip, nothing deleted (leftovers.ts:734; leftovers.ts:719).
- Older teamai recorded pull requests without their branches: skip (leftovers.ts:748).
- Another install owns the run inside its grace: skip (leftovers.ts:706).
- Retry of a succeeded run restores its recorded branches first (`restoreRecordedBranches`, leftovers.ts:291; caller run-controls.ts:834).

**Not verified.**
- `publishRunEnd` (`src/workflow/handoff.ts`:800-810) returns no error when the run is missing, corrupt, unpublished or running. Otherwise it returns the publish error, with `not_owner` turned into `claimedElsewhere`. The error codes are the `HandoffError` union (`src/workflow/handoff.ts`:41-66).
- `withCleanupLock` (`src/workflow/store.ts`:74-84) makes one attempt and returns `busy` at once when the lock is held. `withFileLock` (`src/update.ts`:845-873) retries `wait.attempts` times, `wait.delayMs` apart. A lock is stale only when its holder is provably gone (`src/update.ts`:451-461), and `acquireLock` reclaims a stale lock under a sentinel (`src/update.ts`:729 onward).
- `WorkflowFolder.prune` (`src/workflow/folder.ts`:207-221) removes a stored folder that no run references, once its mtime is more than an hour old (`UNREFERENCED_GRACE_MS`, `src/workflow/folder.ts`:200). It takes each folder's lock with one attempt, so a folder a pin holds is skipped. A pin of an existing folder re-stamps its mtime (`pin`, `src/workflow/folder.ts`:160-169; `store`, same file), which keeps it.
- `removeRun` (`src/workflow/leftovers.ts`:608-655) removes the run's worktrees, then the refs `keptRefs` lists (`refs/teamai/kept/<attempt>` and `refs/teamai/kept-modules/<attempt>/`, `src/workflow/leftovers.ts`:579-585), then its branches except those in `keep`. Any failure makes the result incomplete, and the warning points to `teamai doctor --fix`.
- `fetchMissingCommits` (`src/workflow/worktree.ts`:1058-1072) lists the commits the checkout lacks, fetches the run's `teamai/<run>/*` branches from origin (and the branch itself when the run's refspec does not cover it), then checks again, since a fetch that matches nothing still exits 0. In `deleteBranches` (`src/workflow/leftovers.ts`:117-178), a branch checked out in a worktree that is not a teamai workflow worktree is kept, not counted as a failure (`sessionHostKept`, `src/workflow/leftovers.ts`:143, 157-160).

---

## 2. Checkout roles

**Purpose.** A workflow copy of a project can run with a team role (a step's `role`). The role is recorded per copy in `checkout-roles.json` and applied to that copy's config on every load. Every pull, hook and step tool in the copy then reads the same role selection (`src/checkout-roles.ts`:1-6).

**Entry points.**
- `recordCheckoutRole` (checkout-roles.ts:59). Called from `src/workflow/place/clone.ts`:681 and `src/workflow/place/role-copy.ts`:358.
- `clearCheckoutRole` (checkout-roles.ts:80). Called from `src/workflow/place/role-copy.ts`:326 and :449.
- `withCheckoutRole` (checkout-roles.ts:105). Called from `src/config.ts`:145 (through `applyRoleAssignment`), `src/workflow/place/clone.ts`:276 and `src/workflow/place/role-copy.ts`:127.

**What the module owns.**
- The file's location: `getCheckoutRolesPath` returns `<data home>/checkout-roles.json` (`src/types.ts`:4023-4025).
- The schema: a record from a non-empty copy key to a non-empty role string (checkout-roles.ts:15).
- The key: `checkoutKeyOf` returns the real path of the checkout, or the resolved path when that fails (checkout-roles.ts:54-55). Callers pass the workspace root (`clone.ts`:681) or the copy directory (`role-copy.ts`:358).
- The lock: `${file}.lock`, taken with `withFileLock` for 50 attempts at 100 ms (checkout-roles.ts:20, 62, 64). Readers take no lock (checkout-roles.ts:5).

**Main steps.**
- **Write (`recordCheckoutRole`).** Take the lock (checkout-roles.ts:64). Read the file. If it is unreadable, return without writing (checkout-roles.ts:67). Otherwise write `{ ...live entries, [this copy's key]: role }` (checkout-roles.ts:68). `liveRoles` (checkout-roles.ts:46-50) drops entries whose copy path no longer exists, so a role never passes to a copy made later at the same path.
- **Clear (`clearCheckoutRole`).** Read first. If the file is unreadable or has no entry for this key, return `recorded` without taking the lock (checkout-roles.ts:85). Otherwise take the lock, re-read, drop the key, and write (checkout-roles.ts:88-93).
- **Apply (`withCheckoutRole`).** Only a project config with a `projectRoot` is affected (checkout-roles.ts:108). The member's own `stepRole` is replaced by the recorded role for the copy's real path, or removed when there is none (checkout-roles.ts:106, 118-120).

**Corrupt file, on read.** `readCheckoutRoles` returns `unreadable` when the JSON is invalid or not an object (checkout-roles.ts:35) or when a value is not a role id (checkout-roles.ts:38). `withCheckoutRole` then calls `warnOnce` (checkout-roles.ts:113), with a message that names the file and the read error and says no workflow copy of the project runs with a team role until the file is fixed or deleted, and returns the config without a role.

**Corrupt file, on write.** The write returns `{ kind: 'unreadable', file, error }` and does not touch the file (checkout-roles.ts:67, 91). The write also returns `{ kind: 'busy', lock }` when the lock is not acquired (checkout-roles.ts:73). Callers:
- `clone.ts`:681-683 returns `undelivered(role, { kind: 'role_file', written })` on any non-`recorded` result.
- `role-copy.ts`:358-360 returns `refused({ kind: 'role_file', written })`.
- In `role-copy.ts`:326-335, clearing treats `unreadable` as "no role" (`{ paths, tools: [] }`, role-copy.ts:332-333). It treats `busy` as `role_unavailable` (role-copy.ts:334-335).

**Files read and written.** `<data home>/checkout-roles.json` (read and written), `<data home>/checkout-roles.json.lock` (checkout-roles.ts:62).

**Failure and refusal cases.** Unreadable file on read (checkout-roles.ts:113). Unreadable file on write (checkout-roles.ts:67, 91; `clone.ts`:683; `role-copy.ts`:360). Lock busy after the wait (checkout-roles.ts:73; `role-copy.ts`:334-335). Clear with no entry for the copy: no lock taken (checkout-roles.ts:85).

**Not verified.**
- `withFileLock` (`src/update.ts`:845-873): `held: true` means `body` ran under the lock. `held: false` means every attempt found the lock busy, or, with `createParent: false`, that the lock's directory is gone. A stale lock is one whose holder is provably dead (`src/update.ts`:451-461), and `acquireLock` reclaims it under a sentinel (`src/update.ts`:729 onward).
- The role is the workflow step's `role` (`src/workflow/types.ts`:142-148). A step that names none takes its nearest enclosing `workflow` step's role, or `defaults.role` (`resolvedRoleOf`, `src/workflow/workspace.ts`:1223-1233). It reaches the copy as the lease's role. `clone.ts` records it with `recordCheckoutRole` (`src/workflow/place/clone.ts`:655, 680-681), and `role-copy.ts` records it for a worktree copy (`src/workflow/place/role-copy.ts`:358).
- Yes, while its path exists. `liveRoles` (`src/checkout-roles.ts`:46-51) checks only that each recorded copy path exists, and it runs inside each write (`src/checkout-roles.ts`:68, 93). An entry whose path is gone is dropped by the next write from any copy. `withCheckoutRole` (`src/checkout-roles.ts`:105-121) does not prune on read.

---

## 3. Team revision pin

**Which field.** The team revision a run pins is `RunState.teamPin` (`src/workflow/types.ts`:527), with `RunState.teamRevision` (types.ts:525) for cached workflows. `RunState.base` (types.ts:585) is a different field. It is the commit the run's workspaces and agent configuration start from, and the branch it was on (types.ts:581-582). `base` is not the team revision.

**Entry point.** `createRun` calls `TeamPin.capture(config)` (`src/workflow/engine.ts`:1594) and stores `teamPin: team?.pin` on the run (engine.ts:1608).

**How the pin is computed (`TeamPin.capture`, `src/workflow/team-pin.ts`:85-99).**
1. Resolve the team repository root: the business root in self mode, else the member's repo path (team-pin.ts:86, `repositoryRoot` at :31).
2. Return undefined when the root is not a git top level with a commit, or when the team files sit outside it (team-pin.ts:91).
3. `pushedRevision` (team-pin.ts:41-46) takes the newest commit of HEAD that a remote-tracking ref of origin reaches, using `git rev-list --boundary HEAD --not --remotes=origin`. It falls back to HEAD.
4. `changesPast` (team-pin.ts:53-76) builds a patch of the team files past that revision. It uses a copy of the member's index in a temp directory, so untracked files are included and the member's index is untouched. A failure is logged and the run reads the revision without the edits (team-pin.ts:95).
5. The pin is `{ revision }`, or `{ revision, patch: sha256(patch) }` when there are edits (team-pin.ts:98). The patch is kept under `runs/<run>/team-pin.patch` by `keepPatch` (team-pin.ts:102-103; path at :25-27).

**Cache helpers.**
- `TeamPin.withTree` (team-pin.ts:111) runs a use-callback at a pinned revision. It calls `withTeamRevision` (`src/workflow/cache.ts`:1027) at team-pin.ts:121, then applies the saved patch with `git apply` (team-pin.ts:123-125).
- For cached workflow definitions, `teamRevision` is set in `src/workflow/cache.ts`:520-530. It takes `remotelyReachableRevision` (`src/utils/team-revision.ts`:30) and keeps it only when `revisionHoldsSources` (`src/utils/team-revision.ts`:57-81) finds each source byte-identical at that revision.
- `teamCommitReach` (`src/workflow/cache.ts`:1004) reports whether a commit is in the member's checkout, another ref, or missing. Its callers were not traced.

**Base.** `base` is set at run creation from `admitStart`'s `base` option (`engine.ts`:1541, stored at :1622). `workflow start` passes the checkout's HEAD commit through `startNamed` (`src/workflow/protocol.ts`:988). A later `next` payload with `base` sets `run.base` only when it is still empty (`engine.ts`:2713; payload parsed at engine.ts:3173). `base` feeds the branch cleanup in `src/workflow/leftovers.ts`:224.

**Failure and refusal cases.**
- The patch file is missing, or its hash differs from the pin: `withTree` returns a failure that says the changes are not on this machine (team-pin.ts:117-119).
- The patch does not apply to the pinned revision (team-pin.ts:125).
- The team repo does not have the commit even after fetching origin (`cache.ts`:1042). The commit cannot be checked (`cache.ts`:1046).
- A git diff failure is logged and the run continues without the patch (team-pin.ts:95).

**Files read and written.** `runs/<run>/team-pin.patch` (team-pin.ts:25-27, written at :103). A temporary index directory (team-pin.ts:54). A temporary shared clone at the pinned revision (`cache.ts`:1052-1053).

**Not verified.**
- `withTeamRevision` (`src/workflow/cache.ts`:1027-1068) makes its temporary directory with `mkdtemp` (`src/workflow/cache.ts`:1048). It removes that directory recursively in a `finally` (`src/workflow/cache.ts`:1066), whether `use` returns or throws.
- `remotelyReachableRevision` (`src/utils/team-revision.ts`:30-43) uses the checkout's HEAD commit (`getHeadCommit`), not a chosen revision. It returns that commit only if a `refs/remotes/origin/` ref contains it (`isTeamRemoteRevision`, `src/utils/team-revision.ts`:17-27).
- `teamCommitReach` (`src/workflow/cache.ts`:1004-1020) has three callers: `src/workflow/handoff.ts`:1458 (the run's pinned team commit), `src/workflow/handoff.ts`:1511 (a revision the handoff is given), and `src/workflow/fleet/member.ts`:1350, which trusts a team commit's definitions only when the member's checkout or origin's default branch reaches it.
- `headCommit` (`src/workflow/worktree.ts`:871-885) returns undefined when `rev-parse HEAD` fails or prints nothing, or when `symbolic-ref` does not answer. When HEAD names no branch, it returns the commit without `ref`.

---

## 4. `teamai digest --json`

**Purpose.** Prints "what an improvement starts from": the failing score labels of the last 30 days, each with its subject and the commit its work started at, plus each scorer's cohorts (`src/digest-failures.ts`:1-5). It never reads a judge's reasoning, prompt or transcript.

**Entry points.**
- The command is defined at `src/index.ts`:1423-1446. With `--json` it calls `DigestFailures.print` (index.ts:1431-1432). Without `--json` it calls `generateDigest` (index.ts:1444-1445). `--scorer` and `--proposal` without `--json` are refused with an error and exit code 1 (index.ts:1437-1441).
- `DigestFailures.print` (`src/digest-failures.ts`:50) and `DigestFailures.read` (digest-failures.ts:29).

**How the failing labels are collected (`read`, digest-failures.ts:29-43).**
1. `readScorerLabels(config, { refresh })` (`src/dashboard/scorers.ts`:377) reads the labels. `refresh` defaults to true and refreshes the reports checkout from origin first (digest-failures.ts:26-27).
2. `rubricLabelsOf` and `FailureLinks.read` run in parallel (digest-failures.ts:31).
3. `ScorerResults.failures` (`src/scorers/results.ts`:752) builds the failures over `WINDOW_DAYS = 30` (digest-failures.ts:23, 32).
4. Each failure is annotated with its benchmark `task` and, for session failures, the learnings that name the session (digest-failures.ts:36-41).

**Output.** Without `--scorer`, it prints `{ data: view }` (digest-failures.ts:55). With `--scorer`, it adds `data.improvement` from `SelfImprovement.plan` (digest-failures.ts:60-72). If planning fails, it prints `{ error }` to stdout, the message to stderr, and sets exit code 1 (digest-failures.ts:63-67).

**Dashboard reader.** The only dashboard module that reads these failures is `src/dashboard/self-improvement.ts`. It imports `DigestFailures` at :18, and `selfImprovementView` (:390) calls `DigestFailures.read(config, { now, refresh })` at :391. It uses `DigestFailures.WINDOW_DAYS` at :393.

**Consumer workflow.** The default `teamai-self-improvement` workflow reads `digest --json --scorer` (`src/index.ts`:994).

**Files read.** Score labels and reports checkout through `readScorerLabels` (`src/dashboard/scorers.ts`:377-380). Failure links through `FailureLinks.read` (`src/scorers/failure-links.ts`:68-75). The `--json` path writes no file of its own: `print` writes only the JSON to stdout (`src/digest-failures.ts`:50-56). The read refreshes the reports checkout from origin by default (`src/dashboard/scorers.ts`:380; `src/utils/reports-branch.ts`:116). With `--scorer`, planning takes the sync lock under the data home (`src/self-improvement.ts`:167-177).

**Failure and refusal cases.**
- `--scorer` or `--proposal` without `--json`: error, exit 1 (`src/index.ts`:1437-1441).
- `SelfImprovement.plan` returns an error (digest-failures.ts:63-67).
- The dry-run guard refuses `digest` with `--dry-run`, because it refreshes the reports worktree (`src/dry-run-guard.ts`:113).

**Not verified.**
- `ScorerResults.failures` (`src/scorers/results.ts`:752-777) keeps the newest label per key (`current`, `src/scorers/results.ts`:352-362), keeps those scored inside the window (`ScorerResults.window`, `src/scorers/results.ts`:735), and lists the ones whose `passed` is false, newest first. Each model judge's cohort also gets its agreement with hand labels.
- `FailureLinks.read` (`src/scorers/failure-links.ts`:68-75) builds two lookups. `taskOf` returns the task of a pulled suite whose `source` equals the failure's subject (`tasksBySource`, `src/scorers/failure-links.ts`:56-66). `learningsOf` returns the learnings whose frontmatter `session` names that session (`learningsBySession`, `src/scorers/failure-links.ts`:32-53).
- `rubricLabelsOf` (`src/dashboard/scorers.ts`:266-303) takes each scorer's rubric from its cached definition. For a hand-labelled scorer whose rubric is not cached, and whose label names a 40-64 character hex team revision, it reads the scorer's files at that revision (`committedRubric`, `src/dashboard/scorers.ts`:214-259).
- `SelfImprovement.plan` (`src/self-improvement.ts`:217-240) rejects a suite path that its pattern refuses, and a scorer with no valid cached copy. It reads the origin tasks under the sync lock (`coveringTasks`, `src/self-improvement.ts`:167-177), then runs `pick` over the failures, checking whether each failure's start commit is present in the checkout.

---

## 5. Codex project trust

**Two files, two roles.** `src/codex-project-trust.ts` evaluates whether Codex trusts a checkout, and is read-only. Its header says granting trust is in `src/codex-trust.ts` (codex-project-trust.ts:1-6). `src/codex-trust.ts` is the module that grants trust (codex-trust.ts:17-27 describe the hook-trust purpose).

**How a resource declares its gate.**
- The type is `ReadGate`, with the variant `{ kind: 'codex-project-trust'; config; checkout }` (`src/locate.ts`:175-177).
- The declaration for Codex is in `readGatesOf` (`src/locate.ts`:915-916). `config` is `.codex/config.toml` under the Codex home. `checkout` is the install's project root.

**How the check learns the verdict.**
- `readGateVerdict` (`src/read-gates.ts`:75) handles `codex-project-trust` at read-gates.ts:77-78. It calls `codexProjectTrust`.
- `codexTrustFix(trust, gate, cause)` (`src/codex-project-trust.ts:65`) writes the manual fix text for an untrusted project. `readGateVerdict` calls it at `src/read-gates.ts:85`, with a cause sentence that names the resource.
- `src/doctor-delivery.ts`:258 is the caller that evaluates each gate.
- The verdict is `MET` when trusted (read-gates.ts:80). Otherwise it is `unanswered` when Codex has no entry for the checkout, and `blocked` when an entry decides against it or the config cannot be read (read-gates.ts:84).

**`codexProjectTrust` steps (`src/codex-project-trust.ts`:30-61).**
1. Compute the candidate directories: the real checkout path, the workspace root, and the main checkout (codex-project-trust.ts:33-36). Codex takes the first `projects."<dir>"` entry with a `trust_level` among them.
2. A missing config file means untrusted, with the main checkout reported (codex-project-trust.ts:38).
3. An unreadable file returns `unreadable` (codex-project-trust.ts:41). A TOML parse error returns `unreadable` (codex-project-trust.ts:45-49).
4. The first directory with a `trust_level` decides. `trusted` returns trusted. Any other level returns untrusted with `decidedBy` (codex-project-trust.ts:53-58).
5. No entry decides: untrusted (codex-project-trust.ts:61).

**Manual fix text.** `codexTrustFix` (codex-project-trust.ts:65-88) names the config file, the entry to set, or the main checkout to trust.

**Grant path.**
- `trustCodexHooks` (codex-trust.ts:586) is the one that grants project trust. It calls `ensureProjectTrusted` (codex-trust.ts:591).
- `ensureProjectTrusted` (codex-trust.ts:484) reads `config/read` through the app server. It returns `untrusted` and writes nothing when the member already set `untrusted` (codex-trust.ts:491). Otherwise it calls `batchWrite` on the `projects` key with `trust_level = "trusted"` (codex-trust.ts:492, `batchWrite` at :468). Then it calls `onWritten` (codex-trust.ts:493).
- The hook trust that follows is written to `hooks.state` (codex-trust.ts:611). A project that stayed untrusted returns `project-untrusted` (codex-trust.ts:616).
- `src/hooks.ts`:5029-5034 supplies `onProjectTrusted`. It records a receipt `{ home, project }` in `state.codexProjectTrust` (types.ts:1499) so a later uninstall can remove only what teamai created (hooks.ts:5033-5034).
- `trustCodexProject` (codex-trust.ts:503) also grants trust. No non-test caller was found by grep. Only `src/__tests__/codex-trust.test.ts`:905-908 calls it.
- Removal: `removeOwnedCodexProjectTrust` (codex-trust.ts:516) removes an entry only while it holds exactly `trust_level = "trusted"` (`OwnedProjectTrustSchema`, codex-trust.ts:466). It returns `{ kind: 'kept' }` when the entry is not owned (codex-trust.ts:524), `{ kind: 'removed' }` after the write (codex-trust.ts:533), or an `unavailable` or `failed` result (`AppServerFailure`, codex-trust.ts:419). Its caller is `cleanGitDirectoryHooks` (`src/hooks.ts`:5215, call at :5225). That function is called from `src/hooks.ts`:5363.

**Failure and refusal cases.**
- Config missing: untrusted, no fix needed, but Codex asks (codex-project-trust.ts:38; read-gates.ts:84 gives `unanswered`).
- Config unreadable or unparseable: `unreadable`, with a fix that names the file (codex-project-trust.ts:41, 47-49, 70-72).
- Member marked the project `untrusted`: teamai leaves it (codex-trust.ts:491).
- App server failed: `failed` (codex-trust.ts:28-40 type). A requested hook that did not load also gives `failed`, unless the project is `untrusted`, in which case the result is `project-untrusted` (codex-trust.ts:597, :616).

**Files read and written.** Read: `<codex home>/config.toml` (locate.ts:916). Written by the app server: `projects` and `hooks.state` in the Codex config (codex-trust.ts:492, 611). Written by teamai: `state.codexProjectTrust` in the teamai state (hooks.ts:5034).

**Not verified.**
- `resolveAnchors` (`src/utils/git.ts`:1821-1831) caches per directory and reads the anchors through `readAnchors` (`src/utils/git.ts`:1833 onward). `realFilePath` (`src/git-exclude.ts`:300-303) follows the symlink target and takes the native path of the existing ancestor (`realEntryPath`, `src/git-exclude.ts`:285-291), falling back to the file itself when the link cannot be read.
- `openAppServer` (`src/codex-trust.ts`:299 onward) starts `<codex> app-server` with stdio pipes and exchanges JSON-RPC lines. A start that fails with ENOENT reports 'codex is not on PATH', and an exit fails every pending request. Every request, `initialize` included, has a 10 s timer (`request`, `src/codex-trust.ts`:369-386): when it fires, the request fails with `codex app-server did not answer <method> within 10s`, and a failed `initialize` closes the server (`src/codex-trust.ts`:395, :399-401). `unavailable` (`src/codex-trust.ts`:36) means no `codex` on PATH and no desktop app. `unaccepted` (`src/codex-trust.ts`:38) means a team instance whose command no member accepted here.
- The enclosing function is `reconcileTeamHooksForConfig` (`src/hooks.ts`:5275). Its dry-run block returns at `src/hooks.ts`:5341-5342, so `cleanGitDirectoryHooks` (`src/hooks.ts`:5363, after `migrateLegacyManagedHooks` at `src/hooks.ts`:5362) runs only on a real reconcile.

---

## 6. Dry-run preview allowlist

**Where the list is.** `DRY_RUN_PREVIEW` is a set of full command paths in `src/dry-run-guard.ts`:14-105. The set covers the commands whose action honors `--dry-run` or only reads (dry-run-guard.ts:3-13). Keys are full paths such as `skill exclude add`, so leaf names do not collide (dry-run-guard.ts:10).

**Refused commands.** `NO_DRY_RUN_PREVIEW` (dry-run-guard.ts:112-189) lists commands that refuse the flag, with a reason each. It is documentation for the choice, and a test enforces it (dry-run-guard.ts:107-111; `src/__tests__/dry-run-guard.test.ts`:22-31). The test fails for a command in neither list.

**How an unlisted command is treated.** Refused. `dryRunRefusal` (dry-run-guard.ts:197) builds the command path from the command's parents (dry-run-guard.ts:199-201). It returns `noDryRunPreview(path)` for any path not in `DRY_RUN_PREVIEW` (dry-run-guard.ts:219). The message is `teamai <command> has no --dry-run preview, nothing was run` (dry-run-guard.ts:192-194).

**When the guard runs.** Only when the user passes `--dry-run`. `src/index.ts`:155 gates the call with `if (opts.dryRun)`. The refusal goes to `thisCommand.error(refusal, { exitCode: 1 })` (index.ts:158). Without the flag, an unlisted command runs normally.

**Special cases before the list lookup.**
- `ci extract-mr --output` is refused (dry-run-guard.ts:203).
- `import` refuses `--from-iwiki`, `--from-tools` and `--from-claude` unless a source that previews is given (dry-run-guard.ts:205-216).

**Files.** `src/dry-run-guard.ts` only. `src/index.ts` is the caller.

**Not verified.**
- No such command can run with the flag through the CLI. `src/__tests__/dry-run-guard.test.ts`:20-26 requires every runnable command in the command table to be in `DRY_RUN_PREVIEW` or `NO_DRY_RUN_PREVIEW`. `dryRunRefusal` (`src/dry-run-guard.ts`:197-220) refuses any path outside `DRY_RUN_PREVIEW`, and `src/index.ts`:155-158 calls it before the action runs. The test was read, not run, in this pass.
- The `preAction` hook (`src/index.ts`:133) first sends stdout to stderr for `--json` (`src/index.ts`:138), then, when an attempt marker is set, resolves a clone's install home (`src/index.ts`:142-146), then runs the dry-run guard (`src/index.ts`:155-158), and only after that the auto-migration of the legacy layout.

---

## 7. Driver `fleet` refusal

**Reserved names.** `RESERVED_DRIVERS` lists `local`, `skill`, `none`, `fleet` and `host` (`src/workflow/reserved-drivers.ts`:7). `isReservedDriver` (reserved-drivers.ts:17-19) tests a name exactly as written. The module's comment says no driver definition file may take one (reserved-drivers.ts:1-6).

**Where `fleet` is refused.**

1. **The driver name, as `--driver` or `workflows.driver` gives it.** `parseDriver` (`src/workflow/driver-name.ts`:32) returns `{ ok: false, reason: 'fleet is a driver name teamai reserves, and no driver of it exists yet' }` for `fleet` (driver-name.ts:44-45).
   - `--driver` uses `parseDriver` at `src/workflow-commands.ts`:1104, which maps a failure to kind `unknown` (`askedDriver`, workflow-commands.ts:1102-1106).
   - The team and member config path uses it at `src/default-driver.ts`:25. A failure there warns "Ignoring workflows.driver in <file>: <reason>." (default-driver.ts:27).
2. **A driver definition file named `fleet`.** `definitionName` (`src/workflow/runtimes/definitions.ts`:31) returns `"fleet" is a name teamai keeps for its own driver` when `isReservedDriver` is true (definitions.ts:32, 34). `parseDriverDefinition` turns that into an invalid-definition failure (definitions.ts:138, 140). `resolveDriver` (definitions.ts:239) returns the `driver_not_found` failure with the message `No driver definition can be named "fleet": "fleet" is a name teamai keeps for its own driver.` (definitions.ts:245).

**Not the same as the fleet runtime.** A runtime with `use: fleet` is valid. It is a built-in runtime that `src/workflow/runtimes/sources.ts`:341 builds through `fleetRuntime`. The refusal above is only about a driver named `fleet`.

**Files.** `src/workflow/reserved-drivers.ts`, `src/workflow/driver-name.ts`, `src/workflow/runtimes/definitions.ts`, `src/default-driver.ts`, `src/workflow-commands.ts`.

**Not verified.**
- `askedDriver` (`src/workflow-commands.ts`:1102-1106) gives kind `unknown` for a name that `parseDriver` rejects. `refusedDriver` (`src/workflow-commands.ts`:1118) turns it into `unsupportedDriver` (called at `src/workflow-commands.ts`:1123, :1129 and :1134), whose message is `Driver "<name>" is not available. Use --driver local or --driver skill.` (`src/workflow-drive.ts`:44-46).
- `invalid` (`src/workflow/runtimes/definitions.ts`:112-114) returns code `driver_invalid` with the message `Driver definition <location> is not valid: <reason>. Fix the file and start again.`
- No. `resolveDriver` (`src/workflow/runtimes/definitions.ts`:239-247) checks the name with `definitionName` first (line 243) and returns `driver_not_found` before its `findInLayers` call (line 247), so a `drivers/fleet/` entry is not read for `--driver fleet`. The `findInLayers` call at `src/workflow/runtimes/definitions.ts`:225 searches only `host`.

---

## 8. Delivered-file removal (removeDelivered)

**Purpose.** `removeDelivered` deletes one copy teamai delivered, then drops the delivery-record entries at or under that path, so the record never names a file that is gone (`src/resources/delivered-copies.ts`:823-826). It does not decide whether the copy may go. Each caller judges that first (see refusal cases).

**Entry points.**
- Definition: `removeDelivered` (`src/resources/delivered-copies.ts`:827-832).
- Pull sweeps: `src/pull.ts`:467, 559, 829, 878, 3008, 3046. Where traced, each follows a judgment in the same function (`keepsTrackedCopy` at pull.ts:463, `judgeRemoval` at pull.ts:542, 822, 862, 3038). The judgment for 3008 was not traced.
- Resource removal, through `teamai remove <type> <names...>` (`src/index.ts`:417) into `remove` (`src/remove.ts`:16), which calls `handler.removeItem` (`src/remove.ts`:302). For skills, `removeItem` is `src/resources/skills.ts`:1566. It opens the record with `editDeliveryRecord` (skills.ts:1588; `src/pull.ts`:1639). Its calls are at skills.ts:1652, 1660 and 1664.
- Other non-test callers: `src/resources/skills.ts`:191, 270, 844; `src/resources/rules.ts`:523, 538, 549, 714, 776, 849, 1044, 1058, 1081, 1119, 1352, 1651, 1882; `src/resources/agents.ts`:1234, 1251, 1440, 1481, 1940, 2668; `src/resources/delivered-folders.ts`:562.
- `teamai uninstall` does not call it. `src/index.ts`:775-783 hands off to `src/uninstall.ts`, where a grep for `removeDelivered` finds no match. Details are below.

**What it removes.** `remove(dest)` (`src/utils/fs.ts`:733-735) calls `fse.remove` on the expanded path. That is recursive, so a directory goes with everything under it. Then, when a ledger is given, `forgetDelivered` deletes each key of `ledger.hashes` that equals `dest` or starts with `dest + path.sep` (`src/resources/delivered-copies.ts`:818-820; `recordedUnder` at :143-145). Without a ledger, only the delete runs (test at `src/__tests__/delivered-copies.test.ts`:286).

**The ledger it consults.**
- Type: `DeliveryLedger` (`src/resources/delivered-copies.ts`:66). `previous` (:68) is the record the pull started from. `hashes` (:70) is `previous` with this pull's writes and removals applied. `openLedger` (:109) builds it.
- Storage: `lastPullByWorkspace[<checkout key>].delivered`, a map from absolute file path to sha256, in `state.json` (`src/types.ts`:1358, 1364; the file is `<data home>/state.json` (`~/.teamai/state.json` only for the user scope; a project scope uses its data home, `src/types.ts:4014-4016`), loaded by `loadStateForScope` at `src/config.ts:1035`).
- Checkout key: `checkoutRecordKey` (`src/pull.ts`:1173). Lookup: `checkoutRecordEntry` (pull.ts:1252), used by `deliveringCheckoutRecord` (pull.ts:1350) and `deliveredHashes` (pull.ts:1433).
- Write-back: `editDeliveryRecord` (`src/pull.ts`:1639) returns `{ ledger, save }`. `save` writes `record.delivered = ledger.hashes` (pull.ts:1651) only when the hashes changed (pull.ts:1646).
- Verdict: `teamDelivery(localConfig, tool, options)` (`src/pull.ts`:1400-1424) is read-only. It returns `{ complete: true, key, record, commit }` when every check passes; otherwise `{ complete: false, key, gap }`, with `record` added when one exists. The gap codes, in the order checked, are `no_record`, `pending_full_sync` (skipped when `beforeOwnPull` is set), `awaiting_full_sync`, `no_baseline`, `tool_not_delivered`, `unresolved_revision` and `mixed_revisions` (pull.ts:1409-1421).

**Steps.**
1. The caller decides whether the copy is removable (see refusal cases).
2. `remove(dest)` deletes the file or directory (`delivered-copies.ts`:829).
3. If a ledger is passed, `forgetDelivered` removes the record entries at or under `dest` (`delivered-copies.ts`:831).
4. The caller's `save` persists `ledger.hashes` (pull.ts:1651), when the caller uses one.

**Refusal cases.** `removeDelivered` refuses nothing. It has no check for links, tracked files or edits, and it does not catch errors, so a failed delete rejects to the caller. The protection is in the callers:
- `judgeRemoval` (`src/resources/delivered-copies.ts`:716-758) returns `edited` for a symlink the member put there (:722-723), for a recorded copy the member changed (`classifyCopy`, :56), and for a directory that holds a file the member added. It returns `notTeamais` for a file with no record that is not proven teamai's (`isTeamaiCopy`, :273). Callers: `src/pull.ts`:542, 822, 862, 3038; `src/resources/agents.ts`:2655; `src/resources/skills.ts`:267; `src/resources/rules.ts`:1101.
- `keepsTrackedCopy` (`src/resources/delivered-copies.ts`:761) keeps a copy that the repository tracks, so the deletion would change the member's repository (#915). Callers: `src/pull.ts`:463, `src/resources/skills.ts`:1649, `src/uninstall.ts`:2329, and `src/local-agent.ts`:3981 and 3986.
- The lint rule `teamai/remove-delivered` rejects a bare `remove(` only in `src/pull.ts` and `src/resources/` (`oxlint-plugin-teamai/rules/remove-delivered.js`:8-9, 36, message at :11). Uninstall and `local-agent.ts` are outside its scope.

**Uninstall does not use it.** `teamai uninstall` (`src/uninstall.ts`) reads the record and deletes copies on its own path.
- It reads the record with `deliveredHashes` (`src/uninstall.ts`:1215) and uses it to decide ownership (`ownsSkillDir` and `teamaiSkillFiles`, uninstall.ts:1227, 1231; `ownsRuleCopy` and `isLegacyLayoutCopy`, uninstall.ts:1437, 1444).
- It deletes with `removeOwnedFiles` (uninstall.ts:3188) and bare `remove` (uninstall.ts:3199; `remove` imported from `src/utils/fs.ts`, uninstall.ts:102). It keeps git-tracked copies first (`keepTrackedCopies`, uninstall.ts:2327-2331).
- It also edits the record directly. `forgetUninstalledToolPaths` (uninstall.ts:2796) deletes `record.delivered` entries for paths that no longer exist under the removed tool (uninstall.ts:2838-2839). This writer does not go through `removeDelivered`.

**Files.** `src/resources/delivered-copies.ts` (definition, ledger, judgment helpers). `src/utils/fs.ts` (`remove`). `src/pull.ts` (ledger lookup, `editDeliveryRecord`). `src/types.ts` (record schema). The state file, `~/.teamai/state.json`.

**Not verified.**
- Open: how `fse.remove` treats a symlink at `dest`: whether it unlinks the link or follows it. Only the call was read (`src/utils/fs.ts`:733-735). Searched: the checkout has no `node_modules`, so the locked fs-extra (11.3.4, `package-lock.json`) is not on disk. A globally installed teamai-cli on this machine ships fs-extra 11.4.1, whose `remove` calls `fs.rm(path, { recursive: true, force: true })`. How Node's `fs.rm` treats a symlink is outside the repository and was not checked, so the claim stays open.
- Each pull path saves its own write through `saveStateForScope`. `editDeliveryRecord`'s `save` (`src/pull.ts`:1651-1652) writes only when the hashes changed. The rule re-render path sets `record.delivered` and saves (`src/pull.ts`:1694-1695), and the agent redeploy path does the same (`src/pull.ts`:1758-1772). The full sync sets it at `src/pull.ts`:3234 and saves at `src/pull.ts`:3300. The rule reclaim and tombstone cleanup call `save` at `src/pull.ts`:2425-2427 and 2438-2440.
- `teamai remove` (`src/remove.ts`:302-304) does not save the record itself. The skill, rule and agent handlers save inside `removeItem`: `src/resources/skills.ts`:1671, `src/resources/rules.ts`:790 and `src/resources/agents.ts`:1255.
- Yes, when it removed entries. `forgetUninstalledToolPaths` (`src/uninstall.ts`:2796-2863) saves only when `changed` (`src/uninstall.ts`:2860). The normal path calls it after the removals (`src/uninstall.ts`:4297). The exclusion-only branch calls it first, at `src/uninstall.ts`:4125, before its exclusion write.
- Open: the caller-by-caller refusal behavior of the call sites not listed under `judgeRemoval` or `keepsTrackedCopy`. Searched: the `removeDelivered(` call sites in `src/pull.ts` (lines 467, 559, 829, 878, 3008, 3046) and the `src/resources/` list in this document. None of the unlisted sites was opened in this pass, so the claim stays open.
