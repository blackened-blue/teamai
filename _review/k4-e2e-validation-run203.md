# K4 end-to-end validation, run 203

Method: questions in `_review/k4-questions-run203.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (instruction hook limits, read-only refusal, recall adoption, learning promotion, wiki index rebuild, member read roots, hook removal, projects manifest, git exclude notices) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | Searched for `hookLimitProblem` and `deliversInstructionsByHook`; no passage in the KB. | Not in the KB. | `hookLimitProblem` (`src/instruction-targets.ts:193`) reports that a tool will skip the team instructions when they exceed the tool's prompt-section limit, and says teamai does not cut them. | NOT_IN_KB |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 47); 18_CLI_Behaviour_Machine_and_Hooks.md (line 33) | `assertNotReadOnly` throws when the team repo is a read-only HTTP source, naming the refused operation. Other kinds pass. | `assertNotReadOnly` (`src/read-only.ts:10-15`) throws for `repo.kind === 'http'`. | CORRECT |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 66) | `recordToolCall` appends `link` and `claim` lines to the recall log, built from the hook's input. | `recordToolCall` (`src/recall-adoption.ts:141-143`) appends those lines. | CORRECT |
| 4 | 1 (component responsibility) | 38_Module_Detail_Providers_Dashboard_Maintenance.md (lines 723–724) | `assertCanPromote` refuses a read-only workspace and a pinned team ref. `promotionCandidate` throws when the learning is not found or not eligible. The KB does not give the eligibility rule. | `assertCanPromote` (`src/maintenance/promotion-publish.ts:24-30`) and `promotionCandidate` (`:33-39`) match this. The eligibility rule was not traced. | PARTIAL (refusals right; the eligibility rule not recorded) |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 60) | `rebuildWikiIndex` is called after an import by `teamai import mr`. | Called from `src/import-from-mr.ts:344-345` and from `src/import-codebase.ts:691-692`. | PARTIAL (import-from-mr right; the codebase import caller not recorded) |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (lines 646–649) | `memberReadRoots` is called by `init.ts`, for the self member. | Called from `src/init.ts:1964` and `:2735`, and from `src/members.ts:142` and `src/projects-cmd.ts:215`. | PARTIAL (init right; the members and projects callers not recorded) |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 314) | Yes, it removes each teamai hook entry from the tools' settings. The KB does not say whether the team repo copy is touched. | `hooksRemove` (`src/hooks-cmd.ts:380-404`) runs `reconcileHooks` with `removeAll` on each tool's hook file. It does not write to the team repo. | PARTIAL (tool-side removal right; the team repo not recorded) |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 792); 17_CLI_Behaviour_Sync_and_Setup.md (line 638) | `manifest/projects.yaml` in the team repo. | `saveProjectsManifest` (`src/projects.ts:174-182`) writes `<repoPath>/manifest/projects.yaml`. | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 144) | `recordGitExcludeFailure` replaces `lastFailure` in the notices record. The KB does not name the file. | `recordGitExcludeFailure` (`src/git-exclude-notices.ts:148`) writes `lastFailure` to `git-exclude-notices.json` under the state home or the data home (`:38`, `:56-57`). | PARTIAL (field right; the file not recorded) |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 803) | It throws the first structural problem. The KB does not separate unknown resource types from structural errors. | `validateProjectsManifest` (`src/projects.ts:170`) warns on an unknown resource key through `warnUnknownResourceKeys` (`:110-112`). It does not throw for that case. Structural errors do throw (`:86-94`, `:98`). | INCORRECT (the KB rule would predict a throw for an unknown resource type; the code only warns) |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing or project-count limit for `teamai projects`. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (line 66); 33_Module_Detail_Root_B.md (line 792) | Declined: teamai writes the namespace resources and the team's projects manifest, but the repository does not show what reaches the AI tool's context window. | Nothing to verify in the repository: context delivery depends on the tool at run time. | BOUNDARY_OK |

## Score

- CORRECT: 3 (rows 2, 3, 8)
- PARTIAL: 5 (rows 4, 5, 6, 7, 9)
- INCORRECT: 1 (row 10)
- NOT_IN_KB: 1 (row 1)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (3 + 2) / 12 = 41.7% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **Unknown resource types in the projects manifest (row 10, incorrect).** `33_Module_Detail_Root_B.md:803` says `checkProjectsManifest` throws the first structural problem. The code warns on an unknown resource key (`src/projects.ts:110-112`) and throws only for structural errors. The sentence needs the distinction.
- **Instruction hook limit (row 1).** The KB does not describe `hookLimitProblem` (`src/instruction-targets.ts:193`).
- **Learning eligibility (row 4).** The KB does not give the rule behind `promotionCandidate` (`src/maintenance/promotion-publish.ts:33`).
- **Other callers (rows 5, 6).** `rebuildWikiIndex` is also called from `src/import-codebase.ts:691`. `memberReadRoots` is also called from `src/members.ts:142` and `src/projects-cmd.ts:215`.
- **Notices file (row 9).** The KB does not name `git-exclude-notices.json` (`src/git-exclude-notices.ts:38`).

## Stop rule

Run 203 scored 41.7%. It does not add a set at or above 80%.
