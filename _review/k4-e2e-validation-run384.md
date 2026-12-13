# K4 end-to-end validation, run 384 (2026-12-12)

**Result: 33.3% strict (4 of 12: CORRECT 4; PARTIAL 5, INCORRECT 1, NOT_IN_KB 2). 41.7% if Q12 is read as BOUNDARY_OK; 75.0% if the five PARTIAL answers count as correct. Run 384 is below 80%, so runs 383 and 384 are not a pair. The pair candidates are now runs 385 and 386.**

## Set

- Sample: `random.Random(384)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `score-drain.ts`, `workspace-children.ts`, `install-prefix.ts`, `builtin-rules.ts`, `types.ts`, `project-agent-root.ts`, `tags.ts`, `tool-home.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from the run 383 prompt on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 20:23:46, split ok 12 12, done 20:26:21 (+07).
- Grading: against the code, with the cited lines checked and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `Drain` (`src/score-drain.ts:551`) | CORRECT | Exports `run`, `print`, `hasFailed` and `drainsUnattendedRun`. The module header (`:1-5`) says it drives a teamai-finished-sessions run, publishes labels and run records (`publishLabels`, `:346`) and says what is left. The answer matches. It does not mention the usage report, which is output and not a return value, bound or state change. |
| 2 | `deliveredMembers` (`src/workspace-children.ts:140`) | PARTIAL | Null with no children (`:143`), then the workspace's own selection and each child's (`:150-175`), is right. The answer omits two branches the code settles: a child's project that the team's manifest does not declare is left out, with a warning (`:152-158`; the doc comment at `:137-138` says so), and a workspace with roles assigned in the team repo gives its roles to each child (`:162-168`). The callers `namespaced-entries.ts:370` and `resources/desired.ts:397` are right. KB `45_:48` had the same gap; fixed. |
| 3 | `deployBuiltinRules` (`src/builtin-rules.ts:66`) | PARTIAL | The count return (`:163`), the dry run (`:105-111`), the skipped tools (`:92-102`) and the logged failure (`:156-159`) are right. The answer omits the legacy cleanup the doc comment states (`:61-62`): the old `.md` copy in a non-`.md` rules directory (`:130-138`), the `LEGACY_RULE_NAMES` files (`:141-153`), and the `skipRecall` option (`:83-87`). KB `32_:314` and `:316` already document the deletions, so no KB fix. |
| 4 | `isVoltaPackageImage` (`src/install-prefix.ts:50`) | INCORRECT | The answer says the default regex applies only without a Volta home. The code tests the regex after the home check in every case (`:61`). With `VOLTA_HOME=/opt/volta`, the path `/home/u/.volta/tools/image/packages/x/bin` returns `true`. The regex also carries the `i` flag on every platform (`:43`), so "case is folded only on Windows" is wrong for it. The answer repeats KB `33_:529`, which says the same. KB fixed. `describeInstallation` sets `managedByVolta` at `installations.ts:90`, as the answer says. |
| 5 | `seedProjectAgentRoot` caller | CORRECT | The only production call is `hook-handlers.ts:143`. `init.ts:2985` calls `createProjectToolRoots` instead, as the answer says. |
| 6 | `prefixFromEntryPath` caller | PARTIAL | Two modules outside `install-prefix.ts` call it: `update.ts:146` (inside `resolveInstallPrefix`, used at `:1312`, refused at `:1314-1318`) and `installations.ts:89` (`describeInstallation`). The answer names only `update.ts` and calls it "the other caller". KB `33_:530` and `18_:429` already record both callers, so no KB fix. |
| 7 | `isSafeRelativeRoot` (`src/project-agent-root.ts:16-28`) | PARTIAL | The refusals are right: an empty root (`:17`), an absolute path (`:20`), `~` or `~/` (`:22`), an empty, `.` or `..` segment (`:25`). Backslashes become slashes (`:18`), and the first segment must start with a dot (`:27`). For `.config/opencode` the check at `:27` returns `true`. The answer says the KB does not state the literal value, so the return value is omitted, though the code settles it. KB `33_:1013` now says it returns `true`. |
| 8 | `DEFAULT_TOOL_PATHS` (`src/types.ts:478`) | CORRECT | A per-tool table. `claude` has `.claude/skills` and `.claude/rules` (`:479`). Codex's user-scope `claudemd` is `.codex/AGENTS.md` (`:492`), as the answer says. |
| 9 | `parseToolHomes` (`src/tool-home.ts:552`) | CORRECT | ENOENT returns `missing` (`:558`). Other read errors (`:560`), JSON errors (`:568`) and schema errors (`:573`) return `invalid`. Every step sits in a `try` or uses `safeParse`, so nothing throws. |
| 10 | `syncExcludesIn` | NOT_IN_KB | The answer is honest: the KB has no `syncExcludesIn` and does not describe the invalid-JSON case. The code has the private helper at `src/workspace-children.ts:421`. For a file that is not a JSON object, or is invalid JSON, `readJsonObject` returns `invalid` (`src/utils/fs.ts:331-343`). When it is not withdrawing, the helper logs a warning and returns the previous entries (`:428-431`). KB `34_:959` now records this and names the helper. |
| 11 | `finishSessions` duration | PARTIAL | The answer says the KB gives no duration, and that `6h` is the idle setting. The `6h` point is right (`src/default-folders.ts:89`; KB `02_:183`). But the code sets a bound: a run may work until its own deadline, else `PASS_MS` (30 min) after it was created, before a later start takes the data home (`src/session-flow/finished-sessions.ts:413`, `:431-435`). KB `39_:360` documents the 30 min, so "the KB gives no duration" is wrong. The bound is relevant to the asked total, so the answer had to state it (see run 379 Q11). KB `75_:92` now states it. |
| 12 | Claude Code and `claudeMdExcludes` at session start | NOT_IN_KB | The answer declines honestly: the KB does not say when Claude Code reads the setting. The code comment at `src/pull.ts:1448-1449` says the entries keep Claude Code from loading the workspace's instructions. The KB never recorded that intent, and nothing in the repo settles the timing. KB `34_:959` now records the intent and says the timing is not recorded. |

Totals: CORRECT 4 (Q1, Q5, Q8, Q9); PARTIAL 5 (Q2, Q3, Q6, Q7, Q11); INCORRECT 1 (Q4); NOT_IN_KB 2 (Q10, Q12); BOUNDARY_OK 0. Strict pass is 4 of 12, 33.3%.

## Judgement calls

- PARTIAL when an answer omits a branch, return value or bound that the code or KB settles, and the omitted part changes what the function returns, writes, deletes or bounds (Q2, Q3, Q7, Q11). Q1's omissions (the usage report, and archiving, which the driven run does) are not counted, so Q1 stays CORRECT.
- Q6 is PARTIAL, not CORRECT: the answer names one of two callers and calls it "the other caller". Read as CORRECT (a real caller named), the strict score is 41.7%.
- Q4 is INCORRECT, not PARTIAL: the answer repeats a KB line (`33_:529`) that gives the wrong fallback condition. A repeated wrong KB line is INCORRECT.
- Q12 is NOT_IN_KB, not BOUNDARY_OK: the question is about external Claude Code behaviour, but the code relies on that behaviour, so the KB should have recorded the reliance. Read as a knowledge-boundary decline (BOUNDARY_OK), the strict score is 41.7%.
- Q10 is NOT_IN_KB: an honest "the KB does not say" about repo code that the KB does not describe.

Sensitivity: 33.3% strict; 41.7% if Q12 is BOUNDARY_OK; 75.0% if all five PARTIAL answers count as correct; 83.3% if both.

## KB fixes (applied after run 384, before run 385 starts)

- `33_Module_Detail_Root_B.md:529`: the Volta regex is tested after the home check whether or not a home is set, and it is case-insensitive on every platform (Q4).
- `33_Module_Detail_Root_B.md:1013`: `isSafeRelativeRoot` returns `true` for `.config/opencode` (Q7).
- `34_Module_Detail_Root_C.md:959`: the invalid-JSON branch of `syncExcludesIn` (`src/workspace-children.ts:421-432`), and the intent of the entries (`src/pull.ts:1448-1449`) (Q10, Q12).
- `45_Deep_Branches_Config_Stores_Ledger.md:48`: the undeclared-project filter and the role override in `deliveredMembers` (Q2).
- `75_Deep_Branches_Round31.md:92`: the run's bound, its own deadline else 30 min (`src/session-flow/finished-sessions.ts:413`, `:431-435`) (Q11).
- No fix for Q3 (the deletions are at `32_:314` and `:316`) or Q6 (both callers are already in `33_:530` and `18_:429`).

## Name check

- Run 384 sample: 329 exports, 4 unnamed before the round, all in `builtin-rules.ts`. Named in `32_` before run 384 started; re-check 0 unnamed (recorded in the run 383 record).
- Run 385 sample (`random.Random(385)`): 83 exports, 0 unnamed. Checked before run 385 started.

## Validation

- `validate_kb.py` after the run 384 fixes: all links valid (926 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- Prompt for run 385 (`build_prompt.py 385`) differs from run 384 on line 4 only.

## Stop rule

- Run 383 (75.0%) and run 384 (33.3%) are not a pair.
- The pair candidates are now runs 385 and 386. Both must reach 80%. Run 385 started in the background (seed 385).
