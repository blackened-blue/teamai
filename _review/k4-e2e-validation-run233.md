# K4 end-to-end validation, run 233

Purpose: a fresh confirmation round after run 232.

Method: the candidate files were chosen by a fixed seed (`random.seed(233)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run233.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 59); 34_Module_Detail_Root_C.md (line 366) | `SessionShare` proposes whether to publish one attended session and which scorers judge it. | `SessionShare` is `{ offer, reminderOffer, proposals }` (`src/session-share.ts:189`). | CORRECT |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 692) | `compareVersions` returns -1, 0 or 1, comparing numeric cores and ranking a prerelease below its release. | `compareVersions` (`src/version.ts:7-27`). | CORRECT |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 227) | `loadRolesManifest` reads `manifest/roles.yaml` from the team repo. | `loadRolesManifest` (`src/roles.ts:146`). | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 831) | `reconcilePlugins` reconciles the plugins the backend wants against the local state: installs, runs and updates them. | `reconcilePlugins` (`src/plugin-lifecycle.ts:130-165`). | CORRECT |
| 5 | 2 (call relationships) | 13_CLI_Core_Design.md (line 93) | `dryRunRefusal` is called from `index.ts`. | Call: `src/index.ts:156`. | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 821) | The KB names `appendUsageEvent` and its line (`:214`), but not its caller. | Caller: `src/skill-use.ts:591`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | Searched the KB for `isValidSkillName` and `SKILL_NAME_REGEX`; none. | Not in the KB. | `isValidSkillName` (`src/usage-tracker.ts:121-123`) tests `SKILL_NAME_REGEX`, which allows only `a-z`, `A-Z`, `0-9`, `_`, `-`, `:` and `.` (`src/types.ts:2087-2090`). So `/` and `\` are refused. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 746) | `entryFilePath` gives `<dir>/<file>` for a root item and `<dir>/<namespace>/<file>` for a namespaced one. | `entryFilePath` (`src/namespaced-entries.ts:90-94`). | CORRECT |
| 9 | 4 (where data is stored) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 57) | `deep-enrich` writes into `evidence/code/<project>/docs/`. | `docsDir = path.join(evidenceDir, 'docs')` (`src/deep-enrich.ts:1150`, `:1217`, `:1237`). | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 227); 52_Deep_Branches_Round8.md (line 192) | An absent `manifest/roles.yaml` throws `RolesManifestNotFoundError`. | `src/roles.ts:152-153`. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai roles list` timing with 200 roles; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 831) | Declined: the repository shows the reconcile rules, not the result of a teardown on the member's machine. | Nothing to verify in the repository: a teardown result is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 3, 4, 5, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 6, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **Caller of `appendUsageEvent` (row 6).** Not in the KB. The caller is `src/skill-use.ts:591`.
- **`isValidSkillName` and its rule (row 7).** Not in the KB (`src/usage-tracker.ts:121-123`, `src/types.ts:2087-2090`).

## Stop rule

This run is valid. It scored 83.3%, at or above 80%. Run 232 (91.7%, valid) came immediately before it. So runs 232 and 233 are two consecutive valid sets at or above 80%, which is the stop rule as recorded.

Caveat: runs 232 and 233 are in the same session, and the questions, answers and grading were written by the same session, as for every run since run 186. The stop rule is therefore met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 232 (see the quality report), which this run did not change.
