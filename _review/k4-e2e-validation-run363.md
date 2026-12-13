# K4 end-to-end validation, run 363 (2026-12-12)

**Result: 66.7% strict (8 of 12: CORRECT 7, BOUNDARY_OK 1). Sensitivity: 75.0% if Q9 counts as a pass; 83.3% if Q9 and Q1 both do.**

## Set

- Sample: `random.Random(363)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `tools.ts`, `dashboard.ts`, `workflow-commands.ts`, `bridged-team-hooks.ts`, `projects-cmd.ts`, `dashboard-collector.ts`, `graph-aggregate.ts`, `claude-hook-host.ts`. The seed reproduces the list in the writer prompt, in order.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 362 template with only the rule-1 file list changed (`diff`: line 4 only). Exit 0, no stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/` (95 `.md` files), limited to Read, Grep and Glob. The copy was taken after the run 362 fixes.
- Pipeline: started 13:09:42, done 13:12:36 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`; `writer.err` and `answers.err` are empty.
- Grading: against the code, with the cited KB lines checked. The writer key was compared, not used as the reference.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `buildAggregatedGraph` (`graph-aggregate.ts:21`) | PARTIAL | Correct on the `evidence/code` null (`:24`), the per-repo read (`:37`), and the skip of a missing or unparsable repo file (`:39`, try `:41`, catch `:89-91`). Omitted: the graphs are merged into one, each node and edge gets `origin` (`:55-57`), cross-repo edges are added (`:59-88`), and the function returns `null` when no repo graph loads (`:32`, `:94`). The index row it cited (22_:35) says it merges. Fixed in `33_`. |
| 2 | `isBridgedTeamHookTool` (`bridged-team-hooks.ts:91`) | CORRECT | Exported. True when `bridgeOf(tool)` is not `null` (`:91-93`). |
| 3 | `copilotRunsEntries` (`claude-hook-host.ts:34`) | CORRECT | Exported. `disableAllHooks` returns `[]` (`:37`), and a file that is not version 1 fails the schema (`:55`). Each run field set on an entry (`bash`, `powershell`, `command`) gives one `[event, matcher, run]` tuple (`:46-48`). The answer's "command" is a loose name for the third element; the KB line had the same simplification, fixed in `32_`. |
| 4 | `startDashboard` (`dashboard.ts:52`) | CORRECT | Exported. Creates the events directory (`:57`) and an empty events file if missing (`:60-64`). Listens on `127.0.0.1` (`:1036`, inside the function). |
| 5 | callers of `bridgedTeamHookEvents` (`bridged-team-hooks.ts:140`) | PARTIAL | Names `hermes-hooks.ts:378` and `kiro-hooks.ts` (`:72`). Missed `agy-hooks.ts:73` and `openclaw-hooks.ts:529`. The KB caller list (32_:268) had only hermes; fixed. |
| 6 | callers of `scopeGlobalGraph` (`graph-aggregate.ts:194`) | CORRECT | Only `code-knowledge-recall.ts:625`. The other mentions are comments. |
| 7 | `parseTools` (`workflow-commands.ts:427`) | NOT_IN_KB | Not exported. The KB had the `invalid_tools` refusal (19_:141) but not the parse rules: pairs are split on commas and trimmed; a piece with no `=`, an empty name or an empty tool is refused (`:437`); a repeated name keeps its last tool; `lint=claude, review=codex` returns `{ lint: 'claude', review: 'codex' }`. The answer's `invalid_tools` path (`:617-623`) is right. Fixed in `19_`. |
| 8 | `BRIDGES` (`bridged-team-hooks.ts:42`) | CORRECT | Non-exported. Maps each hook adapter ID to a `Bridge`, or to `null` (`dsh-hooks`, `:78`). A `Bridge` has a reply format (`bridge`, `kiro`, `hermes`) and a map from the host's tool names to Claude's, such as `bash` to `Bash`. |
| 9 | `runBridgedTeamHooks` with no bridge (`bridged-team-hooks.ts:376`) | PARTIAL | It throws at `:379`, so it returns nothing. The answer did not give what it reports: `<tool> does not run team hooks through teamai's bridge`. With a bridge it returns a `BridgeReply` (`code`, `stdout`, `stderr`, `:291`). The KB line said "throws" without the message; fixed in `32_:262`. |
| 10 | `readLastAssistantOutput` on a missing path (`dashboard-collector.ts:79`) | CORRECT | `stat` throws; the catch logs `dashboard: failed to read transcript` (`:124`) and returns `''` (`:126`). |
| 11 | `scanTranscriptStop` on a 200 MB transcript (`dashboard-collector.ts:297`) | BOUNDARY_OK | Type 6. The code does not time the scan. It does settle the size path: above `INTERVENTION_SCAN_MAX_BYTES` (50 MiB, `packages/tool-core/src/tokens.ts:101`) it logs a warning and returns zero counts without reading (`:384-388`). The answer gave no number. |
| 12 | delay from exit to `process_exit` in `checkPids` (`dashboard.ts:156`) | CORRECT | Type 6. The check runs every `DASHBOARD_PID_CHECK_INTERVAL_MS`, 15 s (`types.ts:2482`, `dashboard.ts:196`), so "at most 15 s" is the bound, apart from the time the check's own reads take. The answer omitted that stopped sessions and sessions without a monitor PID are skipped (`:164`, `:166`). That does not change the delay. The KB row (20_:121) had the same gap; fixed. |

Totals: CORRECT 7 (Q2, Q3, Q4, Q6, Q8, Q10, Q12); BOUNDARY_OK 1 (Q11); PARTIAL 3 (Q1, Q5, Q9); NOT_IN_KB 1 (Q7); INCORRECT 0. Strict pass is 8 of 12, 66.7%.

## Judgement calls

- Q1 is PARTIAL: the function's output is the merged graph, which the answer did not state. Counted as a fail; 75.0% if read leniently.
- Q9 is PARTIAL: the question asks what the function reports, and the answer gave only the throw. Counted as a fail; 75.0% if read leniently.
- Q5 is PARTIAL: it lists two of the four callers. Counted as a fail.
- Q3 is CORRECT: the third tuple element is simplified, but the behaviour is right.
- Q11 is BOUNDARY_OK: the code settles the size path, not the seconds, and the answer gave no number.
- Q12 is CORRECT: the delay bound matches the 15 s interval; the skip conditions the answer missed do not change it.

## KB fixes (this round)

- `32_Module_Detail_Root_A.md`: the `runBridgedTeamHooks` throw message (Q9); the four `bridgedTeamHookEvents` callers (Q5); the `copilotRunsEntries` tuple shape (Q3).
- `33_Module_Detail_Root_B.md`: the `buildAggregatedGraph` merge, `origin` stamping, cross-repo edges and the null return (Q1).
- `19_CLI_Behaviour_Workflows_and_Scoring.md`: the `--tools` parse rules (Q7).
- `20_CLI_Behaviour_Knowledge_and_Dashboard.md`: the `process_exit` conditions (Q12).
- Index rows: `23_Module_Index_Root_C.md` (tools.ts: 3 names; workflow-commands.ts: 3 names); `22_Module_Index_Root_B.md` (projects-cmd.ts: 1 name).

These fixes were applied before run 364 started, so run 364 measures them.

## Name check

- Eight sample files: 94 exports, 7 unnamed before this round (`tools.ts` 3, `workflow-commands.ts` 3, `projects-cmd.ts` 1), 0 after.
- Global unnamed count: 491 before, 484 after (`/tmp/k4_exports.txt`, 2354 names; the same method reproduced 491 before the fixes).

## Validation

- `validate_kb.py`: all links valid (905 files checked); AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 363 (66.7%) is below 80%, so runs 362 and 363 are not a pair (361 and 362 were not a pair either). The next pair candidates are runs 364 and 365; both must reach 80%.
