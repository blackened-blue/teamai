# K4 end-to-end validation, run 352 (2026-12-11)

**Result: 41.7% strict (5 of 12: CORRECT 4, BOUNDARY_OK 1).** Sensitivity: 50.0% if Q1 counts as correct; 58.3% if Q1 and Q7 do; 66.7% if Q8 also reads leniently.

## Set

- Sample: `random.Random(352)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `git-exclude-notices.ts`, `contribute-check.ts`, `tags.ts`, `checkout-roles.ts`, `self-improvement.ts`, `exclude.ts`, `config.ts`, `recall.ts`.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 349 template with only the file list changed (checked with `diff`).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, limited to Read, Grep and Glob.
- Pipeline: done 21:36:43; `writer.exit` 0, `answers.exit` 0, `split ok 12 12`.
- Grading: against the code, with the cited KB lines checked. The writer key was not used as the answer.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `recordCheckoutRole` (`checkout-roles.ts:59`) | PARTIAL | Module, lock, `unreadable` and `busy` returns, and the drop of dead entries are right. Omits the value: the write stores `{ ...live entries, [copy key]: role }`, and the answer never says the copy's key maps to the role. `14_:116` had the same gap. |
| 2 | `sayGitExcludeNotices` (`git-exclude-notices.ts:164`) | CORRECT | `log.warn` for an unsaid failure (:168), `warnOnce` per notice (:170), marks the failure said and drops printed notices (:172-178), returns whether a failure is on record, said or not (:180). |
| 3 | `computeIdfBaseline` (`recall.ts:154`) | PARTIAL | Module and purpose are right: it is the baseline of the learnings cut-off. Omits the computation, `log((N + 1) / 2) + 1`, or 1 when N is 0 (:179-181). `15_:72` named the function without the formula, and the answer said so. |
| 4 | `tagsRemove` (`tags.ts:264`) | PARTIAL | Module, caller (`index.ts:666-667`), the type-check refusal (`index.ts:661-664`) and the unreadable-file branch are right. Omits the success path: removes the named tags (:293-303), deletes an emptied entry (:311-312), saves unless dry-run (:317-323). The KB had none of this, and the answer said so. |
| 5 | callers of `clearCheckoutRole` | CORRECT | `role-copy.ts:326` and `:449`; no other non-test caller. The answer also noticed that `32_:354` listed only :326. |
| 6 | callers of `readReminderDecisions` | CORRECT | `dashboard/scorers.ts:361` is the only non-test caller. The answer did not name the defining file, `contribute-check.ts:309`; the KB never gave it (fixed). |
| 7 | `hasGitCommitInSession` (`contribute-check.ts:405`) | PARTIAL | Refusal before git for a malformed timestamp (:406-408), false on any git error (:418-420), and true for an allowed input when `git log --after` lists a commit are right. "Malformed" is not defined: the refused inputs fail the ISO-like pattern at :406 (`YYYY-MM-DDTHH:MM:SS`, optional fraction, optional `Z` or offset). The KB gave no pattern either. |
| 8 | `CHECKOUT_ROLES_LOCK_WAIT` (`checkout-roles.ts:20`) | INCORRECT | Location and content `{ attempts: 50, delayMs: 100 }` are right. The gloss is off by one: "retries the lock up to 50 times". `withFileLock` (`update.ts:845-873`) makes 50 attempts and sleeps after each failed one, so there are 49 retries, and `busy` arrives after about 5 s. |
| 9 | `readGitExcludeNotices` (empty file) | CORRECT | Returns `{ lastFailure: null, notices: [] }` and does not throw; `parseFile` returns `{}` for blank content (:66-67). The answer's "an empty file is not valid JSON" is a loose reason, but the result is right. |
| 10 | `loadLocalConfig` (`config.ts:708`) | PARTIAL | Returns null (:728) is right. Omits what is logged: `Invalid local config: <reason>` through `log.error` (:726). The KB gave only "logged", and the answer said so. |
| 11 | `collectCodePages` on 10,000 pages, cold cache | BOUNDARY_OK | No number given. The KB has no `collectCodePages` (0 mentions), and `collectCode` (`06_:60`) has no timing. The code states no timing either: `collectCodePages` (`recall.ts:402-430`) has no timeout, cache or cap. The comment at `recall.ts:521-522` is a saving estimate (about 65 ms at 3,000 pages), not a bound for 10,000 pages. |
| 12 | swept reminder record, wall-clock removal | NOT_IN_KB | The answer said the KB gives no fixed delay, which is true, and listed the pieces, but not the bound the code settles. The record's 30 days run from its write at the sweep (:283; mtime checked at :297), and a state file is swept only once its mtime is over 24 h (:199, :269). So the record goes at least 30 days after its state file goes stale, with no upper bound, because the sweep runs only when a contribute state is written (:193). `32_:619` omitted the 24 h condition and said the sweep unlinks every non-current file. |

Totals: CORRECT 4 (Q2, Q5, Q6, Q9); BOUNDARY_OK 1 (Q11); PARTIAL 5 (Q1, Q3, Q4, Q7, Q10); INCORRECT 1 (Q8); NOT_IN_KB 1 (Q12).

## Judgement calls

- Q1 is PARTIAL because the value written is the role, and the answer never says it. Read as correct, the score is 50.0%.
- Q7 is PARTIAL because "malformed" is never defined. Read as correct too (with Q1), 58.3%.
- Q8 is INCORRECT on a strict reading of "retries 50 times" (49 retries). Read leniently as "50 attempts", 66.7% with Q1 and Q7.
- Writer key errors: the Q12 key said the code does not settle the removal time; the code settles a lower bound (30 days after the state file goes stale). The Q11 key cites the `recall.ts:521-522` comment; that is a saving estimate, not a bound, so BOUNDARY_OK stands.

## KB fixes (this round)

- `15_Additional_Modules_Design.md:72`: the `computeIdfBaseline` formula, with the `df` and `dfByDomain` rules.
- `14_Uncovered_Modules_Design.md:116`: the write stores the role as the value.
- `32_Module_Detail_Root_A.md`: `:347` lock wait (50 attempts, a sleep after each failed one, 49 retries, `busy` after about 5 s); `:348` the write value and the throw on a failed write; a new `Result` bullet (`CheckoutRoleWrite`); `:352-354` callers (`clone.ts:681`, `role-copy.ts:449`, and the three `withCheckoutRole` callers); the config.ts section names `markMemberSettingsWritten`, `loadState`, `saveState`, `hasUserScopeInstall`, `isUninitialized`, `TeamaiInit`, `resolveDataHomeForScope` and `UnreadableConfigSink`; `:619` sweep (the 24 h condition, the record written at the sweep, 30 days from there); a new `Reminder decisions` bullet (defined at `contribute-check.ts:309`, only caller `scorers.ts:361`); `:626` the accepted timestamp pattern.
- `34_Module_Detail_Root_C.md:572`: a new `Remove` bullet for `tagsRemove`. The recall.ts section names `normalizeLearningsScoreForRanking`, `RankableResult`, `RelationContext`, `collectCodePages`, `resolveRelationTarget`, `relationLines`, `relatedRefsOf`, `DerivedEdges` and `computeDerivedRelations`.
- `50_Deep_Branches_Round6.md:77`: the logged text of `loadLocalConfig`, and "has no content" as the null condition.

## Name check

- 97 distinct exported names in the eight files. Before the fixes: 18 unnamed (`checkout-roles.ts` 1, `config.ts` 8, `recall.ts` 9). After the fixes: 0.

## Validation

- `validate_kb.py`: All links valid (894 files checked). Bidirectional link check: 81/81. Overall score 60/100 (not a gate).

## Stop rule

- Runs 351 (33.3%) and 352 (41.7%) are not a pair. The next pair candidates are runs 353 and 354.
