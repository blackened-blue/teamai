# K4 end-to-end validation, run 247

Purpose: a fresh confirmation round after run 246.

Method: the candidate files were chosen by a fixed seed (`random.seed(247)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run247.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 76) | The KB describes `member-settings-report.ts` as reporting which level set each member setting. It does not describe `memberSettingLines` itself. | `memberSettingLines` (`src/member-settings-report.ts:98`) formats the report rows for the given scope. | PARTIAL (module correct; the function's output is not in the KB) |
| 2 | 1 (component responsibility) | Searched the KB for `reconcileTeamwiki`; no passage. | The KB does not describe `reconcileTeamwiki`. | `reconcileTeamwiki` (`src/import-codebase.ts:644`) calls `reconcileKnowledge` on the wiki root. | NOT_IN_KB |
| 3 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 176) | `saveApiKey` saves the trimmed key to the key file with mode `0600`, and throws on an empty key. | `saveApiKey` (`src/api-key.ts:49-57`). | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 400–402) | `reconcileIwikiWithCodebase` writes the updated graph JSON to `graphPath`. The KB does not say what it reconciles. | `reconcileIwikiWithCodebase` (`src/import-iwiki.ts:253-256`) returns `MapsToEdge[]` for the iWiki documents against the teamwiki root. | PARTIAL (the write is in the KB; the reconciliation is not) |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 605) | The KB names four files that import the tool-instances module. It does not name who calls `personalToolInstances`. | Caller outside its file: `src/config.ts:340`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 02_Default_Resources_Design.md (line 138) | `deployBuiltinSkills` is called from `pull.ts`, `init.ts` and `recall-toggle.ts`. | Calls: `src/pull.ts:2413`, `:3087`; `src/init.ts:3024`; `src/recall-toggle.ts:136`. | CORRECT |
| 7 | 3 (allowed or refused) | Searched the KB for `ignorePersonalToolInstances`; no passage. | The KB does not describe `ignorePersonalToolInstances`. | `ignorePersonalToolInstances` (`src/tool-instances.ts:371-374`) sets `readsPersonal` to false. The only reset is `resetToolInstancesForTests`. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 172) | `getApiKeyPath` is `<user home>/.teamai/apikey`. | `getApiKeyPath` (`src/api-key.ts:22-24`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 605) | `personalToolsDir` is `~/.teamai/tools/`. Teamai reads it and never writes it. | `personalToolsDir` (`src/tool-instances.ts:343-344`). | CORRECT |
| 10 | 5 (error or failure) | 19_CLI_Behaviour_Workflows_and_Scoring.md (line 38) | `models remove` is refused for a team profile or an unknown id. | `modelsRemove` (`src/models-cmd.ts:706-712`) throws `Team model profiles are read-only` or `Unknown local model profile`. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai models switch` timing with 200 profiles; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 32_Module_Detail_Root_A.md (line 172) | Declined: the repository shows where the key is saved, not whether the provider accepts it. | Nothing to verify in the repository: provider acceptance is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 3, 6, 8, 9, 10)
- PARTIAL: 2 (rows 1, 4)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 2, 5, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3%.

## KB gaps

- **`memberSettingLines` (row 1).** The KB does not describe its output (`src/member-settings-report.ts:98`).
- **`reconcileTeamwiki` (row 2).** The KB does not describe it (`src/import-codebase.ts:644`).
- **Callers of `personalToolInstances` (row 5).** The KB names the importers of the module, not the callers. The caller outside its file is `src/config.ts:340`.
- **`reconcileIwikiWithCodebase` (row 4).** The KB does not say what is reconciled (`src/import-iwiki.ts:253`).
- **`ignorePersonalToolInstances` (row 7).** The KB does not describe it (`src/tool-instances.ts:371-374`).

## Stop rule

This run is valid. It scored 58.3%, below 80%. Run 246 (91.7%) came immediately before it, so runs 246 and 247 do not form a consecutive pair at or above 80%.

The stop rule remains recorded as met at runs 232 to 235. A new consecutive pair needs runs 248 and 249 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 246 (see the quality report), which this run did not change.
