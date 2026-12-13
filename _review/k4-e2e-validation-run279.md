# K4 end-to-end validation, run 279

Purpose: a fresh confirmation round after run 278 (58.3%). Runs 278 and 279 are not a pair. Run 279 starts a new pair candidate only if run 280 is also at or above 80%.

Method: the candidate files were chosen by a fixed seed (`random.seed(279)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run279.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method. Questions were drawn from seven of the eight chosen files; `src/import-local.ts` contributed none.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 04_Tool_Adapters_Design.md (line 112) | `launchAdapterOf` returns the launch adapter for a tool, typed by the tool id. | `launchAdapterOf` (`src/launch-registry.ts:54-56`) returns `LAUNCH_ADAPTERS[launchAdapterIdOf(tool)]`. | CORRECT |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 40); 49_Deep_Branches_Round5.md (line 120) | `pruneLegacyBuiltinSkills` removes the legacy built-in skills, by name, from a tool's skills folder. | `pruneLegacyBuiltinSkills` (`src/builtin-skills.ts:124-127`) takes the skills folder and a set of names, defaulting to `LEGACY_BUILTIN_SKILL_NAMES`. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 765) | `resolveOpenclawConfigPath` returns the `OPENCLAW_CONFIG_PATH` override when it is set, and otherwise `<state dir>/openclaw.json`. | `resolveOpenclawConfigPath` (`src/openclaw-home.ts:49-55`). | CORRECT |
| 4 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 49) | The KB names `coAuthorLocalSettingsFiles` in the module row, but does not say what it lists. | `coAuthorLocalSettingsFiles` (`src/coauthor-reconcile.ts:501-507`) lists the project's local settings files that hold the co-author setting, or cannot be read. | NOT_IN_KB |
| 5 | 2 (call relationships) | 02_Default_Resources_Design.md (line 138) | `deployBuiltinSkills` is called from `pull.ts`, `init.ts` and `recall-toggle.ts`. | Callers: `src/pull.ts:2413`, `:3087`, `src/init.ts:3024`, `src/recall-toggle.ts:136`. The KB gives `pull.ts:3086` (one line off); the modules are all correct. | CORRECT (module set complete; one KB line number is off by one) |
| 6 | 2 (call relationships) | 43_Module_Detail_Scripts_Plugin_Website.md (line 885) | The KB mentions `launchAdapterIdOf` only in the lint plugin's own resolver section, not as a call from a `src` module. | Callers in `src`: `src/workflow/confined-launch.ts:50`, `src/workflow/step-model.ts:107`, `src/workflow/runtimes/tool-caller.ts:197`, `src/workflow/runtimes/sources.ts:42`, `src/workflow/steps/prompt.ts` (several). None of these is in the KB. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 10_Hooks_Design.md (line 204); 07_Resource_Sync_Design.md (line 141) | `uninstall` removes only teamai's hook entries, found with `hasTeamaiHooks`, and uses the ledger to decide which copies to remove. The KB does not say how it treats a tool config it did not write. | `uninstall.ts` checks `hasTeamaiHooks` before it removes hooks (`src/uninstall.ts:570`, `:732-742`, `:789`, `:1407`). | PARTIAL (the teamai-entry rule and the ledger are named; the treatment of a config teamai did not write is not) |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 763) | `resolveOpenclawStateDir` returns `toolHome('openclaw')`, the recorded or environment home for OpenClaw. | `resolveOpenclawStateDir` (`src/openclaw-home.ts:33-35`). | CORRECT |
| 9 | 4 (where data is stored) | 22_Module_Index_Root_B.md (line 46); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 362) | `ImportFromMr` keeps the drafted learning and publishes the accepted ones. With `--output`, it writes `learning.md` under the given path instead. The KB does not say where a published learning is stored. | `ImportFromMr` (`src/import-from-mr.ts:441`); `--output` writes at `:215-231`. The publish target was not traced. | PARTIAL (the output path is stated; the publish destination is not) |
| 10 | 5 (error or failure) | Searched the KB for `executablesOf` with a missing executable; the KB gives only the non-launch tool case. | The KB does not say what `executablesOf` returns for an adapter with no executable. | `executablesOf` (`src/launch-registry.ts:69-75`) returns `[executableOf(launched), ...installs]`, with `installs` optional. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai uninstall` timing with 20 tools; none. | Declined: the KB records no duration for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 765) | Declined: the KB and the repository show the OpenClaw config path the plugin reads, not that OpenClaw loaded the plugin. | Nothing to verify in the repository: loading by a running tool is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 1, 2, 3, 5, 8)
- PARTIAL: 2 (rows 7, 9)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 4, 6, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3%.

## KB gaps

- **What `coAuthorLocalSettingsFiles` lists (row 4).** The KB names the function in the module row only (`src/coauthor-reconcile.ts:501-507`).
- **Callers of `launchAdapterIdOf` in `src` (row 6).** None named (`src/workflow/confined-launch.ts:50`, `src/workflow/step-model.ts:107`, `src/workflow/runtimes/tool-caller.ts:197`, `src/workflow/runtimes/sources.ts:42`, `src/workflow/steps/prompt.ts`).
- **Treatment of a tool config teamai did not write by `uninstall` (row 7).** Not in the KB (`src/uninstall.ts:570`, `:732-742`).
- **Publish destination of an MR learning (row 9).** Not in the KB (`src/import-from-mr.ts:441`).
- **Empty-executable result of `executablesOf` (row 10).** Not in the KB (`src/launch-registry.ts:69-75`).
- **Line number (row 5, minor).** The KB gives `src/pull.ts:3086` for `deployBuiltinSkills`; the call is at `:3087`.

## Stop rule

This run is valid. It scored 58.3%, below 80%. Run 278 (58.3%) came immediately before it, so runs 278 and 279 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 280 and 281 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 278 (see the quality report), which this run did not change.
