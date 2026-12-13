# K4 end-to-end validation, run 248

Purpose: a fresh confirmation round after run 247.

Method: the candidate files were chosen by a fixed seed (`random.seed(248)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run248.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 99) | `PublishedRuns` lists the running runs published on `teamai-reports` that another install can resume. The KB says it lists, not records. | `PublishedRuns` (`src/workflow-published-runs.ts:386`) exposes `list`, `candidates`, `resumable` and `standing`. | CORRECT (premise corrected from the KB) |
| 2 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 65) | `lintResourceGraph` counts resource relations, resources without any relation, and unresolved relations, for `teamai codebase --lint`. | `lintResourceGraph` (`src/lint-resource-graph.ts`). | CORRECT |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 480); 23_Module_Index_Root_C.md (line 70) | `skillCandidates` lists the installed skills a hook event may show the agent loaded, from the prompt path or the tool call path. | `skillCandidates` (`src/skill-use.ts:331-334`). | CORRECT |
| 4 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 64) | `installSkillZip` unpacks a skill ZIP into the target skills directory. | `installSkillZip` is in `src/skill-command.ts`, which the KB describes as unpacking skill ZIPs into the skills directory. | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 562) | `memberScopeGraphs` is called by `viz.ts`, at line 506. | Call: `src/viz.ts:506`. | CORRECT |
| 6 | 2 (call relationships) | Searched the KB for callers of `ownedSkillFiles`. 15_Additional_Modules_Design.md (line 231) describes the function and names no caller. The KB names the callers of `removeOwnedFiles`, not of `ownedSkillFiles`. | The KB names no caller of `ownedSkillFiles`. | Callers: `src/builtin-skills.ts:146, 192, 244, 362`; `src/uninstall.ts:3188`; `src/resources/skills.ts:1654`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | Searched the KB for `isValidSkillName`; no passage. | The KB does not describe `isValidSkillName`. | `isValidSkillName` (`src/usage-tracker.ts:121-123`) tests `SKILL_NAME_REGEX`, which does not allow `/`. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 508); 34_Module_Detail_Root_C.md (line 821) | `appendUsageEvent` writes to `<data home>/usage.jsonl`, or to `~/.teamai/user-usage.jsonl` for user scope. | `appendUsageEvent` (`src/usage-tracker.ts:214`) writes to `getUsagePath(config)` (`:34`). | CORRECT |
| 9 | 4 (where data is stored) | Searched the KB for `buildSkillChangePathspec`; no passage. | The KB does not describe the pathspec. | `buildSkillChangePathspec` (`src/digest.ts:112-118`) returns `<subdir>/skills/*/SKILL.md`. | NOT_IN_KB |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 740); 22_Module_Index_Root_B.md (line 81) | Two active matches for one item become a conflict. | `resolveNamespacedItems` (`src/namespace-resolver.ts:184-185`) records a conflict when the first candidate has a namespace or the second has none. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai skill install` timing with a 2 GB zip; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 23_Module_Index_Root_C.md (line 70) | Declined: the repository shows how usage is recorded, not whether an event reached the dashboard. | Nothing to verify in the repository: a dashboard's display is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 5, 8, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 6, 7, 9)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `ownedSkillFiles` (row 6).** The KB names none. The callers are in `src/builtin-skills.ts`, `src/uninstall.ts` and `src/resources/skills.ts`.
- **`isValidSkillName` (row 7).** The KB does not describe it (`src/usage-tracker.ts:121-123`).
- **`buildSkillChangePathspec` (row 9).** The KB does not describe it (`src/digest.ts:112-118`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 247 (58.3%) came immediately before it, so no consecutive pair at or above 80% exists after run 246.

The stop rule remains recorded as met at runs 232 to 235. A new consecutive pair needs runs 249 and 250 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 247 (see the quality report), which this run did not change.
