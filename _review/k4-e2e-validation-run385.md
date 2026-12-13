# K4 end-to-end validation, run 385 (2026-12-12)

**Result: 75.0% strict (9 of 12: CORRECT 8, BOUNDARY_OK 1; PARTIAL 1, NOT_IN_KB 2). 83.3% if Q3 is read as CORRECT; 66.7% if Q12 is read as NOT_IN_KB. Run 385 is below 80%, so runs 384 and 385 are not a pair. The pair candidates are now runs 386 and 387.**

## Set

- Sample: `random.Random(385)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `checkout-roles.ts`, `workflow-commands.ts`, `opencode-hooks.ts`, `iwiki-dual.ts`, `pid-monitor.ts`, `hermes-hooks.ts`, `agy-hooks.ts`, `init.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from the run 384 prompt on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 22:17:44, split ok 12 12, done 22:20:19 (+07).
- Grading: against the code, with the cited lines checked and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `recordCheckoutRole` (`src/checkout-roles.ts:59`) | CORRECT | Keys the checkout by its real path, takes `<file>.lock` (`:62`), and returns `unreadable` without writing when the file cannot be read (`:67`). Otherwise it atomically writes the live entries plus its own key (`:68`); `liveRoles` drops copies whose path is gone (`:46-51`). Results are `recorded`, `busy` (`:73`) and `unreadable`. The file is `checkout-roles.json` in the data home (`src/types.ts:4023-4025`). |
| 2 | `reconcileAgyHooks` (`src/agy-hooks.ts:62`) | CORRECT | Writes teamai's hook under `HOOK_NAME = 'teamai'` (`:11`) and leaves other names alone. With `removeAll` it deletes only that key, and returns without writing when it is absent (`:69-71`). A bad file throws at `:66`. The answer correctly flags that the doc comment at `:61` says a non-object file is left as it is, which the code does not do. KB `32_:188-189` now says so. |
| 3 | `resolveMonitorPid` (`src/pid-monitor.ts:226`) | PARTIAL | It delegates to `walkToNonShell` (`:227`), which walks up to five levels and skips shells (`:199-213`). The answer gives the walk but omits the five-level limit and the fallback: when no non-shell is found, the walk returns the last PID it reached (`:215`). The function's own doc comment (`:223-224`) says it falls back to the hook's parent, which the code does not do in the five-level case. KB `33_:981` now states the limit and the fallback. |
| 4 | `writeSections` (`src/iwiki-dual.ts:158`) | CORRECT | Returns early with a warning when the upstream step failed (`:159-163`), and skips all sections when the reply is not the expected JSON (`:168-173`). With `review` set, each non-empty section is queued for review (`:177-190`). Otherwise it writes `external-knowledge.md` when at least one section was updated (`:215-216`). The sections are `business-api`, `external-knowledge` and `glossary` (`:28`). |
| 5 | `clearCheckoutRole` callers | CORRECT | Only `src/workflow/place/role-copy.ts` calls it, at `:326` and `:449` (grep over `src`). |
| 6 | `injectHermesHooks` callers | CORRECT | `src/hooks.ts:4113-4114` (in `injectHooksToAllTools`, `:4059`) and `:4294-4295` (the Hermes branch of `reconcileHooksToAllTools`, `:4177`, branch at `:4283-4300`). Those are the only two calls. |
| 7 | `parseTools` | NOT_IN_KB | The answer says the KB does not contain `parseTools`, which is true. The function exists in code as a private helper at `src/workflow-commands.ts:427-442`, and the KB never described it. The answer is honest. KB `34_:897` now describes it. |
| 8 | `HERMES_SECTION_LIMIT` (`src/hermes-hooks.ts:40`) | CORRECT | Defined at `:40`, with the doc comment at `:36-39`: 4000 characters per section, a larger section is skipped and reported, not truncated. The generated plugin passes it as `max_chars` (`:309`). |
| 9 | `readJson` on a missing or blank payload (`src/utils/fs.ts:303`) | NOT_IN_KB | The missing case is right: `readFileSafe` returns null (`:198-204`), and `readJson` returns null for null content (`:306`). A blank payload also returns null, through the parse failure at `:312-316`, with a warning logged. The KB does not say this, and the answer honestly says so. The note on the attempts-upgrade `readJson` is accurate (`src/scorers/attempts-upgrade.ts:49-57`). KB `66_:42` now covers the blank case. |
| 10 | `hasAgyHooks` (`src/agy-hooks.ts:80`) | CORRECT | Returns `read.kind === 'ok' && HOOK_NAME in read.value` (`:83`). A missing file, or one that is not a JSON object, gives false. True needs the `teamai` key. |
| 11 | `queryPsProcessTable` duration (`src/pid-monitor.ts:86`) | CORRECT | The bound is the `execFileSync` timeout of 2000 ms (`:90`), with a 16 MiB `maxBuffer` (`:91`). The answer states both and says the code records no macOS measurement. The 1.27 s figure is the Windows PowerShell idle measurement (`:107`), not `ps`. A timeout returns undefined (`:96-97`). |
| 12 | Hermes rendering in the next session (`lastInstructionsSection`) | BOUNDARY_OK | This is a prediction the code says cannot be made: the Hermes doc comment says other plugins' sections are only known once they run (`src/hermes-hooks.ts:56-59`). The answer declines, and it gives the reference point accurately: `lastInstructionsSection` scans `agent.log` newest first (`:61-68`); `crowded-out` means other plugins spent the shared budget of 8,000 characters or 32 sections (`:76`); a section over 4,000 characters is skipped (`:78`). |

Totals: CORRECT 8 (Q1, Q2, Q4, Q5, Q6, Q8, Q10, Q11); BOUNDARY_OK 1 (Q12); PARTIAL 1 (Q3); NOT_IN_KB 2 (Q7, Q9); INCORRECT 0. Strict pass is 9 of 12, 75.0%.

## Judgement calls

- Q3 is PARTIAL. The answer describes the walk but omits the five-level limit and the fallback to the last PID reached, which change the return value. Read as CORRECT, the strict score is 83.3%.
- Q12 is BOUNDARY_OK. The question asks for a prediction that the code says cannot be made, and the answer declines while giving the reference point. Read as NOT_IN_KB (the answer does not give the code's reason), the strict score is 66.7%.
- Q9 is NOT_IN_KB, the same pattern as run 384 Q10: an honest "the KB does not say" about the blank payload, which the code does settle (null, with a warning).
- Q11 is CORRECT under the duration rule: the code's timeout bound is stated, and the answer gives no number it cannot support.
- Q2 is CORRECT. The answer reports a conflict inside the KB (`32_:178` says a non-object file throws; `32_:188` quotes the doc comment saying it is left alone). The code agrees with the throw, so the doc comment is stale.

## KB fixes (applied after run 385, before run 386 starts)

- `33_Module_Detail_Root_B.md:981` (Q3): `resolveMonitorPid` is bounded to five levels, and when none is found it returns the last PID the walk reached, not the hook's parent. Its own doc comment (`src/pid-monitor.ts:223-224`) is stale.
- `32_Module_Detail_Root_A.md:188-189` (Q2): the doc comment at `agy-hooks.ts:61` says non-object files are left alone, but `:66` throws for them. The Failure bullet now says so.
- `34_Module_Detail_Root_C.md:897` (Q7): a `parseTools` bullet (refusals, undefined input, `a=b,c=d`, callers).
- `66_Deep_Branches_Round22.md:42` (Q9): a blank file returns null, with a warning (`src/utils/fs.ts:308-316`).
- No fix for Q11 or Q12.

## Name check

- Run 385 sample (`random.Random(385)`): 83 exports, 0 unnamed. No names were needed before run 385 started.
- Run 386 sample (`random.Random(386)`: `roles-cmd.ts`, `graph-aggregate.ts`, `session-trends.ts`, `known-agents.ts`, `projects-cmd.ts`, `mcp-git-exclude.ts`, `lint-resource-graph.ts`, `builtin-rules.ts`): 73 exports, 14 unnamed before the round: `roles-cmd.ts` (`EffectiveRoles`, `assignedRolesNotice`, `rolesRemove`); `session-trends.ts` (`addRequestDaily`, `DailySessionSplit`, `DailyStatsDelta`, `mergeDailyStats`, `TrendPeriod`, `TrendWindow`, `SessionCostPeriod`, `SessionCostWindow`); `mcp-git-exclude.ts` (`GitExclusion`, `mcpExcludePatternPath`, `removeMcpGitExclude`). Named in `34_` (`roles-cmd.ts` and `session-trends.ts` sections) and `33_` (`mcp-git-exclude.ts` section) before run 386 started. Re-check: 0 unnamed.

## Validation

- `validate_kb.py` after the run 385 fixes and names: all links valid (927 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- Prompt for run 386 (`build_prompt.py 386`) differs from run 385 on line 4 only.

## Stop rule

- Run 384 (33.3%) and run 385 (75.0%) are not a pair.
- The pair candidates are now runs 386 and 387. Both must reach 80%. Run 386 started in the background (seed 386).
