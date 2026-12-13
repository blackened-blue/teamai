# K4 end-to-end validation, run 397 (2026-12-13)

**Result: 66.7% strict (8 of 12: CORRECT 7, BOUNDARY_OK 1; PARTIAL 1, NOT_IN_KB 2, INCORRECT 1). 75.0% if one of Q1, Q5 or Q7 counts as a pass; 83.3% if two do; 91.7% if all three do. Run 397 is below 80%, so runs 396 and 397 are not a pair. The pair candidates are runs 398 and 399.**

## Set

- Sample: `random.Random(397)`, k=8, over the top-level `src/*.ts` candidates: `codebuddy-team-hooks.ts`, `code-knowledge-recall.ts`, `iwiki-dual.ts`, `member-settings-report.ts`, `tools.ts`, `status.ts`, `agent-observation.ts`, `shared-instruction-source.ts`.
- Writer: fresh `claude -p` process in an empty `writer-cwd`, with `--allowedTools Read Grep Glob`, and no KB read. Exit 0, stderr 0 bytes.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with the same tools. Exit 0, stderr 0 bytes.
- Pipeline: `/tmp/k4/tools/pipeline-retry.sh` under `caffeinate -i`. Started 02:25:48, split ok, done 02:27:52 (+07), per `pipeline.status`. No pipeline `claude -p` process remained afterwards. Two desktop-gateway `claude` processes were running; they are not from this pipeline, and they were left alone.
- Prompt: `build_prompt.py 397` differs from the run 396 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with each cited line read, and the KB copy checked for the claims each answer relies on. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `runCodebuddyTeamHook` (`src/codebuddy-team-hooks.ts:152`) | PARTIAL | Exported. The 0 return outside the project, the forwarding and the timeout return of 1 are right (`:167`, `:181-193`). The answer leaves out the invalid-gate branch: it writes `teamai: invalid CodeBuddy project hook gate` and returns 1 when the gate does not decode (`:159-163`). The KB line `32_:556` leaves it out too (it cites `:167-191`); fixed. |
| 2 | `queryCodeKnowledge` (`src/code-knowledge-recall.ts:637`) | CORRECT | Exported at `:637`. Returns `[]` when no page loads (`:643-645`). At `route` it runs no search and returns the first page with score 10 (`:647-658`). `context` (the default, `:641`) and `lookup` score with BM25 and the graph boost (`:660-681`). `recall.ts:1343` passes `limit: 3`. |
| 3 | `writeSections` (`src/iwiki-dual.ts:158`) | CORRECT | Exported. Returns early with a warning on an upstream failure (`:159-163`), and skips all sections on an invalid AI reply (`:168-173`). With review, each non-empty section is queued as a `codebase-section` target (`:177-195`). Otherwise it creates the sections folder, reads or builds `external-knowledge.md`, and writes it when a section changed (`:197-217`). |
| 4 | `memberSettingRows` (`src/member-settings-report.ts:88`) | INCORRECT | The module is right. The location "index entry at :238" is wrong: `:238` is `memberSettingsReport`, and `memberSettingRows` is at `:88-95`. The answer then declined the body ("the KB does not describe its body"), which the code settles. The KB gap is fixed (a `memberSettingRows` bullet in `33_`). Either label is a fail. |
| 5 | Callers of `isCodebuddyTeamGateForProject` outside its file | NOT_IN_KB | The answer is accurate about the KB: `32_:561` names no caller. The code settles it: `src/hooks.ts:1220`, in `isGatedForProject`. KB gap fixed (the caller is added to `32_:561`). |
| 6 | Callers of `shadowedSharedInstructionFiles` outside its file | CORRECT | Defined at `src/shared-instruction-source.ts:77`. The only caller is `src/doctor-delivery.ts:2935`. The answer's correction is also right: `src/doctor-delivery.ts:2945` and `src/resources/desired.ts:836` call `existingSharedInstructionDirs`. KB `34_:463-464` says the same. |
| 7 | `isRecordableName`, `claude-sonnet-4.6` | NOT_IN_KB | `isRecordableName` returns `NAME.test(value)` (`src/agent-observation.ts:116-118`). `NAME` (`:30`) allows a letter or digit first, then letters, digits, `.`, `_`, `:`, `@`, `/` or `-`, up to 80 characters, with no drive letter, no `:/` and no `..`. `claude-sonnet-4.6` passes, so the return is true. The answer correctly said the KB lacks the character set, but the code settles it. KB gap fixed (`32_:126`). |
| 8 | `RELATION_WEIGHT` (`src/code-knowledge-recall.ts:55`) | CORRECT | Constants at `:52-56`. The map at `:55` holds `DEPENDS_ON` 3, `REFERENCES` 2, `MAPS_TO` 2 and `CONTAINS` 1. |
| 9 | `codebuddyTeamHookPayload` (`src/codebuddy-team-hooks.ts:75`) | CORRECT | Returns null unless `parseCodebuddyTeamGate` matches a complete rendered command (`:76-77`). Otherwise it returns the base64url-decoded `encodedCommand` (`:78`). KB `32_:561` says the same. |
| 10 | `existingSharedInstructionDirs` on ENOTDIR (`src/shared-instruction-source.ts:38`) | CORRECT | Only ENOENT returns null (`:45-47`). Any other error is rethrown (`:47`), so the `Promise.all` rejects with the ENOTDIR error. The file's comment says the same (`:32-36`). |
| 11 | `readHookPayload` one-second cap (`src/codebuddy-team-hooks.ts:118`) | CORRECT | The 1 s timer (`:134`) destroys stdin (`:142`), and the bytes received so far are passed on (`:144`, `:181`). The answer's "No" means that finishing within 1 s is not guaranteed, which the code cannot settle; read that way the claim is correct. Read as BOUNDARY_OK, it still passes. |
| 12 | Token cost and call time of `buildDualContext` for 300 pages | BOUNDARY_OK | Token count and call time depend on the model and the environment, so the code cannot settle them. The answer declined and gave code facts that check out: the 5000-character cut (`src/iwiki-dual.ts:19`, `:38-40`), no total time for the fetch, with a 30 s per-request timeout (`src/utils/iwiki-client.ts:20`, `:129-132`), and a default `maxPages` of 200 (`:23`). It did not connect the 200-page default to a 300-page space, which the import path also caps (`src/import-iwiki.ts:116`, `maxPages: 200`). That is an omission, not a false claim. |

Totals: CORRECT 7 (Q2, Q3, Q6, Q8, Q9, Q10, Q11); BOUNDARY_OK 1 (Q12); PARTIAL 1 (Q1); NOT_IN_KB 2 (Q5, Q7); INCORRECT 1 (Q4). Strict pass is 8 of 12, 66.7%.

## Judgement calls

- Q1 is PARTIAL. The answer repeated the KB's omission of the invalid-gate return. The rule: an omitted branch that the code settles, in a what-does-it-do answer, is PARTIAL.
- Q4 is INCORRECT rather than NOT_IN_KB. The location `:238` is a false claim about the code (the same rule as run 352 Q8). The body was also declined. Either label is a fail, so the figures do not change.
- Q11 is CORRECT. "No" reads as "not guaranteed", which the code supports. It passes under either reading.
- Q12 is BOUNDARY_OK. Not connecting the 200-page cap to the 300-page space is an omission, not a false claim.

Sensitivity: 66.7% strict; 75.0% if one of Q1, Q5 or Q7 counts as a pass; 83.3% if two do; 91.7% if all three do. Q4 fails under every reading.

## KB fixes (applied after grading, before run 398 started)

- `32_Module_Detail_Root_A.md`, `runCodebuddyTeamHook` (Q1): the invalid-gate return and its stderr message are added. The cited range now starts at `:159`.
- `32_Module_Detail_Root_A.md`, `isCodebuddyTeamGateForProject` (Q5): its caller `src/hooks.ts:1220` is added.
- `32_Module_Detail_Root_A.md`, the `NAME` constraints (Q7): the full character set and the `:/` ban are added.
- `33_Module_Detail_Root_B.md`, the `member-settings-report.ts` section (Q4): a `memberSettingRows` bullet (`:88-95`) says how rows are made and what `below` and `unused` hold.
- `32_Module_Detail_Root_A.md`, the `dsh-hooks.ts` section (name check for seed 398): bullets for `resolveDshHomePatchPath` (`:49-51`) and `DshHookReconcileOptions` (`:137-144`), which were unnamed.

## Name check

- Run 397 sample (`random.Random(397)`): 72 exports, 0 unnamed, before run 397 started.
- Run 398 sample (`random.Random(398)`): 136 exports, 2 unnamed (`dsh-hooks.ts`: `resolveDshHomePatchPath`, `DshHookReconcileOptions`). Both are named in the `dsh-hooks.ts` section now. Re-run: 0 unnamed. Run 398 started after that.

## Validation

- `validate_kb.py` after the run 397 fixes: all links valid (939 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- Prompt for run 398 (`build_prompt.py 398`) differs from run 397 on line 4 only (checked with `diff`).

## Stop rule

- Run 396 (66.7%) and run 397 (66.7%) are not a pair.
- Both are below 80%, so the pair candidates are now runs 398 and 399. Run 398 started in the background (seed 398).
