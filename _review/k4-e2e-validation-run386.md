# K4 end-to-end validation, run 386 (2026-12-12)

**Result: 50.0% strict (6 of 12: CORRECT 4, BOUNDARY_OK 2; PARTIAL 5, NOT_IN_KB 1). 75.0% if Q1, Q3 and Q4 are read as CORRECT; 41.7% if Q10 is read as PARTIAL. Run 386 is below 80%, so runs 385 and 386 are not a pair. The pair candidates are now runs 387 and 388.**

## Set

- Sample: `random.Random(386)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `roles-cmd.ts`, `graph-aggregate.ts`, `session-trends.ts`, `known-agents.ts`, `projects-cmd.ts`, `mcp-git-exclude.ts`, `lint-resource-graph.ts`, `builtin-rules.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from the run 385 prompt on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 22:25:51, split ok, done 22:28:11 (+07).
- Grading: against the code, with the cited lines checked and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `effectiveRoles` (`src/roles-cmd.ts:180`) | PARTIAL | Names the four returned fields and gives the `source` branch correctly (`:184-186`). Omits how `roles` and `additionalRoles` are built: `roles` is the primary role and the additional roles without duplicates, and both are empty without a primary role (`:181-194`). "For a scope" repeats KB `23_:44`; the function takes the member's `LocalConfig`, with no scope argument. KB `34_:238` had the same gap and is fixed. |
| 2 | `aggregateDailySessions` (`src/session-trends.ts:63`) | PARTIAL | The module and the event fold are right. Omits that a session gets a snapshot only with a Stop event and with metrics (`:77-82`), so "one snapshot per session" is incomplete. "Does no validation of its own" repeats KB `34_:435`, which is misleading given those filters. Omits that `date` is the first Stop day, that duration sums the gaps up to the idle timeout (`:84-90`), and that `succeeded` needs no error, interruption or correction (`:92`, `:99`, `:104`). |
| 3 | `ensureExcludedFromGit` (`src/mcp-git-exclude.ts:143`) | PARTIAL | Correct on the `outsideRepo` mapping (`:153-154`), on the failure mapping (`:155-156`), and on `tracked` becoming `failed` (`src/git-exclude.ts:1131-1141`). Omits that `excluded` and `pending` results are returned unchanged (`:149-152`); `pending` is a dry run that found nothing in the way (`src/git-exclude.ts:1063-1065`). KB `33_:726` had the same gap and is fixed. |
| 4 | `computeLintResourceGraph` (`src/lint-resource-graph.ts:60`) | PARTIAL | The module, the two `viz.ts` call sites (`:509`, `:527`), and the in-memory `ordered` and `unresolved` maps are right. Omits `resourceCount` (the return has four fields, `:158-164`), and omits what makes a relation unresolved: a declared target that `targetExists` does not find (`:82-89`). "Reads no files" is true of the function body only; `unresolved` depends on the caller's disk check (`scopeTargetExists`, `:174`). "Counts" is loose for `withoutRelation` and `unresolved`, which are lists. |
| 5 | `lintResourceGraph` callers (`src/lint-resource-graph.ts:295`) | CORRECT | The only other caller is `src/codebase-cmd.ts`. The lint paths at `:303` and `:323` call `lintResourceGraphForMember` (`:349-353`), which calls `lintResourceGraph` at `:352`. `viz.ts` calls `computeLintResourceGraph`, not `lintResourceGraph`. The "exact line is unclear" hedge was not needed; KB `32_:471` was ambiguous and is fixed. |
| 6 | `aggregateGlobalGraph` callers (`src/graph-aggregate.ts:447`) | CORRECT | The only other caller is `src/import-codebase.ts:684-685`, in `refreshTeamwikiIndexes` (`:682`). It runs before `rebuildWikiIndex` (`:690-692`) and writes `.indices/graph-index.json` (`src/graph-aggregate.ts:453`). |
| 7 | `normalizeAgentList` (`src/known-agents.ts:38`) | NOT_IN_KB | The allow side is right: a string or a string array; undefined or empty gives `[]` (`:39`); entries split on commas, trim, drop blanks and repeats, and keep first-seen order (`:44-53`). `['claude, ,codex', 'claude']` gives `['claude', 'codex']`. The refuse side is not answered. The code refuses nothing (`:45` converts any element with `String()`), and the answer says only that the KB does not describe refusal. KB `33_:601` did not say it refuses nothing; it is fixed. |
| 8 | `KNOWN_AGENTS` (`src/known-agents.ts:87`) | CORRECT | Definition at `:87`; `KnownAgent` fields at `:71-79`; `category` type at `:69`; first entry `claude` with `.claude/skills` at `:89`; last entry `agents` with `.agents/skills` at `:138`. |
| 9 | `rolesRemove`, last role (`src/roles-cmd.ts:419`) | PARTIAL | The message is right (`:448`). Omits that the refusal logs an error and sets the exit code to 1 (`:448-449`), and that it returns before any manifest write (`:447-452`, before `updatedManifest` at `:454`), so nothing is written. The answer hedged that no write "is described"; the code settles it. KB `34_:232` now says so. |
| 10 | `scopeGlobalGraph` (`src/graph-aggregate.ts:194`) | CORRECT | Returns `null` (`:352-354`): the withheld codebase has no origin tag (`:264`), and its per-repo file throws and is caught (`:286`, `:344`), so it is unaccounted for. The answer cites `:35-40` for the missing-file skip, but those lines belong to `buildAggregatedGraph`, not `scopeGlobalGraph`. The result and the no-throw conclusion still hold. |
| 11 | `buildAggregatedGraph` duration (`src/graph-aggregate.ts:21`) | BOUNDARY_OK | A prediction the code cannot make: the function sets no time bound. The answer declines and gives an accurate reference point: one graph read per repo (`:37`), and `null` when `evidence/code` is missing (`:24`) or no repo graph loads (`:94`). |
| 12 | `computeDailyStatsDelta` heap (`src/session-trends.ts:306`) | BOUNDARY_OK | Neither the code nor the KB gives a memory figure, and the code cannot predict heap use. The answer declines and gives an accurate reference point: a session not yet reported is counted once on its first Stop day (`:318-320`), and `succeeded` is a signed difference (`:326`). |

Totals: CORRECT 4 (Q5, Q6, Q8, Q10); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 5 (Q1, Q2, Q3, Q4, Q9); NOT_IN_KB 1 (Q7); INCORRECT 0. Strict pass is 6 of 12, 50.0%.

## Judgement calls

- Q1, Q3 and Q4 are PARTIAL. Each states the core behaviour and omits a returned field or a pass-through branch. Read as CORRECT, the strict score is 75.0%.
- Q2 is PARTIAL, not a detail: the Stop and metrics filter decides which sessions have a snapshot at all.
- Q7 is NOT_IN_KB, the same pattern as run 384 Q10: an honest "the KB does not say" where the code settles the answer.
- Q9 is PARTIAL, not NOT_IN_KB, because the KB's own sentence ("refuses ..., then edits the manifest") already implies that the refusal writes nothing, and the answer did not draw that conclusion.
- Q10 is CORRECT, with the wrong citation noted. Read as PARTIAL, the strict score is 41.7%.
- Q11 and Q12 are BOUNDARY_OK under the duration and prediction rules.

## KB fixes (applied after run 386, before run 387 starts)

- `34_Module_Detail_Root_C.md:238` (Q1): `roles` and `additionalRoles` derivation; `effectiveRoles` takes the member's `LocalConfig`, with no scope argument.
- `34_Module_Detail_Root_C.md:435` (Q2): the Stop and metrics filter, `date`, duration and `succeeded` rules; "does no validation of its own" replaced.
- `34_Module_Detail_Root_C.md:232` (Q9): a refusal logs an error, sets the exit code to 1 and writes no manifest.
- `33_Module_Detail_Root_B.md:601` (Q7): `normalizeAgentList` refuses no input.
- `33_Module_Detail_Root_B.md:646` (Q4): `resourceCount`, `relationCount`, and the `targetExists` unresolved rule; "reads no files" limited to the function body.
- `33_Module_Detail_Root_B.md:726` (Q3): `excluded` and `pending` results are returned unchanged.
- `32_Module_Detail_Root_A.md:471` (Q5): the lint-path call sites (`:303`, `:323`) are separated from the definition (`:349-353`) and the `lintResourceGraph` call (`:352`).
- No fix for Q6, Q8, Q10, Q11 or Q12.

## Name check

- Run 386 sample (`random.Random(386)`): 73 exports, 14 unnamed before the round. They were named in `34_` and `33_` before run 386 started (see the run 385 record). Re-check: 0.
- Run 387 sample (`random.Random(387)`: `mcp-cmd.ts`, `doctor-agent-models.ts`, `builtin-agents.ts`, `uninstall.ts`, `default-folders.ts`, `update.ts`, `doctor-git-exclude.ts`, `default-workflows.ts`): 58 exports, 6 unnamed before the round, all in `update.ts` (`isCacheValid`, `lockHolder`, `LockHolderFields`, `LockHolder`, `LockDirectoryGoneError`, `UpdateOptions`). They were named under the `## Update lock` heading (`33_Module_Detail_Root_B.md:1132`) before run 387 started. Re-check: 0.

## Validation

- `validate_kb.py` after the run 386 fixes and names: all links valid (928 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- Prompt for run 387 (`build_prompt.py 387`) differs from run 386 on line 4 only.

## Stop rule

- Run 385 (75.0%) and run 386 (50.0%) are not a pair.
- The pair candidates are now runs 387 and 388. Both must reach 80%. Run 387 started in the background (seed 387).
