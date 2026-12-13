# K4 end-to-end validation, run 359 (2026-12-12)

**Result: 58.3% strict (7 of 12: CORRECT 6, BOUNDARY_OK 1). Sensitivity: 50.0% if Q7 reads as PARTIAL; 66.7% if Q11 reads as BOUNDARY_OK.**

## Set

- Sample: `random.Random(359)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `code-knowledge-recall.ts`, `outcomes.ts`, `known-agents.ts`, `recall-quality.ts`, `openclaw-home.ts`, `read-only.ts`, `global-options.ts`, `team-scripts.ts`. The seed reproduces the list in the writer prompt, in order.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the shared template (the run 355 template) with only the rule-1 file list changed (checked with `diff`).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, copied after the run 358 fixes, limited to Read, Grep and Glob.
- Pipeline: started 11:47:59, done 11:49:47 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`; `writer.err` and `answers.err` are empty.
- Grading: against the code, with the cited KB lines checked. The writer key was not used as the answer.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `queryCodeKnowledge` (`code-knowledge-recall.ts:637`) | PARTIAL | The module, the BM25 and graph-boost ranking, the options and the `[]` return are right. It omits the `route` depth, which runs no search and returns the first loaded page as one suggestion with score 10 (`:647-658`). KB `32_:439` had no route rule either, so this is PARTIAL, not INCORRECT. Fixed. |
| 2 | `uniqueOutcomes` (`outcomes.ts:53`) | CORRECT | Keeps each outcome once, keyed by kind and value, in the order it first appears (`:52-59`). `dashboard-collector.ts:1897` is a caller, as the answer says. |
| 3 | `seedSelfModeToolDirs` (`known-agents.ts:187`) | CORRECT | Outside self mode it skips built-in tools (`:217`), seeds the HOME hook root when the hook scope differs (`:202`), never seeds a disabled agent (`:210`), and returns the ids it ensured (`:232`). |
| 4 | `runTeamScript` (`team-scripts.ts:111`) | PARTIAL | The `skipped` (unsafe path), `absent` and `ran` returns are right. It omits that a prompted event (`preInit`, `postInit`) is skipped when the run is not interactive (`:127-136`), and that an error returns `skipped` (`:165-168`). KB `34_:625` had neither. Fixed. |
| 5 | callers of `recordRecallQuality` | CORRECT | `src/recall.ts:1535` is the only caller. The call is skipped when `TEAMAI_RECALL_DISABLED=1` or `dryRun` is set (`:1533`). |
| 6 | callers of `openclawBootstrapBudget` | NOT_IN_KB | The only caller is `doctor-delivery.ts:3005`, inside a dynamic import at `:3004`. The KB did not name the function. Fixed in `33_` and `22_`. |
| 7 | `assertNotReadOnly` (`read-only.ts:10`) | CORRECT (judgement) | Throws an `Error` naming the operation when `repo.kind` is `http` (`:11-15`). For any other kind it returns nothing, which is what the answer's "passes silently" says. The answer never uses the word "return". Alternative: PARTIAL (50.0%). KB `34_:50` had no return value; fixed to say it returns nothing. |
| 8 | `GLOBAL_OPTIONS` (`global-options.ts:6`) | CORRECT | A constant of `[flags, description]` tuples: `--dry-run` (`:7`) and `-v, --verbose` (`:8`), each with its help text. No I/O. |
| 9 | `readRecallQuality` (`recall-quality.ts:151-157`) | CORRECT | Returns `null` when there is no cache (`:154`) and when the hit and miss counts are both zero (`:156`). |
| 10 | `resolveOpenclawWorkspace` (`openclaw-home.ts:81`) | NOT_IN_KB | The KB had no entry. When the config parses and the candidate directory does not exist, the code returns `{ kind: 'none', tried, candidate }` (`:104`). Fixed in `33_` and `22_`. |
| 11 | `detectHomeInstalledAgents` (`known-agents.ts:328-358`) | INCORRECT (judgement) | The timing part is right: the KB gives no time, and the code sets none. The answer also said a relocated root "exists under HOME". It does not. The default root is checked under HOME (`:352`); the relocated root is checked at the path its variable gives, wherever that is (`:350`, `:352`). KB `33_:600` was worded so a reader could take "under HOME" to cover both. Fixed. Alternative: BOUNDARY_OK (66.7%). |
| 12 | `openclawTeamHookPluginIn` and OpenClaw's loader | BOUNDARY_OK | The code does not show whether OpenClaw loads the file. The answer says so, and cites `teamHookPluginBlocker` (`openclaw-hooks.ts:608`) for the config gates it checks. |

Totals: CORRECT 6 (Q2, Q3, Q5, Q7, Q8, Q9); BOUNDARY_OK 1 (Q12); PARTIAL 2 (Q1, Q4); INCORRECT 1 (Q11); NOT_IN_KB 2 (Q6, Q10). Strict pass is 7 of 12, 58.3%.

## Judgement calls

- Q7 is CORRECT, not PARTIAL. "Passes silently" says the call returns nothing, which is the code's behaviour. Read strictly, because the answer never says "return", it is PARTIAL (50.0%).
- Q11 is INCORRECT, not BOUNDARY_OK. The timing boundary was handled right, but the answer's second sentence was false, and the KB sentence at `33_:600` invited it. Read as a boundary answer only, it is BOUNDARY_OK (66.7%).
- Q1 and Q4 are PARTIAL. Each omits a rule the KB also lacked, so neither is INCORRECT.

## KB fixes (this round)

- `32_Module_Detail_Root_A.md`, after the `queryCodeKnowledge` bullet (`:439`): a route-depth bullet. Route runs no search; only `context` and `lookup` score pages with BM25 and the graph boost.
- `34_Module_Detail_Root_C.md`, `runTeamScript` (`:625`): the prompted-event skip when not interactive (`:127-136`) and the error skip (`:165-168`).
- `34_Module_Detail_Root_C.md`, `assertNotReadOnly` (`:50`): "passes silently and returns nothing".
- `33_Module_Detail_Root_B.md`: the `resolveOpenclawWorkspace` return shapes, the `openclawBootstrapBudget` return, cap and caller, and the `withOpenClawPlugin` load-path write (`openclaw-hooks.ts:627`), all after the `openclawTeamHookPluginIn` bullet; and the `detectHomeInstalledAgents` relocated-root sentence (`:600`), which now says the relocated root is checked wherever its variable points and only the default root is looked up under HOME.
- `22_Module_Index_Root_B.md`, index rows `:84` and `:88`: the names of the 11 unnamed exports of the eight files (`OpenclawWorkspace`, `resolveOpenclawWorkspace`, `openclawBootstrapBudget`, `WorkOutcome`, `OutcomeKind`, `addCounts`, `outcomeValue`, `learningIdOf`, `SessionUsageSchema`, `SessionUsage`, `SessionOutcomeEventSchema`).

These fixes were applied before run 360 started, so run 360 measures them.

## Name check

- Eight sample files: 50 exports, 11 unnamed before the round, 0 after.
- Global unnamed count: 543 before, 532 after (`/tmp/k4_unnamed.txt`).

## Validation

- `validate_kb.py`: all links valid (901 files, counted before this record was written). Bidirectional link check 81/81. AI Quick Reference 81/81. Overall score 60/100 (not a gate).

## Stop rule

- Runs 358 (58.3%) and 359 (58.3%) are below 80%, so they are not a pair. The next pair candidates are runs 360 and 361.
