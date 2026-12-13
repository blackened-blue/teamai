# K4 end-to-end validation, run 87

Answers come from the knowledge base alone, following README.md routing (Rules 1 to 4). No source repository was read. Questions: `_review/k4-questions-run87.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 37_Module_Detail_WikiEngine_Benchmark_CI.md, section `src/benchmark/suite.ts` (Exports, Parsing, Failure states) | `parseSuite` (src/benchmark/suite.ts:606) parses the suite and its task files; the diagnostics field is `diagnostics` in the `{ ok: false, diagnostics }` result. | not checked | pending |
| 2 | 1 (component responsibility) | 01_Shared_Utilities_Design.md, section `regular-file.ts` (module table, core mechanisms, failure table) | `openRegularFile` in packages/shared/src/regular-file.ts (:52) opens with O_NONBLOCK and O_NOFOLLOW and checks the handle type before any read; a non-regular file throws `NotRegularFileError` (:39). | not checked | pending |
| 3 | 1 (component responsibility) | 35_Module_Detail_Workflow_Core.md, section `handoff.ts` (data read and written) | Not covered. The KB names `readReportsOriginFile` (handoff.ts:967) as the reader of the run snapshot, but records neither its definition nor a status for a failed fetch. Declined. | not checked | pending |
| 4 | 2 (call relationships) | 19_CLI_Behaviour_Workflows_and_Scoring.md, section `workflow publish`; 35_Module_Detail_Workflow_Core.md, sections `handoff.ts` and `drivers/skill/skill-driver.ts` (Callers) | index.ts:971 registers the command, then the publish action in src/workflow-commands.ts (about :1410 to :1453, name not recorded) calls `whileNoDriverHere` (skill-driver.ts:185, called at workflow-commands.ts:1437), which calls `publishRun` (src/workflow/handoff.ts:266). Partial: the full publishability decision is not recorded. | not checked | pending |
| 5 | 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md, section 3.1 contribute (Writes); 35_Module_Detail_Workflow_Core.md, section `store.ts` (Callers, Outcomes) | Partial: contribute.ts:236 calls `appendAttemptOutcome`, which the workflow store (store.ts, outcomes/<attempt>.jsonl) uses to record the outcome; the helper at contribute.ts:220-255 is not named. KB line references conflict (see KB gaps). | not checked | pending |
| 6 | 3 (allowed or refused) | 35_Module_Detail_Workflow_Core.md, section `handoff.ts` (refusal codes); 19_CLI_Behaviour_Workflows_and_Scoring.md, section `workflow publish` (refusals) | Not covered. The KB lists publish refusals (nested_workflow, invalid_run, busy, runRemovalRefusal, privateUnpublishable for an open private step) but none for a team-workspace step whose deliver is not publish. Declined. | not checked | pending |
| 7 | 3 (allowed or refused) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md, section 3.1 contribute (Options, Exit codes); 58_Deep_Branches_Round14.md (contribute() at src/contribute.ts:334) | Refused, exit 1: a `--scope` value outside user or workspace gives a parser message at contribute.ts:366-371, with `process.exitCode = 1` at :370. The KB does not name the function at those lines; it lists only user and workspace as values, not global. | not checked | pending |
| 8 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md, section `src/utils/reports-branch.ts`; 18_CLI_Behaviour_Machine_and_Hooks.md (knowledge-wt); teamai-cli-Technical-Architecture.md (data home, workspace) | In git mode the reports worktree is `knowledge-wt` (KNOWLEDGE_WORKTREE_DIRNAME, types.ts:3808) under the data home `~/.teamai/projects/<slug>/`, beside `team-repo`, not inside the clone; the path is set at reports-branch.ts:307-308 for the `reportsBranch` instance (:44). Partial: the enclosing function is not named, and the git-mode placement is partly inferred. | not checked | pending |
| 9 | 4 (where data is stored) | 37_Module_Detail_WikiEngine_Benchmark_CI.md, sections `src/benchmark/plan.ts` (Naming) and `src/benchmark/start.ts` (Writes); 55_Deep_Branches_Round11.md (pinScorers) | Not covered. The KB names generated correctness scorers `teamai:correctness:<task>` (plan.ts:556-558) and says the plan is frozen in memory with the run storing its definition, but gives no on-disk file or path builder. Declined. | not checked | pending |
| 10 | 5 (error or failure) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md, section 3.1 contribute (Exit codes, table row "Unreadable") | Reported in src/contribute.ts (contribute(), :348-351) as `Cannot read file: <path> — <cause>`; exit 0, because the code logs and returns without setting an exit code (G2). The KB has no row for a missing file as such; this case is inferred from "Unreadable". | not checked | pending |
| 11 | 5 (error or failure) | 37_Module_Detail_WikiEngine_Benchmark_CI.md, section `src/benchmark/suite-cache.ts` (cache and sync bullets) and section `src/benchmark/start.ts` (refusals); 45_Deep_Branches_Config_Stores_Ledger.md (Writer) | After a pull, `syncTeamDefinitions` (src/benchmark/suite-cache.ts:38) logs the no-runnable-version warning at :324; `teamai benchmark plan <suite>` then returns `benchmark_not_found` (start.ts:174-175), inside the planStep range (from :130). Partial: the function at :174-175 is not named, and 37 calls the sync function `syncSuites`, which appears nowhere else. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, "Performance, load and latency figures"; 19_CLI_Behaviour_Workflows_and_Scoring.md, section `benchmark plan` | Declined: the knowledge base records no timing for `benchmark plan` on any suite size; benchmarks are described, not measured. | not checked | pending |

## KB gaps

- **Q3:** the definition of `readReportsOriginFile` (handoff.ts:967) and its status for a failed fetch are not documented.
- **Q4:** the name of the publish action in src/workflow-commands.ts is not recorded, and the publishability decision beyond `privateUnpublishable` (handoff.ts:140, checked at :306) is not documented.
- **Q5:** the name of the helper at contribute.ts:220-255 is not recorded. Docs 20 and 35 place the attempt outcome at :220-255 and :236, but 58 places the marker at :459-460 inside contribute(). The two line sets conflict.
- **Q6:** no refusal is documented for a team-workspace step whose `deliver` is not `publish`. `place_kept` (handoff.ts:271) exists, but its condition is not recorded.
- **Q7:** the KB lists `--scope user|workspace` only and does not say whether `global` is a value. The function that raises the error at :366-371 is not named.
- **Q8:** the function that sets the reports worktree path (reports-branch.ts:307-308) is not named. The git-mode data home relation is inferred from the Technical Architecture data-home row, not stated for the reports worktree.
- **Q9:** no on-disk location is documented for generated correctness scorers, and no path builder is named.
- **Q10:** the KB has no explicit row for a missing file, only "Unreadable". The printed cause text is not recorded.
- **Q11:** the sync function is named `syncTeamDefinitions` in 45, 60 and 37's exports, but `syncSuites` in 37's writes bullet. The function at start.ts:174-175 is not named.
- **Q12:** no performance or timing data exists in the KB, by design (README boundary).
- **Q1 (minor):** parseSuite's export is cited at :606, while its return shape is cited at :597 in the same document.

## Code verification (run 87, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `parseSuite` is at `src/benchmark/suite.ts:606`. The diagnostics field name was not verified in this pass. |
| 2 | CORRECT | `openRegularFile` (`packages/shared/src/regular-file.ts:52`), `NotRegularFileError` (`:39`), read opened with `O_NONBLOCK` (`:16`). |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | The `publishRun` and skill-driver hops are named; the publish action name and the full decision were not given. |
| 5 | PARTIAL | `appendAttemptOutcome` is called from `src/contribute.ts:236` (store in `src/workflow/store.ts`). The helper name at `:220-255` was not given. |
| 6 | NOT_IN_KB | Declined. |
| 7 | PARTIAL | `--scope` is parsed by `parseInstallScope` in a try block (`src/contribute.ts:366-372`), which sets exit 1. The function that raises the error was not named. |
| 8 | PARTIAL | The worktree is `knowledge-wt` (`src/types.ts:3808`) under `getDataHome` for non-self repos (`src/utils/reports-branch.ts:307-308`). The enclosing function was not named. |
| 9 | NOT_IN_KB | Declined. |
| 10 | CORRECT | `Cannot read file: <path> — <cause>` (`src/contribute.ts:349`), returns without setting an exit code (`:351`), so exit 0. |
| 11 | PARTIAL | The warning is at `src/benchmark/suite-cache.ts:324`; `benchmark_not_found` at `src/benchmark/start.ts:175`. The enclosing functions were not named. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q2, Q10), PARTIAL 6/12 (Q1, Q4, Q5, Q7, Q8, Q11), INCORRECT 0/12, NOT_IN_KB 3/12 (Q3, Q6, Q9), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0% (target at least 80%: NOT met).
KB fix made after this run: none. The gaps are function names, which were not verified against the source in this pass.
