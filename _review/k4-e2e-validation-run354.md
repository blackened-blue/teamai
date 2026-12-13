# K4 end-to-end validation, run 354 (2026-12-11)

**Result: 33.3% strict (4 of 12: CORRECT 3, BOUNDARY_OK 1).** Sensitivity: 41.7% if Q9 counts as correct; 58.3% if Q3 and Q7 also do.

## Set

- Sample: `random.Random(354)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `doctor-git-exclude.ts`, `digest-failures.ts`, `coauthor-reconcile.ts`, `session-collector.ts`, `codebase-cmd.ts`, `tool-registry.ts`, `tool-home-record.ts`, `update-policy.ts`.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 353 template with only the file list changed (checked with `diff`).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, limited to Read, Grep and Glob.
- Pipeline: started 21:57:39, done 22:00:14; `writer.exit` 0, `answers.exit` 0, `split ok 12 12`.
- Grading: against the code, with the cited KB lines checked. The writer key was not used as the answer.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `buildDeliveredGitExcludeChecks` (`doctor-git-exclude.ts:152`) | PARTIAL | The module and "read-only" are right: the file has no write call. Omits the checks: none without a project scope (:166), an unreadable-setting check (:176-184), the kept-out and foreign-checkout checks when the setting is on (:186-225), and the last-failure check (:227-235). The KB had them at `32_:932`, and the answer did not use them. |
| 2 | `DigestFailures` (`digest-failures.ts:75`) | PARTIAL | `WINDOW_DAYS` of 30, the members, the `digest --json` role and the dashboard's `read` caller are right. Omits the per-failure `task` and, for a session failure, its `learnings` (:36-41), and the error path of `print` (exit 1, :63-68). It also gave scorer cohorts per failure; they are per scorer, and the KB row (`21_:77`) said the same (fixed). |
| 3 | `reconcileCoAuthorForConfig` (`coauthor-reconcile.ts:535`) | PARTIAL | The purpose (intent applied idempotently), the signature and the `pull.ts` caller are right. Omits the return value (the changes and the managed map, :587-619) and the no-intent case, which settles only pre-fix shared files and returns early (:553-588). The KB had both in the write-pass bullet, added in run 353, and the answer did not use them. |
| 4 | `collectSession` (`session-collector.ts:83`) | INCORRECT | Says it folds events "into a scrubbed Markdown summary". It returns a `SessionSummary` object (:83, :138-157); `renderSessionMarkdown` (:175) renders Markdown. The answer repeated the KB row at `23_:56`, which said the same (fixed). The null return is right (:86). |
| 5 | callers of `resolveEffectiveUpdatePolicy` | NOT_IN_KB | Says the KB names no caller, and that `hook-handlers.ts` is the only other link. The KB's Callers line (`34_:775`) also named `update.ts:12` as an importer, and it had no calls. The code calls it at `update.ts:1256` and `:1296`, and `member-settings-report.ts:436` (dynamic import at :434). Fixed in `34_:775`. |
| 6 | callers of `coAuthorLocalSettingsFiles` | CORRECT | `pull.ts` is named, with `pull.ts:5190` (KB `32_:434`; the code calls it in a loop at `pull.ts:5190`). The answer hedged, calling it "the closest documented caller", but the module is right. |
| 7 | `removeTopLevelJsonMember` (`coauthor-reconcile.ts:284`) | PARTIAL | The refusal by `null` (not an object, or the key not held exactly once) is right. Omits the success return: the document text with the member and one adjoining comma removed (:348-359). The answer said the KB did not state it; the code does, and the KB now does (`32_`). |
| 8 | `INIT_RECORDS` (`tool-home-record.ts:20`) | CORRECT | The three rules match :20-24: `own` replaces and needs no home; `xdg` replaces and needs one; `platform-default` only fills and needs one. KB `34_:665` agrees. |
| 9 | `recordToolHomes`, write failure (`tool-home-record.ts:123`) | PARTIAL | "Not thrown" is right for a file-system write failure (:131-136). Omits the return, `[]` (:136). The KB had "not thrown" but no return (fixed in `34_:663`, which also states that a non-write error is rethrown, :131). |
| 10 | `printCodebaseStatus` without `source-manifest.json` (`codebase-cmd.ts:361`) | NOT_IN_KB | The answer found the KB silent on the missing-manifest output and exit code, which the code states: `--json` prints `{"error":"no-manifest",...}`, otherwise a yellow line names the path, and `process.exitCode` is 1 (:387-396). The answer also found a real KB conflict: `32_:460` said `--status` prints "the git baseline", but the code prints the Knowledge-base baseline from `source-manifest.json` (:414). That line was my own run 353 edit (fixed). |
| 11 | `appendMonthlyLog` lock wait (`session-collector.ts:220`) | CORRECT | The answer gives 5 s, then `Cannot lock session log`. The code sets a 5 s deadline (:231), sleeps at most 50 ms between tries (:240), and throws at the deadline (:236-238). The writer key said the code does not settle it; it settles the wait, though not how long the other holder keeps the lock. |
| 12 | `keptTrackedCopies` (`doctor-git-exclude.ts:97`) | BOUNDARY_OK | No number, and the KB has no timing for it. The answer did not find the question's function. It is real at `doctor-git-exclude.ts:97` (not exported; one `git ls-files` with a 10 s timeout, :110-114), and no KB file named it. The answer pointed to `keepTrackedCopies` in `uninstall.ts`, a different function. The KB now names `keptTrackedCopies` (`32_`). |

Totals: CORRECT 3 (Q6, Q8, Q11); BOUNDARY_OK 1 (Q12); PARTIAL 5 (Q1, Q2, Q3, Q7, Q9); INCORRECT 1 (Q4); NOT_IN_KB 2 (Q5, Q10). Strict pass is 4 of 12, 33.3%.

## Judgement calls

- Q11 is CORRECT, though the writer key labels it a boundary question. The code states the 5 s deadline. As BOUNDARY_OK it would still pass.
- Q12 is BOUNDARY_OK: no number, and the code gives no wall-clock bound. Read as INCORRECT, because the answer points away from the real function, the score is 25.0%.
- Q9 is PARTIAL: the throw behaviour is right and the return is missing. Read as correct, 41.7%.
- Q1 and Q3 are PARTIAL: each gives the purpose and omits the checks or the return value. The KB had the material in both cases.

## KB fixes (this round)

- `23_Module_Index_Root_C.md:56`: the session-collector row says `collectSession` returns a `SessionSummary`, and that `renderSessionMarkdown` renders Markdown. `:87`: the update-policy row names `withAutoUpdate`.
- `21_Module_Index_Root_A.md:77`: the digest row gives the scorer cohorts per scorer.
- `32_Module_Detail_Root_A.md`: a `DigestFailure` bullet in the digest section (`task`, `learnings`); a `keptTrackedCopies` bullet in the doctor section (:97, the `git ls-files` call and its `[]` returns); the `removeTopLevelJsonMember` success return (:348-359); in the codebase-cmd "After the target" bullet, `--status` prints the Knowledge-base baseline, not "the git baseline".
- `34_Module_Detail_Root_C.md`: the session-collector "Result" bullet (null at :86, the `SessionSummary` fields, `renderSessionMarkdown` at :175); the tool-home-record "Behavior" bullet (the `[]` return at :136, and the `isWriteFailure` split at :131); the update-policy "Callers" bullet (`update.ts:1256` and `:1296`, `member-settings-report.ts:434-436`, and `hook-handlers.ts` importing only `UPDATE_BUDGET_MS`) and a `withAutoUpdate` bullet; the printCodebaseStatus bullet (the no-manifest output and exit code, :387-396).

## Name check

- 78 distinct exports in the eight files. Before this round's fixes: 2 unnamed (`DigestFailure`, `withAutoUpdate`). After: 0 unnamed.
- The non-exported question symbol `keptTrackedCopies` was named in no KB file. It is named in `32_` now.

## Validation

- `validate_kb.py`: All links valid (896 files checked). Bidirectional link check: 81/81. Overall score 60/100 (not a gate).

## Stop rule

- Runs 353 (33.3%) and 354 (33.3%) are not a pair. The next pair candidates are runs 355 and 356.
