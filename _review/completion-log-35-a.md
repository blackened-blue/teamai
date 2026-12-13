
# Completion log 35-a: doc 35, first half of the partial files

Commit read: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read and grep only. No repository file, `~/.teamai` or team repo was written. The doc edited is `35_Module_Detail_Workflow_Core.md`; its header note and 21 section edits were applied by a script that asserted each old text matched once.

Order and scope: `completion-log-32-36.md` names 30 files for doc 35 (the "Resolved inside partial sections" list, then "Still partial"). The log's own total says 32; the 2 unnamed files are not identified here. The first 15 of the 30 were taken, in the log's order: records, expression, describe, confined-place, workspace, child-brief, journal, session-host-profiles, skill-driver, step-state, run-location, confined-launch, fan-out, handoff, lease-wire.

## Completed (13 of 15)

| File | Ranges read and added |
|---|---|
| records.ts | `runRecordStates` 400-406; callers `records.ts:396`, `src/dashboard/workflow-runs.ts:366, 504` |
| expression.ts | callers `self-improvement.ts:52`, `parse.ts` 450, 538, 941, 961, 1486, 1521, 2161, `whole-workflow.ts:155`, `engine.ts` 780, 864, 882, 891, `template.ts` 123, 388 |
| describe.ts | callers `protocol.ts` 664, 855, 869, `workflow-published-runs.ts:172`, `engine.ts:1906`, `describe.ts:66`; `skill-driver.ts:526` |
| confined-place.ts | `checkConfinedDir` 125-151 (`confined.json` read at 133-135); callers: only `decideConfined` (199); `confined-step.ts` calls neither; request at `engine.ts:1952-1953` |
| workspace.ts | `branchName` 103-112 (format `teamai/<run>/<steps>/p<pass>`); callers `deliveryProblem`: `admission.ts:93`, `protocol.ts:668`; `planWorkspace`: `engine.ts` 1813, 2609, 2661, 2754, 3288, 3582, `workspace.ts:1412` |
| drivers/skill/child-brief.ts | `attemptResultPath` `store.ts:186-187`; `attemptOutDir` 140-141; `attemptDir` 122-123; `ATTEMPT_RESULT_FILE` 179; brief text `child-brief.ts:116`; caller `tick.ts:725` |
| drivers/skill/journal.ts | lock 168-188, `busy` branch 186-188 |
| drivers/skill/session-host-profiles.ts | `sessionOffers` 102-108; `sessionToolJudge` 112-116; `confinedToolLevel` `confined-launch.ts` 74-87 (home-gone 81); callers `tick.ts:593`, `tick.ts:420`, `skill-driver.ts:526` |
| drivers/skill/skill-driver.ts | `parseInputsFlag` 309-317; `NOBODY_ANSWERS` 327; `hitlOf` 334-338; `parseSkillResume` 344; `parseSkillCall` 371-458 (379, 386-388, 426, 434, 450, 452) |
| run-location.ts | callers of `partitionConfig` (only `run-location.ts:74`); `existingCheckout` callers `run-location.ts:74, 90`, `run-controls.ts:795`, `runtimes/cancelled.ts:89, 494` |
| fan-out.ts | `itemLimit` 142-152; callers in `engine.ts` (996, 1061, 1084, 1107, 1108, 1117, 1197, 1209-1217, 1260, 1589, 1970), `run-controls.ts` (336, 560-595), `limits.ts` (33, 199), `workspace.ts` (630-743), `scope.ts:280` |
| handoff.ts | `publishRun` caller `src/workflow-commands.ts:1437` (inside `whileNoDriverHere`); `takeOver` call `handoff.ts:1420`; `handedRun` 1430-1441 |
| lease-wire.ts | `readLease` `engine-replies.ts` 14-18; `LocalLeaseSchema` `local-driver.ts` 275-276, use 1442, refusal 1453; callers `protocol.ts` 548, 556, 912, 941, `engine-replies.ts:17`, `local-driver.ts:275` |

Corrections made to the doc in this pass:
- `confined-launch.ts`: the doc said `confinedOffers` was called by `session-host-profiles.ts` through `sessionOffers`. It is not. Its callers are `local-driver.ts:722` and `src/scorers/judges-here.ts:46`. The `login_held`/`login_missing` codes come from the Codex login hold (`:177`), not from `runConfined` itself.
- `lease-wire.ts`: the doc cited `engine-replies.ts:90` as the lease schema use. Line 90 is the `NextDataSchema` check. The lease parse is `readLease` at `engine-replies.ts:16-18`. The local driver's refusal is `local-driver.ts:1453`.
- `handoff.ts`: the log named a "workspace file 1437". `handoff.ts:1437` is `pinned.folder = definitions.folder.sourceHash`. The 1437 hit for `publishRun` is `src/workflow-commands.ts:1437`.
- `workspace.ts`: the doc called the `branchName` format `<step>/<pass>`. The code joins step segments and appends `/p<pass>` (`workspace.ts:103-112`).
- `skill-driver.ts`: the doc's description of `parseSkillResume` was not read; now it is (344).

## Still partial (2 of 15)

- `step-state.ts`: callers now listed (`limits.ts:199`, `records.ts:264`, `scope.ts:305`, `run-controls.ts:265, 661, 927`, `handoff.ts:1420`, `loop.ts:223-242, 231, 275`, `judge-work.ts:33`). Still unread: the call lines in `src/workflow/engine.ts` for the names it imports (`release`, `skip` and others, `engine.ts:38-40`), and call lines in the other importers (36 non-test files import the module in total).
- `confined-launch.ts`: callers complete (`confined-step.ts:150`, `local-driver.ts:722`, `judges-here.ts:46`). Still unread: the launcher package `@teamai/runtime-tools/confined`, which owns the files a confined run writes under the attempt directory passed as `group` (`confined-step.ts:150-152`); and whether `holdLoginFrom` (`runtimes/login.ts:471`) takes the release lock named at `login.ts:340`.

## Not started (second half, untouched by this pass)

In the log's order, the second half is the next 15 named files: loop, output, parse-context, parse-hitl, parse-roles, parse, protocol, reads, requirements, scope, store, template, whole-workflow, preflight, transitions. They keep the notes that `completion-log-32-36.md` gives. The 2 files the log does not name are also not identified here.
