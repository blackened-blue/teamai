# K4 end-to-end validation, run 392 (2026-12-13)

**Result: 66.7% strict (8 of 12: CORRECT 7, BOUNDARY_OK 1; NOT_IN_KB 3, INCORRECT 1, PARTIAL 0). 75.0% if Q6 counts as correct; 58.3% if Q12 is read as PARTIAL. Run 392 is below 80%, so runs 391 and 392 are not a pair (run 391 was 33.3%). The next pair candidates are runs 393 and 394.**

## Set

- Sample: `random.Random(392)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `review-store.ts`, `member-env.ts`, `member-settings-report.ts`, `review-branch.ts`, `viz-render.ts`, `skill-use.ts`, `session-collector.ts`, `doctor-agent-models.ts`.
- Writer: fresh `claude -p` process, run in an empty directory (`writer-cwd`), with `--allowedTools Read Grep Glob`. It had not read the KB. Exit 0, empty stderr, split ok (12 questions, 12 keys).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`), under `caffeinate -i`. Started 01:46:48, split ok, done 01:48:33 (+07). One pipeline in the run directory.
- Prompt: `build_prompt.py 392` differs from the run 391 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with the cited lines read and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `memberEnvironment` (`src/member-env.ts:53`) | CORRECT | Exported from `src/member-env.ts`. It discounts values that teamai's `env.sh` files exported, and reads every listed `env.sh` (`:79-84`). Its only direct caller is `src/env-resolution.ts:131`. |
| 2 | `memberSettingsReport` (`src/member-settings-report.ts:238`) | CORRECT | Exported at `:238`. It reads the machine config at `<teamai home>/config.yaml` (`:239-241`) and the scope config at `<data home>/config.yaml` (`:243`). Called by `src/doctor.ts:1303`, and by the dashboard through `src/dashboard/member-settings.ts:18`. |
| 3 | `appendPendingReview` (`src/review-store.ts:245`) | CORRECT | Appends one line with `fs.appendFile` (`:269`, inside `withReviewLock`) to `.teamai/pending-review.jsonl` (`PENDING_REVIEW_PATH`, `:51`). The id comes from `computeReviewId` unless the caller passes `id` (`:255`). |
| 4 | `collectSession` (`src/session-collector.ts:83`) | CORRECT | Returns `null` when no event has the session id (`:86`). Otherwise it returns a `SessionSummary` object, not Markdown, with tool and intervention counts, a redacted first prompt cut to `FIRST_PROMPT_MAX_CHARS` = 160 (`:64`, `:132-134`), and a `valuable` flag (`:155`). Called by `src/save-session.ts:74`. |
| 5 | `memberEnvironmentWithoutScope` callers | NOT_IN_KB | The code has four callers: `src/mcp-reconcile.ts:253` and `src/env-exec.ts:157`, `:168`, `:177`. The KB named none. The answer said so honestly and gave the accurate description of the function's empty scope (`33_:777`). |
| 6 | `heldAgentNames` caller | INCORRECT | The caller `doctor-delivery.ts:1488` is right. But the answer gave the definition as `src/doctor-agent-models.ts:95-101`, a range repeated from `32_:895`. The function runs to `:104` (`return held;` at `:103`). A repeated wrong function range is INCORRECT, as in run 375 Q3. It is a side detail, so 75.0% if read as correct. |
| 7 | `isScannable` (`src/review-branch.ts:926`) | NOT_IN_KB | Not exported, so the name check cannot see it. The KB has no `isScannable` and no "scannable" text (case-insensitive search). The code refuses `null` content, content whose `.length` is over `MAX_SCANNED_FILE_BYTES` (512 * 1024, `:851`), and content with a NUL character (`:927`). Text that passes returns `true`, a type guard. The answer said the KB has no such text. |
| 8 | `HIGH_RISK_SECTIONS` (`src/review-store.ts:54`) | NOT_IN_KB | Not exported. The KB has no `HIGH_RISK_SECTIONS` text. The only "high-risk" text is the heading at `graph/G7_teamai-cli_Architecture_Risks_and_Impact_Analysis.md:33`, as the answer said. The code sets nine section names, English and Chinese, which `inferRisk` (`:93`) rates `high`. |
| 9 | `loadPendingReview` with no file (`src/review-store.ts:173`) | CORRECT | Returns `[]` when the file is absent (`:176-178`). |
| 10 | `removePendingReview` with no matching id (`src/review-store.ts:293`) | CORRECT | `decidePendingReview` returns `undefined` and writes nothing when no item has the id (`:283`). `removePendingReview` maps that to `false` (`:294`). The answer's citation `:293-295` covers `removePendingReview`. |
| 11 | `withReviewLock` wait | CORRECT | `withFileLock` (`src/update.ts:845`) makes 100 attempts, and sleeps 50 ms after each failed attempt, including the last. The wait is 100 × 50 ms = 5 s before it returns `{ held: false }`. The answer gave about 5 s with that calculation. Its note on the 5-second lock in `session-collector.ts` (`34_:371`, `src/session-collector.ts:231-241`) is accurate. |
| 12 | `renderReport` time and output size | BOUNDARY_OK | No time measurement exists, so the code cannot give a duration for 50,000 entries. The answer declined that. Its reference points are accurate: a complete standalone HTML string (`src/viz-render.ts:824`) and no I/O (the file imports only types, `:8-11`). It omitted the caps: `renderReport` caps no list itself (no `slice` call in `src/viz-render.ts`), but `buildVizData` caps the author list at 15 (`src/viz.ts:490`, in `buildAuthors`) and `topRecalled` at 20 (`src/viz.ts:577`). These bound some lists, not the whole output. A partial bound is BOUNDARY_OK with a note. |

Totals: CORRECT 7 (Q1, Q2, Q3, Q4, Q9, Q10, Q11); BOUNDARY_OK 1 (Q12); PARTIAL 0; NOT_IN_KB 3 (Q5, Q7, Q8); INCORRECT 1 (Q6). Strict pass is 8 of 12, 66.7%.

## Judgement calls

- Q6 is INCORRECT, not CORRECT. Its core answer (the caller) is right, but the stated definition range is wrong. Read as a side detail, the score is 75.0%.
- Q12 is BOUNDARY_OK with a note on the list caps. Read as PARTIAL, the score is 58.3%.
- Q11 is CORRECT. The loop sleeps after every failed attempt, so 100 attempts give 5.0 s, and the answer's calculation matches the code.
- Q5, Q7 and Q8 are NOT_IN_KB, not PARTIAL: each answer said plainly that the KB does not contain the fact, and the code settles it.
- Q7 and Q8 name non-exported symbols. The name check (exports only) cannot see them. This is the known gap for names that are not exported.

## KB fixes (applied after run 392 grading, before run 393 started)

- `33_Module_Detail_Root_B.md`, the `memberEnvironmentWithoutScope` bullet (Q5): its callers, `src/mcp-reconcile.ts:253` and `src/env-exec.ts:157`, `:168`, `:177`.
- `32_Module_Detail_Root_A.md`, the `heldAgentNames` bullet (Q6): the definition range corrected to `src/doctor-agent-models.ts:95-104`.
- `34_Module_Detail_Root_C.md`, the `review-branch.ts` section (Q7): a "Scan filter" bullet for `isScannable` (`src/review-branch.ts:926-928`, `:851`).
- `34_Module_Detail_Root_C.md`, the `review-store.ts` section (Q8): a "High-risk sections" bullet for `HIGH_RISK_SECTIONS` (`src/review-store.ts:54-58`) and its use in `inferRisk` (`:93`).
- `34_Module_Detail_Root_C.md`, the `viz-render.ts` section (Q12): a "Size" bullet. `renderReport` caps no list; the caps are in `buildVizData` (`src/viz.ts:490`, `:577`).

## Name check

- Run 392 sample (`random.Random(392)`): 59 exports, 5 unnamed, all in `member-settings-report.ts`. They were named in the `member-settings-report.ts` section of `33_Module_Detail_Root_B.md` before run 392 started. Re-checked: 0 unnamed.
- Run 393 sample (`random.Random(393)`): 63 exports, 0 unnamed. Checked before run 393 started.

## Validation

- `validate_kb.py` after the run 392 fixes: all links valid (934 files checked), AI Quick Reference 81/81, bidirectional 81/81, README index 98/932 (warning), overall 60/100 (not a gate).
- Prompt for run 393 (`build_prompt.py 393`) differs from run 392 on line 4 only (checked with `diff`).

## Stop rule

- Run 391 (33.3%) and run 392 (66.7%) are not a pair. Runs 389 to 392 contain no pair.
- Run 393 started in the background (seed 393). The pair candidates are now runs 393 and 394. Both must reach 80% or more.
