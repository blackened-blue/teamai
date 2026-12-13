# K4 end-to-end validation, run 389 (2026-12-13)

**Result: 83.3% strict (10 of 12: CORRECT 8, BOUNDARY_OK 2; PARTIAL 1, NOT_IN_KB 1, INCORRECT 0). 91.7% if Q1 counts as correct; 75.0% if Q11 or Q12 is read as PARTIAL; 66.7% if both are. This is the first run at or above 80% since run 378. Runs 388 and 389 are not a pair. The pair candidates are runs 389 and 390, and run 390 decides it.**

## Set

- Sample: `random.Random(389)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `session-collector.ts`, `score-commands.ts`, `import-local.ts`, `recall-log.ts`, `update.ts`, `lint-resource-graph.ts`, `pull.ts`, `doctor-scorers.ts`.
- Writer: fresh `claude -p` process, run in an empty directory (`writer-cwd`), with `--allowedTools Read Grep Glob`. It had not read the KB. Exit 0, empty stderr, split ok (12 questions, 12 keys).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`), under `caffeinate -i`. Started 01:20:40, split ok, done 01:23:08 (+07). One pipeline in the run directory.
- Grading: against the code, with the cited lines checked and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `pruneMonthlyLogs` (`src/session-collector.ts:268`) | PARTIAL | The module, the retention rule, the empty list for an unreadable directory (`:276-278`), the skipped unlink failure (`:295-297`) and the `save-session` caller are right. The answer omits the success return, the basenames it removed (`:301`). It also says the export is not confirmed, but `export async function` at `:268` confirms it. KB `34_:371` gets the return; KB `23_:56` gets the export. |
| 2 | `scoreCommand` (`src/score-commands.ts:252`) | CORRECT | The drain branch (`:255-259`) calls `drainHere()`. Otherwise `score(options)` runs, then `startScore`, `startTry` or `writeEnvelope`. |
| 3 | `ImportLearnings` (`src/import-local.ts:352`) | CORRECT | Both default workflows exist (`workflows/teamai-import-rules.yaml`, `workflows/teamai-import-learnings.yaml`). The verbs match the export. `startRules` (`:348`) is the `teamai import --from-tools` path (`:347`). |
| 4 | `checkoutBaseRevs` (`src/pull.ts:1155`) | NOT_IN_KB | The KB names it only in a call line inside `pushBaseRevs` (`58_Deep_Branches_Round14.md:104`), with no description. The code returns the revisions an unedited checkout can be at (`:1155-1160`). The name check passed on that reference line alone. KB `33_` now gets the entry. |
| 5 | `lintResourceGraph` callers | CORRECT | The only caller is `src/codebase-cmd.ts:352`. The definition is `src/lint-resource-graph.ts:295`. |
| 6 | `scorerNotes` callers | CORRECT | The only callers are `src/doctor.ts:1263` (the import) and `:1274` (the spread). The definition is `src/doctor-scorers.ts:98`. |
| 7 | `parseBoolean` (`src/import-local.ts:127-130`) | CORRECT | Accepts exactly `'true'` and `'false'`. Any other value throws an `ImportInputError` that names the flag. |
| 8 | `LOCK_BASENAMES` (`src/update.ts:914`) | CORRECT | The seven names match `:914-922`. The run 387 fix in `33_` was used. |
| 9 | `readCandidate` (`src/import-local.ts:199-205`) | CORRECT | The quoted text matches the start of the message thrown at `:202`. |
| 10 | `collectSession` null (`src/session-collector.ts:83`) | CORRECT | Returns null when the events hold no session (`:83-86`). |
| 11 | Team-repo fetch vs `INLINE_LOCK_WAIT_MS` | BOUNDARY_OK | `INLINE_LOCK_WAIT_MS` (`src/pull.ts:138`) bounds the lock wait (`:3880`), not the fetch, and the answer says so. The 5 s hook cap (`GIT_PULL_FETCH_CAP_MS`, `src/hook-handlers.ts:345`) and the 10-25 s comment (`:103-104`) are accurate. The answer omits the per-call stall timer (`createGitWithBlockTimeout`, `src/utils/git.ts:308`). That timer is a stall limit, not a total cap. |
| 12 | Monthly log size (`src/session-collector.ts:220`) | BOUNDARY_OK | The answer gives accurate reference points. It omits the 160-character first-prompt cap (`:64`, `:133`), which bounds one part of each block, not the file total. The month file (`${month}.md`, `:220-261`) has no size cap. |

Totals: CORRECT 8 (Q2, Q3, Q5, Q6, Q7, Q8, Q9, Q10); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 1 (Q1); NOT_IN_KB 1 (Q4); INCORRECT 0. Strict pass is 10 of 12, 83.3%.

## Judgement calls

- Q1 is PARTIAL, not CORRECT: the answer omits a return value that the code settles (the removed basenames). Read as CORRECT, the strict score is 91.7%.
- Q11 and Q12 are BOUNDARY_OK: each answer gives accurate reference points and omits a per-call stall timer or a per-part cap, which does not bound the whole asked total. Read as PARTIAL, the strict score is 75.0% for one of them and 66.7% for both.
- Q4 is NOT_IN_KB: the KB has no description of `checkoutBaseRevs`, and the code settles its return value.
- Sensitivity: 91.7% if Q1 counts as correct; 75.0% if Q11 or Q12 is read as PARTIAL; 66.7% if both are.

## KB fixes (applied after run 389 grading, before run 390 started)

- `34_Module_Detail_Root_C.md`, `session-collector` "Prune" bullet (Q1): the success return, the basenames it removed (`src/session-collector.ts:301`).
- `23_Module_Index_Root_C.md`, the session-collector row (Q1): `appendMonthlyLog` and `pruneMonthlyLogs` added to the exports and to the purpose.
- `33_Module_Detail_Root_B.md`, the `pull.ts` "Exports not described above" bullet (Q4): a `checkoutBaseRevs` entry (`:1155`), with its deduplication and forced-full-sync rule.

Not applied: notes for Q11 (the per-call stall timer) and Q12 (the 160-character first-prompt cap). Both answers are BOUNDARY_OK, so the pass does not depend on them.

## Name check

- Run 389 sample (`random.Random(389)`): 90 exports, 16 unnamed before the round, all in `pull.ts` (`settleLateUsageReport`, `CheckoutRecord`, `addPushBaseRev`, `CheckoutBases`, `userScopeRecord`, `DeliveryGap`, `TeamDelivery`, `recordedAgentModels`, `deliverySelection`, `PullDelivery`, `compileCulture`, `compileClaudemd`, `resolveInstructionBlocks`, `compileDirectRecallRulesBlock`, `compileRecallRulesBlock`, `liveDeliveredLists`). They were named under `## pull.ts` in `33_Module_Detail_Root_B.md` before run 389 started. Re-check: 0.
- `checkoutBaseRevs` was not among the 16 because its name appears in a reference line (`58_Deep_Branches_Round14.md:104`). The name check therefore passed a name with no description (Q4). A passing name check does not prove that a name is described.
- Run 390 sample (`random.Random(390)`): 30 exports, 0 unnamed. Checked before run 390 started.

## Validation

- `validate_kb.py` after the run 389 fixes: all links valid (931 files checked), AI Quick Reference 81/81, bidirectional 81/81, README index 98/929 (warning), overall 60/100 (not a gate).
- Prompt for run 390 (`build_prompt.py 390`) differs from run 389 on line 4 only (checked with `diff`).

## Stop rule

- Run 388 (50.0%) and run 389 (83.3%) are not a pair.
- Run 389 is at or above 80%, so runs 389 and 390 are the pair candidates. Run 390 started in the background (seed 390). The stop rule holds only if run 390 is also at or above 80%.
