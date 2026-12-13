# K4 end-to-end validation, run 356 (2026-12-12)

**Result: 41.7% strict (5 of 12: CORRECT 3, BOUNDARY_OK 2).** Sensitivity: 50.0% if any one PARTIAL answer counts as correct; 33.3% if Q12 is read as NOT_IN_KB (see judgement calls).

## Set

- Sample: `random.Random(356)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `script-commands.ts`, `builtin-agents.ts`, `models-cmd.ts`, `env-listing.ts`, `launch-context.ts`, `manifest-schema.ts`, `review-store.ts`, `mcp-reconcile.ts`. `review-store.ts` also appeared in run 355, as the seed selected it.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 355 prompt with only the rule-1 file list changed (checked with `diff`).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/` (copied 11:25, after the run 355 fixes), limited to Read, Grep and Glob.
- Pipeline: started 11:25:45, done 11:27:47 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`.
- Grading: against the code, with the cited KB lines checked. The writer key was not used as the answer.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `scriptRun` (`script-commands.ts:14`) | PARTIAL | The module, `teamai script run <event>`, the event list and the three exit-1 cases are right (`:15-19`, `:25-29`, `:35-37`). Omits a prompting script refused in a non-interactive session (`:42-44`), the `runTeamScript` call (`:49-53`), the `absent` and path-outside refusals (`:55-61`), and the `syncMcpAfterPostInit` call after `postInit` (`:66`). KB `34_:303-306` had none of these; fixed. |
| 2 | `deployBuiltinAgents` (`builtin-agents.ts:226`) | PARTIAL | The module, its purpose, the team-agent replacement and both callers (`recall-toggle.ts:122`, `:129`; `pull.ts:2403`, `:3115`) are right. Omits the return count (`:350`), the 0 returns (`:240`, `:248`, `:258`) and the dry-run behaviour (`:293`, `:317-319`). The KB had none of this; fixed in `32_` (Return and dry run). |
| 3 | `modelsList` (`models-cmd.ts:347`) | INCORRECT | Says `printResults` (`:329`) prints the results of `modelsList`. `printResults` is called only by `modelsSwitch` (`:687`) and `modelsRestore` (`:703`); `modelsList` prints its own output. The answer repeated KB `38_:1238`, which said the same; fixed. It also omits what the listing shows: each profile's `From` source, the API-key state (never the key value), gateway, models and agents, and `No model profiles found.` when there are none. |
| 4 | `envListing` (`env-listing.ts:36`) | INCORRECT | Says its caller is `src/status.ts:480-481`. The `env` listing path also calls it: `envList` (`env-commands.ts:34`) calls `envListing` at `:50`, and the CLI registers `envList` at `index.ts:805` and `:814`. The answer repeated KB `32_:1103`, which listed only `status.ts`; fixed. The module and the masking rule are right. |
| 5 | callers of `shippedAgentRender` | CORRECT | `src/resources/agents.ts` calls it at `:482` and `:2466` (import at `:15`), as the answer says. The one call inside `builtin-agents.ts` (`:306`) is the module's own file, which is excluded. |
| 6 | callers of `syncTeamModelProfiles` | NOT_IN_KB | The description (it re-applies team profiles to agents the user already switched, `models-cmd.ts:741`) matches KB `33_:810`. The KB lists no caller outside the file (`33_:816`), and the answer says so. The code calls it from `pull.ts:2292-2293` through a dynamic import. Fixed in `33_:816`. |
| 7 | `isSafeNamespaceSegment` (`manifest-schema.ts:55`) | PARTIAL | The refusal list is right: empty, `/`, `\`, `:` and control characters, trailing dot or space (which also covers `.` and `..`), and Windows device names (`:55-60`). The answer does not give the return value. The function returns a boolean, and `frontend` matches no refusal, so it returns `true`. KB `33_:698` gave the refusals but no return; fixed. |
| 8 | `PENDING_REVIEW_PATH` (`review-store.ts:51`) | CORRECT | An exported constant holding `'.teamai/pending-review.jsonl'`. `getPendingReviewPath` joins it with `cwd` (`:68-70`). |
| 9 | `loadPendingReview`, no file | CORRECT | Returns `[]` when the file is absent (`review-store.ts:176-178`). |
| 10 | `readManifestFile`, missing with no dangling link | NOT_IN_KB | The KB had no return value for it, and the answer says so. The code returns `null` on `ENOENT` when no link on the path is dangling (`manifest-schema.ts:244-247`), and throws for a dangling link (`:248`). The answer's side claim, that `readManifest` in `codebase-freshness.ts` tells an absent manifest from a dangling link, checks out. Fixed in `33_` (new `readManifestFile` bullet). |
| 11 | `resolveMcpTargets` timing | BOUNDARY_OK | No number. The body (`mcp-reconcile.ts:646` onward) sets no timeout. The answer's description (tools from `toolPaths`, `none` and `unknown` channels skipped, `locate` per tool) is right. |
| 12 | review-lock hold time in `decidePendingReview` | BOUNDARY_OK | No hold time given. The 5 s is the acquisition budget (100 attempts, 50 ms apart; `review-store.ts:225-231`), and the answer labels it as waiting to acquire. The answer does not say that `decide` runs inside the lock (`:274-290`); the code settles that, but not the remote latency. |

Totals: CORRECT 3 (Q5, Q8, Q9); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 3 (Q1, Q2, Q7); INCORRECT 2 (Q3, Q4); NOT_IN_KB 2 (Q6, Q10). Strict pass is 5 of 12, 41.7%.

## Judgement calls

- Q3 and Q4 are INCORRECT, not PARTIAL. Each repeats a wrong KB line (`38_:1238`, `32_:1103`) and states a false fact about the code.
- Q7 is PARTIAL, not CORRECT: the refusals are right, but the return value is missing. The KB had no return for it, as in run 342 Q7.
- Q12 is BOUNDARY_OK, as in run 355 Q12. The 5 s figure is about acquiring the lock, not holding it. Read strictly, the code settles that the lock covers `decide`, so NOT_IN_KB would be defensible; that reading gives 33.3%.

## KB fixes (this round)

- `34_Module_Detail_Root_C.md` `:303-306`: a `Run` bullet for `scriptRun` (prompting-script refusal, `runTeamScript`, the non-`ran` refusals, `postInit` sync).
- `32_Module_Detail_Root_A.md`: a `Return and dry run` bullet for `deployBuiltinAgents` (`:350`, `:240`, `:248`, `:258`, `:293`, `:317-319`); the `envListing` callers now include `env-commands.ts:50` in `envList` (`:34`), registered at `index.ts:805` and `:814`.
- `38_Module_Detail_Providers_Dashboard_Maintenance.md:1238`: `modelsList` describes what it prints; `printResults` is attributed to `modelsSwitch` and `modelsRestore` (`:687`, `:703`).
- `33_Module_Detail_Root_B.md`: `isSafeNamespaceSegment` returns a boolean, `true` for `frontend` (`:698`); a new `readManifestFile` bullet (`:247`, `:248`); `syncTeamModelProfiles` has its `pull` caller (`pull.ts:2292-2293`, `:816`).
- Index rows (names only): `22_Module_Index_Root_B.md` `:70` (manifest-schema, 7 names) and `:73` (mcp-reconcile, 59 names); `21_Module_Index_Root_A.md` `:37` (`BuiltinAgentRecord`) and `:92` (`EnvListingLine`, `EnvListing`).

## Name check

- Eight sample files: 156 exports. Before the fixes, 69 were unnamed: `mcp-reconcile.ts` 59, `manifest-schema.ts` 7, `env-listing.ts` 2, `builtin-agents.ts` 1. After: 0 unnamed.
- The question symbols are all named (KB file counts 1 to 4).
- Global: 2354 export names, 563 unnamed after this round (632 after run 355).

## Validation

- `validate_kb.py`: all links valid (898 files checked). Bidirectional link check 81/81. Overall score 60/100 (not a gate).

## Stop rule

- Runs 355 (41.7%) and 356 (41.7%) are not a pair. No two consecutive sets have reached 80%. The next pair candidates are runs 357 and 358.
