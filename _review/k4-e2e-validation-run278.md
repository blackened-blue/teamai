# K4 end-to-end validation, run 278

Purpose: a fresh confirmation round after run 277 (66.7%). Runs 277 and 278 are not a pair. Run 278 starts a new pair candidate only if run 279 is also at or above 80%.

Method: the candidate files were chosen by a fixed seed (`random.seed(278)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run278.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method. Questions were drawn from all eight chosen files: `global-options.ts` (row 1), `opencode-hooks.ts` (rows 2, 10), `git-exclude-delivered.ts` (rows 3, 8), `namespaced-entries.ts` (row 4), `scope-selection.ts` (row 5), `builtin-agents.ts` (row 6), `models-cmd.ts` (row 7) and `session-share.ts` (row 9).

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 13_CLI_Core_Design.md (line 55) | `GLOBAL_OPTIONS` defines the two root options, `--dry-run` and `-v, --verbose`, with their help text. | `GLOBAL_OPTIONS` (`src/global-options.ts:6-9`). | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 779) | `resolveOpencodePluginDir` gives the plugin folder: `<base>/.opencode/plugin` for project scope, and the adapter directory for user scope. | `resolveOpencodePluginDir` (`src/opencode-hooks.ts:65-67`). | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 122) | `deliveredOwnerElsewhere` names the partition's `delivered/<partition id>` block, so projects that share a tool home keep their own lines. | `deliveredOwnerElsewhere` (`src/git-exclude-delivered.ts:133-135`) returns an owner for that block; it does not check anything. | CORRECT (the question's word "check" does not fit; graded on what the function returns) |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 746) | `entryFileAbsolutePath` joins the entry file path onto the repository path. | `entryFileAbsolutePath` (`src/namespaced-entries.ts:97-99`). | CORRECT |
| 5 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md (lines 571, 617); 34_Module_Detail_Root_C.md (line 219) | `saveScopeSelection` is called from `roles-cmd.ts` and `projects-cmd.ts`. | Callers: `src/projects-cmd.ts:156`, `src/roles-cmd.ts:333`, `src/dashboard/distribution.ts:235`, `:241`. The KB names two of the three modules. | PARTIAL (`dashboard/distribution.ts` is missing) |
| 6 | 2 (call relationships) | 02_Default_Resources_Design.md (lines 55, 136) | `shippedAgentRender` is called by `deployBuiltinAgents` in `builtin-agents.ts`. The KB names no caller in another module. | Callers: `src/builtin-agents.ts:306` (same file), `src/resources/agents.ts:482` and `:2466` (another module). | NOT_IN_KB (the KB names only the in-file caller) |
| 7 | 3 (allowed or refused) | 19_CLI_Behaviour_Workflows_and_Scoring.md (lines 121–126) | Yes. The KB lists only two refusals for `models remove` (a team profile, and an unknown id), and says agent settings are not changed. No active-profile refusal is listed. | `modelsRemove` (`src/models-cmd.ts:706-719`) removes the profile and its values; it has no check for the active profile. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 121); 22_Module_Index_Root_B.md (line 30) | `DELIVERED_FOLDERS_OWNER` is the owner id of the self-mode folder block, `delivered-folders`. That block sits in `.git/info/exclude`. The KB states the file for the root `delivered` block; it does not state the file for the folder block. | `DELIVERED_FOLDERS_OWNER` (`src/git-exclude-delivered.ts:167`) is the owner id. | PARTIAL (the id is named; the file for the folder block is only implied) |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (lines 363–367); 23_Module_Index_Root_C.md (line 59) | `SessionShare` proposes whether to publish a session and which scorers judge it. The KB does not say whether it stores a shared session. | `src/session-share.ts` contains no file write. Its exports `offer`, `reminderOffer` and `proposals` return values (`:189`). The question's premise, that it keeps a shared session, is wrong. | NOT_IN_KB (the KB says what it proposes but does not state that it stores nothing) |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 780) | `buildPluginSource` throws `Cannot resolve the teamai CLI entry` when there is no entry. The KB does not describe a failed write of the hook file. | `buildPluginSource` (`src/opencode-hooks.ts:92-93`) builds the source text; the write of the hook file is not in this function. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai models add` timing with a slow provider; none. | Declined: the KB records no duration for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 779) | Declined: the KB and the repository show the plugin source and folder, not that a running OpenCode loaded it. | Nothing to verify in the repository: loading by a running tool is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 1, 2, 3, 4, 7)
- PARTIAL: 2 (rows 5, 8)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 6, 9, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3%.

## KB gaps

- **Callers of `saveScopeSelection` (row 5).** Missing: `src/dashboard/distribution.ts:235`, `:241`.
- **File for the folder delivered block (row 8).** The KB states the file for the root block only (`.git/info/exclude`).
- **Callers of `shippedAgentRender` in another module (row 6).** Not in the KB (`src/resources/agents.ts:482`, `:2466`).
- **Whether `SessionShare` stores anything (row 9).** The KB does not state that it stores nothing (`src/session-share.ts:189`).
- **Failed write of the OpenCode hook file (row 10).** Not in the KB (`src/opencode-hooks.ts:92-93` covers the source build only).

## Question quality note

Row 3 asked what `deliveredOwnerElsewhere` "checks", and row 9 asked where `SessionShare` "keeps" a shared session. Neither premise fits the code. Row 3 is graded on what the function returns. Row 9 is graded NOT_IN_KB because the KB does not state the negative fact, not because a stored value was missed.

## Stop rule

This run is valid. It scored 58.3%, below 80%. Run 277 (66.7%) came immediately before it, so runs 277 and 278 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 279 and 280 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 277 (see the quality report), which this run did not change.
