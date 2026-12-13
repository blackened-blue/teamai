# K4 end-to-end validation, run 373 (2026-12-12)

**Result: 75.0% strict (9 of 12: CORRECT 7, BOUNDARY_OK 2). Sensitivity: 83.3% if Q6 counts as CORRECT (a nit on a line range); 66.7% if Q11 or Q12 is read as NOT_IN_KB.**

## Set

- Sample: `random.Random(373)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `bootstrap.ts`, `codebase.ts`, `self-improvement.ts`, `team-ref.ts`, `types.ts`, `codebuddy-team-hooks.ts`, `skill-owned-files.ts`, `default-workflows.ts`. The seed-373 list was computed from the seed, and the same filter reproduces the seed-372 list.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt is the run 351 template with only the rule-1 file list changed (`diff`: line 4 only). Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 17:55:07, split ok 12 12, done 17:57:27 (+07).
- Grading: against the code, with the cited lines checked. `answer-key.md` and the raw writer output were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `bootstrapSelfMode` (`src/bootstrap.ts:253`) | CORRECT | Exported. The config write (`:290`), the member registration under `members/` on `teamai-reports` (`:337-362`), the lock (`:267`), the non-blocking failures (`:367-370`), the three results (`:34`) and the authentication gate (`src/bootstrap.ts` planning, `:138-145`) all match. Dry runs never reach it: the callers return a preview first (`src/config.ts:1298-1300`). |
| 2 | `transitionTeamRepo` (`src/team-ref.ts:94-191`) | INCORRECT | The location, the `unpinned` and `pinned` results, and the clean-tree check are right. But "always fetches remote branches and tags first" is false. With no ref, `pullRepo` runs first and returns (`:102-104`), so the explicit fetch is skipped; a dry run with no ref also pulls, since `pullRepo` runs before the dry-run check. The KB line `34_:997` says this, and the answer contradicted it. Fixed in `34_`. |
| 3 | `SelfImprovement` (`src/self-improvement.ts:242`) | CORRECT | Exported as a const object. The header (`:1-12`) and `plan` match: the suite and scorer refusals (`:220-224`), the sync lock (`:170`), the start commits found in the checkout (`pick`, `:237`), and `wouldImprove`'s threshold (`:48-57`). |
| 4 | `gatherRepoContext` (`src/codebase.ts:33`) | CORRECT | Exported. The caps are `GIT_LOG_MAX_COUNT = 20` (`:19`), `FILE_TREE_MAX_CHARS = 5000` (`:10`) and `DOCS_MAX_FILES = 3` (`:16`). It reads `package.json` and `docs/` when they exist. Its only caller is `src/import-from-repo.ts:231-234`. |
| 5 | callers of `removeOwnedFiles` (`src/skill-owned-files.ts:183`) | CORRECT | The callers are `builtin-skills.ts:146, :192, :362`, `uninstall.ts:3188` and `resources/skills.ts:1654`, as the answer lists. `doctor-delivery.ts` imports `skillsGuardBase` from the same module (`:38`) and makes no call. |
| 6 | callers of `previewSelfBootstrap` (`src/bootstrap.ts:229`) | INCORRECT | The caller `src/config.ts:1382-1383` is right. But the answer places the function at `229-248`. It ends at `:244`; `:246-248` is the doc comment of `bootstrapSelfMode`. The wrong range is in `32_:243`, and the answer repeated it (see the judgement calls). Fixed in `32_`. |
| 7 | `teamRefBlocker` (`src/team-ref.ts:19`) | CORRECT | Checks, in order: no workspace (`:20`), user scope including `inheritUserScope` (`:22`), self mode (`:26`), HTTP (`:28`). Any other input returns `null` (`:30`). A refusal returns `{ block, message }`, not a throw. The messages are in `17_:347`. |
| 8 | `DEFAULT_TOOL_PATHS` (`src/types.ts:478`) | NOT_IN_KB | The KB does not define it and does not say what it holds; it names it only in the `renderToolSupportPage` line (`43_:358`). The code settles it: the built-in path table keyed by tool id (`src/types.ts:478`), read by `scripts/tool-support.ts:244`. The answer was right that the KB is silent, so this is a KB gap, not a false claim. Fixed in `34_` (the `types.ts` section). |
| 9 | `decodeCodebuddyProjectGate` (`src/codebuddy-team-hooks.ts:27-35`) | CORRECT | Returns `null` when the JSON parse throws (the `catch`) or the schema check fails (`safeParse`). `runCodebuddyTeamHook` then writes `teamai: invalid CodeBuddy project hook gate` and returns 1 (`:157-162`). |
| 10 | `resolveTeamRef` (`src/team-ref.ts:37-73`) | CORRECT | Throws `TeamRefError` (`:9-11`) with the quoted message. `<list>` is the accepted remote branch names (`:41-42`). A SHA is accepted only when a remote-tracking branch contains it (`:65-67`), so a tag-only SHA is rejected. The rethrow is at `:188`. `pull.ts:253-261` passes it through unchanged, and `pull.ts:1936` sets exit 1 for a pinned or `--team-ref` pull. |
| 11 | `walkFiles` on 50,000 files (`src/skill-owned-files.ts:94-108`) | BOUNDARY_OK | `walkFiles` has no cap and no timer, so the code settles no duration, and the answer gives none. Its `__pycache__` point is in the function's own comment (`:89-93`). |
| 12 | host stdin write against the 1 s read window (`src/codebuddy-team-hooks.ts:118-145`) | BOUNDARY_OK | The answer gives the reader's window and what happens at 1 s (`:134`, `:142-144`), both correct. The code shows no host write timing, so the host question is a boundary, and the answer says the KB does not record it. |

Totals: CORRECT 7 (Q1, Q3, Q4, Q5, Q7, Q9, Q10); BOUNDARY_OK 2 (Q11, Q12); NOT_IN_KB 1 (Q8); INCORRECT 2 (Q2, Q6). Strict pass is 9 of 12, 75.0%.

## Judgement calls

- Q6 is INCORRECT, not a nit. The function ends at `:244`, but the answer repeats `229-248` from `32_:243`. The same rule graded run 344's Q5 as a failure: a repeated wrong call line. Read as CORRECT, 83.3%.
- Q2 fails under any reading. "Always fetches first" is a claim about the normal path, which the code does not follow. It is INCORRECT, and PARTIAL would give the same strict score.
- Q11 and Q12 are BOUNDARY_OK. For Q11 the code settles no duration. For Q12 the code settles the reader's 1 s window, but the answer gives that figure and host timing is outside the code. Read as NOT_IN_KB, 66.7%.
- Q8 is NOT_IN_KB, not INCORRECT: the answer's "the KB does not define it" is true.

## KB fixes (this round)

These were applied before run 374 started, so run 374 measures them.

- `34_Module_Detail_Root_C.md`: the no-ref path of `transitionTeamRepo`, where the fetch is skipped and a dry run pulls (Q2); the `DEFAULT_TOOL_PATHS` bullet in the `types.ts` section (Q8).
- `32_Module_Detail_Root_A.md`: the `previewSelfBootstrap` range `:229-244` (Q6).

## Name check

- Eight sample files: 298 exports, 0 unnamed before, 0 after.
- Global unnamed count: 211 before, 211 after (`/tmp/k4_exports.txt`, 2354 names).
- The name check tests only whether a name appears somewhere in the KB. `DEFAULT_TOOL_PATHS` passed it through a reference line in `43_:358`, so Q8 was a depth gap that the check cannot show.

## Validation

- `validate_kb.py` after the fixes and this record: 916 `.md` files; all links valid; AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 373 (75.0%) is below 80%, so runs 372 and 373 are not a pair. The next pair candidates are runs 374 and 375; both must reach 80%.
