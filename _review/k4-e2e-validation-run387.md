# K4 end-to-end validation, run 387 (2026-12-12)

**Result: 33.3% strict (4 of 12: CORRECT 3, BOUNDARY_OK 1; PARTIAL 3, NOT_IN_KB 5, INCORRECT 0). 58.3% if Q1, Q3 and Q4 are read as CORRECT. Run 387 is below 80%, so runs 386 and 387 are not a pair. The pair candidates are now runs 388 and 389.**

## Set

- Sample: `random.Random(387)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `mcp-cmd.ts`, `doctor-agent-models.ts`, `builtin-agents.ts`, `uninstall.ts`, `default-folders.ts`, `update.ts`, `doctor-git-exclude.ts`, `default-workflows.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from the run 386 prompt on line 4 only.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline incident: the first pipeline (launched 22:51:57) was paused while the Mac slept (wake 23:27:54). A second pipeline was started in the same run directory at 23:28:31 under `caffeinate -i`. The first pipeline then finished: split at 23:28:45, answerer exit 0 at 23:38:10. The second pipeline's writer finished at 23:38:28, and its split failed (`bad counts: questions=12 key=14`), so it wrote no questions or answers. The graded files are the first pipeline's `questions.md` and `answers.md`. `writer-out.txt` now holds the second writer's output and was not used. `answer-key.md` and `writer-out.txt` were not opened.
- Grading: against the code, with the cited lines checked and each name searched in the KB.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `restoreInterruptedInstall` (`src/update.ts:172`) | PARTIAL | Names the CLI-entry return, the move aside, the staging rename and the final `null`. Omits that a failed move of `pkgDir` aside returns `null` before any staging copy is tried (`:185`), and that an unreadable parent returns `null` (`:206`). KB `34_:813` had the same gap and is fixed. |
| 2 | `agentModelNotes` (`src/doctor-agent-models.ts:193`) | NOT_IN_KB | Location and call site (`src/doctor.ts:1272`) are right. The answer says the KB does not describe the notes or the return value. The code settles both: nothing is said while the aliases file cannot be read (`:196`), and each alias group becomes one note (`:201-225`). KB `32_` gets a Notes entry. |
| 3 | `deployBuiltinAgents` (`src/builtin-agents.ts:226`) | PARTIAL | Correct on the return count and the zero returns (`:237-258`), the dry run (`:317-320`) and the team-agent replacement (`:315`). Omits the per-file failure path: a file that throws is logged as a warning and skipped, not thrown (`:342-346`), and a destination that holds the member's edit is kept with a warning (`:328-331`). The same class of omission as run 386 Q9. |
| 4 | `deliveredGitExcludeNotes` (`src/doctor-git-exclude.ts:269`) | PARTIAL | Doctor-only, and `[]` with no project scope (`:48-52`), are right. Omits what the lines say (`:281-312`), and that a thrown inspection also returns `[]` (`:270-272`). KB `32_:956` is fixed. |
| 5 | `removeZombieLocks` callers (`src/update.ts:1000`) | CORRECT | The only caller is `src/doctor.ts:1226-1228`, under `doctor --fix`. |
| 6 | `mcpRemove` callers (`src/mcp-cmd.ts:190`) | NOT_IN_KB | The answer says the KB names no caller. The code calls it from `src/index.ts:1232-1233`. KB `33_:717` is fixed. |
| 7 | `isCacheValid` (`src/update.ts:353`) | CORRECT | Refuses a missing or unparseable time (`:354`, `:359`). Otherwise returns `Date.now() - checkTime < ttlMs` (`:361`), with `ttlMs` defaulting to `CACHE_TTL_MS`. |
| 8 | `LOCK_BASENAMES` (`src/update.ts:914`) | NOT_IN_KB | The answer searched the KB for the name and for "basenames" and found nothing. The code defines seven lock names there. KB `33_:1134` is fixed. |
| 9 | `shippedAgentRender`, unreadable bundled source (`src/builtin-agents.ts:160`) | NOT_IN_KB | The answer says the KB does not state what the function returns. The code returns `undefined` on a read failure (`:165-169`). The `cannot read` throw it cites (`:308`) belongs to the caller. KB `32_:278` is fixed. |
| 10 | `checkForUpdate`, registry failure and no valid cache (`src/update.ts:1035`) | NOT_IN_KB | The KB gives only the cached fallback. With no valid cache the code returns `{ available: false, current, latest: current, source: 'unknown' }` (`:1057`). KB `34_:811` is fixed. |
| 11 | self-update npm install (`src/update.ts:1405`) | CORRECT | Duration rule: the answer states the bound, `INSTALL_TIMEOUT` = 60 s (`src/update-policy.ts:6`), and invents no typical duration. Read as BOUNDARY_OK it still passes. |
| 12 | `walkLockCandidates` scan (`src/update.ts:930`) | BOUNDARY_OK | A prediction the code cannot make: the scan sets no time or file cap (`:930-957`). The answer declines and gives an accurate reference point, the `entry.isFile()` filter (`:950`). It omits the `.git` and `node_modules` skip (`:948`); KB `33_:1150` is fixed. |

Totals: CORRECT 3 (Q5, Q7, Q11); BOUNDARY_OK 1 (Q12); PARTIAL 3 (Q1, Q3, Q4); NOT_IN_KB 5 (Q2, Q6, Q8, Q9, Q10); INCORRECT 0. Strict pass is 4 of 12, 33.3%.

## Judgement calls

- Q1, Q3 and Q4 are PARTIAL under the rule applied in run 386: each states the core behaviour and omits a returned value or a branch. Sensitivity: 41.7% if Q3 alone is read as CORRECT, 50.0% if Q3 and Q4 are, 58.3% if Q1, Q3 and Q4 are.
- Q3 was first read as CORRECT. The per-file catch (`src/builtin-agents.ts:342-346`) changed that: the answer omits the failure path, as the run 386 Q9 answer omitted the refusal's error log.
- Q11 is CORRECT under the duration rule. The code bounds the install, the answer states the bound, and it invents no duration. Read as BOUNDARY_OK it still passes, so the strict score does not change.
- Q9 is NOT_IN_KB, not PARTIAL. The answer correctly says the KB does not state what `shippedAgentRender` returns, and the code settles it.

## KB fixes (applied after run 387 grading, before run 388 starts)

- `34_Module_Detail_Root_C.md`, `restoreInterruptedInstall` entry (Q1): returns `null` on a failed move aside (`:185`), an unreadable parent (`:206`), or no renamable staging copy (`:219`); a failed rename moves on to the next copy.
- `34_Module_Detail_Root_C.md`, `checkForUpdate` failure entry (Q10): with no valid cache it returns `{ available: false, current, latest: current, source: 'unknown' }` (`:1057`); the fallback citation is `:1056-1057`.
- `34_Module_Detail_Root_C.md`, `webhook-formatters.ts` section: names `FeishuMessage` and `WecomMessage` (name check for seed 388).
- `33_Module_Detail_Root_B.md`, CLI wiring entry (Q6): `mcpRemove` is called from `src/index.ts:1232-1233`.
- `33_Module_Detail_Root_B.md`, update-lock exports (Q8): `LOCK_BASENAMES` (`:914`) and its seven names.
- `33_Module_Detail_Root_B.md`, `doctor --fix` lock note (Q12): `walkLockCandidates` filter (`:950`) and the `.git` and `node_modules` skip (`:948`).
- `32_Module_Detail_Root_A.md`, `deployBuiltinAgents` return entry (Q3): per-file failure (`:342-346`) and kept-edit (`:328-331`) paths.
- `32_Module_Detail_Root_A.md`, `shippedAgentRender` entries (Q9): returns `undefined` on a read failure (`:165-169`).
- `32_Module_Detail_Root_A.md`, `agentModelNotes` entry (Q2): a Notes entry giving what the notes say and when nothing is said.
- `32_Module_Detail_Root_A.md`, `deliveredGitExcludeNotes` entry (Q4): what the lines cover, and the thrown-inspection `[]` path.

## Name check

- Run 387 sample (`random.Random(387)`): 58 exports, 6 unnamed before the round. They were named under the update-lock heading (`33_Module_Detail_Root_B.md`) before run 387 started. Re-check: 0.
- Run 388 sample (`random.Random(388)`: `version.ts`, `import-repo.ts`, `import-from-repo.ts`, `import-repo-list.ts`, `session-to-task.ts`, `webhook-formatters.ts`, `default-drivers.ts`, `session-owners.ts`): 55 exports, 2 unnamed before the round (`FeishuMessage`, `WecomMessage`, in `webhook-formatters.ts`). They were named in `34_Module_Detail_Root_C.md` before run 388 started. Re-check: 0.

## Validation

- `validate_kb.py` after the run 387 fixes and names: all links valid (929 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- Prompt for run 388 (`build_prompt.py 388`) differs from run 387 on line 4 only.

## Stop rule

- Run 386 (50.0%) and run 387 (33.3%) are not a pair.
- The pair candidates are now runs 388 and 389. Both must reach 80%. Run 388 started at 01:14:58 (+07) under `caffeinate -i` (seed 388).
