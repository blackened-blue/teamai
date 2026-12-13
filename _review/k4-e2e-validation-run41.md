# K4 Step 4 E2E validation, run 41

Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Answers came from the knowledge base only; code was checked with Read and grep (read only).

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 02_Default_Resources_Design.md:101; 15_Additional_Modules_Design.md §7 | The scorer sync refuses a default-named file through `DefaultScorers.problems`; the file may read only `task.prompt` and `task.successCriteria`. | src/default-scorers.ts:26 (VARIABLES), :113-127 (problems); src/scorers/cache.ts:344-347 | CORRECT |
| 2 | Type 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md:588-598 | `hooks list` prints tool, status and settings; statuses are installed, missing or not configured, but the KB does not say which applies to a tool with no entry. | src/hooks-cmd.ts:25 (status type), :47-63 (columns), :278-283 ("not configured" only when no settings path); src/hooks.ts:3781-3783 (no teamai hook held gives "missing") | PARTIAL |
| 3 | Type 1 (component responsibility) | 12_Dashboard_Design.md:96 | KB covers only the `/api/sessions` route and the SSE session list; it does not describe the Sessions page fields or status labels. | src/dashboard.ts:538 (route exists); no page-level status labels traced in the KB | NOT_IN_KB |
| 4 | Type 2 (call relationships) | 33_Module_Detail_Root_B.md:441; 13_CLI_Core_Design.md:176 | A non-git path at the clone location is warned about and removed, then the clone runs through `provider.cloneRepo`. | src/init.ts:2447-2448 (warn, `remove(localPath)`); src/init.ts:2466 (`provider.cloneRepo`) | CORRECT |
| 5 | Type 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks.md:606-620; 10_Hooks_Design.md:60 | An explicit `hooks inject` ignores `sharing.hooks.autoApply`; the KB names `injectHooksToAllTools` and `reconcileHooksToAllTools` but does not trace the call chain from inject. | src/hooks-cmd.ts:150-155 (`auto: false`); src/resources/hooks.ts:508 (gate only when `opts.auto`); src/hooks.ts:5416 (`reconcileHooksToAllTools` called from `reconcileTeamHooksForConfig`). KB "Writes" cites hooks-cmd.ts:191-199, which is inside `hooksList`, not `hooksInject` (18:618). | PARTIAL |
| 6 | Type 2 (call relationships) | 14_Uncovered_Modules_Design.md:49-52; 35_Module_Detail_Workflow_Core.md:523-539 | `workflows.retention` is read from scope file, machine config, then team `teamai.yaml`; an invalid value warns and the next level decides; `doctor --fix` applies it; the default is 14d. | src/workflow/retention.ts:13, :58-62; src/workflow/kept-setting.ts:25-29 (levels); src/doctor.ts:1138-1140 (`sweepLeftovers`) | CORRECT |
| 7 | Type 3 (allowed or refused in a state) | 33_Module_Detail_Root_B.md:439, :807; 39_Module_Detail_Session_Flow_Pkg.md:890 | In self mode, a non-dry-run pull runs `migrateSelfModeGitignore` from `refreshTeamRepo`, which rewrites `.teamai/.gitignore` atomically and does not commit it. | src/pull.ts:201-212 (dry-run guard, call); src/types.ts:3767-3769 (self mode and `projectRoot` required); src/init.ts:1424-1441 (rewrite only when content changes; `writeFileAtomic`) | PARTIAL |
| 8 | Type 3 (allowed or refused in a state) | 17_CLI_Behaviour_Sync_and_Setup.md:184; 62_Deep_Branches_Round18.md:106 | Init keeps the settings it does not set and reuses an existing `dataHome`; the KB gives no field-level keep/overwrite list. | src/init.ts:198-211 (`settingsReinitKeeps`: drops repo, username, scope, projectRoot, roles, projects, toolRoots, enabledAgents, etc.; also drops subscribedTags and excludedSkills when the remote differs); src/init.ts:1063-1069 (new repo, username, scope, projectRoot, additionalRoles) | PARTIAL |
| 9 | Type 4 (where data is stored or written) | 40_Module_Detail_Scorers_Resources_Utils.md:1303; 20_CLI_Behaviour_Knowledge_and_Dashboard.md:185 | Recall reads a shared index under the data home or a workspace index; the KB calls the home file a "global fallback" and does not say which scope uses which path. | src/types.ts:2904-2906 (user scope: `~/.teamai/search-index.json`); src/types.ts:3894-3905 (project scope: `<dataHome>/search-index.json`, or `workspaces/<id>/` in self mode or for a step role); src/recall.ts:948-949 | PARTIAL |
| 10 | Type 4 (where data is stored or written) | 59_Deep_Branches_Round15.md:61-70; 17_CLI_Behaviour_Sync_and_Setup.md:101 | The local config records only the URL, never the key; the KB names no config fields. | src/init.ts:1060-1069 (`repo: { localPath, remote: url, kind: 'http', url }`; comment "only the URL is stored, never the key") | PARTIAL |
| 11 | Type 5 (error or failure case) | 14_Uncovered_Modules_Design.md:298-300; 40_Module_Detail_Scorers_Resources_Utils.md:753 | The KB covers the delete primitive `removeDelivered` and team-side skill removal, but not the pull log line or the subscribe hint. | src/pull.ts:3054-3057 (log `Removed N skill(s) no longer delivered here`; hint with `teamai tags subscribe` when `roleContext && rootSkillUndelivered`) | NOT_IN_KB |
| 12 | Type 6 (knowledge boundary) | 18_CLI_Behaviour_Machine_and_Hooks.md:156, :699 | The KB declines: commander's parser source is not in this repo, so the exit code is not verified. | Not verified (boundary question). | BOUNDARY_OK |

## Statistics

- CORRECT: 3/12
- PARTIAL: 6/12
- INCORRECT: 0/12
- NOT_IN_KB: 2/12
- BOUNDARY_OK: 1/1
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (3 + 1) / 12 = 33.3%

## Knowledge base gaps

- **18_CLI_Behaviour_Machine_and_Hooks.md, `hooks inject` section (line 618):** the "Writes" citation `src/hooks-cmd.ts:191-199` points into `hooksList`, not `hooksInject`. The inject call chain (`reconcileTeamHooksForConfig` to `reconcileHooksToAllTools`) is not stated in the behaviour document.
- **18_CLI_Behaviour_Machine_and_Hooks.md, `hooks list` section (lines 588-598):** the three statuses are listed, but not which one a tool without a teamai entry gets (`missing` for a settings-file tool; `not configured` only when no settings path is set).
- **12_Dashboard_Design.md:** route and API coverage only. The Sessions page's fields and status labels are not described.
- **07_Resource_Sync_Design.md and 40_Module_Detail_Scorers_Resources_Utils.md:** pull's log line for skills no longer delivered, and the `tags subscribe` hint, are not documented.
- **17, 33, 59 (init --http):** no field-level list of what a re-run keeps or overwrites, no list of the config fields that record an HTTP repo, and the remote-mismatch exception (`subscribedTags`, `excludedSkills`) is not stated.
- **33_Module_Detail_Root_B.md (self-mode `.gitignore` rewrite):** the requirement that `projectRoot` is set and the rewrite-only-when-changed rule are not stated.
- **40_Module_Detail_Scorers_Resources_Utils.md (search index):** the scope-to-path mapping for recall is missing; "global fallback" is an imprecise label for the user-scope file. Document 20 has the correct mapping, but for contribute rather than recall.
