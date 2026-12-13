# K4 end-to-end validation, run 357 (2026-12-12)

**Result: 41.7% strict (5 of 12: CORRECT 3, BOUNDARY_OK 2).** Sensitivity: 50.0% if Q8 (50 MB written for 50 MiB) counts as correct; 66.7% if every PARTIAL answer counts as correct (see judgement calls).

## Set

- Sample: `random.Random(357)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `default-folders.ts`, `import.ts`, `skill-command.ts`, `checkout-roles.ts`, `dashboard-collector.ts`, `enrich-with-ai.ts`, `exclude.ts`, `contribute-check.ts`. The sample was reproduced from the seed.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 355 template with only the rule-1 file list changed (checked with `diff`).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/` (copied 11:31, after the run 356 fixes), limited to Read, Grep and Glob.
- Pipeline: started 11:32:37, done 11:34:49 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`.
- Grading: against the code, with the cited KB lines checked. The writer key was not used as the answer.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `DefaultFolders` (`default-folders.ts:519`) | INCORRECT | Says an unreadable folder throws `cannot be read` and a broken one throws `is broken`. Those throws (`:399`, `:402`) apply only to teamai's own shipped folder. A team copy that breaks the contract does not throw: `load` uses teamai's folder (`:456-464`), and `problems` gives the reasons pull refuses it (`:470`). The answer repeated KB `32_:800`, which said it for every folder; fixed. It also omits what `load`, `problems` and `compare` do. |
| 2 | `installSkillZip` (`skill-command.ts:172`) | PARTIAL | The module role, the 50 MB refusal, the unzip and missing-`SKILL.md` throws, and the check running before any change (`:187-190`, `:195`) are right. Omits the prefix from `resolveSkillPrefix` (`:187`), the removal of the prior install (`:193-200`), the path-escape throw (`:213`), the `SKILL.md` rename (`:218-231`), the slug-map write (`:235`) and the returned directory name (`:237`). The 50 MB cap is in `downloadZip`, not `installSkillZip`; the answer labelled its tie to this function as an inference. KB `34_` had none of the install mechanics; fixed. |
| 3 | `recordCheckoutRole` (`checkout-roles.ts:59`) | PARTIAL | The lock, the unreadable return, the atomic write, the dropping of missing copies and the throw on a failed write are right (`:59-71`; KB `32_:349`). Omits the `busy` return when the lock is still held after the wait (`:73`; KB `32_:350`) and the typed result union. |
| 4 | `excludeAdd` (`exclude.ts:52`) | INCORRECT | Says it skips an already listed name and reports `Already excluded.`. That message is logged only when no name is new (`:63-66`); with a mix of new and listed names it says nothing about the listed ones. The answer repeated KB `15_:200`, which said the same; fixed in `15_:200` and `32_:1155`. Omits that the save clears `lastPullRev` (`:29`), so the next pull is a full sync. |
| 5 | callers of `scanTranscriptStop` | CORRECT | The only caller outside its own file is `contribute-check.ts:723` (import at `:8`). The calls at `dashboard-collector.ts:952` and `:1195` are in the definer's own file. |
| 6 | callers of `clearCheckoutRole` | CORRECT | `role-copy.ts:326` and `:449` are the only callers, as the answer says. |
| 7 | `parsePositiveInt` (`import.ts:80`) | INCORRECT | Repeats KB `33_:385`, which said it "does the same" as `parseMaxFiles`. An undefined or empty value returns the fallback (`:81`); `parseMaxFiles` returns `undefined` there. The answer said the KB does not state the absent case, but the KB's "same" wording implied `undefined`. Fixed in `33_:385`. The integer check and the error text are right. |
| 8 | `MAX_ZIP_BYTES` (`skill-command.ts:38`) | PARTIAL | Location right. The value is `50 * 1024 * 1024`, which is 52,428,800 bytes (50 MiB). "50 MB" is the KB's own wording and is ambiguous: a reader who takes MB as 10^6 bytes gets the cap about 4.9% wrong. Fixed in `34_:466` (exact bytes). |
| 9 | `readContributeState` (`contribute-check.ts:146`) | NOT_IN_KB | The return is right: with no state file and no swept record it returns `defaultState()`, `{ contributed: false }` (`:136-140`, `:154`). The answer did not say whether it throws, and reported the KB as silent. The code settles it: the outer `catch` returns the default (`:174-175`). Fixed in `32_:631`. |
| 10 | `executeSkillCommand`, `uninstall_skill` | CORRECT | Does not throw. With the directory missing and no map entry, nothing is removed and the call logs at debug (`:285-287`) and returns. Only an unsafe slug throws (`assertSafeResourceName`, `:249`). |
| 11 | `hasGitCommitInSession` duration | BOUNDARY_OK | No duration given. The answer cites the 3-second timeout (`:414`) as a limit, not a measured time, and says the KB has no measured time. The code sets no duration, and a timeout is a code-cited number for a different quantity. Fixed in `32_:635` (the timeout is the only time bound). |
| 12 | `readLastAssistantOutput` duration | BOUNDARY_OK | No duration given. It cites `TRANSCRIPT_TAIL_BYTES` = 10240 (`dashboard-collector.ts:63`) and the `''` returns (`:84`, `:123-126`), all correct. Storage speed is not in the source. |

Totals: CORRECT 3 (Q5, Q6, Q10); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 3 (Q2, Q3, Q8); INCORRECT 3 (Q1, Q4, Q7); NOT_IN_KB 1 (Q9). Strict pass is 5 of 12, 41.7%.

## Judgement calls

- Q1, Q4 and Q7 are INCORRECT, not PARTIAL. Each repeated a wrong KB line (`32_:800`, `15_:200`, `33_:385`) and so stated a false scope or condition.
- Q9 is NOT_IN_KB, not PARTIAL. The question had two parts: the return, which the KB gave, and whether it throws, which the KB did not settle. The code settles the second part.
- Q8 is PARTIAL on units. If MB is read as MiB, the answer is right, and the figure is 50.0%.
- Q11 is BOUNDARY_OK. The 3-second timeout bounds the call but does not measure it, and the answer said that.

## KB fixes (this round)

- `32_Module_Detail_Root_A.md`: `default-folders` failures now name teamai's shipped folder as the only one that throws, with a new `Load` bullet (`:800`); `readContributeState` does not throw (`:631`); the `hasGitCommitInSession` timeout is the only time bound (`:635`); `excludeAdd` logs `Already excluded.` only when nothing is new, and the save clears `lastPullRev` (`:1153`, `:1155`).
- `34_Module_Detail_Root_C.md`: `MAX_ZIP_BYTES` is 52,428,800 bytes, checked by `downloadZip` (`:466`); a new `Install (installSkillZip)` bullet (prefix, prior-install removal, path check, `SKILL.md` rename, slug map, return).
- `33_Module_Detail_Root_B.md`: `parsePositiveInt` returns the fallback for an undefined or empty value (`:385`).
- `15_Additional_Modules_Design.md:200`: the `excludeAdd` condition for `Already excluded.`.
- `21_Module_Index_Root_A.md`: names added to the `default-folders.ts` row (`:74`: 8 types) and the `enrich-with-ai.ts` row (`:88`: 12 names).

These fixes were applied before run 358 started, so run 358 measures them.

## Name check

- Eight sample files: 96 exports. Before the fixes 20 were unnamed (`default-folders.ts` 8, `enrich-with-ai.ts` 12). After: 0 unnamed.
- Global: 2354 export names, 543 unnamed after this round (563 after run 356).

## Validation

- `validate_kb.py`: all links valid (899 files checked before this round's record was written; run 356's record reported 898, most likely because the run 356 record was created after its own check). Bidirectional link check 81/81. AI Quick Reference 81/81. Overall score 60/100 (not a gate).

## Stop rule

- Run 357 (41.7%) is below 80%, so runs 356 and 357 are not a pair. The next pair candidates are runs 358 and 359.
