# Completion log 35-b: doc 35, second half of the partial files

Commit read: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read and grep only. No repository file, `~/.teamai` or team repo was written. The first half is in `completion-log-35-a.md` and was not edited here.

The second half is the 15 files the log names after loop.ts: loop, output, parse-context, parse-hitl, parse-roles, parse, protocol, reads, requirements, scope, store, template, whole-workflow, preflight, transitions. All 15 had their open notes resolved. Every caller and range below was checked with Read, except where marked "grep only" or "not read".

Two corrections to earlier text, made in this pass:
- `HOST_BACKGROUND` (transitions.ts:276) was said to be read by preflight.ts and the skill driver. grep finds one use, `transitions.ts:437`, inside `describeRow`.
- output.ts said `admission.ts` used `outputMismatch`. admission.ts uses `BundleSchema` (admission.ts:72). `outputMismatch` is used by parse.ts:1639, engine.ts:1449, engine.ts:3627, runtimes/host.ts:38.

Also: `whole-workflow.ts` `wholeFit` calls `DefaultWorkflows.isShipped` (whole-workflow.ts:51), which runs `fs.existsSync` on the shipped workflow folder (default-workflows.ts:94-100). This is the only file access the section records for that module.

Count note: the log's totals say 32 partial files for doc 35, but the lists name 30 (15 per half). The two missing entries are not identifiable from the log.

## loop.ts: completed

- Ranges read: 1-426 (whole file).
- Callers added (Read): judge-work.ts 29-31, 53-55; engine.ts 1315-1316, 1394-1395, 1412-1413; fan-out.ts 29-30; scorers/scoring-evidence.ts 42-43; dashboard/workflow-runs.ts 531-532; session-flow/session-publish.ts 213-216; workspace.ts 570-571; limits.ts 219-220; run-controls.ts 685-686; scope.ts 296-298, 324-325; protocol.ts 791.
- Grep only: scorers/scoring-evidence.ts:60, scorers/scoring-stages.ts:41, engine.ts:1021.
- Unread: none in the file.

## output.ts: completed

- Ranges read: 1-120 (whole file).
- Callers added: parse.ts 1637-1639; engine.ts 1446-1450, 3625-3628; runtimes/host.ts 36-38; drivers/skill/child-brief.ts 70-72; steps/prompt.ts 516-518; admission.ts 70-72 (BundleSchema); lease-wire.ts 45-47 (OutputSchemaSchema). Grep only: runtimes/host.ts:30 (expectedOutput).
- Unread: none.

## parse-context.ts: completed

- Ranges read: 1-179 (whole file).
- Callers added: benchmark/suite.ts 741-743 (locate); workflow/cache.ts 711-713 (valueNode, locate); parse.ts 12-14 and reads.ts 5-7 (imports).
- Unread: none.

## parse-hitl.ts: completed

- Ranges read: 1-69 (whole file).
- Callers added: parse.ts 583-588 (approve and choose).
- Unread: none.

## parse-roles.ts: completed

- Ranges read: 1-463 (whole file).
- Caller added: parse.ts 365-368.
- Unread: none.

## parse.ts: open notes resolved; body partly read

- Ranges read: 1-820 (entry points, the body loop and its step checks), 1160-1173, 1300-1315, 1384-1424, 1637-1639, 1850-1851, 2283-2410.
- Callers added: default-workflows.ts 58-68 (parseWorkflow, resolveFolderFiles); review-branch.ts 1424-1426 and 1434-1436 (parseWorkflow; INVOKE_ALIAS_SINCE and STEP_ROLE_SINCE); benchmark/arm-workflow.ts 173-174; admission.ts 154-156 (with files); admission.ts:124 grep only; cache.ts 473-474, 669-670, 1170-1171, 1198-1199 (parseWorkflow), 1182-1183, 1351-1352 (promptFileDiagnostics), 1261-1263 (resolveFolderFiles), 1328-1331 (stepField); engine.ts 3504-3507, 3634-3637 (workflowField).
- Unread (remaining): parse.ts 821-1159, 1174-1299, 1316-1383, 1425-1636, 1640-1849, 1852-2282. Diagnostics emitted by these ranges are not listed in the section.

## protocol.ts: completed

- Ranges read: 1-1157 (whole file).
- Callers added: score-drain.ts 285-286; hook-handlers.ts 448-449; workflow-commands.ts 201-202, 589-590, 897-898, 638-639, 1183-1184, 1203-1204, 1545-1546, 1582-1583; drivers/skill/tick.ts 433-434, 623-624; workflow-published-runs.ts 172-173, 187-190; drivers/local/local-driver.ts 296-298, 332-333, 425-426, 448-449, 455-457, 1251-1253; drivers/skill/skill-runner.ts 212-213, 506-507; index.ts 1979-1981; fleet/member.ts 951-953; drivers/skill/skill-driver.ts 529-540; drivers/skill/preflight.ts 89; conformance-interpreter.ts 682-683.
- Unread: none.

## reads.ts: completed

- Ranges read: 1-335 (whole file).
- Callers added: parse.ts 452-453, 1161-1163, 1172, 2325, 2334-2337. Grep only: parse.ts:1155.
- Unread: none.

## requirements.ts: completed

- Ranges read: 1-693 (whole file).
- Callers added: describe.ts 162-163, 214-215, 335-336; engine.ts 464-465, 1730-1731, 2426-2427, 2700-2701; fleet/member.ts 172-173, 1320-1321; workflow-published-runs.ts 305-306; parse.ts 1850-1851.
- Unread: none.

## scope.ts: completed

- Ranges read: 1-360 (whole file).
- Callers added: engine.ts 282, 332, 776, 1030, 1078-1079, 1432-1433, 1773-1774, 3332-3333; limits.ts 159-160, 348-349, 363-364; run-controls.ts 569-570, 685-686; snapshot.ts 366-367, 375-376; session-flow/session-publish.ts 213-214; scorers/score-labels.ts 299-300; scorers/score-plan.ts 241-242; benchmark/result.ts 277-278; benchmark/run-plan.ts 42-43; workflow/protocol.ts 360, 374, 384, 784; dashboard/workflow-runs.ts 464-465; handoff.ts 144-145, 158-159; fleet/owner.ts 636-637, 722-723.
- Grep only: workspace.ts:664, :714.
- Unread: none.

## store.ts: completed (open note: isRunHere callers)

- Ranges read this pass: 270-438, 500-600. Lines 1-269 were not re-read in this pass; the section keeps their earlier citations. Unread: 439-499 (the run schema area) and 601-622 (the end of `installOwner`).
- Callers added: runtimes/attempt.ts 1109-1119 (isRunHere, inside the removal lock); drivers/skill/skill-runner.ts 94-95 (withRunnerLock); contribute.ts 233-236 (appendAttemptOutcome); engine.ts 3566-3568 (readAttemptOutcomes); drivers/local/local-driver.ts 428-430, 511-513 (keepAttemptStdout, withRunLock); fleet/member.ts 321-323 and 951-954; workflow-commands.ts 1369-1371 (takeRunLock); run-controls.ts 70-72 (withCleanupLock), 389-391 and 782-784 (takeRunLock); leftovers.ts 258-260 (withCleanupLock); protocol.ts 742-744, 1039-1040 (withRunLock).
- Added to the section: `installOwner` writes `<dataHome>/workflows/owner.json`; `withRunnerLock` returns `held`; `runnerAlive` tests the lock without taking it; `readRuns` and `isRunHere` behaviour.

## template.ts: completed

- Ranges read: 1-426 (whole file).
- Callers added: workspace.ts 1343-1344; fan-out.ts 146-147; engine.ts 285-286, 342-345, 816-817, 988-989; fleet/record.ts 476-478; default-scorers.ts 83-85, 97-100; whole-workflow.ts 158, 167-168 (via the read of whole-workflow.ts).
- Unread: none.

## whole-workflow.ts: completed

- Ranges read: 1-190 (whole file); default-workflows.ts 84-100 (isShipped, :94-100).
- Callers added: engine.ts 1137-1138, 1773-1774; fleet/member.ts 1415-1416; fleet/record.ts 423-424, 522-523; drivers/local/local-driver.ts 448-449; fleet/owner.ts 27 (type, import only, not read in this pass).
- Unread: none.

## drivers/skill/preflight.ts: completed

- Ranges read: 1-496 (whole file).
- Callers added: drivers/skill/skill-driver.ts 487-488, 524-525, 529-540, 554-558, 558-562; drivers/skill/tick.ts 162-163, 412, 426-428; workflow-published-runs.ts 172-173, 187-190.
- Grep only: skill-driver.ts:567 (localPromptTool).
- Unread: none.

## drivers/skill/transitions.ts: completed (open notes: callers)

- Ranges read this pass: 208-229, 250-289, 423-485; plus the caller lines in tick.ts and skill-driver.ts listed in the section.
- Callers added: skill-driver.ts 539-541, 558-562 (preflight.ts:333 is grep only); tick.ts 162-163, 176, 277-278, 411-412, 425-428, 460-461, 569-570.
- Corrected: `HOST_BACKGROUND` is used only at transitions.ts:437.
- Unread (remaining): transitions.ts 1-207, 230-249, 290-422, 486-1418, except the rows named by earlier passes (R8 :49, R28 :54, D1 :70, J8 :143; not re-read here) and the lines cited in the section. The row table lines 36-153 and the row functions from `readiedRow` (:501) to `lockBusyRow` (:1059) were not read line by line.
