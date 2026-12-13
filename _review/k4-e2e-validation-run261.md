# K4 end-to-end validation, run 261

Purpose: a fresh confirmation round after run 260.

Method: the candidate files were chosen by a fixed seed (`random.seed(261)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. `src/bin.ts` has no export, so its question is about its top-level behaviour. The questions were written first, in `_review/k4-questions-run261.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 610); 22_Module_Index_Root_B.md (line 69) | `pullLatest` is in `manifest-edit.ts`. It pulls the team repo under a spinner, and a detached-repo error is rethrown while other pull failures are a warning. | `pullLatest` (`src/manifest-edit.ts:9-17`). | CORRECT |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 71) | `DeepEnrich` is in `deep-enrich.ts`. It is the steps of the default codebase deep-enrich workflow (plan, write, graph, finish, publish) over component and architecture docs. | `DeepEnrich` (`src/deep-enrich.ts:1337`) is the object of those six steps. | CORRECT |
| 3 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 225) | `BRIDGED_TEAM_HOOK_EVENTS` lists the five events a bridge runs team hooks on: SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop. | `BRIDGED_TEAM_HOOK_EVENTS` (`src/bridged-team-hooks.ts:82`) holds those five names. | CORRECT |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (lines 381, 384); 23_Module_Index_Root_C.md (line 61) | `aggregateDailySessions` folds dashboard events into one cumulative snapshot per session. | `aggregateDailySessions` (`src/session-trends.ts:63-66`). | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 231); 67_Deep_Branches_Round23.md (line 58) | `runBridgedTeamHooks` is called from the `--team-hooks` command in `index.ts` (line 1504) and from the agy branch of `hook-dispatch-cli.ts` (line 691). | Callers: `src/index.ts:1504` and `src/hook-dispatch-cli.ts:692` (the import is at line 691). | CORRECT (the KB's line 691 is the import line of the same call) |
| 6 | 2 (call relationships) | 09_Sessions_and_Scoring_Design.md (line 28) | `score-commands.ts` starts a `teamai-score` run per subject. The KB names only that run and does not name the other caller. | Callers in other modules: `src/score-commands.ts:319` (`teamai-score`) and `:351` (the try-scorer run). Both are in `score-commands.ts`, but the KB names only the first. | PARTIAL (the KB names one of two `startWorkflow` calls in the module) |
| 7 | 3 (allowed or refused) | 23_Module_Index_Root_C.md (line 96) | The KB says `workflow-commands.ts` implements `workflow start` and the shortcut that starts a feature's default workflow on the configured driver. It does not say whether the file launches an AI tool itself. | `workflow-commands.ts` imports no AI launcher. It starts runs through `startWorkflow` (`:506`, `:936`, `:2124`, `:2190`), and the drivers do the launching. | NOT_IN_KB (the KB does not say the file never launches an AI tool) |
| 8 | 4 (where data is stored) | 77_Deep_Branches_Round33.md (line 74) | `bridgedTeamHookDir` returns `getTeamaiHomeDir()/team-hooks`, and a bridged tool's team hooks sit in `<tool>.json` under it. | `bridgedTeamHookDir` (`src/bridged-team-hooks.ts:96-98`) returns `path.join(getTeamaiHomeDir(), 'team-hooks')`. | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 391) | Premise corrected from the KB and source: `takeDailySession` writes nothing. It takes a run's snapshot and the amount left, and returns the run's share. | `takeDailySession` (`src/session-trends.ts:248-251`) is a pure function returning a split. Its one caller, `src/team-push.ts:350`, uses the result. | CORRECT (premise corrected from the KB and source) |
| 10 | 5 (error or failure) | 76_Deep_Branches_Round32.md (lines 100–101); 19_CLI_Behaviour_Workflows_and_Scoring.md (line 199) | `workflowRespond` reaches `respondToHitl`, which refuses the answer with an error code. The KB names the codes, including `not_waiting`, and their lines, but not which state gives which code. | `respondToHitl` (`src/workflow/run-controls.ts:217-250`): a step that already has an answer gives `repeated_response` (`:244`); a step with no HITL request gives `not_hitl` (`:246`); otherwise a step not waiting gives `not_waiting` (`:248`). The call is at `src/workflow-commands.ts:1337`. | PARTIAL (the KB names the codes and lines, but not the conditions) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai pull` timing with 500 checkouts; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 19_CLI_Behaviour_Workflows_and_Scoring.md (line 265) | Declined: the repository shows the run's done envelope, not whether the AI tool actually finished the work. | Nothing to verify in the repository: an AI tool's run outcome is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 5, 8, 9)
- PARTIAL: 2 (rows 6, 10)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Second `startWorkflow` caller in `score-commands.ts` (row 6).** The KB names the `teamai-score` run (`src/score-commands.ts:319`) but not the try-scorer run (`:351`).
- **Whether `workflow-commands.ts` launches AI tools (row 7).** The KB does not state it (`src/workflow-commands.ts`, imports and `startWorkflow` at `:506`).
- **Conditions for `not_waiting`, `repeated_response` and `not_hitl` (row 10).** The KB names the codes and lines, not the conditions (`src/workflow/run-controls.ts:244-248`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 260 (75.0%) came immediately before it, so runs 260 and 261 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 262 and 263 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 260 (see the quality report), which this run did not change.
