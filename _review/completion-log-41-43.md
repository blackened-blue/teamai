# Completion log: partial coverage in docs 41, 42, 43 (pass 2)

Source commit: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read and grep only: the repository, `~/.teamai` and the team repo were not written, and no lint, test, build or script was run. Each range below was opened with Read or `sed`/`cat -n`, unless the entry says grep-located.

Scope: the items that `completion-log-37-43.md` lists as partial for docs 41, 42 and 43, plus the callers that the doc headers named as open.

## Summary

- Doc 41 (`41_Module_Detail_Packages_Core.md`): the log-listed partials are closed. Still partial overall.
- Doc 42 (`42_Module_Detail_Tool_Packages.md`): the log-listed partials are closed. Still partial overall (see the caller lines noted below).
- Doc 43 (`43_Module_Detail_Scripts_Plugin_Website.md`): the log-listed partials are closed. Still partial overall (the "not re-read" files in section 5).

## Doc 41

Completed (read in full, facts added with Read-verified lines):
- `packages/runtime-sandbox/src/judge.ts` (`:1-350`). Added: `JUDGE_FILES`, `JudgeLaunch`, `JudgeReading`, `JudgeTool`, `linesOf`, the `ClaudeResult` and `CodexLine` schemas, the Codex reply rules, `judgeTool`, `offersSignedIn`, `inEvidenceDir`, the filter rule constants, the `judgeOf` port default, and the `FILTER_SCRIPT` rule parsing. The stale "body not read" mark on `FILTER_SCRIPT` was removed.
- `packages/runtime-sandbox/src/warm.ts` (`:1-240`). Added: `planWarm` (key, tag, refusals, `make`), `inFolder`, `folderFiles`, `scratchOf`, `WarmRemoval`.
- `packages/runtime-sandbox/src/providers/cli.ts` (`:1-146`). Added: `cliOf` (`run`, timeouts, `unstartable`, `why`), `signalled`, `definedOnly`, `mountsOf`, `unmountable`. The 64 Ki and 8000-character limits were checked against `bounded-tail.ts:9`, `:12`.
- `packages/runtime-sandbox/src/providers/native.ts` (`:1-363`). Added: `nativeProvider` (paths, `create`, `placeOf`, `launchOf`, `groupsOf`, `stop`, `reachable`, `offer`, `exec`, `destroy`), the `LAUNCH` watcher, and the helpers. Corrected: `applyTar` is in `vercel-copy.ts`, not here.
- `packages/runtime-sandbox/src/providers/vercel-copy.ts` (`:1-234`). Added: `readTar`, `fingerprintOf`, `fingerprintsOf`, `walk`, `hasRealParents`, and the full `applyTar` rules. Corrected: an added root's file is written when the archive's bytes differ from `wentIn`, not when they match.
- `packages/runtime-paseo/src/daemon/client.ts` (`:1-185`). Added: `manifestOf`, `packageDir`, `clientBeside`, `loadExport`. The `findOnPath` line is `:106-107`.
- `this-machine.ts`, `provider-commands.ts`, `host-commands.ts`: unchanged (already complete).

Still partial in doc 41 (kept as marks, listed in the header "Later revision (coverage pass 2)" paragraph):
- `packages/runtime-sandbox/src/providers/container.ts`: everything after `:221` (warm builds, sandbox create, judge filter and network, `warmImagesSaved`, `removeWarmImages`).
- `packages/runtime-sandbox/src/providers/sbx.ts`: beyond `:161`.
- `packages/runtime-sandbox/src/providers/vercel.ts`: `authOf` and the functions not traced.
- `packages/runtime-sandbox/src/sign-in.ts`: `isGivenSignIn` (`:103`), `offerSignedIn` (`:142`), `MissingCommand` (`:130`).
- `packages/runtime-sandbox/src/providers/seatbelt.ts`, `bwrap.ts`: beyond the lines cited.
- `packages/runtime-sandbox/src/attempt-socket.ts`: `askSocket` body (`:284`).
- `packages/runtime-sandbox/src/runtime.ts`: beyond `:396`. `exec.ts`: beyond `:206`. `prompt.ts`: beyond `:98`.
- `packages/runtime-sandbox/src/testing/*`: harness bodies.

## Doc 42

Completed (log-listed items):
- `packages/tool-testing/src/fake-agent.ts` (whole file read). Corrected: the cleanup is `FakeAgent.stopLeft()` (`:102-106`) and `leftFakeAgents()` (`:194-196`), not an `afterEach` of the module. Added: the engine script, the call and pid logs, `runFakeAgent` (`:174-190`), `killSame` (`:129-135`).
- `fakeAgent` importers: one non-test importer, `src/__tests__/helpers/step-runtime-e2e.ts:8`, plus the test importers listed with lines. Three testing indexes name `fakeAgent` only in comments (`tool-claude`, `tool-codex`, `tool-opencode`). `oxlint-plugin-teamai/utils.js:31` lists it in `PROCESS_STARTERS`.
- `packages/tool-testing/src/conformance.ts`: `replayed` (`:138-151`, call at `:141`), and the wiring of `describeLaunch` (`:228`), `describePlatform` (`:230-235`) and `fakeCli` (`:257`).
- Runtime that calls a family's launch profile: `packages/runtime-sandbox/src/step.ts:38-43` (`stepToolOf`) through `stepLaunchOf` (`packages/tool-definitions/src/registry.ts:36-41`, which returns `family.launch[id]?.step`).
- Caller marks closed by grep (not opened): `callLaunch` (`packages/runtime-tools/src/answer.ts:20`), `toolLauncherConformance` (test importers only), `writeIdeSession` (no caller outside the package), and `SIGN_INS` (`sign-in.ts:3`, `:57`, `:71`, `:82`).

Still partial in doc 42:
- The "grep-located" caller lines named in the doc (for example `callLaunch`'s caller at `answer.ts:20`) were not opened.
- Tool bodies outside the list above were not re-read in this pass; the doc's own Method and gap notes still apply.

## Doc 43

Completed (read in full, facts added with Read-verified lines):
- `scripts/doc-checks/workflow-docs-examples.ts` (`:1-972`). Added the checks in file order: pages, example writes, pull and dry-run, `--inputs` starts, the advanced page, `driveExample`, CI and link checks, scorer and benchmark pages, runtimes and definitions, sandbox profiles, shipped definitions, and run and attempt ids.
- `scripts/verify/ledger.ts` (`:1-830`). Added the sections (a) to (e), the `uninstallChanges` excuse list, `ledgerRules`, `PROGRAMS_STATE`, `TOOL_LEFTOVERS`, `TEAMAI_LEFTOVERS`, `repositoryView`, `withoutEmptyTable`, `unobservedEntries`, and the `ledgerPlaces` order.
- `scripts/verify/leftovers.ts` (`:1-428`). Added the ties and attribution, `worldTier`, the `Finding`, `Observed`, `CleanupRule` types, `scanRecords`, `otherWorlds`, `rowsFor`, `contextOf`, `leftoversSection`, `linesOf`, `probeHere`.
- `scripts/verify/observer.ts` (`:1-438`). Added the attempt names, the environment-read script, declared credentials, `bwrapSteps`, the look and stop logic.
- `scripts/verify/world.ts` (`:1-755`). Added `worldFiles`, `gitconfigText`, `runtimeHostCommands`, `hostCommand`, `runProbe`, `linkHostCommands`, the lock functions, `loadWorld` checks, `liveWorlds`, `memberProgramOf`, `recordWriters`, `writeCommandLog`, `runInWorld`.
- `scripts/verify/leftovers/sbx.ts` (`:1-126`) and `scripts/verify/leftovers/remote.ts` (`:1-10`).
- `scripts/mock-teamai-server.mjs` (`:1-123`). Corrected: the file writes nothing to disk; `/download` needs no auth; the 404, 500 and listen lines are cited.
- `website/styles.css` lines 41-103. Added: the `.cases-section` light island (`:78`, `:79`).

Still partial in doc 43 (listed in section 5 of the doc):
- Not re-read in this pass: `scripts/doc-checks/anchors.ts`, `readme-matrix.ts`, `skill-content.ts`, `skill-commands-exist.ts`; `scripts/tool-support.ts` beyond its first 60 lines; `scripts/model-routes-e2e.mjs` beyond its first 60 lines; `scripts/codemods/1304-move-drivers.mjs` beyond the cited ranges.
- `scripts/verify/instances.ts`, `members.ts`, `doctor.ts`, `help.ts`, `target.ts` (beyond `runOn` 114-153), and `agent-wait-budget.ts` (most of `measureAgentWait`, `compareAgentWait`, `fileSystemCalls`, `otherProcesses`).
- `scripts/verify/leftovers/containers.ts`, `places.ts`, `processes.ts`: headers and exports only.
- `oxlint-plugin-teamai/imports.js` (lines 1-86, 150-249), `fs-calls.js` bodies, `anti-slop/shared/dictionary-types.ts` (helpers `:50-318`, `:373-480`), `padding-line-between-statements.ts` (929 lines), `padding-line-ast.ts`, `padding-line-options.d.ts`, and `no-known-value-widening.ts` lines 1-264.
