# K4 end-to-end validation, run 206

Method: questions in `_review/k4-questions-run206.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (delivery recorder, adopted-doc upvotes, workspace children, default folders, projects commands, hook handler filter, git exclude delivered block) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 119, 126) | `createDeliveryRecorder` keeps three sets, `reports`, `succeeded` and `failed`. The KB does not describe the recorder's methods. | `createDeliveryRecorder` (`src/git-exclude-delivered.ts:78`) returns a recorder with `report`, `succeeded`, `failed` and `fullSync`, backed by those sets and a `judged` set. | PARTIAL (the three sets right; the methods not recorded) |
| 2 | 1 (component responsibility) | Searched for `eligibleUpvotes` and `buildAdoptedSummary`; no passage in the KB. | Not in the KB. | `eligibleUpvotes` (`src/hook-handlers.ts:683`) keeps every adopted doc id, except that a project scope drops docs recalled from the user scope. `buildAdoptedSummary` (`:668`) writes the adopted-doc summary line. | NOT_IN_KB |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 745); 23_Module_Index_Root_C.md (line 100) | `readWorkspaceChildren` finds the teamai-configured children of a workspace, so the workspace delivers their selections. | `readWorkspaceChildren` (`src/workspace-children.ts:83`) returns the workspace unchanged unless it is a project scope with a `projectRoot`, and otherwise walks the tree. | CORRECT |
| 4 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 74); 32_Module_Detail_Root_A.md (line 664) | `DefaultFolders` loads teamai default folders with their `params.yaml` and text variables. | `DefaultFolders` (`src/default-folders.ts:519`) exports `names`, `isName`, `read`, `load`, `problems` and `compare`. | CORRECT |
| 5 | 2 (call relationships) | 16_CLI_Command_Reference.md (line 159); 33_Module_Detail_Root_B.md (line 795) | `projectsMembers` lists a project's members, and the `teamai projects members <id>` command runs it. | `projectsMembers` (`src/projects-cmd.ts:169`) is called from `src/index.ts:583-584` for that command. | CORRECT |
| 6 | 2 (call relationships) | 10_Hooks_Design.md (line 193) | `filterHandlersForConfig` is called by the hook dispatch in `src/hook-dispatch-cli.ts:627`, and keeps the handlers that match the scope and repo kind. | `filterHandlersForConfig` is called from `src/hook-dispatch-cli.ts:627` and filters the handler registry (`src/hook-handlers.ts:1472-1485`). | CORRECT |
| 7 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md (line 638) | Yes. The removal goes ahead. Directories with the project active fall back to role-only filtering, and the command warns about that. | `projectsRemove` (`src/projects-cmd.ts:442`) removes the project from the manifest. It does not check workspace children. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 119–120) | In the git exclude file (`.git/info/exclude` for the module), in the self-mode folder block owned by `delivered-folders`. | `DELIVERED_FOLDERS_OWNER` (`src/git-exclude-delivered.ts:167`) is the owner id of that block, written by `excludeDeliveredFolders` under the exclude file's lock. | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 744); 23_Module_Index_Root_C.md (line 100) | The children are in the workspace's directory tree, up to three levels below the workspace. | `readWorkspaceChildren` walks the tree from the workspace root (`src/workspace-children.ts:87-91`), and depth is bounded (`:37-38`). | CORRECT |
| 10 | 5 (error or failure) | Searched for `formatProjectsManifestWarning`; no passage in the KB. | Not in the KB. | `formatProjectsManifestWarning` (`src/workspace-children.ts:214`) builds the warning. The caller at `:258` logs it. Its text was not traced. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no disk usage for `teamai projects`. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (lines 119–127) | Declined: teamai writes the exclude block on the checkout it runs in. Whether every machine keeps the files out of commits is not something the repository can prove. | Nothing to verify in the repository: each machine's exclude file and commit behaviour are outside it. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 3, 4, 5, 6, 7, 8, 9)
- PARTIAL: 1 (row 1)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 2, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **Recorder methods (row 1).** The KB does not describe the methods of `createDeliveryRecorder` (`src/git-exclude-delivered.ts:78-92`).
- **Adopted doc upvotes (row 2).** Not in the KB (`src/hook-handlers.ts:668`, `:683`).
- **Manifest warning (row 10).** Not in the KB (`src/workspace-children.ts:214`).

## Stop rule

Run 206 scored 75.0%. It does not add a set at or above 80%.
