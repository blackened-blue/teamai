# K4 end-to-end validation, run 365 (2026-12-12)

**Result: 50.0% strict (6 of 12: CORRECT 5, BOUNDARY_OK 1). Sensitivity: 58.3% if Q1 counts as correct.**

## Set

- Sample: `random.Random(365)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `session-owners.ts`, `git-exclude-notices.ts`, `skill-directory.ts`, `tool-home-record.ts`, `copilot-hook-claim.ts`, `git-exclude.ts`, `review-branch.ts`, `default-workflows.ts`. The seed reproduces the list in the writer prompt, in order.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 364 template with only the rule-1 file list changed (`diff`: line 4 only). Exit 0, no stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/` (95 `.md` files), with `--allowedTools Read Grep Glob`. The copy was taken after the run 364 fixes.
- Pipeline: started 13:29:37, done 13:32:36 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`; `writer.err` and `answers.err` are empty.
- Grading: against the code, with the cited KB lines checked. The writer key was not used as the reference.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `readGitExcludeNotices` (`git-exclude-notices.ts:98`) | PARTIAL | Exported. Reads without a lock. An owner key returns that owner's slice; a project home has no owner key and returns the whole record (`:102`). Invalid JSON or a non-object reads as `{ lastFailure: null, notices: [] }` without throwing (`:65-76`). The answer gave the owner case only. The KB line (`33_`, `readGitExcludeNotices` bullet) had the same gap. Fixed. |
| 2 | `describeSkippedSkillDirectory` (`skill-directory.ts:67`) | NOT_IN_KB | Exported. Not in the KB. The answer named the nearest entry, `describeSkillDirectoryBlock`, and said the KB does not give the full message, which is correct. It repeated the KB wording that `describeSkillDirectoryBlock` gives "the warning a skipped skill shows" (`34_`). That function returns the reason only; the full line `Skipped <skill> (<tool>): <reason>. <next>` comes from `describeSkippedSkillDirectory` (`:67-77`). Fixed. |
| 3 | `recordSessionOwners` (`session-owners.ts:437`) | CORRECT | Exported. Skips ids that start with `pid-` or already have an owner, and appends one JSON line per new id (`:437-450`). Its one caller is `team-push.ts:1159` (`:1159-1162`). |
| 4 | `nextToolHomes` (`tool-home-record.ts:46`) | CORRECT | Exported (`:46-84`). Works out the changed homes from the host environment under the `INIT_RECORDS` and `PULL_RECORDS` rules. A blank init variable records `dir: null` (`:55-62`). `recordToolHomes` returns `[]` when nothing changes (`:124`). No caller outside the file. |
| 5 | callers of `claimCopilotHookEvent` (`copilot-hook-claim.ts:60`) | CORRECT | The only non-test caller is `hook-dispatch-cli.ts:616` (imported at `:33`). |
| 6 | callers of `creditedPrompts` (`session-owners.ts:461`) | NOT_IN_KB | The KB (`34_`, `creditedPrompts` bullet) names the definition and no caller. The one caller is `team-push.ts:752` (`:23` is the import). The answer said "none found", which describes the KB, not the code. Fixed. |
| 7 | `markersOf` refusals and `local-agent` (`git-exclude.ts:72`) | CORRECT | Refuses any owner outside `^[a-z0-9/_%-]+$` (`:48`) with a `TypeError` (`:73`). `local-agent` passes and gets `# [teamai:local-agent:start]` and `# [teamai:local-agent:end]` from the template at `:77`. The answer cited `:49`, the MARKER regex, which matches those lines. The citation is loose; the content is right. |
| 8 | `CONTRACTS` (`default-workflows.ts:129`) | CORRECT | Not exported. A `Map` with one entry: `SCORE_WORKFLOW` (`teamai-score`, `src/scorers/judging-workflows.ts:7`) to `ScoreOverride` (`src/scorers/score-override.ts:260`). |
| 9 | `ensure` on a git-tracked path (`git-exclude.ts:1089`) | NOT_IN_KB | Not in the KB. The answer's two side claims are right: the KB's `added: false` is the MCP wrapper's mapping of `outsideRepo` (`mcp-git-exclude.ts:153-154`), and a tracked file gets no teamai line (`mcp-reconcile.ts:3207`). The code returns `{ kind: 'tracked', reason, fix }` before any write (`:1131-1142`). The MCP wrapper maps that result to `failed` (`mcp-git-exclude.ts:155-156`). Fixed. |
| 10 | `placeFindings` (`review-branch.ts:441`) | NOT_IN_KB | Not exported, and not in the KB. Code: a place pull's reader cannot read is a `fail` in `format`, worded with the reader's reason and the type's "pull leaves … as they are" sentence (`:448-449`, `:472-473`). A folder pull skips is a `warn` in `naming` (`:455`). Fixed. |
| 11 | `sync` on 50,000 delivered files (`git-exclude.ts:858`) | BOUNDARY_OK | Type 6. The code gives no whole-sync duration, and the answer gave none. It correctly said the 10 s cap on each git call (`runGit`, `:215`) does not bound the whole sync. It missed the lock wait: `updateFileLocked` makes up to 25 attempts 100 ms apart, then returns `locked` (`:533`, `:551`, `:565-571`). Fixed. |
| 12 | Windows junction under the skill base (`skill-directory.ts:21`) | NOT_IN_KB | The KB never mentions junctions. The answer's code claims are right: the file has no platform check (no `win32`, no `process.platform`), and `link-outside-base` applies only when the resolved path leaves the base (`:51`). Whether lstat reports a Windows junction as a link is not settled by this code. Fixed. |

Totals: CORRECT 5 (Q3, Q4, Q5, Q7, Q8); BOUNDARY_OK 1 (Q11); PARTIAL 1 (Q1); NOT_IN_KB 5 (Q2, Q6, Q9, Q10, Q12); INCORRECT 0. Strict pass is 6 of 12, 50.0%.

## Judgement calls

- Q1 is PARTIAL, not CORRECT: the answer gave the owner-keyed return only. A project home returns the whole record, a return shape it left out. The KB line had the same gap.
- Q2 is NOT_IN_KB: the verdict on the asked name is right. The answer also repeated a KB line that overstates `describeSkillDirectoryBlock` (it gives the reason, not the warning). If that repeated line counts as an incorrect statement, Q2 is INCORRECT and the strict score stays at 50.0%.
- Q6 is NOT_IN_KB: "none found" describes the KB, not the code, and the answer does not say that no caller exists.
- Q7 is CORRECT: the marker strings and the owner rule are right. The citation `:49` is the MARKER regex; the template is at `:77`.
- Q9 is NOT_IN_KB: the two side claims were checked against the code and hold.
- Q11 is BOUNDARY_OK: the code settles a 10 s cap per git call and a lock wait of 25 attempts, 100 ms apart, but no total for `sync`. The answer gave no total.
- Q12 is NOT_IN_KB: the code has no platform branch, and it does not settle how Windows reports a junction.

## KB fixes (this round)

- `33_Module_Detail_Root_B.md`: the project-home return of `readGitExcludeNotices` (Q1); the `sync` timing (no overall limit, a failed listing recorded in `checkFailed`, and the `updateFileLocked` lock wait) (Q11); the `ensure` `tracked` result, and a new bullet under the owner operations, plus the MCP wrapper's `failed` mapping (Q9).
- `34_Module_Detail_Root_C.md`: the `describeSkillDirectoryBlock` wording corrected and `describeSkippedSkillDirectory` added (Q2); the `creditedPrompts` caller `team-push.ts:752` (Q6); a "Place findings" bullet for `placeFindings` (Q10); a "Platform" bullet for `findSkillDirectoryBlock` (Q12).
- Index rows (names of the eight files): `22_Module_Index_Root_B.md` (`git-exclude.ts`: 23 names); `23_Module_Index_Root_C.md` (`skill-directory.ts`: `describeSkippedSkillDirectory`).

These fixes were applied before run 366 started, so run 366 measures them.

## Name check

- Eight sample files: 98 exports, 24 unnamed before this round (`skill-directory.ts` 1, `git-exclude.ts` 23). 0 after.
- Global unnamed count: 266 before, 242 after (`/tmp/k4_exports.txt`, 2354 names).

## Validation

- `validate_kb.py`: all links valid (907 files; the validator walks the whole KB, `_review/` included, so the count moves with each record; run 364 recorded 906); AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 365 (50.0%) is below 80%, so runs 364 and 365 are not a pair. The next pair candidates are runs 366 and 367; both must reach 80%.
