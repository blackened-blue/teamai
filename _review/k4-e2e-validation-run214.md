# K4 end-to-end validation, run 214

Purpose: a fresh confirmation round after the gap fixes for runs 198 to 213. The stop rule (two consecutive valid sets at or above 80%) was reached at runs 212 and 213. This round was run to confirm that result.

Method: the candidate files were chosen by a fixed seed (`random.seed(214)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run214.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 791); 22_Module_Index_Root_B.md (line 91) | The Pi extension file is `teamai-hooks.ts`, the name held by `PI_HOOK_FILE`. | `PI_HOOK_FILE = 'teamai-hooks.ts'` (`src/pi-hooks.ts:33`). | CORRECT |
| 2 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 49); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 392) | `ImportLearnings` scans the tools' rule files, classifies each through the AI, and writes the accepted items as learnings. | `ImportLearnings` (`src/import-local.ts:352`) exports `scanRules`, `classifyReply`, `writeLearnings`, `startRules` and the parse helpers. | CORRECT |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (lines 262–266) | `Drain` drains each scope in order, and publishes the queued run records to teamai-reports. | `Drain = { run, print, hasFailed, drainsUnattendedRun }` (`src/score-drain.ts:551`); `run` drains each scope in order (`:376-377`). | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 219–223) | `scopeGlobalGraph` throws in two cases: a per-repo graph that fails validation, and a withheld codebase with an empty graph. The KB does not say what it scopes the global graph to. | `scopeGlobalGraph` (`src/graph-aggregate.ts`) is not traced for its full purpose in this round. | PARTIAL (throw cases right; the purpose of scoping not recorded) |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 550); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 435) | `viz.ts` uses the member graphs, and the lint path (`codebase --lint`) reads them. The KB does not name `memberScopeGraphs` as the call. | `memberScopeGraphs` is called from `src/viz.ts:506` (outside its own file) and from `lintResourceGraph` in its own file (`src/lint-resource-graph.ts:296`). The lint command reaches it through `lintResourceGraph`, not directly. | PARTIAL (viz.ts right; the direct call not in the KB) |
| 6 | 2 (call relationships) | Searched the KB for `validateProjectsManifest`; not present. | Not in the KB. | `validateProjectsManifest` is exported by `src/projects.ts`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 899) | No. `removePiHooks` removes the generated extension only when it carries the TeamAI marker. | `removePiHooks` (`src/pi-hooks.ts:286-292`) returns unless `hasPiHooks` holds, which requires the TeamAI marker (`:338-342`). | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 590) | `personalToolsDir()` is `~/.teamai/tools/`. Teamai reads it and never writes it. | `personalToolsDir()` returns `<teamai home>/tools` (`src/tool-instances.ts:343-344`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 791, 795) | The legacy project directory is `<baseDir>/.pi/extensions`, used only to clean up old copies. | `resolvePiProjectExtensionsDir(baseDir)` is `<baseDir>/.pi/extensions` (`src/pi-hooks.ts:38-40`). | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (lines 262–266) | Not in the KB for a scorer failure. The KB names `hasFailed` but not what a scorer failure does. | `hasFailed` is exported (`src/score-drain.ts:551`); the outcome of a failed scorer was not traced. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for import timing; no timing for 1,000 learnings. | Declined: the KB records no time for `teamai import local`. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 791) | Declined: the repository shows the hook file is written, not that Pi loads it on the next session. | Nothing to verify in the repository: Pi's loading happens at runtime. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 1, 2, 3, 7, 8, 9)
- PARTIAL: 2 (rows 4, 5)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 6, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7%.

## KB gaps

- **`validateProjectsManifest` (row 6).** Not in the KB. The KB covers `checkProjectsManifest` and `loadProjectsManifest` only.
- **Drain on a scorer failure (row 10).** The KB names `hasFailed` but not what a failed scorer does to the drain.
- **Purpose of `scopeGlobalGraph` (row 4).** The KB lists its throws but not what it scopes.
- **Direct caller of `memberScopeGraphs` (row 5).** The KB names the lint path and `viz.ts`, but not the direct call from `viz.ts:506`.

## Stop rule

This run is valid, and it does not confirm the stop rule. It scored 66.7%, below 80%. Runs 212 and 213 remain the only consecutive valid sets at or above 80%, and this confirmation round is below that bar.
