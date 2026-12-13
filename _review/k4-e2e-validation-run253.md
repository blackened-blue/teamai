# K4 end-to-end validation, run 253

Purpose: a fresh confirmation round after run 252, requested explicitly by the user.

Method: the candidate files were chosen by a fixed seed (`random.seed(253)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run253.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 857) | `projectsMembers` lists a project's members. The members are on the teamai-reports branch and the manifest on the default branch, so the two are read separately. | `projectsMembers` (`src/projects-cmd.ts:169-172`). | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 845–846); 22_Module_Index_Root_B.md (line 95) | `createProjectToolRoots` creates each tool root (for example `.claude`) under the checkout with `ensureDir`. It returns early when the tool list is empty or no project config is found. | `createProjectToolRoots` (`src/project-agent-root.ts:57-99`). | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 546) | `explainRunMode` explains the run mode: a valid `TEAMAI_MODE` wins; otherwise `unattended` when `CI` is set, else `attended`. An invalid value is kept as `ignored`. | `explainRunMode` (`src/launch-context.ts:43-53`). | CORRECT |
| 4 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 825) | `driverIdentity` identifies a workflow driver by kind, host name and resolved workspace path. | `driverIdentity` (`src/driver-identity.ts:9-18`). | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for callers of `seedInheritedCheckoutRoots`; 33_Module_Detail_Root_B.md (line 846) gives its return values only. | The KB does not name any caller of `seedInheritedCheckoutRoots`. | Caller: `src/pull.ts:2310`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 14_Uncovered_Modules_Design.md (line 105) | `recordCheckoutRole` is called from `src/workflow/place/clone.ts` and `src/workflow/place/role-copy.ts`. | Calls: `src/workflow/place/clone.ts:681` and `src/workflow/place/role-copy.ts:358`. | CORRECT |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (line 826) | No. `sameDriver` compares kind, machine and workspace; all three must match. | `sameDriver` (`src/driver-identity.ts:22-24`) requires `kind`, `machine` and `workspace` to be equal. | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 294) | `getMachineSecretsPath` is `<teamai home>/secrets/machine.json`, the values for every team on the machine. | `getMachineSecretsPath` (`src/secret-store.ts:145-147`). | CORRECT |
| 9 | 4 (where data is stored) | 14_Uncovered_Modules_Design.md (line 116) | `recordCheckoutRole` takes a lock, reads the file, and writes back the live entries plus this copy's key. It does not write if the file is unreadable. | `recordCheckoutRole` (`src/checkout-roles.ts:59-70`). | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 298) | Premise corrected from the KB: the secrets file is JSON, not YAML. Invalid JSON makes `readSecretStore` return `ok: false` with a reason and a fix. | `readSecretStore` (`src/secret-store.ts:155-194`): `JSON.parse` failure returns `ok: false`. | CORRECT (premise corrected from the KB) |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai init` timing with 5,000 projects; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (line 298) | Declined: the repository shows how secrets are read and stored, not whether a value reached an AI tool. | Nothing to verify in the repository: what an AI tool receives is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 9 (rows 1, 2, 3, 4, 6, 7, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 1 (row 5)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (9 + 2) / 12 = 91.7%.

## KB gaps

- **Callers of `seedInheritedCheckoutRoots` (row 5).** The KB gives the return values only. The caller is `src/pull.ts:2310`.

## Stop rule

This run is valid. It scored 91.7%, at or above 80%. Run 252 (58.3%) came immediately before it, so runs 252 and 253 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair would be runs 253 and 254, and it needs run 254 at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 252 (see the quality report), which this run did not change.
