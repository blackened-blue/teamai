# K4 end-to-end validation, run 361 (2026-12-12)

**Result: 91.7% strict (11 of 12: CORRECT 9, BOUNDARY_OK 2). Sensitivity: 83.3% if either BOUNDARY_OK answer counts as a failure; 75.0% if both do.**

## Set

- Sample: `random.Random(361)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `review-store.ts`, `codex-trust.ts`, `team-ref.ts`, `tool-instances.ts`, `kiro-hooks.ts`, `mcp-cmd.ts`, `agy-hooks.ts`, `locate.ts`. The seed reproduces the list in the writer prompt, in order.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 360 template with only the rule-1 file list changed (`diff`: line 4 only).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, limited to Read, Grep and Glob (`tools/pipeline.sh`). The copy matches the KB after the run 360 fixes. The only files that differ from the KB now are the four edited for this round (`21_`, `22_`, `34_`, `55_`).
- Pipeline: started 12:03:53, done 12:05:48 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`; `writer.err` and `answers.err` are empty.
- Grading: against the code, with the cited KB lines checked. The writer key was compared, not used as the reference.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `computeReviewId` (`review-store.ts:75`) | NOT_IN_KB | The KB named it only in the module index row (`23_:42`), with no description. Code: the first 12 hex characters of the SHA-1 of `file\|section\|ts`, with an empty section when none is given (`:75-85`). `appendPendingReview` uses it unless the caller passes `id` (`:255`). Fixed in `34_`. |
| 2 | `acceptToolCommand` (`tool-instances.ts:802`) | CORRECT | Returns `{ ok: true }` for a non-team instance or one with no command (`:806`). Otherwise the `acceptTeamCommand` result, with a refusal re-shaped to `{ ok: false, code: 'tool_not_accepted', message }` (`:807-809`). |
| 3 | `reconcileKiroTeamHooks` (`kiro-hooks.ts:65`) | CORRECT | Throws when `teamai-team.json` exists and is not owned by teamai (`:68-70`). Removes the file when the team has no Kiro events, otherwise writes the entries with `writeIfChanged` (`:72-75`). |
| 4 | `locate` (`locate.ts:358`) | CORRECT | The answer names both exports: `src/locate.ts:358` and `src/workflow/parse-context.ts:12`. |
| 5 | callers of `reconcileAgyHooks` | CORRECT | `hooks-cmd.ts:476` and `uninstall.ts:3073` (both `removeAll`), and `hooks.ts:3425`, `:4082`, `:4389`. Checked with grep. |
| 6 | callers of `teamRefBlocker` | CORRECT | `pull.ts:22` (import), with the message and exit 1 at `:3966-3975`; `benchmark/trial.ts:125`, inside `trialBlocker`. |
| 7 | `teamRefBlocker` refusals (`team-ref.ts:19`) | CORRECT | Checked in order, first match wins: no workspace, user scope (`inheritUserScope` or the same remote as the user config), self mode, HTTP (`:20-28`). Returns `null` for an allowed workspace (`:30`). |
| 8 | `PENDING_REVIEW_PATH` (`review-store.ts:51`) | CORRECT | A string constant, `.teamai/pending-review.jsonl`. `getPendingReviewPath` joins it with cwd (`:68-70`). |
| 9 | `decidePendingReview` with no matching id | CORRECT | Returns `undefined` and writes nothing, before `decide` runs and inside the review lock (`:274-291`). `applyReview` maps that to `not found: id=...` (`review-cmd.ts:183-184`); `removePendingReview` maps it to `false` (`:293-295`). |
| 10 | `loadPendingReview` over the size cap | CORRECT | Throws when the file is over `MAX_CONFIG_FILE_BYTES`, 10 MB (`:61`, `:182-183`). The answer gives no error text; the question did not ask for it. |
| 11 | `appendPendingReview` duration on a network drive | BOUNDARY_OK | The code states no duration. The KB gives the lock (100 attempts, 50 ms apart, `34_:210`) and `fs.appendFile` (`:209`). The answer gives no figure and says the KB does not settle it. |
| 12 | `trustCodexHooks` hash match at run time | BOUNDARY_OK | The code writes the `currentHash` Codex reported (`src/codex-trust.ts:612`, `:689`) and computes no hash (`:22-26`). How Codex checks it at run time is outside this code. The KB did not mention `currentHash` before this round. Fixed in `55_`. |

Totals: CORRECT 9 (Q2 to Q10); BOUNDARY_OK 2 (Q11, Q12); NOT_IN_KB 1 (Q1); PARTIAL 0; INCORRECT 0. Strict pass is 11 of 12, 91.7%.

## Judgement calls

- Q1 is NOT_IN_KB, not PARTIAL: the KB named `computeReviewId` only in an index row, so none of the answer's content was in the KB.
- Q11 is BOUNDARY_OK: the code states no duration for a network drive, and the answer gives none. Counted as a failure, the score is 83.3%.
- Q12 is BOUNDARY_OK: the code writes Codex's reported hash, but the run-time check is outside this code. Counted as a failure, the score is 83.3%. Both counted as failures: 75.0%.

## KB fixes (this round)

- `34_Module_Detail_Root_C.md`: an `Id` bullet in the `review-store.ts` section (the `computeReviewId` rule, and `appendPendingReview` using it unless the caller passes `id`, `:255`).
- `55_Deep_Branches_Round11.md`: a `Trust value` paragraph before the write path. `trusted_hash` is the `currentHash` Codex reported, written at `:612` and `:689`; teamai computes no hash (`src/codex-trust.ts:22-26`).
- `21_Module_Index_Root_A.md` (codex-trust row): 7 names. `22_Module_Index_Root_B.md` (locate row): 20 names.

These fixes were applied before run 362 started, so run 362 measures them.

## Name check

- Eight sample files: 123 exports, 27 unnamed before this round (`codex-trust.ts` 7, `locate.ts` 20), 0 after.
- Global unnamed count: 521 before, 494 after (`/tmp/k4_unnamed.txt`).

## Validation

- `validate_kb.py`: all links valid (903 files). Bidirectional 81/81. AI Quick Reference 81/81. Overall 60/100 (not a gate).

## Run 362 restart

- The first run 362 attempt started at 12:27:45. Its writer produced no output (`writer-out.txt` empty, no `writer.exit`). A check at 13:01 found no matching process (`pgrep`). The background job had been stopped at its 30-minute limit.
- The run was restarted with `tools/pipeline-retry.sh`. It is the same pipeline, except that `claude` runs through `tools/claude-retry.sh`: up to three attempts, 480 s each, each a fresh process. The wrapper was checked with stand-in commands: a success passes its output through, and a hung command is killed at its limit and retried.
- The pipeline and wrapper are scratch tools outside the KB. The earlier rounds used `tools/pipeline.sh`, unchanged.

## Stop rule

- Run 361 (91.7%) is the first set at or above 80% since run 342 (83.3%). Runs 343 to 360 are all below 80%. Run 361 is not a pair yet: runs 361 and 362 are the pair candidates, so run 362 must reach 80%.
