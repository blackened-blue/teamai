# K4 end-to-end validation, run 252

Purpose: a fresh confirmation round after run 251.

Method: the candidate files were chosen by a fixed seed (`random.seed(252)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run252.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 618); 04_Tool_Adapters_Design.md (line 57) | `toolInstancesFor` takes a purpose, `use` or `guard`. The KB gives the argument but not the list each purpose returns. | `toolInstancesFor` (`src/tool-registry.ts:54-59`): `use` returns the instance table, `guard` returns the declared table. | PARTIAL (purpose named; return contents missing from the KB) |
| 2 | 1 (component responsibility) | Searched the KB for `assignedRolesNotice`; no passage. | The KB does not describe `assignedRolesNotice`. | `assignedRolesNotice` (`src/roles-cmd.ts:197-200`) builds the message that roles are assigned in the team repo file. | NOT_IN_KB |
| 3 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 31); 32_Module_Detail_Root_A.md (lines 154–161) | `reconcileAgyHooks` writes and reconciles teamai's one named hook in the Antigravity `hooks.json`, and leaves other names alone. | `reconcileAgyHooks` (`src/agy-hooks.ts`) reads the file with `readJsonObject` and keeps other entries. | CORRECT |
| 4 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 60); 34_Module_Detail_Root_C.md (line 374) | `SessionToTask` proposes inputs for `teamai-session-to-task` (start commit, solution commit, benchmark suite). Its export is `{ proposals }`. | `SessionToTask` (`src/session-to-task.ts:169`) is `{ proposals }`. | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for callers of `effectiveRoles`; 34_Module_Detail_Root_C.md (line 218) gives its source logic only. | The KB does not list callers of `effectiveRoles`. | Callers: `src/roles-cmd.ts:212` and `:278`. No caller in another module. | NOT_IN_KB |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 866); 48_Deep_Branches_Round4.md (line 42) | `loadProjectsManifest` is called by `push.ts` and in `resolveProjectsForInit`. | Callers in other modules: `push.ts`, `init.ts`, `workspace-children.ts`, `import-from-repo.ts`, `namespaced-entries.ts`, `projects-cmd.ts`, `resource-namespaces.ts`, `review-branch.ts`, `benchmark/suite-cache.ts`, `resources/skills.ts`, `dashboard/distribution.ts`. | PARTIAL (the KB names two callers; the rest are missing) |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 199) | `gitHookStatus` reports `not-configured` when teamai's events or script blocks are missing or stale. The KB does not say how a foreign line in the same file is treated. | `gitHookStatus` (`src/git-hook.ts:139-170`) checks teamai's events and scripts; the foreign-line case is not described in the KB. | PARTIAL (block check covered; foreign-line case missing) |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 559) | `resolveLearningsSubdir` returns the single active learnings namespace as the subdirectory, or none. A namespace with a path separator or `..` throws. | `resolveLearningsSubdir` (`src/contribute.ts:45-52`). | CORRECT |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 159) | `agyHookFile` is `<hookAdapterDir('agy-hooks')>/hooks.json`. | `agyHookFile` (`src/agy-hooks.ts:13-15`). | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (lines 862, 867) | `validateProjectsManifest` runs the same checks a load runs. Unknown resource keys do not throw; they only warn. | `validateProjectsManifest` (`src/projects.ts:170-172`) calls `checkProjectsManifest`, which calls `warnUnknownResourceKeys` (`:110`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai viz` timing with 10,000 members; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 199) | Declined: the repository shows how the hook is configured, not whether it ran on a particular commit. | Nothing to verify in the repository: a hook's run on one commit is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 3, 4, 8, 9, 10)
- PARTIAL: 3 (rows 1, 6, 7)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 2, 5)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3%.

## KB gaps

- **`toolInstancesFor` return contents (row 1).** The KB gives the purpose argument only (`src/tool-registry.ts:54-59`).
- **`assignedRolesNotice` (row 2).** The KB does not describe it (`src/roles-cmd.ts:197-200`).
- **Callers of `effectiveRoles` (row 5).** The KB does not list them (`src/roles-cmd.ts:212`, `:278`).
- **Callers of `loadProjectsManifest` (row 6).** The KB names `push.ts` and `resolveProjectsForInit`. Nine more callers exist.
- **Foreign hook lines in `gitHookStatus` (row 7).** The KB covers the block check, not how a foreign line is treated (`src/git-hook.ts:139-170`).

## Stop rule

This run is valid. It scored 58.3%, below 80%. Run 251 (83.3%) came immediately before it, so runs 251 and 252 do not form a pair. The pair at 250 and 251 is already recorded.

The stop rule remains recorded as met at runs 232 to 235 and again at runs 250 and 251. Run 252 is below 80%, so it adds no new consecutive pair.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 251 (see the quality report), which this run did not change.
