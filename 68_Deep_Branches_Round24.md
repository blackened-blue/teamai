# 68 Deep Branches, Round 24
<!-- search-anchor: Deep Branches, Round 24, src/scorers/marks.ts, src/doctor.ts, src/dashboard.ts, src/workflow/pr-delivery.ts, src/workflow/leftovers.ts, src/scorers/score-plan.ts, src/workflow/delivery-ledger.ts, src/workflow/step-state.ts, src/index.ts, src/workflow/run-controls.ts, startsAgain, pushSessions, protected_path, deliverPr, deliveryFailed, allPassed, MarkState, openOrLapsed, judgeRan, isExpired, cleanUpSucceededRun, teamai-score -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: lapse definition, dashboard disconnect cleanup, refused delivery branch keeping, doctor result computation |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code: /Users/blackened-blue/Desktop/codespaces/teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f. All paths below are relative to that repository root. Read and grep only; no command was run against ~/.teamai, the team repo, doctor, dashboard or workflow commands.

## 1. MARK_LAPSES: what counts as a lapse

**Rule.** A mark is closed after `MARK_LAPSES = 4` lapses (src/scorers/marks.ts:19, doc at :18: "The fourth lapse closes a mark."). A lapse is a mark whose launching `teamai-score` run ended with the mark still open. Automatic judging starts it again until the fourth (src/scorers/marks.ts:35-39, the `MarkState` doc, specifically :36-37). A run that ended before a judge attempt of its group ran counts no lapse, until 14 days after the mark first opened (src/scorers/marks.ts:37-38). The window is `MARK_WINDOW_MS` = 14 days (src/scorers/marks.ts:21-22).

**Where the lapse is counted.**
- `openOrLapsed` (src/scorers/marks.ts:256-268) reads the run. If the run is still running (`ended === false`), the mark stays `open` (src/scorers/marks.ts:259).
- If the run is known, its group did not run a judge attempt for this subject and scorer (`judgeRan`), and `now` is still within 14 days of `firstOpenedAt`, the result is `lapsed` with the count unchanged and `uncounted: true` (src/scorers/marks.ts:262-263). The `uncounted` flag is documented at src/scorers/marks.ts:87: it spends no daily-limit slot.
- Otherwise the count goes up by one (src/scorers/marks.ts:266) and the state is `lapsed` with that count (src/scorers/marks.ts:268).

**Where the fourth lapse stops automatic judging.**
- `startsAgain` returns true for `unmarked`, `waiting`, or `lapsed` with `lapses < MARK_LAPSES` (src/scorers/marks.ts:307-309). A mark at four lapses does not restart automatically.
- `derive` turns a state that would start again into `expired` when `isExpired` is true (src/scorers/marks.ts:311-315). `isExpired` checks 14 days from the later of the run's `changedAt` and the last request (src/scorers/marks.ts:243-250).
- The stored restart count is capped at `MARK_LAPSES - 1`: the line schema (src/scorers/marks.ts:84) and the carried-mark clamp (src/scorers/marks.ts:183).
- `restartable` returns only lapsed or waiting marks that `startsAgain` accepts (src/scorers/marks.ts:493-497).

**Inputs.** `readRun` comes from `markFacts` (src/scorers/score-plan.ts:168-177). `ended` is `run.status !== 'running'`, and `judgeRan` checks the judged-scorer set (src/scorers/score-plan.ts:177).

**Result.** `MarkState` has `{ kind: 'lapsed'; lapses: number }` (src/scorers/marks.ts:44).

**Line 70.** The task named "the check around line 70". Line 70 is a comment on `Launch.run` (src/scorers/marks.ts:69-70): "its end without a write or a settle is a lapse." It states the rule, but it is not a check. The check is `startsAgain` at src/scorers/marks.ts:307-309.

**Not verified.**
- The `open` line is written with `lineOf` (`src/scorers/marks.ts:350`) for each launch that `openOrLapsed` (`:256`) opens. The call site in `src/scorers/score-plan.ts` is outside this note.
- The daily-limit interaction is documented only by the comment at src/scorers/marks.ts:87. Its enforcement was not traced.

## 2. Dashboard disconnect cleanup

**Registration.** The `/events` SSE handler (src/dashboard.ts:910-936) adds the response to `clients` (src/dashboard.ts:918) and records its scope in `clientScopes` (src/dashboard.ts:919). The types are `SSEClient = http.ServerResponse` (src/dashboard.ts:40), a `Map` (src/dashboard.ts:87) and a `Set` (src/dashboard.ts:92).

**Cleanup on disconnect.** The handler is `req.on('close', ...)` at src/dashboard.ts:930. It does two things:
1. `clients.delete(res)` (src/dashboard.ts:931). The response leaves the broadcast set that `pushSessions` writes to (src/dashboard.ts:110-112).
2. `clientScopes.delete(res)` (src/dashboard.ts:932). The scope that `pushSessions` reads per client (src/dashboard.ts:111) is removed.

**What is not cleaned up.** The handler does not end `res` and does not clear any timer. The two server-wide intervals, `eventsPoll` (src/dashboard.ts:142) and `pidCheckInterval` (src/dashboard.ts:196), are shared by all clients. They are cleared only at shutdown (src/dashboard.ts:1046-1047), and shutdown ends every remaining client (src/dashboard.ts:1049-1051). Grep for `on('close'` and `on('error'` in src/dashboard.ts found no other handler for response clients.

**Result.** A disconnected client is removed from the broadcast set and from the scope map. A later `pushSessions` pass does not iterate it.

**Not verified.**
- The disconnect cleanup is registered on the request's `close` event (`src/dashboard.ts:930`). Whether that event also fires for a server-side `end` was not run here; no live server was started.
- `client.write` (`src/dashboard.ts:112`) sits inside the `try` whose `catch` at `:114-116` logs the error at debug level. A throw there is logged, not raised.

## 3. Refused delivery keeps its work on origin

**The branch named at src/workflow/pr-delivery.ts:341.** That line is the message `deliveryFailure` builds for the `protected_path` fault (src/workflow/pr-delivery.ts:321-341). It says the work is kept on origin, and the retry command follows. It is not the code that keeps the branch.

**Condition for the protected-path refusal.** `deliverPr` (src/workflow/pr-delivery.ts:89) checks the changed files of the checked tip (src/workflow/pr-delivery.ts:113-116).
- If protected paths changed and the tip differs from the step's own head, the step's own changes are checked (src/workflow/pr-delivery.ts:118-122). Owned protected paths give `protected_path`, otherwise `later_protected_path` (src/workflow/pr-delivery.ts:124).
- If protected paths changed and the tip is the step's head, the result is `protected_path` (src/workflow/pr-delivery.ts:127).

**Effect.** `deliverPr` returns the failure before the origin lookup, the gate and the create. The create call is at src/workflow/pr-delivery.ts:165 and is never reached on this path.
- `completeDelivery` (src/workflow/delivery-ledger.ts:124-145) sees a failed outcome that is not `branch_ahead`, so it calls `deliveryFailed` (src/workflow/delivery-ledger.ts:142).
- `deliveryFailed` (src/workflow/step-state.ts:468-473) fails the step and keeps its settlement, and the failure message (src/workflow/pr-delivery.ts:341) reports the kept branch.

**Why the branch stays on origin.** Nothing on this path deletes it.
- There is no push in `deliverPr`. A grep for `push` in src/workflow/pr-delivery.ts found only a comment at :149 and :169 and the message at :355.
- The only run-branch deletion is `cleanUpSucceededRun` (src/workflow/leftovers.ts:248-262), which runs only when `run.status === 'succeeded'` (src/workflow/leftovers.ts:254). Its deletions go through `settleSucceeded` and `deleteBranches` (src/workflow/leftovers.ts:190-237).

**Second refusal, the gate.** The gate `CreateGate` can return `refused` (src/workflow/pr-delivery.ts:64-68). That gives `withdrawn` (src/workflow/pr-delivery.ts:161), and its message says "The work is kept in branch" (src/workflow/pr-delivery.ts:407-410). The task's line 341 is the protected-path message, so this second case is the one a gate refusal would hit.

**Not verified.**
- `deliveryFailed` returns a `FailedStep` (`src/workflow/step-state.ts:469-472`), so a failed delivery step is in the failed state, not `succeeded`. How `fail` changes the run status is outside this note.
- The callers of `cleanUpSucceededRun` (`src/workflow/leftovers.ts:248`) are `src/workflow/run-controls.ts:86` and `src/workflow/leftovers.ts:693`.

## 4. doctor(): the result and its exit-code decision

**Signature.** `doctor(options: DoctorOptions): Promise<boolean>` (src/doctor.ts:1187).

**Inputs.**
- `options.json` selects JSON output (src/doctor.ts:1188). `options.fix` runs the cleanup before the checks (src/doctor.ts:1226-1237).
- `explainRunMode(process.env)` (src/doctor.ts:1192). The comment at src/doctor.ts:1191 says it is information, not a check, so it does not affect the result.
- `resolveDoctorContext()` (src/doctor.ts:1193). With no context, `doctor` returns `false` (src/doctor.ts:1195-1213).
- `buildChecks(ctx)` plus `codexHookTrust(ctx).checks` (src/doctor.ts:1249-1250), run by `runChecks` (src/doctor.ts:1120-1133).
- `pkgDoctorReport(localConfig, process.cwd())` (src/doctor.ts:1253-1254).

**Result.**
- `allPassed = results.every((r) => r.ok)` (src/doctor.ts:1251).
- `allPassed` is set to false when `packageReport.allPassed` is false (src/doctor.ts:1256).
- Warnings are `ok: true` with `warning: true` (src/doctor.ts:166-169; src/doctor.ts:1128), so a warning does not fail the run.
- The notes at src/doctor.ts:1258-1301 are not part of `allPassed`; the comment at src/doctor.ts:1258 says "Info, not checks".
- `doctor` returns `allPassed` in JSON mode (src/doctor.ts:1306, :1314) and in human mode (src/doctor.ts:1338-1344). The JSON report carries it as `ok` (src/doctor.ts:1306).

**Exit-code decision.** `src/index.ts:438` awaits `doctor`, and `src/index.ts:440` sets `process.exitCode = 1` when the result is false.

**Not verified.**
- Which checks in `buildChecks` (`src/doctor.ts:857`) can return `false` is outside this note.
- `sweepRunLeftovers` runs at `src/doctor.ts:1237`, before the checks. Its effects are outside this note.
