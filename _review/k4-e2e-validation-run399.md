# K4 end-to-end validation, run 399 (2026-12-13)

**Result: 75.0% strict (9 of 12: CORRECT 7, BOUNDARY_OK 2; PARTIAL 1, NOT_IN_KB 2, INCORRECT 0). 83.3% if Q4 counts as a pass. Run 399 is below 80%, so runs 398 and 399 are not a pair. The pair candidates are runs 400 and 401.**

## Set

- Sample: `random.Random(399)`, k=8, over the top-level `src/*.ts` candidates: `bridged-team-hooks.ts`, `dashboard-collector.ts`, `skill-health.ts`, `review-cmd.ts`, `agy-hooks.ts`, `dry-run-guard.ts`, `codebase-cmd.ts` and `session-share.ts`.
- Writer: fresh `claude -p` process in an empty `writer-cwd`, with `--allowedTools Read Grep Glob`, and no KB read. Exit 0, stderr 0 bytes.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with the same tools. Exit 0, stderr 0 bytes. The answerer had no access to the code, so every answer rests on the KB copy.
- Pipeline: `/tmp/k4/tools/pipeline-retry.sh` under `caffeinate -i`. Started 02:38:30, split ok, done 02:41:23 (+07), per `pipeline.status`. No pipeline `claude -p` process remained afterwards.
- Prompt: `build_prompt.py 399` differs from the run 398 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with each cited line read, and the KB copy checked for the claims each answer relies on. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `runBridgedTeamHooks` (`src/bridged-team-hooks.ts:376`) | CORRECT | The module is named. The tools in the answer (OpenCode, OMP, Pi, Kiro, Hermes, OpenClaw, Antigravity CLI) are the seven bridged adapters in `BRIDGES` (`:43-77`). The reply is `BridgeReply` with `code`, `stdout` and `stderr` (`:291`, `:297-303`). The throw at `:379` and the Hermes first-turn events at `:394-395` match. "Module index entry at line 376" is a label slip; `:376` is the function's own line. |
| 2 | `parseHookEvent` (`src/dashboard-collector.ts:1075`) | NOT_IN_KB | The module, the callers (`hook-handlers.ts:554`, `local-agent.ts:6819`) and the `correctionKeywords` field are accurate. The answer says the KB does not describe the logic, which is true: the KB has the entry and the callers only (`32_:712-714`). The code settles the logic (empty, invalid-JSON and unknown-event returns, Copilot session and cwd handling, `:1080-1113`). KB gap fixed. |
| 3 | `calculateTeamHealth` (`src/skill-health.ts:50`) | CORRECT | Totals each skill across users (`:53-77`). Returns `skill`, `score`, `stars`, `totalCount` and `contributors` (`:50-52`). The only production caller is `generateDigest` at `src/digest.ts:523`. |
| 4 | `reconcileAgyHooks` (`src/agy-hooks.ts:62`) | PARTIAL | The module is named. The throw for invalid or non-object JSON (`:66`), the `removeAll` branch (`:69-71`) and the callers (`hooks-cmd.ts:476`, `uninstall.ts:3073`, `hooks.ts:3425`, `:4082`, `:4389`) are accurate. The answer leaves out the other branch: without `removeAll` it sets `hooks.teamai` and writes the file (`:72-76`). Its honest statement that the KB does not describe that branch is accurate, but the code settles the branch, so the answer is incomplete. KB gap fixed. |
| 5 | Callers of `codebaseCmd` outside its file | CORRECT | Only `src/index.ts` calls it, at `:1962-1963`. The imports at `src/index.ts:2251` are `startDeepEnrich` and `hiddenDeepEnrichTarget` from `./codebase-cmd.js`, not `codebaseCmd`. |
| 6 | Callers of `reviewCmd` outside its file | CORRECT | Only `src/index.ts` calls it: a dynamic import at `:2178-2179`, called with the global options, the command options and `idArg`. |
| 7 | `dryRunRefusal` inputs and the `status` return | CORRECT | The refusal rules match `src/dry-run-guard.ts:197-219`, including `ci extract-mr --output` (`:203`) and the `import` source rules (`:205-217`). `status` is in `DRY_RUN_PREVIEW` (`:18`), so the return is `undefined`. The KB has no member list, but `17_:94` says every command in that file is on the list except `init`, which supports the inference. The answer's "status section" is looser than "this file". |
| 8 | `REQUEST_LOG_RETENTION_DAYS` (`src/dashboard-collector.ts:150`) | CORRECT | Defined as 90. Used by `reconcileRequestLog` (lock file `:1446`, cutoff `:1447`). The answer says the Providers/Dashboard detail doc "imports" it. That doc (`38_:955`) describes the importer, `src/dashboard/token-costs.ts:1`, which uses it for the previous-window check (`:124`). The wording is loose; the substance is right. |
| 9 | `readLastAssistantOutput` with a missing transcript | CORRECT | Returns `''` on any error, and the catch at `src/dashboard-collector.ts:123-126` logs a warning. A missing file throws at the stat and reaches that catch. |
| 10 | `readLocalRequestRecords` with no data | NOT_IN_KB | The answer declines because the KB does not say. The code settles it: the map starts empty (`:1398`), the catch at `:1408-1410` leaves it empty, and `:1412` returns it. KB gap fixed. |
| 11 | `scanTranscriptStop` time for a 100 MB transcript | BOUNDARY_OK | Seconds depend on the machine, so the answer declined honestly. Its code facts are accurate: above `INTERVENTION_SCAN_MAX_BYTES` the scan is not streamed, logs a warning and returns zero counts (`:384-388`). The constant is `50 * 1024 * 1024` (`packages/tool-core/src/tokens.ts:101`). The answer did not apply that rule to a 100 MB file, which is over the cap, but it made no false claim. |
| 12 | Whether the agy host kills a hook past its timeout | BOUNDARY_OK | Host behaviour is outside the code. The answer's claims are accurate: `BUILTIN_TIMEOUT = 60` is at `src/agy-hooks.ts:23`, and the dispatcher budget in `10_:239` concerns teamai's own dispatcher. `dispatchCommand` was missing from the KB (now added). |

Totals: CORRECT 7 (Q1, Q3, Q5, Q6, Q7, Q8, Q9); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 1 (Q4); NOT_IN_KB 2 (Q2, Q10); INCORRECT 0. Strict pass is 9 of 12, 75.0%.

## Judgement calls

- Q4 is PARTIAL, not NOT_IN_KB. The answer declines the non-`removeAll` branch honestly, but the code settles that branch and it is part of what the function does. Under a lenient reading (an honest gap counts as a pass) it passes: 83.3%.
- Q2 and Q10 are NOT_IN_KB: each answer declines behaviour the code settles, with accurate statements of what the KB lacks.
- Q7 and Q8 are CORRECT with notes (see the table).
- Q1's "module index entry at line 376" is a label slip, not a wrong location.
- Q11 is BOUNDARY_OK: the seconds are environment-dependent.

Sensitivity: 75.0% strict; 83.3% if Q4 counts as a pass. Q2 and Q10 fail under every reading, because the KB lacks the behaviour the questions ask about.

## KB fixes (applied after grading, before run 400 started)

- `32_Module_Detail_Root_A.md`, agy-hooks section (Q4, Q12): a "Hook command" bullet for `dispatchCommand` and the timeout formula (`src/agy-hooks.ts:18-20`, `:31-34`), and an "Add path" bullet for the non-`removeAll` branch (`src/agy-hooks.ts:72-76`).
- `32_Module_Detail_Root_A.md`, dashboard-collector section (Q2, Q10, Q11): `parseHookEvent`'s return cases and its Copilot handling (`src/dashboard-collector.ts:1080-1113`); the empty result of `readLocalRequestRecords` (`:1397-1412`); and the `INTERVENTION_SCAN_MAX_BYTES` import and value (`src/dashboard-collector.ts:19`, `packages/tool-core/src/tokens.ts:101`).
- `32_Module_Detail_Root_A.md`, dry-run-guard section (Q7): a membership bullet for `status` (`src/dry-run-guard.ts:18`).

## Name check

- Run 399 sample (`random.Random(399)`): 66 exports, 0 unnamed, checked after the run 398 fixes and before run 399 started.
- Run 400 sample (`random.Random(400)`): 67 exports, 18 unnamed at first, all in `env-exec.ts` (5) and `votes.ts` (13). They were named in `32_` (env-exec section) and `34_` (votes.ts section) before run 400 started. Re-run: 0 unnamed.

## Validation

- `validate_kb.py` after the run 399 and run 400 name fixes: all links valid (941 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- Prompt for run 400 (`build_prompt.py 400`) differs from run 399 on line 4 only (checked with `diff`).

## Stop rule

- Run 398 (41.7%) and run 399 (75.0%) are not a pair.
- Run 399 is below 80%, so the pair candidates are now runs 400 and 401. Run 400 started in the background (seed 400).
