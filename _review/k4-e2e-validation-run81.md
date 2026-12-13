# K4 E2E validation, run 81

Source questions: `_review/k4-questions-run81.md` (12 questions).
Method: answers from the knowledge base only. Start at `README.md`, follow its routing rules, read only the documents the routing points to. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §3.2 recall (`--depth` row); `32_Module_Detail_Root_A.md` §code-knowledge-recall.ts; `15_Additional_Modules_Design.md` (queryCodeKnowledge paragraph) | `queryCodeKnowledge(query, options)` in `src/code-knowledge-recall.ts` (entry at :637) decides the page set; `context` keeps allow-listed pages and excludes `router.md`, `index.md` and `hot.md`; `lookup` also adds pages reached by forward dependency edges in the graph, with a 20000-token budget; the KB does not say whether `lookup` includes the navigation files | not checked | pending |
| 2 | 1 (component responsibility) | `17_CLI_Behaviour_Sync_and_Setup.md` (pull flags; `--force` notes); `07_Resource_Sync_Design.md` (options table, `--force` row); `33_Module_Detail_Root_B.md` §pull.ts | `--force` skips the unchanged-revision fast path (Step 1b, `src/pull.ts:2320-2324`), so the full sync runs; the check reads `state.json` (`lastPullRev`, with `lastPullTargets` and the recorded places); `--force` also skips the session-start cooldown (`src/pull.ts:240-242`) but not the team fetch | not checked | pending |
| 3 | 1 (component responsibility) | `34_Module_Detail_Root_C.md` §score-commands.ts; `09_Sessions_and_Scoring_Design.md` Flow A | `startScore()` starts the `teamai-score` workflow run; `score(options)` decides between a start, a try run (`startTry()`) or a returned envelope, which includes the refusal; both in `src/score-commands.ts` (`scoreCommand` at :252, the decision at :260-266) | not checked | pending |
| 4 | 2 (call relationships) | `19_CLI_Behaviour_Workflows_and_Scoring.md` §models switch; `37_Module_Detail_WikiEngine_Benchmark_CI.md` §src/models/switch.ts (Locking); `51_Deep_Branches_Round7.md` (dry-run path) | The `models switch` path goes from `src/models-cmd.ts` (the call at :687) into `switchModelProfile` (`src/models/switch.ts:1515`), which takes `withManifestLock` (`<manifest>.lock`, :95-109; call at :1520-1522) around the per-agent update `switchModelProfileUnlocked`; a dry run skips the lock | not checked | pending |
| 5 | 2 (call relationships) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §3.1 contribute (flags and writes); `58_Deep_Branches_Round14.md` §4 markContributed; `32_Module_Detail_Root_A.md` §contribute.ts | The platform function is not named in the KB (`--session-id` handling is at `src/contribute.ts:262-273` with no function name); `markContributed` (`src/contribute-check.ts:911-914`) is called at `src/contribute.ts:498-499`, after `savePendingLearning` (:448) has queued the learning, so marking happens after the pending-queue save and does not wait for origin | not checked | pending |
| 6 | 3 (allowed or refused) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §7.1 ci extract-mr (options and exit codes); `37_Module_Detail_WikiEngine_Benchmark_CI.md` §src/ci/extract-mr.ts (failure cases) | No. `start` (`src/ci/extract-mr.ts:390-393`) throws `write mode requires --team-repo` when the mode is `write` or `both` without a team repo; the KB records this as a thrown error with exit status 1 | not checked | pending |
| 7 | 3 (allowed or refused) | `18_CLI_Behaviour_Machine_and_Hooks.md` §remove (refusals, exit codes); `34_Module_Detail_Root_C.md` §remove.ts; `40_Module_Detail_Scorers_Resources_Utils.md` (`publishedNameFor`) | No. The ambiguity check (`src/remove.ts:209-216`, inside the `remove` core at :93-399) refuses; the output is `"<name>" names agents in several places (…)` followed by `Nothing was removed.`; exit status 1 (`src/remove.ts:246-247`) | not checked | pending |
| 8 | 4 (where data is stored) | `17_CLI_Behaviour_Sync_and_Setup.md` §status (`--all` row); `57_Deep_Branches_Round13.md` (status scan); `01_Shared_Utilities_Design.md` (home.ts, partition.ts); `41_Module_Detail_Packages_Core.md` (`useInstallHome`) | The list comes from `~/.teamai/projects`, enumerated in `statusAll` (`src/status.ts:245-247`) via `projectsRootDir()` (`src/utils/partition.ts:449`); the home comes from `getUserHome()`, which returns the install home when `useInstallHome()` has set one, and the preAction hook sets it for a workflow attempt's clone (`src/index.ts:142-146`); whether `projectsRootDir()` with no argument follows that override is not stated | not checked | pending |
| 9 | 4 (where data is stored) | `19_CLI_Behaviour_Workflows_and_Scoring.md` §benchmark report; `37_Module_Detail_WikiEngine_Benchmark_CI.md` §src/benchmark/result.ts (File path) and §benchmark report.ts | The record is written to `<runs dir>/<run id>/benchmark.json`; the path is built by `benchmarkRecordFile` (`src/benchmark/result.ts:158-159`); the file is written first (`.tmp` then rename, `src/benchmark/report.ts:84-87`) and only then queued for publication (`queueBenchmarkRecord`, :88) | not checked | pending |
| 10 | 5 (error or failure case) | `34_Module_Detail_Root_C.md` §recall.ts (Entry); `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §3.2 recall (depth row and exit table) | An invalid depth (not `route`, `context` or `lookup`) logs a warning and falls back to `context`; the run continues and exits 0; `recall()` in `src/recall.ts` (:1189-1194) is the module that reports it; the warning text is not recorded in the KB | not checked | pending |
| 11 | 5 (error or failure case) | `18_CLI_Behaviour_Machine_and_Hooks.md` §remove (refusals, exit codes) | Nothing is removed; `refuseUnrefreshedRemoval` (`src/remove.ts:84`) reports `The team repo could not be refreshed (…) … Nothing was removed.`, raised when `pullRepo` fails (:108-110); exit status 1 (:90) | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` §Cognitive boundary declaration (Explicitly not covered: performance, load and latency figures) | Declined. The KB holds no latency or performance figures for `recall --depth lookup`; the repo has no load-test data and benchmarks are described, not measured, so no millisecond value is given | not checked | pending |

## KB gaps

- **Q1:** The KB does not name the function that picks `lookup` pages versus `context` pages; the line references `:552`, `:685`, `:691-697` and `:708` in doc 20 carry no file name. Attributing them to `src/code-knowledge-recall.ts` is my inference from the neighbouring citations. It is not stated whether `lookup` includes the navigation files.
- **Q2:** The function that holds the unchanged-revision check (Step 1b, `src/pull.ts:2320-2324`) is not named; the KB places it inside `pullForScope` (`src/pull.ts:1866`) by line range only.
- **Q4:** The enclosing function of the `models-cmd.ts:687` call is not named. The body of `switchModelProfileUnlocked` (`src/models/switch.ts` :1530-1700) was not read.
- **Q5:** No function is named for the platform decision at `src/contribute.ts:262-273`. The KB has no entry for it.
- **Q7:** The function that contains the ambiguity check at `src/remove.ts:209-216` is not named; only the core range `src/remove.ts:93-399` is given.
- **Q8:** The KB does not say whether `projectsRootDir()` with no argument resolves through the install-home override. Stale and orphan partition flags in `status --all` were not traced (doc 17, status section).
- **Q10:** The exact text of the depth warning is not recorded; only that a warning is logged.
- **Q12:** Out of scope by design: the KB has no performance measurements, so the question cannot be answered from it.

## Code verification (run 81, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `queryCodeKnowledge` is at `src/code-knowledge-recall.ts:637`. The `lookup` extra pages (forward edges, budget) were not verified in this pass. |
| 2 | PARTIAL | The `!options.force` guard on the unchanged-revision check is at `src/pull.ts:2324`. The state record name and the cooldown claim were not verified. |
| 3 | CORRECT | `score(options)` returns `start`, `tryFiles` or an envelope, branched in `scoreCommand` (`src/score-commands.ts:262-266`); `startScore` starts the run. |
| 4 | CORRECT | `models-cmd.ts:687` calls `switchModelProfile` (`src/models/switch.ts:1515-1522`), which wraps `switchModelProfileUnlocked` in `withManifestLock` and skips the lock on a dry run. |
| 5 | PARTIAL | `markContributed` (`src/contribute.ts:499`) runs after the pending-queue save (`:448`), as the answer said. The platform function was not named. |
| 6 | CORRECT | `start` throws `write mode requires --team-repo` (`src/ci/extract-mr.ts:391-393`). |
| 7 | CORRECT | Ambiguity refusal (`src/remove.ts:209-216`), `Nothing was removed.` and exit 1 (`:245-247`). |
| 8 | PARTIAL | `statusAll` lists `projectsRootDir()` (`src/status.ts:246`, `src/utils/partition.ts:449`). The answer left open whether the install-home override applies; it does, since the default argument is `getUserHome()` and the attempt clone sets the override (`src/index.ts:142-146`). |
| 9 | PARTIAL | `benchmarkRecordFile` (`src/benchmark/result.ts:158-159`) is right. The write-before-queue order (`src/benchmark/report.ts:84-88`) was not verified in this pass. |
| 10 | CORRECT | Warning and fallback to `context` (`src/recall.ts:1191-1194`), no exit code change. |
| 11 | CORRECT | `refuseUnrefreshedRemoval` (`src/remove.ts:84-90`), exit 1. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 6/12 (Q3, Q4, Q6, Q7, Q10, Q11), PARTIAL 5/12 (Q1, Q2, Q5, Q8, Q9), INCORRECT 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (6 + 1) / 12 = 58.3% (target at least 80%: NOT met).

KB fix made after this run: doc 57 (`projectsRootDir` follows the install-home override inside an attempt clone).
