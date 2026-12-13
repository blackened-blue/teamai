# K4 end-to-end validation, run 191

Method: questions in `_review/k4-questions-run191.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (CodeBuddy team hooks, OpenCode and OMP hooks, model profiles, git exclude, skill exclude, scope selection, webhooks, local agent config) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 57); 32_Module_Detail_Root_A.md (lines 454–458) | `src/codebuddy-team-hooks.ts`. `parseCodebuddyTeamGate` parses the CodeBuddy team hook command and decodes the base64url project gate in it. | `parseCodebuddyTeamGate` (`src/codebuddy-team-hooks.ts:50`) matches `CODEBUDDY_TEAM_GATE_RE` and decodes the gate from the capture group (`:54`). | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`opencode-hooks.ts`, line 718) | `OPENCODE_MCP_FILE` is `teamai-mcp.json`, read in the project's `.opencode` directory. | `OPENCODE_MCP_FILE = 'teamai-mcp.json'` (`src/opencode-hooks.ts:48`). | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`omp-hooks.ts`, lines 694–700) | The generated source forwards OMP events to `teamai hook-dispatch <event> --tool omp`. The KB does not say how the CLI entry is embedded. | `buildOmpExtensionSource` (`src/omp-hooks.ts:87-88`) builds a launcher from `process.execPath` and `resolveCliEntry()`, so the source embeds the CLI entry. | PARTIAL (dispatch right; CLI entry embedding not recorded) |
| 4 | 1 (component responsibility) | Searched all knowledge-base files for `syncTeamModelProfiles`; no passage. The nearest passage is 19_CLI_Behaviour_Workflows_and_Scoring.md (lines 90–92), which covers `models list` output only. | Not in the KB. | `syncTeamModelProfiles` (`src/models-cmd.ts:741`) syncs each agent to its team model profile and is called from `src/pull.ts:2293`. | NOT_IN_KB |
| 5 | 2 (call relationships) | Searched for `withOwnerLines`; no passage. 15_Additional_Modules_Design.md (line 258) covers `gitTracks` and `keepsTrackedCopy` only. | Not in the KB. | `withOwnerLines` (`src/git-exclude.ts:189`) is imported by `src/git-exclude-delivered.ts:15`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 211); 17_CLI_Behaviour_Sync_and_Setup.md (lines 571, 617); 38_Module_Detail_Providers_Dashboard_Maintenance.md (line 880) | `teamai roles set` and `teamai projects set` call `saveScopeSelection`; the dashboard distribution module also calls it. | `saveScopeSelection` is called from `src/roles-cmd.ts:333`, `src/projects-cmd.ts:156` and `src/dashboard/distribution.ts:235, :241`. | CORRECT |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (line 194); 15_Additional_Modules_Design.md (line 196) | No. `skill exclude remove` edits only the member's own `LocalConfig.excludedSkills` list; the team repo is not changed. | `excludeRemove` (`src/exclude.ts:80-102`) removes names from `config.excludedSkills` and saves that scope config only. | CORRECT |
| 8 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md (lines 519, 697) | In `teamai.yaml` under `sharing.webhooks`, with `endpoints[]`. | `loadWebhookConfig` (`src/webhook.ts:147-152`) reads the sharing webhooks from the team config, loaded from the local repo path, or auto-detected when there is no local config. | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 121, 157, 173) | `gitExcludeFile` returns the exclude file that git reports for the repository (`.git/info/exclude`) with `root` and `prefix`. The KB does not say which file a linked worktree gets. | `gitExcludeFile` (`src/git-exclude.ts:242`) uses `checkoutLocation`, then `git rev-parse --git-path info/exclude` (`:223-241`). The linked-worktree result was not traced. | PARTIAL (general resolution right; the linked-worktree case not recorded) |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (lines 531–532) | Not in the KB. The KB covers only the `disabled: true` case, which returns `null`. | `readJson` (`src/utils/fs.ts:303-316`) returns `null` on a parse failure and logs a warning. The rest of `loadLocalAgentConfig` (`src/local-agent.ts:1032-1114`) was not traced for an invalid file. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai models list` with 50 profiles. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | README.md (cognitive boundary: the repository does not run a receiver) | Declined: the repository shows the payload `sendWebhook` posts, not that a receiver accepts it. | Nothing to verify: a receiver is outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 1, 2, 6, 7, 8)
- PARTIAL: 2 (rows 3, 9)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 4, 5, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **`syncTeamModelProfiles` (row 4).** No knowledge-base passage names it or describes the model-profile sync at pull time (`src/pull.ts:2293`).
- **`withOwnerLines` (row 5).** No passage names it or the git exclude owner-block writer that imports it.
- **OMP CLI entry (row 3).** The KB does not say the generated source embeds the resolved CLI entry in its launcher (`src/omp-hooks.ts:88`).
- **Linked worktree exclude file (row 9).** The KB does not say which exclude file a linked worktree uses.
- **Invalid local agent config (row 10).** The KB does not describe `loadLocalAgentConfig` on an unparseable file.

## Stop rule

Run 191 scored 58.3%. It does not add a set at or above 80%.
