# K4 E2E validation, run 10

Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Answers were drawn from the knowledge base only; code was checked afterwards with read-only search and reads of `/Users/blackened-blue/Desktop/codespaces/teamai-cli`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 35_Module_Detail_Workflow_Core.md (drivers/skill/child-brief.ts) | KB says the brief is written to brief.md and the child's result is read back; it does not describe the "How to work" rules per `changes` value or what `confined` forbids. | child-brief.ts:100-107 ("How to work" per `changes` value; `confined` reads only its directory and changes nothing) | NOT_IN_KB |
| 2 | 1 (component responsibility) | 35_Module_Detail_Workflow_Core.md (usage-limits.ts) | KB says resetOf parses Claude Code and Codex reset text (:103-126); it does not give the result for the epoch-number form or the seconds-or-milliseconds rule. | usage-limits.ts:108-113 (epoch regex; 10 or fewer digits read as seconds and multiplied by 1000, more as milliseconds) | NOT_IN_KB |
| 3 | 1 (component responsibility) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (calibration.ts); 40_Module_Detail_Scorers_Resources_Utils.md (sampling.ts) | KB says the key is {calibration: {runId, step}} hashed by isKeySampled at the plan's rate, and that the hash gives the same answer on every read; the resume explanation follows from that determinism. | calibration.ts:28-30 (key `{ calibration: { runId, step } }`); sampling.ts:15-22 (hash of canonical JSON, same on every read and machine); plan.ts:194 (rate is a percent 0-100) | CORRECT |
| 4 | 2 (call relationships) | 35_Module_Detail_Workflow_Core.md (usage-limits.ts) | KB lists the two `UsageLimits.open` call sites; it does not say which passes kept limits, so the skill-driver and local-driver mapping is inferred from the list. | local-driver.ts:1188 `UsageLimits.open()` (no kept state); tick.ts:90, :97 and :294 `UsageLimits.open({ kept: ... })`. KB omits :97 and :294. | PARTIAL |
| 5 | 2 (call relationships) | 35_Module_Detail_Workflow_Core.md (worktree.ts) | KB names removeRunWorktree (:854) and its removal path, but not the function it calls when the run worktree directory is gone. | worktree.ts:863 returns `forgetGoneWorktrees(checkout)` when the directory is missing; `removeWorktree` (:1908) is called only when it exists | NOT_IN_KB |
| 6 | 2 (call relationships) | 35_Module_Detail_Workflow_Core.md (snapshot.ts) | KB gives parseSnapshot at :178 and says snapshotPath and snapshotText are used by handoff.ts:491-493 (writes); it names no caller of parseSnapshot and no return shape. | Callers of parseSnapshot: workflow-published-runs.ts:152, leftovers.ts:546, handoff.ts:227, handoff.ts:968; it returns `Parsed<RunSnapshot>` (snapshot.ts:178). KB handoff.ts:491-493 checked and correct for snapshotPath/snapshotText. | NOT_IN_KB |
| 7 | 3 (allowed or refused in a state) | 35_Module_Detail_Workflow_Core.md (usage-limits.ts) | KB defines WhenIdle and says the messages at :211-225 choose wait, move on or offer; it gives no condition for past_cap. | usage-limits.ts:228 (isPastCap); :264-281 (whenIdle; attended path at :271; past_cap returned at :279-281 when a held limit is past cap) | NOT_IN_KB |
| 8 | 3 (allowed or refused in a state) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (pairing.ts) | KB states the rules: a sourceHash difference excludes the pair; judge_changed excludes only when both sides are judged and a facet differs; anything else compares. A side with no decider therefore compares. | pairing.ts:42 (task_changed); :45-47 (judge_changed requires both `by === 'judge'` and a differing facet); :49 (compared); :61-72 (decider from the correctness verdict, absent when none) | CORRECT |
| 9 | 4 (where data is stored or written) | 35_Module_Detail_Workflow_Core.md (worktree.ts); 24_Module_Index_Workflow_Core.md | KB places worktrees under `<main>/.teamai/workflow-worktrees/<branch>-<hash>` and names setupUnfinished and markSetup, but does not say where the teamai-setup-unfinished marker is kept. | worktree.ts:597-601 (branch is sanitized before the 12-hex hash, which KB omits); :933 (marker name); :935-946 (marker resolved by `git rev-parse --git-path`, so it lives in the worktree's own git directory) | PARTIAL |
| 10 | 4 (where data is stored or written) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (suite-cache.ts) | KB gives the normal cache path, the self-mode path under `workspaces/<managedMcpWorkspaceId>`, and one `<name>.json` per suite; the self-mode split by workspace id is implied by the path. | suite-cache.ts:87-96 (suiteCacheDir; self mode :91-93, normal :95); :98-100 (one file per suite) | CORRECT |
| 11 | 5 (error or failure case) | 35_Module_Detail_Workflow_Core.md (snapshot.ts) | KB lists the SnapshotError variant snapshot_unsupported (:144, :214) but gives no hint text. | snapshot.ts:187 (`value.snapshot !== 1` returns snapshot_unsupported with field `snapshot`); :210-218 (default hint "Update teamai and try again.") | PARTIAL |
| 12 | 6 (knowledge boundary) | None. KB has no ICU or time zone database content; only Intl.Segmenter appears (40_Module_Detail_Scorers_Resources_Utils.md) | Declines: the knowledge base does not cover how ICU compiles zone rules or how Intl.DateTimeFormat resolves a changed zone. | Not verified (boundary question) | BOUNDARY_OK |

## Statistics

- CORRECT: 3/12 (Q3, Q8, Q10)
- PARTIAL: 3/12 (Q4, Q9, Q11)
- INCORRECT: 0/12
- NOT_IN_KB: 5/12 (Q1, Q2, Q5, Q6, Q7)
- BOUNDARY_OK: 1/1 (Q12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (3 + 1) / 12 = 33.3%

## Knowledge base gaps

1. `35_Module_Detail_Workflow_Core.md`, child-brief.ts section: no description of the "How to work" rules per `changes` value or of what `confined` forbids (child-brief.ts:100-107).
2. `35_Module_Detail_Workflow_Core.md`, usage-limits.ts section: no return value for the `usage limit reached|<n>` form and no seconds-or-milliseconds rule (usage-limits.ts:108-113); no condition for the `past_cap` result (usage-limits.ts:228, :279-281); the `kept` argument is not attributed to each driver, and tick.ts:97 and :294 are not listed.
3. `35_Module_Detail_Workflow_Core.md`, worktree.ts section: no fallback named for a run worktree whose directory is gone (worktree.ts:863); no location for the teamai-setup-unfinished marker (worktree.ts:933-946); the path formula omits branch sanitization (worktree.ts:597-601).
4. `35_Module_Detail_Workflow_Core.md`, snapshot.ts section: no callers of parseSnapshot and no return shape (workflow-published-runs.ts:152, leftovers.ts:546, handoff.ts:227, :968); no hint text (snapshot.ts:210-218).

Method note: the knowledge base was read only through its own files (README, the numbered documents and the graph documents). The code was read only through search and file reads; nothing was written to the repository, to `~/.teamai`, or to the team repo.
