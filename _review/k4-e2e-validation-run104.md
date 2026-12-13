# K4 E2E validation, run 104

Scope: answers use only the knowledge base (start at `README.md`, then the routed documents). No source repository was read. Baseline commit of the knowledge base: `56fabd9e8e7493efc140133ed095131e6ef26f8f`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `35_Module_Detail_Workflow_Core.md` §limits.ts (`expire`, :179-200); §step-state.ts (`timeOut`, :510); `08_Workflow_Engine_Design.md` Flow C | `src/workflow/limits.ts` `expire` decides which passed deadline applies (run deadline first, then each step); `src/workflow/step-state.ts` `timeOut` (:510) turns a timed-out running or leased step into a failure with code `timeout`. | not checked | pending |
| 2 | 1 (component responsibility) | `19_CLI_Behaviour_Workflows_and_Scoring.md` §benchmark try; `37_Module_Detail_WikiEngine_Benchmark_CI.md` §suite.ts and §start.ts | The check-or-criteria decision is in `src/benchmark/suite.ts` (:392-396, :464), read by `tryBenchmarkTask` in `src/benchmark/start.ts` (:664, :678-679); the wrapper `benchmarkTry` in `src/workflow-commands.ts` (:2136-2139) writes the JSON envelope. The KB says try prints progress to stderr, but the stderr-only setting is documented only for `runShortcut` (:816-817), so that part of the premise is not confirmed. | not checked | pending |
| 3 | 1 (component responsibility) | `40_Module_Detail_Scorers_Resources_Utils.md` §score-subjects.ts (:53-56, :165-201); `67_Deep_Branches_Round23.md` §selection | `isLeftToLapsed` (`src/scorers/score-subjects.ts:54-56`) admits a pass that has `ended`, or that `PassScoring.started` marks as started by teamai-score; `lapsed()` (:165-201) then adds unplanned passes and restartable marks. | not checked | pending |
| 4 | 2 (call relationships) | `08_Workflow_Engine_Design.md` §Flow C; `35_Module_Detail_Workflow_Core.md` §limits.ts callers; `60_Deep_Branches_Round16.md` | The KB confirms only that `reconcileRun` (`engine.ts:1432`) first applies passed deadlines (:1428-1431) by calling `expire` at :1433, which uses `topScope` and `finallyScope`. The full ordered call list and the condition for a second call are not in the KB. Partly answered. | not checked | pending |
| 5 | 2 (call relationships) | `37_Module_Detail_WikiEngine_Benchmark_CI.md` §start.ts, §trial.ts, §suite-cache.ts, and "Verified names"; `40_Module_Detail_Scorers_Resources_Utils.md` §check-run.ts, §check.ts | Line-order chain: `benchmarkTry` (workflow-commands.ts:2139) → `tryBenchmarkTask` (benchmark/start.ts:664) → `readSuiteFiles` (suite-cache.ts:59) and `parseSuite` (suite.ts:606) → `commitCheckFiles` (benchmark/trial.ts:44) → `runCheckAt` (scorers/check-run.ts:67) → `checkIn` (check-run.ts:45) → `checkVerdict` (scorers/check.ts:125). The KB does not state the exact call order inside `tryBenchmarkTask`, nor what happens between the commit read (start.ts:706, :716) and the check. Partly answered. | not checked | pending |
| 6 | 3 (allowed or refused) | `19_CLI_Behaviour_Workflows_and_Scoring.md` §benchmark try; `37_Module_Detail_WikiEngine_Benchmark_CI.md` §suite.ts (:392-396); `README.md` boundary | Not answered. The KB shows a task with only `successCriteria` is a valid suite task (judge kind `criteria`), but does not say whether `benchmark try` refuses it, what it prints, or its exit status. Documented exit codes: 0 on data, 1 on an error envelope. | not checked | pending |
| 7 | 3 (allowed or refused) | `19_CLI_Behaviour_Workflows_and_Scoring.md` §Shared rules and §workflow next refusals (:1156); `35_Module_Detail_Workflow_Core.md` §attempt-marker.ts (:117-148) | Refused. `workflow next` refuses with `nested_workflow` (`workflow-commands.ts:1156`, built by `nestedWorkflowError`, `attempt-marker.ts:141`) and exits 1 (error envelope). The KB cites the refusal line but not the exact branch condition at :1156. Partly answered. | not checked | pending |
| 8 | 4 (where data is stored) | `37_Module_Detail_WikiEngine_Benchmark_CI.md` §start.ts (Writes); `65_Deep_Branches_Round21.md` §Removal; `19_CLI_Behaviour_Workflows_and_Scoring.md` table | Fetched commits go to a temporary commit cache `teamai-try-commits-*` under `os.tmpdir()` (start.ts:689, :700). Per `65_Deep_Branches_Round21.md`, it is removed in a `finally` at start.ts:707-709, unconditionally, so it is removed when the check fails too. The persistent `benchmarks/objects/` cache belongs to `plan`, not `try`. | not checked | pending |
| 9 | 4 (where data is stored) | `35_Module_Detail_Workflow_Core.md` §store.ts (Data read/written; Failure conditions; Callers) | The line goes to `<dataHome>/workflows/runs/<run>/outcomes/<attempt>.jsonl` (store.ts:195), appended by `appendAttemptOutcome` (:203-207; caller `contribute.ts:236`). The run file `<dataHome>/workflows/runs/<run>.json` must exist; if it is missing, the append returns `'unknown_run'` (:204). | not checked | pending |
| 10 | 5 (error or failure) | `19_CLI_Behaviour_Workflows_and_Scoring.md` §benchmark try; `40_Module_Detail_Scorers_Resources_Utils.md` §check.ts (`checkVerdict`, :125-149) | Partly answered. `checkVerdict` maps exit 0 to `passed` (check.ts:128), and try exits 0 on data or 1 on an error envelope. The KB does not say what try prints for a check that passes at the starting commit, or which error code it uses. | not checked | pending |
| 11 | 5 (error or failure) | `08_Workflow_Engine_Design.md` §Flow C step 4; `35_Module_Detail_Workflow_Core.md` §limits.ts (`expire`), §step-state.ts (`timeOut`); `graph/G2_teamai-cli_Component_Call_Chain_Overview.md` (Leased state) | The lease deadline passes, and `reconcileRun` runs before `workflow next` applies its transition; `expire` fails the leased step with code `timeout` (message `Step "<id>" passed its timeout at <time>`). The KB does not say whether the attempt is added to the run's stopped-attempts list. Partly answered. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` §Explicitly not covered; §Coverage | Declined. The KB states that performance, load and latency figures are not covered; benchmarks are described, not measured. No median or wall-clock figure is given for `teamai score subjects --lapsed`. | not checked | pending |

## KB gaps

- **Q2 premise:** the KB ties "stderr-only output" to `runShortcut` (`workflow-commands.ts:816-817`), not to `benchmarkTry`. It says only that try prints progress to stderr.
- **Q4:** the ordered list of every call made by `reconcileRun`, and the condition that decides whether its second call runs. The KB gives only the deadline pass (:1428-1433).
- **Q5:** the exact call order inside `tryBenchmarkTask` between the commit read (start.ts:706, :716) and `runCheckAt` (start.ts:720). `08_Workflow_Engine_Design.md` Flow A step 7 also says step internals are only partly traced.
- **Q6 and Q10:** whether `benchmark try` refuses a `successCriteria`-only task; what try prints for a check that passes at the starting commit; the error code it uses. No try-specific error code list appears in the KB.
- **Q7:** the branch condition at `workflow-commands.ts:1156` for `nested_workflow`.
- **Q8 wording:** `19_CLI_Behaviour_Workflows_and_Scoring.md` says the try cache is "removed after". `65_Deep_Branches_Round21.md` says "in finally, unconditionally". The answer above follows the more specific source. Not checked against code.
- **Q11:** whether a timed-out attempt is added to the run's stopped-attempts list (`StoppedAttemptSchema`, `step-state.ts:37`).
- **Q12:** no performance or timing data, by design (README boundary).
- Several answers rely on deep-branch documents (`60_`, `65_`, `67_`) and line citations that are themselves unverified against the source at this run.

## Code verification (run 104, by the session that graded it, 2026-12-04)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The deadline decision is in `src/workflow/limits.ts` (`expire`, the `timeout` failure at `:194`), not `step-state.ts`; the answer's file for the failure was wrong. |
| 2 | PARTIAL | The check-or-criteria decision and `tryBenchmarkTask` are right; the stderr premise was flagged as unconfirmed. |
| 3 | CORRECT | `isLeftToLapsed` (`src/scorers/score-subjects.ts:53-56`) returns `pass.ended || PassScoring.started(...)`. |
| 4 | PARTIAL | The deadline pass is named; the full call list was not in the KB. |
| 5 | PARTIAL | The chain is plausible; the exact order inside `tryBenchmarkTask` was not confirmed. |
| 6 | NOT_IN_KB | Declined. |
| 7 | PARTIAL | `nested_workflow` is named; the branch condition at `:1156` was not given. |
| 8 | PARTIAL | The temporary commit cache location was not confirmed in this pass. |
| 9 | CORRECT | `appendAttemptOutcome` (`src/workflow/store.ts:203-207`) appends to `runs/<run>/outcomes/<attempt>.jsonl`, and returns `unknown_run` when the run file is missing (`:204`). |
| 10 | PARTIAL | `checkVerdict` maps exit 0 to `passed`; the printed output and error code were not in the KB. |
| 11 | PARTIAL | The `timeout` failure is right; whether the attempt is added to the stopped-attempts list was not confirmed. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q3, Q9), PARTIAL 8/12 (Q1, Q2, Q4, Q5, Q7, Q8, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q6), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
