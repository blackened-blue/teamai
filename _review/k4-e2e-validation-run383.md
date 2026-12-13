# K4 end-to-end validation, run 383 (2026-12-12)

**Result: 75.0% strict (9 of 12: CORRECT 9; PARTIAL 1, NOT_IN_KB 2). 83.3% if Q12 is read as BOUNDARY_OK. Run 383 is below 80%, so runs 382 and 383 are not a pair. The pair candidates are now runs 384 and 385.**

## Set

- Sample: `random.Random(383)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `pi-hooks.ts`, `post-pull.ts`, `known-agents.ts`, `contribute.ts`, `dry-run-guard.ts`, `namespace-resolver.ts`, `codebase-upgrade-wiki.ts`, `types.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from the run 382 prompt on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 20:16:25, split ok 12 12, done 20:18:32 (+07).
- Grading: against the code, with the cited lines checked and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `runPostPull` (`src/post-pull.ts:167`) | CORRECT | The script runs with `process.execPath` and the repo as cwd (`spawnScript`, `:128-129`). The outcome is logged (`:210-216`). When the wait budget ends, the child is detached and logged as orphaned and still running, and the function returns without an error (`:193-202`). |
| 2 | `dryRunRefusal` (`src/dry-run-guard.ts:197`) | CORRECT | It refuses a path not in `DRY_RUN_PREVIEW` with `teamai <command> has no --dry-run preview, nothing was run` (`:219`). It refuses `ci extract-mr --output` (`:203`) and `import --from-iwiki` when no `--from-org`, `--from-repo` or `--from-repo-list` is given (`:209-211`). The call is in the root preAction hook (`src/index.ts:156`), and a refusal exits with code 1 (`:158`). |
| 3 | `seedSelfModeToolDirs` (`src/known-agents.ts:187`) | CORRECT | It seeds the enabled agents' tool folders and returns the ids it ensured (`:229`, `:232`). Outside self mode it skips built-in tools (`:217`). A non-self scope also seeds the HOME hook root when it differs (`:202`). A disabled agent is never a target (`:209-210`). |
| 4 | `normalizeAgentList` (`src/known-agents.ts:38-56`) | CORRECT | It splits on commas, trims, drops blank and repeated ids, and keeps first-seen order. Undefined gives `[]` (`:39`), and an empty string gives `[]` too (`:46-48`). KB `33_:601` says the same. |
| 5 | `runDeclaredPostPull` caller | CORRECT | The only production caller is `pull.ts`, which imports it (`:97`) and calls it at `:4449`, the last statement of `pull()` (`:3777`). |
| 6 | `injectPiHooks` caller | CORRECT | The only production caller is `hooks.ts`, which calls it at `:4047` after `isPiInstalled` returns true (`:4046`). |
| 7 | `removePiAgentHook` (`src/pi-hooks.ts:326`) | NOT_IN_KB | The KB names the function and says it removes the agent-hook extension an earlier release installed. It does not say which slugs are refused (`assertSafeSlug`, `:303-307`) or which files are deleted (`teamai-agent-<slug>.ts` in two dirs, only when marked, `:310-312`, `:326-335`). The answer says so. Fixed in `33_:969`. |
| 8 | `DEFAULT_TOOL_PATHS` (`src/types.ts:478`) | CORRECT | It is a per-tool table of skills, rules, settings, claudemd, agents and MCP paths. `claude` has `.claude/skills` and `.claude/rules` (`:479`). |
| 9 | `upgradeCodebaseWiki` with no `repos/` folder | NOT_IN_KB | The code logs that no migration is needed (with `--json`, a `nothing-to-migrate` status) and returns without an error (`src/codebase-upgrade-wiki.ts:29-37`). No KB line mentions this branch; the answer says so. Fixed in `32_:515`. |
| 10 | `resolveNamespacedItems` with two active namespaces, same name | CORRECT | Two namespace items with one name make a conflict (`src/namespace-resolver.ts:184-189`), and the call returns that conflict with no items (`:195-197`). The answer gives the return type and the no-items result. |
| 11 | cold-pull wall-clock time | CORRECT | The code states a measured worst case of 25 s (`COLD_PULL_WORST_CASE_MS`, `src/post-pull.ts:36-40`), and `POST_PULL_BUDGET_SEC = 90` is sized under the pull budget minus a cold pull (`:42-48`). The comment in `hook-handlers.ts:104` gives "measured 10-25s". The answer states the 25 s bound and says no laptop time is recorded. |
| 12 | `teamai contribute` time for 50 MB over a slow network | PARTIAL | The answer says the KB has no timing for contribute and that its 50 MB figures are unrelated caps. Both are true. But the publish pushes through `createGitWithBlockTimeout` (`src/utils/branch-worktree.ts:544`), which ends a git command that prints nothing for 30 s (`src/utils/git.ts:188-200`; `TEAMAI_INIT_PUSH_TIMEOUT_MS`). The KB documents this limit as "GitStalledError on a slow remote" (`01_:186`, `:214`) but does not link it to contribute. The answer omits the one network bound the code sets. Fixed in `40_:1202`. Judgement call, see below. |

Totals: CORRECT 9 (Q1, Q2, Q3, Q4, Q5, Q6, Q8, Q10, Q11); PARTIAL 1 (Q12); NOT_IN_KB 2 (Q7, Q9); BOUNDARY_OK 0; INCORRECT 0. Strict pass is 9 of 12, 75.0%.

## Judgement calls

- Q12 is PARTIAL, not BOUNDARY_OK. The question is a duration, and the code sets a bound on the network step of a contribution's publish: a git push that prints nothing for 30 s is killed. The KB documents that bound for a slow remote. A stall limit is not a total time limit, and a push that keeps printing (`--progress`) is not cut. So the answer's "no timing" is true of the total, but it leaves out the bound the code sets. Read as BOUNDARY_OK, the score is 83.3%. This is the one call that decides whether run 383 reaches 80%.
- Q11 is CORRECT, not BOUNDARY_OK: the code settles a 25 s worst case, and the answer states it (see run 381 Q11).
- Q6 and Q5 are CORRECT. Each caller list is complete for production code. The answer's "the KB names" wording is only a hedge.
- Q2's "root preAction hook" claim is checked at `src/index.ts:156`, inside the preAction handler that reads `actionCommand` at `:166`.

## KB fixes (this round)

These were applied after run 383 and before run 384 starts, so run 384 measures them.

- `33_Module_Detail_Root_B.md:969`: `removePiAgentHook` throws for an unsafe slug (`assertSafeSlug`, `:303-307`) and deletes `teamai-agent-<slug>.ts` only where it carries TeamAI's marker, in the current and earlier-release dirs (Q7).
- `32_Module_Detail_Root_A.md:515-516`: the missing-folder and no-`.md` returns of `upgradeCodebaseWiki` (`:29-37`, `:42-50`) (Q9).
- `40_Module_Detail_Scorers_Resources_Utils.md:1202`: the publish's git stall limit, its env override, the `--progress` exception, and the queued fallback for a publish that cannot send (Q12).

## Name check

- Run 383 sample (`random.Random(383)`): 304 exports, 0 unnamed. No names were needed before run 383 started.
- Run 384 sample (`random.Random(384)`: `score-drain.ts`, `workspace-children.ts`, `install-prefix.ts`, `builtin-rules.ts`, `types.ts`, `project-agent-root.ts`, `tags.ts`, `tool-home.ts`): 329 exports, 4 unnamed before the round (all in `builtin-rules.ts`: `BUILTIN_RULE_NAMES`, `RecallTexts`, `RecallFolder`, `RecallResolution`). Named in `32_` before run 384 started. Re-check: 0 unnamed.

## Validation

- `validate_kb.py` after the run 383 fixes: all links valid (924 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).

## Stop rule

- Run 382 (41.7%) and run 383 (75.0%) are not a pair.
- The pair candidates are now runs 384 and 385. Both must reach 80%. Run 384 started in the background (seed 384).
