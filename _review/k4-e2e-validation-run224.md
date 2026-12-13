# K4 end-to-end validation, run 224

Purpose: a fresh confirmation round after run 223.

Method: the candidate files were chosen by a fixed seed (`random.seed(224)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run224.md`, from export and file names only. Before the KB was read, one cell of the question file (the type of row 9) was corrected; the question text was not changed. The knowledge base was read after that. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md (lines 105, 118) | `withCheckoutRole` applies the team role recorded for a copy to that copy's config, for a project config that has a `projectRoot`. | `withCheckoutRole` (`src/checkout-roles.ts:105-121`). | CORRECT |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 695) | `DefaultScorers` holds `NAMES`, `VARIABLES`, `isName`, `shipped`, `problems` and `fillIn`. | `DefaultScorers` (`src/default-scorers.ts:156`). | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 684) | `memberReadRoots` returns the primary root first, then the team repo path when it differs. | `memberReadRoots` (`src/members.ts:35-38`). | CORRECT |
| 4 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 341); 21_Module_Index_Root_A.md (line 46) | `isCliOwnedSkillName` is a membership test over the current and legacy CLI-owned skill names. | `isCliOwnedSkillName` (`src/cli-skill-names.ts:36-37`). | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 409) | The KB gives the definition of `checkoutName` and what it returns. It names no callers. | Called at `src/import-from-repo.ts:351`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (lines 594–598) | The KB names callers of `getMachineId`, not of `detectMachineId`. | `detectMachineId` is called only at `src/machine-id.ts:39`, inside `getMachineId`, the same file. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (lines 844, 931) | The KB says `projectsRemove` is defined at `projects-cmd.ts:442` and called from `index.ts`. It does not say whether a project with members can be removed. | `projectsRemove` removes the project from the manifest and checks only that the project exists (`src/projects-cmd.ts:442-458`). It warns that namespace content stays in the team repo (`:461`). No member check was found. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 14_Uncovered_Modules_Design.md (lines 110, 127); 21_Module_Index_Root_A.md (line 43) | `recordCheckoutRole` records the role in `<data home>/checkout-roles.json`. | `getCheckoutRolesPath` (`src/types.ts:4023-4025`); the write is at `src/checkout-roles.ts:59-68`. | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 594–597) | `getMachineId` takes the platform's machine UUID (`IOPlatformUUID` on macOS, `MachineGuid` on Windows), caches it, and falls back to the host name. | `getMachineId` (`src/machine-id.ts:37-41`); `detectMachineId` (`:45-86`). | CORRECT |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md (line 820) | The question's premise is that no driver can be identified. `driverIdentity` always returns a value; when the host name cannot be read, the machine is `'unknown'`. | `driverIdentity` (`src/driver-identity.ts:9-18`). | CORRECT (premise corrected from the KB) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai projects list` timing with 500 projects; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (lines 594–598) | Declined: the repository shows how an ID is derived, not whether two machines differ. | Nothing to verify in the repository: the values are facts of the machines. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 5, 6, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `checkoutName` (row 5).** Not in the KB. It is called from `src/import-from-repo.ts:351`.
- **Callers of `detectMachineId` (row 6).** Not in the KB. There is no caller outside `src/machine-id.ts`; the call at `:39` is inside `getMachineId`.
- **Whether `projectsRemove` checks members (row 7).** Not in the KB. The code checks only that the project exists (`src/projects-cmd.ts:442-458`) and warns about namespace content that stays in the team repo (`:461`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. The rule was recorded as met at runs 220 and 221. Runs 222, 223 and 224 are all below 80%, so the recorded pair has not held in the three rounds since.

Open from earlier runs, not fixed: `describeToolHomeChange` callers (runs 218 and 220), `isNamespaceDir`, `hooksRemove` with invalid JSON, the iWiki token and endpoint, `loadFailure` (run 218), callers of `createDeliveryRecorder` and `sendWebhook`, the default-branch refusal in `explicitBranchRefusal`, and the `delivered-folders` marker text (run 221), the caller of `removeHermesA2aControl`, the direct callers of `entryFilePath`, and the missing-folder branch of `upgradeCodebaseWiki` (run 222), and the callers of `hookLimitProblem`, `deliversInstructionsByHook`, and the write target of `mcpInject` (run 223).
