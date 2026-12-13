# K4 end-to-end validation, run 349

Questions: `_review/k4-questions-run349.md`. The questions were written by a fresh `claude -p` process that had not read the knowledge base, from a seeded sample (`random.Random(349)`, eight files). The answers came from a fresh `claude -p` process limited to Read, Grep and Glob, run in a copy of the knowledge base without `_review/`, taken after the run 348 fixes. Grading read the code in `src/` and `packages/`, the knowledge-base lines each answer cited, and the callers of each named function (grep, non-test files).

## Grades

| Q | Type | Cited KB lines | Grade | Why |
|---|---|---|---|---|
| 1 | 1 | 22_:63; 33_:599, :602 | CORRECT | The module, the mode order and the `ignored` case match `src/launch-context.ts:43-55`. The claim that `doctor.ts` is the only caller the KB names is true (`src/doctor.ts:1192`). `src/dashboard/session-sharing.ts:157` calls it too, but the KB does not name it. |
| 2 | 1 | 22_:68; 33_:658, :660-664 | PARTIAL | The macOS and Windows reads, the 3000 ms timeouts, the cache and the fallback chain are right. Missing: the Linux branch (`src/machine-id.ts:91-103`), which reads `/etc/machine-id`, then `/var/lib/dbus/machine-id`. |
| 3 | 1 | 22_:34; 33_:233-234, :483 | CORRECT | The two root options, no I/O, and the registration at `src/index.ts:130` match. The recall-adoption skip (`src/recall-adoption.ts:59`) is not stated; the question did not ask for it. |
| 4 | 1 | 23_:75; 34_:578 | NOT_IN_KB | The KB names `mergeStatsWithinTeamSkills` only in an index row and does not describe it. The answer says so. |
| 5 | 2 | 34_:256; 53_:188; 38_:725; 39_:1026, :1034; 33_:993; 46_:252 | PARTIAL | The answer names four of eight call sites (`save-session.ts:146`, `push-file.ts:131`, `promotion-publish.ts:25`, `pkg/commands.ts:239`). Missing: `push.ts:1297`, `contribute.ts:396`, `import-from-mr.ts:414`, `remove.ts:46`. The KB's caller bullet lists import lines for most of these, not calls. |
| 6 | 2 | 33_:545-548; 22_:59 | PARTIAL | The KB's caller bullet was module-level, and the answer read it as this function's callers. `init.ts` reaches `resolveInstructionTargets` only through `instructionChannelProblems` (`src/instruction-targets.ts:366-367`). Six modules call it directly (eight call sites); the answer names two of them. |
| 7 | 3 | 33_:538 | CORRECT | The refusal rule, the message (length, limit, shortening `culture.md` or `claudemd/`, `teamai recall disable`) and the null return match `src/instruction-targets.ts:193-200`. The no-limit case (`hook.limit` undefined) is not stated; the question asked for "an allowed input", which the answer covers. |
| 8 | 4 | 32_:1120, :1122, :1124 | CORRECT | `RECORD_FILE` (`src/env-sh-exports.ts:21`), its file name, `KEPT_PER_KEY = 20` and the path join (`:87-89`) match. |
| 9 | 5 | 32_:1125; 40_:118; 38_:905; 37_:318 | NOT_IN_KB | The KB covers only the missing-file case, and names other `readRecord` functions. The invalid-JSON result (empty map, debug line) is at `src/env-sh-exports.ts:98-110`. |
| 10 | 5 | 40_:976; 28_:158 | NOT_IN_KB | `editBlock` had no KB mention. It returns `{ malformed: true }` unless each marker appears exactly once (`src/instruction-targets.ts:653`). |
| 11 | 6 | 34_:586-588; 01_:186, :197; 40_:1054 | NOT_IN_KB | The code settles part of it. `reportUsage` sets no limit of its own, and its push goes through `createGitWithBlockTimeout` (`src/utils/branch-worktree.ts:923`), which ends a git command with no output for 30 s. The answer found the 30 s limit; the KB did not link it to `reportUsage`. |
| 12 | 6 | 33_:906-907; 22_:87 | NOT_IN_KB | A probe that takes over 5 s returns `''` (`packages/shared/src/exec.ts:102-116`), and `opencodeMajorOf('')` returns 2 (`packages/tool-core/src/launch.ts:35-39`), so the answer is yes. The KB's V2 line omitted the timeout. The answer said the KB does not confirm it. |

Scoreboard:

```
CORRECT:        4 / 12   (Q1, Q3, Q7, Q8)
PARTIAL:        3 / 12   (Q2, Q5, Q6)
INCORRECT:      0 / 12
NOT_IN_KB:      5 / 12   (Q4, Q9, Q10, Q11, Q12)
BOUNDARY_OK:    0 / 12
E2E accuracy = 4 / 12 = 33.3%
```

Sensitivity: 50.0% (6 / 12) if Q2 and Q5 count as correct, since each states only true facts and misses part of a branch or a list. The strict grade is the record's figure.

Writer key errors (this round's key, checked during grading):
- Q11: the key says the code does not settle the timing. It does, in part: `reportUsage` sets no limit, and its push ends on the 30 s no-output stall. Type 6 with a partly settled answer is NOT_IN_KB, not BOUNDARY_OK.
- Q12: the key says the code does not settle it. The probe's 5 s timeout returns `''`, and that gives 2. The key looked only at the eight files.
- Q6: the key's direct-caller list is right. The in-file calls at `:367` and `:502` are excluded correctly for "other than its own file". The key does not mention that `init.ts` and `pull.ts` reach the function through `instructionChannelProblems`.
- Q2, Q3, Q4, Q5, Q7, Q8, Q9, Q10: the key is right.

Finding: the answers failed where the KB was thin, not where it was wrong. Q4 and Q10 are functions the KB did not describe at all. Q5 and Q6 are caller lists, and the KB's bullets mixed imports, direct calls and module-level callers. Q2, Q9, Q11 and Q12 each missed a branch the KB did not describe (the Linux machine-id reader, the invalid-JSON read, the push's stall limit, the probe timeout). Q1 and Q7 were right, and each would have been wrong with a KB line that said less.

Correction made during grading: the first pass said the reports push used `createGitWithBlockTimeout` at `branch-worktree.ts:504` and `:544`. Those lines belong to `retireWhileLockedImpl`, not to the reports path. The reports path is `updateReports` → `updateImpl` → `commitAndPushAt`, which pushes at `:923`.

Fixed in this run (after grading):
- `33_Module_Detail_Root_B.md`:
  - `hookLimitProblem`: the no-limit case (Q7).
  - The instruction-targets.ts section: the direct callers of `resolveInstructionTargets` and the `instructionChannelProblems` path (Q6); 15 names; `editBlock` and `planFile` (Q10).
  - The machine-id.ts section: the Linux branch (Q2).
  - The opencode-version.ts section: the 5 s timeout returns `''` and resolves to 2 (Q12). The `launch.ts` path is now `packages/tool-core/src/launch.ts`.
- `34_Module_Detail_Root_C.md`:
  - The read-only.ts callers as call sites, not import lines (Q5).
  - `mergeStatsWithinTeamSkills` in the team-push.ts section (Q4).
  - `reportUsage`: no time limit of its own, and the push's 30 s no-output stall (Q11).
- `32_Module_Detail_Root_A.md`: `readRecord`'s invalid-JSON result (Q9); three names (`EnvShExports`, `exportDigest`, `envShMarker`).
- `46_Deep_Branches_Round2.md:252`: the caller count, corrected from 10 to 8 call sites, plus a comment at `src/hook-handlers.ts:1470`.
- Name coverage: 87 top-level exports in this round's eight files. Before this round, 18 were unnamed (15 in `instruction-targets.ts`, 3 in `env-sh-exports.ts`). Now 0. The private `editBlock` is named too.
- `validate_kb.py`: "All links valid (891 files checked)".

Stop rule: a pair is two consecutive fresh sets at or above 80%. Run 349 is 33.3% (strict), and run 348 is 50.0%, so runs 348 and 349 are not a pair. The next pair candidates are runs 350 and 351.
