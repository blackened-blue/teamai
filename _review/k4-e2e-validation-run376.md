# K4 end-to-end validation, run 376 (2026-12-12)

**Result: 75.0% strict (9 of 12: CORRECT 7, BOUNDARY_OK 2). Sensitivity: 66.7% if Q11 is read as PARTIAL (see judgement calls).**

## Set

- Sample: `random.Random(376)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `session-outcomes.ts`, `stats.ts`, `skill-recommend.ts`, `known-agents.ts`, `models-cmd.ts`, `git-hook.ts`, `dashboard-html.ts`, `session-analytics.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from run 375 on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 18:19:27, split ok 12 12, done 18:21:51 (+07).
- Grading: against the code, with the cited lines checked, and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `aggregateUsage` (`src/stats.ts:24`) | CORRECT | Folds usage events into per-skill counts and last-used times (`:24-48`). `team-push.ts:7` imports it and `:1212` calls it; `showStats` calls it at `:260`. `23_:72` lists it under `stats.ts`. |
| 2 | `displayRecommendations` (`src/skill-recommend.ts:83`) | NOT_IN_KB | The module is right (`23_:69` lists the export). The KB does not say what the function does; the code prints the list (`:83-94`). Same pattern as run 375 Q6. Fixed in `34_` (skill-recommend section). |
| 3 | `seedSelfModeToolDirs` (`src/known-agents.ts:187`) | CORRECT | Seeds the roots of enabled agents (`:208`). Outside self mode it skips built-in tools (`:217`). It seeds the HOME hook root when that differs from the base dir (`:201-202`, `:227`). It skips disabled agents (`:209-210`) and returns the seeded ids (`:232`). |
| 4 | `timeAnalytics` (`src/session-analytics.ts:92`) | CORRECT | Hours come from `getHours()`, the machine's local timezone (`:90`, `:105`). Gaps under `ACTIVE_GAP_MS` (five minutes, `:86`) count as active (`:124`). With no events the result is zeros and `peakHour` -1 (`:138-144`). Caller `src/stats.ts:438`. |
| 5 | `renderHourSparkline` (`src/session-analytics.ts:152`) | CORRECT | The only caller outside its file is `src/stats.ts:444`, confirmed by search. |
| 6 | `getRecommendations` (`src/skill-recommend.ts:50`) | CORRECT | `src/pull.ts:3332` calls it with `(teamStats, desiredSkillNames)` when `teamStats.length > 0` (`:3331`). The import is at `:3311`, in Step 6. No other production caller. |
| 7 | `isNewCheckout` (`src/git-hook.ts:409`) | PARTIAL | The caller refusal is right: `src/hook-handlers.ts:294` returns null unless the scope is `project` and the checkout is new (the answer omits the `!config` check). The answer omits the return value: the function returns `true` only for an all-zero first argument and a third argument of `1`, and `false` otherwise (`:409-413`). A missing return value is PARTIAL (run 342 Q7). Fixed in `33_:218`. |
| 8 | `KNOWN_AGENTS` (`src/known-agents.ts:87`) | CORRECT | An array of `KnownAgent` entries (`:71-80`) with `id`, `displayName`, `category` and `skillsPath` relative to HOME. First entry `claude` with `.claude/skills` (`:89`); last `agents` with `.agents/skills` (`:138`). Minor: the answer calls the list "known AI coding agents", but it also holds the lobster and central categories. |
| 9 | `readBaseline` (`src/session-outcomes.ts:102`) | NOT_IN_KB | Not exported, and the KB does not name it. The code returns `undefined` on a schema mismatch (`:105`). The answer also says "baseline" appears only for commit baselines and the codebase manifest. That is false: `34_:378` and `34_:602` use it for the session-outcomes snapshot, and about 60 other lines use it in other senses. The misstatement does not change the grade. Fixed in `34_` (session-outcomes section). |
| 10 | `readGitHookFailure` (`src/git-hook.ts:480`) | CORRECT | Returns `null` when the file is missing or unparsable (`readJson` gives `null`), or when the event is not a known git hook event (`:483`). `33_:216` says the same. |
| 11 | `fold` (`src/session-outcomes.ts:274`), 5,000 sessions on a slow disk | BOUNDARY_OK | The code sets no total duration and no session limit. Each git call has a 10 s cap (`GIT_TIMEOUT_MS`, `:31`), but the lookups run together with no overall bound (`Promise.all`, `:308`). The answer gives no number and says why. |
| 12 | `getDashboardHtml` (`src/dashboard-html.ts:7`), Safari 17 on iOS | BOUNDARY_OK | The KB has no Safari, iOS or WebKit mention (checked by search), and the code settles nothing about browsers. The answer's cited facts are right: the inlining (`32_:734`) and the note that embedded JavaScript was not executed or syntax-checked (`27_:169`). |

Totals: CORRECT 7 (Q1, Q3, Q4, Q5, Q6, Q8, Q10); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 1 (Q7); NOT_IN_KB 2 (Q2, Q9); INCORRECT 0. Strict pass is 9 of 12, 75.0%.

## Judgement calls

- Q11 is BOUNDARY_OK. The 10-second cap at `session-outcomes.ts:31` bounds each git call, not the fold's total, and the code sets no total. Read as a code bound the answer had to state, the score is 66.7%.
- Q7 is PARTIAL, not NOT_IN_KB. The caller refusal and the argument semantics are right; the return value is missing. Both readings fail the question, so the score is unchanged.
- Q2 is NOT_IN_KB. The question asks what the function does, and the answer says the KB does not say. Run 375 Q6 had the same shape.
- Q8's "known AI coding agents" is a loose description, not a false claim about the structure (the category field shows the lobster and central entries). Graded CORRECT.
- Q9 is NOT_IN_KB. Its false sentence about where "baseline" appears is a claim about the KB, not the code, so it is recorded but does not change the grade.

## KB fixes (this round)

These were applied before run 377 started, so run 377 measures them.

- `33_Module_Detail_Root_B.md:218` (Q7): `isNewCheckout` returns `true` only for an all-zero first argument (`ZERO_OID`, `src/git-hook.ts:45`) and a third argument of `1` (`:409-413`); any other call returns `false`.
- `34_Module_Detail_Root_C.md`, skill-recommend section (Q2): a Display bullet for `displayRecommendations` (`src/skill-recommend.ts:83-94`).
- `34_Module_Detail_Root_C.md`, session-outcomes section (Q9): a Baseline read bullet for `readBaseline` (`:102-106`). A mismatch or an unreadable file returns `undefined`, and `fold` starts from an empty baseline (`:276-278`).
- `34_Module_Detail_Root_C.md`, session-outcomes section (name check): a Types bullet for `OutcomeFold` (`:70`), `FoldInput` (`:76`) and `CountedSession` (`:368`).
- `34_Module_Detail_Root_C.md`, session-analytics section (name check): a Types bullet for `RepoStat` (`:17`) and `TimeAnalytics` (`:72`).
- `34_Module_Detail_Root_C.md`, stats section (name check): an Options bullet for `ShowStatsOptions` (`src/stats.ts:240`).

## Name check

- Eight sample files: 55 exports. Before the fixes, 6 were unnamed: `OutcomeFold`, `FoldInput`, `CountedSession`, `ShowStatsOptions`, `RepoStat`, `TimeAnalytics`. After the fixes, 0 are unnamed.
- Global unnamed count: 198 before, 192 after (`/tmp/k4_exports.txt`, 2354 names).
- The name check cannot see the gaps in Q2, Q7 or Q9: the names were already in the KB (Q2, Q7), or the function is not exported (Q9).

## Validation

- `validate_kb.py` after the fixes: 918 `.md` files before this record (this record adds one), all links valid (918 checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).

## Stop rule

- Run 376 (75.0%) is below 80%, so runs 375 and 376 are not a pair. The next pair candidates are runs 377 and 378; both must reach 80%.
- Run 377 started in the background (18:48:06, +07) with seed 377: `enrich-with-ai.ts`, `opencode-version.ts`, `codebase-cmd.ts`, `skill-owned-files.ts`, `env-advisories.ts`, `cli.ts`, `uninstall.ts`, `workflow-offers.ts`. Its prompt differs from run 376 on line 4 only.
