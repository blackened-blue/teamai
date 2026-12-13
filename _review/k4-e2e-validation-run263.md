# K4 end-to-end validation, run 263

Purpose: a fresh confirmation round after run 262.

Method: the candidate files were chosen by a fixed seed (`random.seed(263)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run263.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 925); 34_Module_Detail_Root_C.md (line 524) | `tagsList` prints the member's subscriptions and the tag table. | `tagsList` (`src/tags.ts:55`). | CORRECT |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (lines 587–588) | `nextToolHomes` decides which tool homes to record, from the recorded values and the host. For `init`, a blank value can replace a recorded home. | `nextToolHomes` (`src/tool-home-record.ts:46-55`). | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 600–602) | `getMachineId` returns this host's stable machine id, cached for the process. | `getMachineId` (`src/machine-id.ts:37-42`), which caches the result of `detectMachineId`. | CORRECT |
| 4 | 1 (component responsibility) | 06_Codebase_Knowledge_Design.md (line 58) | `localCheckoutSlug` picks the evidence slug for a directory: the remote's slug, or a suffixed one when another source owns the name. | `localCheckoutSlug` (`src/import-codebase.ts:265`). | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for callers of `describeNoLongerTeamaiOnly`; the KB names only the module index row. | The KB does not name a caller of `describeNoLongerTeamaiOnly` outside its file. | Caller in source: `src/pull.ts:4576`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 23_Module_Index_Root_C.md (line 97) | `driveRun` is shared by `workflow start` and the score commands. | Callers: `src/workflow-commands.ts:748` and `src/score-drain.ts:275`. | CORRECT |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (line 839) | `tagsAdd` has no type check of its own; the refusal of a bad type is in the `index.ts` action. The KB does not say whether `tagsAdd` checks that the resource exists. | `tagsAdd` (`src/tags.ts:210-250`) adds the tags under `name` without looking up the team's declared resources. | NOT_IN_KB (the KB does not cover the existence check) |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (lines 585–586) | `recordToolHomes` writes `~/.teamai/tool-homes.json` under the lock `<file>.lock`. | `toolHomesPath` (`src/tool-home.ts:468-470`) is `~/.teamai/tool-homes.json`; the write is under the lock in `src/tool-home-record.ts:125-129`. | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 161) | `RESOURCE_RELATIONS` lists the four relation kinds `MAPS_TO`, `REFERENCES`, `SUPERSEDES` and `CONFLICTS_WITH`. | `RESOURCE_RELATIONS` (`src/resource-relations.ts:25`). | CORRECT |
| 10 | 5 (error or failure) | 06_Codebase_Knowledge_Design.md (line 46) | The KB names `publishStaging` in the publish step, but does not say what it does when the staging folder is missing. | `publishStaging` (`src/import-codebase.ts:460-472`) reads the staging folder through `publishedSource` and has no explicit check at its top. The missing-folder branch was not traced. | NOT_IN_KB (the KB does not cover the missing-staging case) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai tags add` timing with 2,000 resources; none. The KB's only nearby passage (17_CLI_Behaviour_Sync_and_Setup.md, line 54) covers what the command does not call. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (line 585) | Declined: the repository shows where tool homes are recorded, not whether a member's tool read them. | Nothing to verify in the repository: a tool's reading of its home is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 6, 8, 9)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 5, 7, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `describeNoLongerTeamaiOnly` (row 5).** The KB does not name the caller (`src/pull.ts:4576`).
- **Existence check in `tagsAdd` (row 7).** The KB says there is no type check, but not whether the resource must be declared (`src/tags.ts:210-250`).
- **Missing staging folder in `publishStaging` (row 10).** The KB does not cover this branch (`src/import-codebase.ts:460`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 262 (83.3%) came immediately before it, so runs 262 and 263 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 264 and 265 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 262 (see the quality report), which this run did not change.
