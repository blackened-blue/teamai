# K4 end-to-end validation, run 290

Purpose: a fresh confirmation round after run 289 (83.3%). Runs 289 and 290 are not a pair, because run 290 is below 80%. The next pair candidate is runs 291 and 292.

Method: the candidate files were chosen by a fixed seed (`random.seed(290)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run290.md`, from export and file names only. The knowledge base was read after the questions were fixed. Seven of the eight chosen files produced questions: `projects.ts` (rows 1, 8), `import-codebase.ts` (rows 2, 11), `openclaw-home.ts` (row 3), `recall.ts` (row 4), `agent-skills.ts` (row 5), `codex-trust.ts` (rows 6, 12), and `env-commands.ts` (rows 7, 9, 10). `src/builtin-agents.ts` was chosen but contributed no question.

Repeat note: row 3 asks about `resolveOpenclawWorkspace`, which run 286 row 1 also asked about. The seeded sample picked the same function again, and the KB still does not name it.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 97); 33_Module_Detail_Root_B.md (line 867) | `loadProjectsManifest` reads and validates `manifest/projects.yaml`; an absent file means the team has no projects, and it returns null. | `loadProjectsManifest` (`src/projects.ts:146-154`). | CORRECT |
| 2 | 1 (component responsibility) | 06_Codebase_Knowledge_Design.md (lines 14, 46) | `publishStaging` publishes a staged codebase into the team wiki, as the last step of the import publish, and only for items that changed. | `publishStaging` (`src/import-codebase.ts:460`), called from `src/import-from-repo.ts:314` and `:326`. | CORRECT |
| 3 | 1 (component responsibility) | Searched the KB for `resolveOpenclawWorkspace`; no hit (same function as run 286 row 1). | Not in the KB. | `resolveOpenclawWorkspace` (`src/openclaw-home.ts:81-89`). | NOT_IN_KB |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 126) | `isRelevantScore` decides RELEVANT or NOT_RELEVANT from the score for `--check`. | `isRelevantScore` (`src/recall.ts:125-133`). | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for `classifyInstalledSkill`; no hit. | Not in the KB: the KB names `classifySkill` but not `classifyInstalledSkill` or its callers. | Callers: `src/agent-skills.ts:203` (own file), `src/skill-cmd.ts:131`. Outside the file: `skill-cmd.ts`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 14_Uncovered_Modules_Design.md (lines 233–234) | The KB names `trustCodexHooks` in `codex-trust.ts` and says what it calls. It does not name any caller. | Callers: `src/hooks.ts:4836` and `:5029`, both in `hooks.ts`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (line 900); 15_Additional_Modules_Design.md (line 125) | Yes, with a warning: `envSet` accepts a reserved team env name, logs a warning, then continues. | `envSet` (`src/env-commands.ts:89-91`). | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 867) | `loadProjectsManifest` reads `manifest/projects.yaml` in the team repo. | `loadProjectsManifest` (`src/projects.ts:147`). | CORRECT |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 906) | Without `--global`, `envSet` writes to the team's secrets file, from `getTeamSecretsPath`. | `envSet` (`src/env-commands.ts:80`) and the value file from `valuesFile` (`:153`). | CORRECT |
| 10 | 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 244) | When the key is not stored, it prints `<key> has no <value>. Nothing was changed.` and changes nothing. | `envUnset` (`src/env-commands.ts:198-222`): `hasNoValue` logs that message when the key is absent from the store. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `publishStaging` timing with 3,000 codebases; none. | Declined: the KB records no duration for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 14_Uncovered_Modules_Design.md (line 244) | Declined: the KB and the repository show that teamai writes the trust entry, not that Codex honours it at launch. | Nothing to verify in the repository: Codex's behaviour at launch is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 4, 7, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 3, 5, 6)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

Question-quality note: row 3 repeats run 286 row 1.

## KB gaps

- **`resolveOpenclawWorkspace` (row 3).** Not in the KB (`src/openclaw-home.ts:81-89`). Open since run 286.
- **`classifyInstalledSkill` and its callers (row 5).** Not in the KB (`src/agent-skills.ts:136`; callers `src/agent-skills.ts:203`, `src/skill-cmd.ts:131`).
- **Callers of `trustCodexHooks` (row 6).** Not named in the KB (`src/hooks.ts:4836`, `:5029`).

## Stop rule

This run is valid. It scored 75.0%, below 80%.

Run 289 (83.3%) came immediately before it, so runs 289 and 290 do not form a pair. The stop rule stays recorded at runs 280 and 281, at runs 283 to 286, at the pair 250 and 251, and at runs 232 to 235.

The next pair candidate is runs 291 and 292. It forms only if both are at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 289 (see the quality report), which this run did not change.
