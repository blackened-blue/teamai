# K4 end-to-end validation, run 381 (2026-12-12)

**Result: 75.0% strict (9 of 12: CORRECT 8, BOUNDARY_OK 1). 91.7% if Q1 and Q3 count as correct. Run 381 is below 80%, so runs 380 and 381 are not a pair. The pair candidates are now runs 382 and 383.**

## Set

- Sample: `random.Random(381)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `namespace-resolver.ts`, `models-cmd.ts`, `recall-log.ts`, `bin.ts`, `digest.ts`, `codebase-upgrade-wiki.ts`, `git-exclude-notices.ts`, `secret-store.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from the run 380 prompt on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 19:57:56, split ok 12 12, done 19:59:52 (+07).
- Grading: against the code, with the cited lines checked and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `resolveNamespacedItems` (`src/namespace-resolver.ts:146`) | PARTIAL | The per-name rules are right: an active namespace item replaces the root item (`:191`), and two roots or two namespace items conflict (`:184-189`). But any conflict makes the call return that one conflict and no items (`:195-197`), and the answer says only that "both candidates are dropped". It also omits the skip of a namespace candidate whose directory is not declared (`:162-167`). The KB (`40_:408`) names the conflict but not the whole-result return, so the answer repeats that gap. Fixed in `40_:408`. |
| 2 | `recordGitExcludeFailure` (`src/git-exclude-notices.ts:148`) | CORRECT | It replaces `lastFailure` (`:149-150`). `clearGitExcludeFailure` returns when the file is missing (`:155`) and otherwise sets `lastFailure` to `null` (`:156`). KB `33_:156` matches. |
| 3 | `readRecallLog` (`src/recall-log.ts:189`) | PARTIAL | The seven kinds (`RecallLogKindSchema`, `:163`), the silent drop (`:189-193`) and the `recall-adoption.ts` caller are right. The answer says the KB does not give the return for a missing log. The code returns an empty list: `readOrEmpty` returns `''` on ENOENT (`src/utils/jsonl-store.ts:302-309`), and `readJsonl` (`:98`) then has no records. The answer leaves out that branch, as in run 380 Q4. Fixed in `34_:89`. |
| 4 | `upgradeCodebaseWiki` (`src/codebase-upgrade-wiki.ts:26`) | CORRECT | It takes `{ cwd, dryRun, json }` (`:14-18`). It migrates each legacy page through `ImportFromRepo` into `teamwiki/` and publishes one MR when a page migrated. `codebaseCmd` (`src/codebase-cmd.ts:118-125`) catches the rethrown `DetachedTeamRepoError`, logs it and sets `process.exitCode = 1`. KB `21_:54`, `32_:466` and `32_:514` match. |
| 5 | `syncTeamModelProfiles` (`src/models-cmd.ts:741`) | CORRECT | Its only caller is `pull`, through a dynamic import (`src/pull.ts:2292`), which stores the returned hint in `modelCatalogHint` (`:2293`). KB `33_:823` matches. |
| 6 | `updateSecretStore` (`src/secret-store.ts:211`) | CORRECT | Called at `src/env-commands.ts:173` and `:221`, as the answer says. KB `34_:320` matches. |
| 7 | `parseProtocols` (`src/models-cmd.ts:242`) | NOT_IN_KB | The KB names it only in a helper list (`38_:1241`). The answer says the KB gives neither its refusal nor its return. The code throws `Unknown protocol <item>. Use <names>.` for an item that is not a known protocol (`:246`) and returns one protocol per item (`:248`). Fixed in `38_:1241`. |
| 8 | `NOTICES_FILE` (`src/git-exclude-notices.ts:38`) | CORRECT | It is `'git-exclude-notices.json'` (`:38`). A local agent's file is `~/.teamai/local-agent/git-exclude-notices.json` (`:51`, `:56`), and a project's is `getDataHome(home)/git-exclude-notices.json` (`:57`). "State home" is loose wording, copied from `33_:144`, for both; a project's file sits in `getDataHome`, as does `git-hook-failure.json` (`src/git-hook.ts:466`). The paths are exact. Fixed in `33_:144`. |
| 9 | `readSecretStore` (`src/secret-store.ts:155`) | CORRECT | A missing file (ENOENT) gives `{ ok: true, values: {} }` (`:163`). Other read errors give `ok: false` with a reason that names the path, not the content (`:164-170`). KB `34_:323` matches. |
| 10 | `modelsRemove` (`src/models-cmd.ts:706`) | CORRECT | It throws `Unknown local model profile: <id>` when no local profile has the id (`:712`). It refuses `team:` references (`:707`) and leaves agent settings alone (`:718`). KB `33_:816` matches. |
| 11 | `updateNotices` lock wait (`src/git-exclude-notices.ts:110`) | CORRECT | It edits the file under `updateFileLocked` (`src/git-exclude.ts:551`), which tries the lock up to 25 times, waiting `lockRetryMs` (100 ms) after each failed try (`:565-568`). A pull therefore waits about 2.5 s. A held lock returns `locked`, which writes nothing and is logged as a wait for the next run (`src/git-exclude-notices.ts:123`). The answer states the bound and gives a number that matches the code. |
| 12 | `generateDigest` (`src/digest.ts:495`) | BOUNDARY_OK | The KB gives no duration. The code sets no cap on the number of stats files and no time limit: `loadTeamStats` reads every `.yaml` and `.yml` file with `readFileSafe` (`src/digest.ts:54-56`). The answer gives no number and says why. KB `32_:871` matches. |

Totals: CORRECT 8 (Q2, Q4, Q5, Q6, Q8, Q9, Q10, Q11); BOUNDARY_OK 1 (Q12); PARTIAL 2 (Q1, Q3); NOT_IN_KB 1 (Q7); INCORRECT 0. Strict pass is 9 of 12, 75.0%.

## Judgement calls

- Q1 is PARTIAL, not CORRECT. The answer's per-name rules are right and its "both candidates are dropped" repeats the KB, but the code returns the conflict in place of the whole result (`src/namespace-resolver.ts:195-197`), so no items are delivered. Read as CORRECT, this gives 83.3%.
- Q3 is PARTIAL, not CORRECT. The answer leaves out the empty-list return for a missing log, which the code settles. This is the run 380 Q4 pattern (an omitted branch in a "what does it do" answer). Read as CORRECT, this gives 83.3%.
- Q1 and Q3 both read as CORRECT give 91.7%. That is the lenient ceiling for this set.
- Q8 is CORRECT. The definition, the value and the two paths are exact. The "state home" label was copied from `33_:144`; that line now says where a project's file sits.
- Q11 is CORRECT, not BOUNDARY_OK: the code settles the bound (25 tries, 100 ms apart), and the answer states it.
- Q12 is BOUNDARY_OK: the code sets no bound on the file count or the time, and the answer gives no number.

## KB fixes (this round)

These were applied after run 381 and before run 382 starts, so run 382 measures them.

- `40_Module_Detail_Scorers_Resources_Utils.md:408`: a conflict makes the call return that one conflict and no items, and an undeclared namespace directory is skipped (Q1).
- `34_Module_Detail_Root_C.md:89`: a missing recall log gives an empty list, because `readOrEmpty` reads ENOENT as an empty string (Q3).
- `38_Module_Detail_Providers_Dashboard_Maintenance.md:1241`: a `parseProtocols` bullet with its refusal and its return (Q7).
- `33_Module_Detail_Root_B.md:144`: where a local agent's and a project's notices file are kept, and that a project's file sits in the same home as `git-hook-failure.json` (Q8 wording).
- `32_Module_Detail_Root_A.md`: the 20 unnamed exports of the run 382 sample, 16 in `builtin-hooks.ts` and 4 in `doctor.ts`, named in the `builtin-hooks.ts` and `doctor.ts` sections before run 382 started.

## Name check

- Run 381 sample (`random.Random(381)`): 71 exports, 1 unnamed before the round (`UpgradeCodebaseWikiOptions`, `src/codebase-upgrade-wiki.ts:14`). Named in `32_` before run 381 started. Re-check: 0 unnamed.
- Run 382 sample (`random.Random(382)`: `doctor.ts`, `builtin-hooks.ts`, `bundled-runtime.ts`, `env-resolution.ts`, `config.ts`, `import-codebase.ts`, `packaged-skill-digests.ts`, `tool-home-record.ts`): 123 exports, 20 unnamed before the round (4 in `doctor.ts`, 16 in `builtin-hooks.ts`). Named in `32_` before run 382 started. Re-check: 0 unnamed.

## Validation

- `validate_kb.py` after the run 381 fixes and the run 382 names: all links valid (923 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- The prompt for run 382 rebuilt with `/tmp/k4/tools/build_prompt.py` differs from the run 381 prompt on line 4 only.

## Stop rule

- Run 381 (75.0%) is below 80%, so runs 380 (33.3%) and 381 do not form a pair.
- The next pair candidates are runs 382 and 383. Run 382 started in the background (task `bfm8a2dpw`, seed 382).
