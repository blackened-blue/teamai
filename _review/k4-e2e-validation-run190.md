# K4 end-to-end validation, run 190

Method: questions in `_review/k4-questions-run190.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (self-mode bootstrap, known agents, launch order, Kiro hooks, agy hook I/O, project tool roots, Pi extension) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 35); 32_Module_Detail_Root_A.md (lines 204–216) | `src/bootstrap.ts`. The KB names `previewSelfBootstrap` in the index but does not describe how the preview differs from `bootstrapSelfMode`. | `previewSelfBootstrap` (`src/bootstrap.ts:229`) finds a pending bootstrap and plans it with dry-run flags, and returns the planned config. `bootstrapSelfMode` (`:253`) performs the writes. | PARTIAL (module right; preview behaviour not recorded) |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`known-agents.ts`, lines 500–502) | `seedSelfModeToolDirs` seeds each enabled agent's tool folder. Non-self project scope also seeds the HOME hook root when it differs from the base dir. An explicitly disabled agent is never seeded. | `src/known-agents.ts:187-206`: the function uses the self-mode check, the base dir, the scoped tool paths and the install, and seeds per enabled agent. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`launch-registry.ts`, lines 514–519) | `LAUNCH_ORDER` is the priority list of launchable tools, in the order an AI call takes the first one on PATH. `executablesOf` returns `[tool]` for a tool outside the list, and the adapter's candidates otherwise. | `LAUNCH_ORDER` is declared with that order (`src/launch-registry.ts:39-45`); `executablesOf` returns `[tool]` for tools outside it (`:70-73`). | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`kiro-hooks.ts`, lines 490–493) | `teamai-team.json` under `hookAdapterDir('kiro-hooks')` is the team-hook bridge file. | `kiroTeamHookFile` returns `path.join(hookAdapterDir('kiro-hooks'), 'teamai-team.json')` (`src/kiro-hooks.ts:34-36`). | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (`agy-hook-io.ts`, lines 139–150) | Not in the KB. The KB lists the callers of `agyHookPayload` and `agyToolsFor`, but not of `agyHookReply`. | `agyHookReply` (`src/agy-hook-io.ts:152`) is called from `src/hook-dispatch-cli.ts:695`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (`project-agent-root.ts`, line 440 in the init note); 17_CLI_Behaviour_Sync_and_Setup.md (line 221) | `init.ts` calls `createProjectToolRoots` after the config is saved (`src/init.ts:2985`). | `init.ts:2985` is the call the KB cites. `src/hook-handlers.ts:230` also calls `createProjectToolRoots` in `prepareCheckout`; the KB does not list that caller. | PARTIAL (init caller right; the hook-handler caller is not listed) |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (`kiro-hooks.ts`, line 490–493 region) | No. `reconcileKiroTeamHooks` throws when the team-hook file exists and teamai does not own it, and asks the member to move it aside. | `src/kiro-hooks.ts:68-69`: throws `… is not owned by teamai; move it aside …` when the file exists and `ownsKiroTeamHooks` is false. | CORRECT |
| 8 | 4 (where data is stored) | 22_Module_Index_Root_B.md (line 91); 33_Module_Detail_Root_B.md (`pi-hooks.ts`, lines 751–756) | No project file. Pi gets one global extension under `hookAdapterDir('pi-extension')`, named `teamai-hooks.ts`. Project copies are legacy and are only cleaned up. | `PI_HOOK_FILE = 'teamai-hooks.ts'` (`src/pi-hooks.ts:33`). `injectPiHooks` writes under `hookAdapterDir('pi-extension')` (`:269-278`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (`pi-hooks.ts`, line 753) | `resolvePiProjectExtensionsDir` returns `<baseDir>/.pi/extensions`, the legacy project directory. The KB does not say whether it creates the directory. | `resolvePiProjectExtensionsDir` returns `path.join(baseDir, '.pi', 'extensions')` (`src/pi-hooks.ts:38-40`) and creates nothing; its callers were not traced. | PARTIAL (path right; whether it creates the folder not recorded) |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md (`bootstrap.ts`, lines 204–216) | Not in the KB. The KB says `readSelfModeMarker` returns `null` for falsy content, not what `previewSelfBootstrap` does on a read error. | The read-error path of `previewSelfBootstrap` was not traced in this run. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai bootstrap` with ten agents. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | README.md (cognitive boundary: runtime behaviour not verified by running the CLI) | Declined: the repository shows that teamai writes the team hook file for Kiro, not that Kiro loads it. | Nothing to verify: Kiro's own loading is outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 2, 3, 4, 7, 8)
- PARTIAL: 3 (rows 1, 6, 9)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 5, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **Preview versus bootstrap (row 1).** The KB does not describe `previewSelfBootstrap` (`src/bootstrap.ts:229`).
- **`createProjectToolRoots` callers (row 6).** The KB lists only `init.ts`; `src/hook-handlers.ts:230` also calls it.
- **`agyHookReply` callers (row 5).** The KB does not list its caller, `src/hook-dispatch-cli.ts:695`.
- **Pi project directory creation (row 9).** The KB does not say whether a caller of `resolvePiProjectExtensionsDir` creates the folder.
- **Bootstrap marker read error (row 10).** The KB does not describe `previewSelfBootstrap` on a read error.

## Stop rule

Run 190 scored 58.3%. It does not add a set at or above 80%.
