# K4 end-to-end validation, run 239

Purpose: a fresh confirmation round after run 238.

Method: the candidate files were chosen by a fixed seed (`random.seed(239)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run239.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 471) | `encodeCodebuddyProjectGate` encodes the project gate path data as one shell-safe base64url argument. | `src/codebuddy-team-hooks.ts:21-22`. | CORRECT |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 704) | `RunOriginSchema` describes where a run came from: a team run with optional `teamRevision` and `teamaiVersion`, or a default run with a required `teamaiVersion`. | `RunOriginSchema` (`src/default-workflows.ts:106-110`). | CORRECT |
| 3 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 65); 32_Module_Detail_Root_A.md (line 579) | `claimCopilotHookEvent` claims an event so only the first loaded copy of a built-in Copilot hook runs it. | `claimCopilotHookEvent` (`src/copilot-hook-claim.ts:60-75`). | CORRECT |
| 4 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 53); 32_Module_Detail_Root_A.md (line 431) | `annotateCodebaseSourceFreshness` annotates each codebase result as current, stale, missing or unknown against a local checkout. | `annotateCodebaseSourceFreshness` (`src/codebase-freshness.ts:342`). | CORRECT |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 439) | The KB names `describeSkillDirectoryBlock` and its reasons. The only caller it lists is `uninstall.ts:89`, an import line. | Call: `src/uninstall.ts:824`; the import is at `:89`. | PARTIAL (the caller module is named only through an import line; the call site is not in the KB) |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (lines 564–566) | `computeLintResourceGraph` is called by `viz.ts`, with member graphs and with a single scope. | Calls: `src/viz.ts:509`, `:527`. | CORRECT |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (line 257) | No: a link that points into another repository is a block. | `findSkillDirectoryBlock` returns `link-to-other-repository` (`src/skill-directory.ts:21-59`). | CORRECT |
| 8 | 4 (where data is stored) | 21_Module_Index_Root_A.md (line 76) | `DefaultWorkflows` gives the shipped default workflows (`workflows/<name>.yaml` or folders), not the team's copies. | `DefaultWorkflows` (`src/default-workflows.ts:171`) reads the shipped defaults. | CORRECT (premise narrowed from the KB) |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 621); 77_Deep_Branches_Round33.md (line 30) | `NAMESPACE_RULE` is the refusal text, attached by `NamespaceSegmentSchema` to a role's namespace segment that fails the rule. | `NAMESPACE_RULE` (`src/manifest-schema.ts:62`), applied at `:69-71`. | CORRECT |
| 10 | 5 (error or failure) | 35_Module_Detail_Workflow_Core.md (line 386); 34_Module_Detail_Root_C.md (line 755) | `workflow_not_found` comes from `admitStart`. `startWorkflow` writes the refusal as a JSON envelope on stdout and sets exit code 1. | `startWorkflow` (`src/workflow-commands.ts:659-665`); `writeEnvelope` (`:58-62`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai pull` timing with 300 copilot hook events per minute; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 32_Module_Detail_Root_A.md (line 471) | Declined: the repository shows the gate encoding, not whether a hook ran for the right project. | Nothing to verify in the repository: a hook's run in CodeBuddy is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 9 (rows 1, 2, 3, 4, 6, 7, 8, 9, 10)
- PARTIAL: 1 (row 5)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (9 + 2) / 12 = 91.7%.

## KB gaps

- **Call site of `describeSkillDirectoryBlock` (row 5).** The KB names only the import in `uninstall.ts:89`. The call is at `src/uninstall.ts:824`.

## Stop rule

This run is valid. It scored 91.7%, at or above 80%. Run 238 (75.0%) came immediately before it, so runs 238 and 239 are not a consecutive pair at or above 80%. The stop rule remains recorded as met at runs 232 to 235. A new pair needs run 240 at or above 80% too.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 238 (see the quality report), which this run did not change.
