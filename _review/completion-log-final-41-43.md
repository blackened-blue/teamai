# Completion log: final pass on docs 41, 42, 43 (pass 3)

Source commit: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read and grep only: the repository, `~/.teamai` and the team repo were not written. No lint, test, build or script was run. Every citation added in this pass was opened with Read, `cat -n` or `sed -n`.

## Doc 41 (Packages Core)

Completed (read in full, facts added with file:line):
- `packages/runtime-sandbox/src/providers/container.ts` `:1-672`: constants, labels, filter and network helpers, `makeWarm`, `baseOf`, `warmImageFor`, `createdFrom`, `destroy`, `find`, `offer`, `owned`, `create`, judges, `client`, `exec`, `stop`, `removeWarmImages`, `warmImagesSaved`. The stale duplicate JSDoc at `:332-336` is noted.
- `packages/runtime-sandbox/src/providers/sbx.ts` `:1-547`: templates and sign-in constants, parsers, `probeTools`, `linkSignIns`, `makeWarm`, `warmFrom`, `storedLogins`, `reachable`, `offer`, `reachesHost`, `owned`, `create`, `exec`, `stop`, `removeWarmTemplates`.
- `packages/runtime-sandbox/src/sign-in.ts` `:1-202`: `isGivenSignIn`, `offerSignedIn`, the `MissingCommand` and `UnusedGateways` types.
- `packages/runtime-sandbox/src/providers/vercel.ts` `authOf` `:77-123`, with the `signedIn` note.
- `packages/runtime-sandbox/src/attempt-socket.ts` `askSocket` `:284-318`.
- `packages/runtime-sandbox/src/runtime.ts` `:370-591`: `close`, `init`, `readyOfPlace`, handler dispatch.
- `packages/runtime-sandbox/src/exec.ts` `:200-497`: `accept`, `exec`, `stopOf`, `cancel`, `cancelGuarded`, `guarded`, the returned object.
- `packages/runtime-sandbox/src/prompt.ts` `:95-214`: `judgePrompt` outcomes.
- `packages/runtime-sandbox/src/providers/seatbelt.ts` (whole file) and `bwrap.ts` (whole file): `profileOf`, `anchoredOf`, `developerPaths`, `argsOf`, the install-command table.
- `packages/runtime-sandbox/src/testing/`: `harness.ts` (whole file), `native-harness.ts` `:1-100`, `process-provider.ts`, `this-machine.ts`, `vercel-fake-sdk.ts` (`:1-30`, `:129-270`), `leaks.ts` `:1-100`.
- Header: a "Later revision (coverage pass 3)" paragraph replaces the old list of open marks.

Still open in doc 41:
- `testing/leaks.ts` `:101-131` (`closeLeftovers` body).
- `testing/vercel-fake-sdk.ts` `Command` and `Snapshot` classes `:69-128`.
- `testing/native-harness.ts` `:100-152` (`placeIn`, `openPlace`, `exec`, `startOn`).
- Callers marked grep-located: `HOST_COMMANDS` and `PASEO_COMMAND` in paseo `daemon/client.ts`, and the test-file callers in the testing section.

## Doc 42 (Tool Packages)

Completed:
- Grep-located caller lines opened and Read-verified: `packages/runtime-tools/src/answer.ts:20` (`callLaunch`, which passes `spawnHeadless` as `start`), `packages/runtime-tools/src/headless.ts:39` (`runHeadless` inside `runTool`), `packages/runtime-sandbox/src/sign-in.ts:57`, `:71`, `:82` (`SIGN_INS` entries), and `packages/tool-definitions/src/registry.ts:30` (`SIGN_INS`).
- Header Method paragraph states the pass 3 caller closures.

Still open in doc 42:
- The tool package bodies were not re-read in this pass. The large packages (`tool-claude`, `tool-codex`, `tool-opencode`, `tool-core/src/launch.ts`, `tool-core/src/reply.ts`, and the rest of the 21 packages) are still covered by the exports and states cited from `grep -n` and `sed -n` output, as the Method says. The list of such bodies was not enumerated, so "marked tool bodies not in the list" is not fully closed.
- Other callers still marked grep-located, if any, were not opened.

## Doc 43 (Scripts, Plugin, Website)

Completed (read with Read or `cat -n`, facts added with file:line):
- `scripts/verify/doctor.ts` (whole file): `probeHostCommand`, `PROVIDER_READINESS`, `priceOf`, `cheapestListed`, `CHEAPEST_MODEL`, `sbxNotSignedIn`, `sbxInWorld`, `askSbxIn`, `doctorDrivers`.
- `scripts/verify/instances.ts` (whole file): `toolInstancesIn`, `installConfigs`, `installInstances`, `recordInstallInstances`, `recordedInstallInstances`, `judgedInstances`.
- `scripts/verify/members.ts` (whole file): `parseMachine`, `setupBaseline`, `ensureOrigin`, `machineImage`, `removeMachines`, `startMachine`, `addMember`.
- `scripts/verify/help.ts` (whole file): `helpFor` and the topic strings.
- `scripts/verify/target.ts` (whole file): `parseTarget`, `placeOf`, `containerCommand`, `commandOf`, `runOn`, `watchSandboxes`, `captureOn`, `machinesOf`, `hostInstalls`.
- `scripts/verify/leftovers/containers.ts`, `places.ts`, `processes.ts` (whole files).
- `scripts/agent-wait-budget.ts`: `measure` `:389-485`, `waitForBackground`, `gitProcesses`, `subcommand`, `fileSystemCalls`, `otherProcesses`, `measureAgentWait` `:508-600`, `compareAgentWait` `:795-849`.
- `scripts/doc-checks/anchors.ts`, `readme-matrix.ts`, `skill-content.ts`, `skill-commands-exist.ts` (whole files).
- `oxlint-plugin-teamai/imports.js` `:1-86` and `:150-249`.
- `oxlint-plugin-teamai/fs-calls.js` (whole file).
- `oxlint-plugin-teamai/anti-slop/shared/type-alias-resolution.ts` (whole file).
- `oxlint-plugin-teamai/anti-slop/shared/dictionary-types.ts` `:50-318`.
- `oxlint-plugin-teamai/anti-slop/vendor/eslint-stylistic/padding-line-ast.ts` (whole file); `padding-line-between-statements.ts` `:1-60`.
- `oxlint-plugin-teamai/anti-slop/rules/no-known-value-widening.ts` `:1-264`.
- Header: a "Coverage pass 3" paragraph, the agent-wait-budget heading, and section 5 gaps are updated.

Still open in doc 43 (also listed in its section 5):
- `scripts/tool-support.ts` beyond line 60; `scripts/model-routes-e2e.mjs` beyond line 60; `scripts/codemods/1304-move-drivers.mjs` beyond the cited ranges.
- `scripts/agent-wait-budget.ts` `measureAgentWait` `:600-695`, `cleanupWorld` `:696-704`, `checkInvariants` `:705-787`.
- `oxlint-plugin-teamai/imports.js` `:87-149` (`importVisitors`, `sourceImport` bodies; not re-read in pass 3).
- `oxlint-plugin-teamai/anti-slop/shared/dictionary-types.ts` `:1-49`, `:319-372`, `:373-480`, `:481-515` (`isKnownEvidenceExpression` at `:493`).
- `oxlint-plugin-teamai/anti-slop/vendor/eslint-stylistic/padding-line-between-statements.ts` `:61-929` (the matcher and `createPaddingLineRule`).
- `padding-line-options.d.ts` (87 lines, not read).
- `oxlint-plugin-teamai/anti-slop/rules/no-known-value-widening.ts` `:265-417` (visitors, cited by line).
- Items noted in earlier passes that this pass did not touch, such as the `[not verified]` marks on the workflow and scorer pages in section 3.

## Summary

- Doc 41: sandbox provider and runtime bodies closed; testing helper gaps listed above.
- Doc 42: caller marks closed; tool package bodies still open.
- Doc 43: verify, doc-check and lint files named in the task closed; the vendored padding-line matcher, the dictionary helpers and the agent-wait `measureAgentWait` tail stay open.
