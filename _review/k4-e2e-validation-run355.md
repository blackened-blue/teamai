# K4 end-to-end validation, run 355 (2026-12-12)

**Result: 41.7% strict (5 of 12: CORRECT 3, BOUNDARY_OK 2).** Sensitivity: 50.0% if any one PARTIAL answer counts as correct. The Q10 regrade does not change the strict rate.

## Set

- Sample: `random.Random(355)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `dashboard-collector.ts`, `codebase-wiki-lint.ts`, `review-store.ts`, `init.ts`, `import-codebase.ts`, `builtin-skills.ts`, `contribute.ts`, `push.ts`. The same selection was reproduced from the seed before grading.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 353 template with only the rule-1 file list changed (checked with `diff`).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/` (copied 11:04), limited to Read, Grep and Glob.
- Pipeline: started 11:04:45, done 11:07:16 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`.
- Grading: against the code, with the cited KB lines checked. The writer key was not used as the answer.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `readLastAssistantOutput` (`dashboard-collector.ts:79`) | PARTIAL | The module, the 10 KB tail read and the `''` on error are right. Omits the redaction and the 500-character cap (`:119`, `:66`); the KB (`32_:693`) had no cap either. Fixed in `32_:693` and `21_:67`. |
| 2 | `lintTeamwiki` (`codebase-wiki-lint.ts:54`) | PARTIAL | The module and parameters are right. Omits the checks and the return shape `{ issues, summary, graphHealth }` (`:244`). It also attributes report formatting to `lintTeamwiki`; `formatWikiLintReport` (`:247`) is a separate function. Fixed in `32_:516`. |
| 3 | `publishStaging` (`import-codebase.ts:460`) | PARTIAL | The signature, the evidence path, the legacy-slug handling and the `import-from-repo.ts:326` caller are right. Omits the throw for a different published source (`:523-527`). Fixed in `06_:57`. |
| 4 | `loadPendingReview` (`review-store.ts:173`) | PARTIAL | The `[]` for a missing file (`:176-178`), the 10 MB throw (`:182-183`), the invalid-JSON skip (`:196-201`) and the blank-line skip (`:189-192`) are right. Omits normalization: a line that parses but does not normalize is also skipped (`:203-209`). Fixed in `34_:208`. |
| 5 | callers of `keptStubLine` | NOT_IN_KB | The answer says the KB names no caller other than `builtin-skills.ts`, which is true of the KB it read. The code also has `doctor-delivery.ts:565` (dynamic import) and `:570` (call). Fixed in `32_:321`. |
| 6 | callers of `warnIncompleteDeepEnrich` | NOT_IN_KB | The KB (`06_:166`) names no caller. The code has the private `warnIncomplete` (`import-from-repo.ts:361-363`), called at `:384`, `:485` and `:507`. Fixed in `06_:166`. |
| 7 | `resolveInheritUserScope` (`init.ts:777`) | CORRECT | The refusal (requested true, scope not `project`, throws at `:782-784`) and the project, undefined, existing-true case returning `true` (`:786-788`) match the code. |
| 8 | `PENDING_REVIEW_PATH` (`review-store.ts:51`) | CORRECT | It is a constant holding `'.teamai/pending-review.jsonl'`. `getPendingReviewPath` joins it onto `cwd` (`:68-70`). |
| 9 | `decidePendingReview`, no matching id | CORRECT | It returns `undefined` inside the review lock, before `decide` runs, and writes nothing (`:274-291`). |
| 10 | `scanTranscriptStop`, oversize JSONL | INCORRECT | The KB was silent on the return, but the answer repeats the KB's wrong line that the function "reads the transcript tail" (`:297`). The scan streams the whole file. The answer also says the oversize guards at `:384-385`, `:769` and `:866` are not tied to `scanTranscriptStop`. The call graph ties all three: `scanTranscriptStop` reaches `scanJsonlTranscriptOnce` (`:305`, `:373`, guard `:384-388`), and for `index.json` it reaches `scanCodebuddyIndex` (`:300`, `:937`), which calls `readCodebuddyIndexPrompts` (guard `:769`) and `scanCodebuddyBlobs` (`:938`, guard `:866`). Fixed in `32_:688`. Regraded from NOT_IN_KB, because the answer states a false tie; the strict rate is the same either way. |
| 11 | `deployBuiltinSkills` duration on a slow volume | BOUNDARY_OK | No number, and the code does not settle timing. |
| 12 | `contribute` publish duration with a 30 s remote | BOUNDARY_OK | No number for `contribute`. The answer cites a 30 s git stall timeout (`TEAMAI_INIT_PUSH_TIMEOUT_MS`) and says the KB does not link it to this path. The code awaits `publishQueuedLearnings` at `contribute.ts:478` with no timeout, and the duration depends on the remote. |

Totals: CORRECT 3 (Q7, Q8, Q9); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 4 (Q1, Q2, Q3, Q4); INCORRECT 1 (Q10); NOT_IN_KB 2 (Q5, Q6). Strict pass is 5 of 12, 41.7%.

## Judgement calls

- Q10 is INCORRECT, not NOT_IN_KB. The KB silence on the return is real, but the answer states a false tie between the guards and `scanTranscriptStop`. Strict pass is 5 of 12 under either grade.
- Q2 is PARTIAL, not CORRECT: the answer's claim that `lintTeamwiki` formats the report is a misattribution, and the checks are missing.
- Q12 is BOUNDARY_OK. The 30 s figure is a KB fact about another path, and the answer says so.
- Q1, Q3 and Q4 are PARTIAL: each gives the purpose and omits one rule or return. In each case the KB lacked the rule, so the fix is in the KB.

## KB fixes (this round)

- `32_Module_Detail_Root_A.md`: `:321` (keptStubLine doctor caller); `:516` (lintTeamwiki Entry bullet with the return shape, severity filter and the `graphHealth` null rule, and a new Checks bullet listing each category with its severity and lines); `:688` (scanTranscriptStop dispatch, the `:384-388` oversize guard, and the `:769` and `:866` index-path guards; the wrong "reads the transcript tail" line removed); `:693` (readLastAssistantOutput: last assistant text, redaction, 500-character cap, `''` on empty file and error).
- `06_Codebase_Knowledge_Design.md`: `:57` (publishStaging throws for a different published source, `publishedSource` at `:222`, throw at `:523-527`); `:166` (warnIncompleteDeepEnrich callers: `warnIncomplete` at `:361-363`, batch call at `:384`, finish path at `:425`, `:438`, `:485`, `:507`).
- `34_Module_Detail_Root_C.md`: `:208` (loadPendingReview normalization skip, `:203-209`, and `normalizeItem` at `:123`).
- Index rows: `21_Module_Index_Root_A.md` `:40` (`BuiltinSkillsTarget`), `:55` (`WikiLintReport`), `:67` (`readLastAssistantOutput`); `22_Module_Index_Root_B.md` `:45` (`ownLegacySlug`, `reconcileTeamwiki`), `:56` (`buildSelfModeGitignore`); `23_Module_Index_Root_C.md` `:42` (`PendingReviewPayload`, `computeReviewId`, `inferRisk`, `savePendingReview`).

## Name check

- Eight sample files: 103 top-level exports. Before the fixes: 9 unnamed (`BuiltinSkillsTarget`, `WikiLintReport`, `ownLegacySlug`, `reconcileTeamwiki`, `buildSelfModeGitignore`, `PendingReviewPayload`, `computeReviewId`, `inferRisk`, `savePendingReview`). After: 0 unnamed.
- The question symbols are all exported, and each is named in the KB.
- Global: 2354 export names, 632 unnamed after this round (641 before, same method).

## Validation

- `validate_kb.py`: all links valid (897 files checked; 896 at run 354). Bidirectional link check 81/81. Overall score 60/100 (not a gate).

## Stop rule

- Runs 354 (33.3%) and 355 (41.7%) are not a pair. No two consecutive sets have reached 80%. The next pair is runs 356 and 357.
