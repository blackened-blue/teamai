# K4 end-to-end validation, run 371 (2026-12-12)

**Result: 58.3% strict (7 of 12: CORRECT 6, BOUNDARY_OK 1). Sensitivity: 66.7% if one of Q1, Q4 or Q12 counts as a pass; 75.0% if two do.**

## Set

- Sample: `random.Random(371)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `hook-command.ts`, `resource-namespaces.ts`, `lint-resource-graph.ts`, `launch-registry.ts`, `review-cmd.ts`, `codebase-cmd.ts`, `enrich-with-ai.ts`, `hook-dispatch.ts`. The seed-369 and seed-370 lists were reproduced before use. The seed-371 list written in the plan did not match the seeded output; the seeded output is the list used.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt is the run 351 template with only the rule-1 file list changed (`diff`: line 4 only). Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 17:38:36, split ok 12 12, done 17:41:00 (+07).
- Grading: against the code, with the cited lines checked. `answer-key.md` and the raw writer output were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `launchExecutableOf` (`src/launch-registry.ts:244`) | PARTIAL | The module and the PATH rule for an instance are right. Omitted: a target whose instance names no command resolves its tool's executable through `resolveCliPath` (`src/launch-registry.ts:247`), not the PATH-only `resolvePathCommand`. The answer's "only through PATH" describes the instance branch alone. Fixed in `33_`. |
| 2 | `computeLintResourceGraph` (`src/lint-resource-graph.ts:60`) | CORRECT | Exported. Builds `ordered` and `unresolved` in memory (`:64-65`, `:86`) and reads no files (the only `existsSync` is in `scopeTargetExists`, `:174-194`). `viz.ts` calls it with the member graphs (`:509`) and with a single scope (`:527`). |
| 3 | `reviewCmd` (`src/review-cmd.ts:192`) | CORRECT | Dispatches list, show, apply, reject and all-apply (`:190`). Accepted items go through `patchManagedSection` (`applyOne`, `:167`). It runs in `process.cwd()` (`:193`). `--all-apply` takes only `codebase-section` items at or below `--max-risk` (`:197-209`). |
| 4 | `isNamespaceDir` (`src/resource-namespaces.ts:391`) | NOT_IN_KB | The rules are right (`:391-397`): scorers are namespaces with no manifest or when declared; docs, wiki and prompts only when declared; every other type always. The gap is the export status: `export function` at `:391` is not in the KB, and the answer correctly said the index row does not list it. Same rule as run 369's Q3. Fixed in `34_` and `23_`. |
| 5 | callers of `mergeHookOutputs` (`src/hook-dispatch.ts:136`) | CORRECT | The only caller outside `hook-dispatch.ts` is `src/codex-team-hooks.ts:331-332`, on the stdout of runs that exited 0 with output (`:332`). |
| 6 | callers of `lintResourceGraph` (`src/lint-resource-graph.ts:295`) | INCORRECT | The caller is `lintResourceGraphForMember` (`src/codebase-cmd.ts:349-353`), which the lint paths call at `:303` and `:323`. The answer names no caller, a KB gap. It also says the lint path "calls `lintTeamwiki`, not `lintResourceGraph`", which is false: the same path at `:303` calls `lintResourceGraphForMember`, which calls `lintResourceGraph` (`:352`). Fixed in `32_` and `33_`. |
| 7 | `withStepRoleKnowledge` (`src/resource-namespaces.ts:54`) | CORRECT | Throws with no `manifest/roles.yaml` (`:55-57`) and when the manifest does not declare the role (`:59-61`). Returns the member's namespaces with each knowledge-purpose type replaced by the step role's (`:64-70`); other types stay the member's. |
| 8 | `STEP_ROLE_PURPOSE` (`src/resource-namespaces.ts:34`) | NOT_IN_KB | The answer is honest: the KB does not mention it (a search of the KB without `_review/` finds nothing). The code holds the purpose of each namespaced type (`:34-38`, not exported). Fixed in `34_`. |
| 9 | `toolCommandEnv`, `delivered` home recorded but gone | CORRECT | Returns `{ kind: 'home_gone', message }` (`src/launch-registry.ts:189-194`). The message says teamai did not start the tool there, and tells the member to point the variable at the home and re-run `teamai init`, or clear the record. |
| 10 | `applyOne` (`src/review-cmd.ts:138`), target file absent | CORRECT | `fs.pathExists` fails and it returns `{ ok: false, reason: 'target file not found: <filePath>' }` (`:155-156`). |
| 11 | `runHookCommand` on Windows, `taskkill.exe` | BOUNDARY_OK | No figure is given, and the code settles none for taskkill. The timeout is `opts.timeout * 1_000` (`src/hook-command.ts:90`). The taskkill spawn (`:69`) resolves on its `close` (`:75`) with no timer of its own, so its duration is not bounded in this function. |
| 12 | `startDeepEnrich` time for 200 modules | NOT_IN_KB | The concurrency facts are right: 5 in `params.yaml`, and a whole number from 1 to 20 (`src/default-folders.ts:90`). The answer gave no time. The code settles a 600 s cap on each component's `ask` step (`workflows/teamai-codebase-deep-enrich/WORKFLOW.yaml:33`), and on the architecture and scenarios asks (`:58`, `:88`), with `max_parallel` set to `concurrency` (`:24`). Fixed in `32_`. |

Totals: CORRECT 6 (Q2, Q3, Q5, Q7, Q9, Q10); BOUNDARY_OK 1 (Q11); PARTIAL 1 (Q1); NOT_IN_KB 3 (Q4, Q8, Q12); INCORRECT 1 (Q6). Strict pass is 7 of 12, 58.3%.

## Judgement calls

- Q1 is PARTIAL, not CORRECT: the omitted branch is a whole resolution mode of the function. Read as CORRECT, 66.7%.
- Q4 is NOT_IN_KB, not PARTIAL: the behaviour is right and the gap is the export status, as in run 369's Q3. Read as CORRECT, 66.7%.
- Q6 is INCORRECT, not NOT_IN_KB: the answer's "not `lintResourceGraph`" is a false claim about the code, the same rule as run 370's Q11. Both grades fail, so the strict score is the same either way.
- Q12 is NOT_IN_KB, not BOUNDARY_OK: the total time depends on AI work, but the code settles a 600 s cap on each ask, and the answer gave no figure. Read as BOUNDARY_OK, 66.7%.
- Q11 is BOUNDARY_OK: the dispatcher's own timeouts wrap `runHookCommand` from outside, and this grade does not count them.

## KB fixes (this round)

These were applied before run 372 started, so run 372 measures them.

- `22_Module_Index_Root_B.md` (the `lint-resource-graph.ts` row): `LintScopeGraph` and `LintUnresolvedRelation` (name check).
- `23_Module_Index_Root_C.md` (the `resource-namespaces.ts` row): `isNamespaceDir` (Q4).
- `32_Module_Detail_Root_A.md`: the lint path calls `lintResourceGraphForMember`, which calls `lintResourceGraph` (Q6); the startDeepEnrich 600 s ask caps and the concurrency range (Q12).
- `33_Module_Detail_Root_B.md`: the two resolution rules of `launchExecutableOf` (Q1); `ConfinedTool` (name check); the `lintResourceGraph` caller `src/codebase-cmd.ts:349-353` (Q6).
- `34_Module_Detail_Root_C.md`: `isNamespaceDir` is exported (Q4); the `STEP_ROLE_PURPOSE` purposes (Q8).

## Name check

- Eight sample files: 79 exports, 3 unnamed before (`LintUnresolvedRelation`, `LintScopeGraph`, `ConfinedTool`), 0 after.
- Global unnamed count: 214 before, 211 after (`/tmp/k4_exports.txt`, 2354 names).

## Validation

- `validate_kb.py` after the fixes and this record: 914 `.md` files; all links valid; AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 371 (58.3%) is below 80%, so runs 370 and 371 are not a pair. The next pair candidates are runs 372 and 373; both must reach 80%.
