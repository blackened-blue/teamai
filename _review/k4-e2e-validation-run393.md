# K4 end-to-end validation, run 393 (2026-12-13)

**Result: 58.3% strict (7 of 12: CORRECT 6, BOUNDARY_OK 1; PARTIAL 2, NOT_IN_KB 3, INCORRECT 0). 66.7% if Q9 counts as correct; 50.0% if Q6 is read as partial. Run 393 is below 80%, so runs 392 and 393 are not a pair (run 392 was 66.7%). The next pair candidates are runs 394 and 395.**

## Set

- Sample: `random.Random(393)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `import.ts`, `hook-dispatch-cli.ts`, `dashboard.ts`, `agent-observation.ts`, `team-scripts.ts`, `lint-resource-graph.ts`, `member-settings-report.ts`, `read-only.ts`.
- Writer: fresh `claude -p` process, run in an empty directory (`writer-cwd`), with `--allowedTools Read Grep Glob`. It had not read the KB. Exit 0, empty stderr, split ok (12 questions, 12 keys).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`), under `caffeinate -i`. Started 01:53:48, split ok, done 01:56:05 (+07). One pipeline in the run directory.
- Prompt: `build_prompt.py 393` differs from the run 392 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with the cited lines read and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `importCmd` (`src/import.ts:96`) | CORRECT | The precedence matches the code: `fromOrg` (`:103`), `fromRepo` (`:133`), `fromRepoList` (`:183`), `fromIwiki` (`:219`), `fromMr` (`:232`), `dir` (`:243`), then `fromTools` or `fromClaude` (`:280`). The answer omits the no-source path (a usage line through `log.info` at `:292`, then return); a side path, so a note. |
| 2 | `hookDispatchCli` (`src/hook-dispatch-cli.ts:461`) | CORRECT | Entry of the `hook-dispatch` command (`src/index.ts:1473`, action calls it at `:1554`). Reads stdin once (`:512-514`), runs the foreground pass (`:687`), and the parent starts a detached `bgOnly` child for the background handlers (`:669-687`, `:646`). |
| 3 | `startDashboard` (`src/dashboard.ts:52`) | CORRECT | Creates the events directory and file (`:52-64`), serves through `handleRequest` (`:495`, `createServer` at `:1013`), JSON responses (`:213`), bound to `127.0.0.1` (`:1036`). Called by `src/index.ts:1456`. |
| 4 | `settleObservation` (`src/agent-observation.ts:246`) | CORRECT | Signature `(report, definition)` (`:246-249`). Returns `undefined` when there is no agent or the tool is not label-shaped (`:253`). Keeps `team` on `revision` and `project` on `commit`, both COMMIT-shaped (`:262-263`). Stamps the teamai version and driver kind (`:288`). Callers `src/session-flow/captures.ts:133, 229, 471` and `src/workflow/engine.ts:3671` match. Notes: the answer says "their revision" for both, but the project field is `commit` (the KB says "revision or commit", which is exact); the answer also omits the `fingerprint` (`:292-294`) and the record head, which are secondary. |
| 5 | `lintResourceGraph` caller | CORRECT | The only caller is `lintResourceGraphForMember` in `src/codebase-cmd.ts:349-353`, at `:352`. |
| 6 | `memberSettingsReport` caller | CORRECT | Names `src/doctor.ts:1303` (`const memberSettings = await memberSettingsReport(ctx);`), which is right. It omits the second caller, `src/dashboard/member-settings.ts:18`; a sensitivity note (run 342 Q6 precedent). |
| 7 | `parsePositiveInt` (`src/import.ts:80-89`) | PARTIAL | The answer said the KB does not contain `parsePositiveInt`. False: `33_Module_Detail_Root_B.md:387` names it and gives the fallback (`:81`) and the refusal (`:84-85`). A false claim about the KB only is PARTIAL (run 390 Q4 precedent). |
| 8 | `MEMBER_SETTING_REPORT_KEYS` | NOT_IN_KB | Not exported; the KB has no mention. The code defines a 19-key `as const` list at `src/member-settings-report.ts:116-136`, copied into a `Set` at `:255`. The answer said the KB does not define it and named the different `MEMBER_SETTING_KEYS` (`src/config.ts:376`), which is accurate. |
| 9 | `runTeamScript` when the declared script is missing (`src/team-scripts.ts:111-119`) | PARTIAL | Correct on `status: absent`, on "not an error" (`34_:647`), and on `teamai script run` exiting 1 for any result that is not `ran` (`src/script-commands.ts:55-64`). It omits the `code` value: `{ status: 'absent', code: null }` (`:119`). That value is part of what the function returns. The KB also left it out (`34_:653` listed null only for skip, timeout and spawn error). |
| 10 | `sweepStalePayloads` with an unreadable temp directory | NOT_IN_KB | The answer said the KB does not say, which is true of `33_:318`. The code settles it: the readdir failure is caught by the outer `try` (`src/hook-dispatch-cli.ts:362-364`), and the function returns `removed`, which is 0 (`:366`). |
| 11 | WMI child and the host's job object (`src/hook-dispatch-cli.ts:165-186`) | NOT_IN_KB | The answer said the KB never mentions a job object, which is true. The code settles it: the comment at `:168-172` says a WMI-created process is outside the host's job by construction, while a plain detached child dies with the hook. |
| 12 | `observeCheckout` time for 5,000 files (`src/agent-observation.ts:165`) | BOUNDARY_OK | The answer declined the prediction. The code has no timing constant or file-count bound (`:165-204`: two `Promise.all` calls, no timer). Reference points are accurate: `observeLaunch` runs it in parallel (`src/agent-observation.ts:153`), and `src/benchmark/start.ts` calls it (`:620`). |

Totals: CORRECT 6 (Q1 to Q6); BOUNDARY_OK 1 (Q12); PARTIAL 2 (Q7, Q9); NOT_IN_KB 3 (Q8, Q10, Q11); INCORRECT 0. Strict pass is 7 of 12, 58.3%.

## Judgement calls

- Q7 is PARTIAL, not NOT_IN_KB. The KB has the fact at `33_:387`; the answer's claim that it lacks the function is a false claim about the KB.
- Q9 is PARTIAL. The omitted `code` value is part of the return value the question asked about. Read as correct, the score is 66.7%.
- Q1 and Q4 are CORRECT. Each answer summarised the main steps correctly and omitted a secondary path (Q1: the no-source usage line; Q4: `fingerprint` and the record head). Read strictly, each is PARTIAL: Q1 alone gives 50.0%, and Q1 with Q6 gives 41.7%.
- Q4's "their revision" is a loose paraphrase, not a false claim: the project's COMMIT check is on `commit`, and the KB says "revision or commit".
- Q6 is CORRECT with a note (one of two callers named). Read as partial, the score is 50.0%.
- Q8, Q10 and Q11 are NOT_IN_KB, not PARTIAL: each answer said plainly that the KB does not contain the fact, and the code settles it.
- Q12 is BOUNDARY_OK: the question asks for a duration the code cannot predict, and no bound applies.

Sensitivity: 58.3% strict; 66.7% if Q9 counts as correct; 50.0% if Q6 is read as partial; 41.7% if Q1 and Q6 are both read as partial.

## KB fixes (applied after run 393 grading, before run 394 started)

- `33_Module_Detail_Root_B.md`, the `trySpawnDetachedViaWmi` bullet (Q11): a WMI-created child sits outside the host's job object, so it survives when the host terminates that job; a plain detached child does not (`src/hook-dispatch-cli.ts:168-172`).
- `33_Module_Detail_Root_B.md`, the sweep bullet (Q10): an unreadable temp directory also returns 0; the failure is caught and logged at debug, and `removed` is still 0 (`src/hook-dispatch-cli.ts:362-366`).
- `33_Module_Detail_Root_B.md`, the `memberSettingsReport` callers bullet (Q6): `src/dashboard/member-settings.ts:18` is now named as a caller; the same module also calls `memberSettingRows` (`:25`).
- `33_Module_Detail_Root_B.md`, a new bullet after the member-settings types (Q8): `MEMBER_SETTING_REPORT_KEYS` (`src/member-settings-report.ts:116-136`, not exported), the 19-key base list, copied into a `Set` at `:255`.
- `34_Module_Detail_Root_C.md`, the `TeamScriptResult` bullet (Q9): `code` is null for an absent script (`src/team-scripts.ts:119`).
- No change for Q7: `33_:387` already describes `parsePositiveInt`; the answer missed it.

## Name check

- Run 393 sample (`random.Random(393)`): 63 exports, 0 unnamed. Checked before run 393 started.
- Run 394 sample (`random.Random(394)`): 49 exports, 0 unnamed. Checked before run 394 started, after the run 393 fixes.

## Validation

- `validate_kb.py` after the run 393 fixes: all links valid (935 files checked), AI Quick Reference 81/81, bidirectional 81/81, README index 98/933 (warning), overall 60/100 (not a gate).
- Prompt for run 394 (`build_prompt.py 394`) differs from run 393 on line 4 only (checked with `diff`).

## Stop rule

- Run 392 (66.7%) and run 393 (58.3%) are not a pair.
- Run 394 started in the background (seed 394). The pair candidates are now runs 394 and 395. Both must reach 80% or more.
