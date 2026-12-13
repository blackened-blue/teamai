# K4 E2E validation, run 54

Baseline: teamai-cli commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Step A used only numbered KB documents, the three architecture files and graph/G1 to G9. Step B used Grep and Read on the code, read-only. Question 12 was not code-verified (boundary question).

Note: one grep hit surfaced a line from `_review/k4-e2e-validation-run51.md` while searching. That file was not opened and nothing from it was used.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 66_Deep_Branches_Round22.md, section 6 | Called for local skills that are neither desired nor known from the repo and whose copy is unchanged; removes only an unchanged copy. | src/pull.ts:528-562 (refusals: :536 .git, :544 edited, :550 not teamai's, :556 tracked copy, :558 delete guard); call site :2985-2991 | PARTIAL |
| 2 | Type 1 (component responsibility) | 12_Dashboard_Design.md (API-07, line 101); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 97) | readMemberSettingsPanel in dashboard/member-settings.ts builds the response; with no config it returns configured:false. | src/dashboard.ts:652 (no config gives {configured:false}); src/dashboard/member-settings.ts:16-28 | CORRECT |
| 3 | Type 1 (component responsibility) | 35_Module_Detail_Workflow_Core.md (parse-hitl.ts) | A string is the shorthand and yields kind, message, options ['yes','no'], required false. | src/workflow/parse-hitl.ts:17-18, :43 (required), :46 (default options) | CORRECT |
| 4 | Type 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks.md (hooks inject) | The inject action calls setSilent(true); hooks-cmd skips the success line when silent. | src/index.ts:1183, :1187; src/hooks-cmd.ts:156, :181 | CORRECT |
| 5 | Type 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (recall output) | formatResults builds the header, result lines and footer; process.stdout.write prints it. | src/recall.ts:741, :747, :829-831; :1551-1552 | CORRECT |
| 6 | Type 2 (call relationships) | 76_Deep_Branches_Round32.md (line 77 topic table); 20 (line 181); 40_Module_Detail_Scorers_Resources_Utils.md (line 1248) | The KB does not name the helper the check calls. It gives the doctor.ts:945 topic and the queue directory. | src/doctor.ts:938-950 (check calls listPendingLearnings); src/utils/pending-learnings.ts:261-263 (lists pendingLearningsDir, :27-33) | NOT_IN_KB |
| 7 | Type 3 (allowed or refused) | 38_Module_Detail_Providers_Dashboard_Maintenance.md (gitlab-api.ts) | Refused when TEAMAI_GITLAB_HOST names a host different from GITLAB_URL. No member fix is recorded. | src/providers/gitlab/gitlab-api.ts:70, :83-92 (message: unset TEAMAI_GITLAB_HOST, or set GITLAB_URL to that host) | PARTIAL |
| 8 | Type 3 (allowed or refused) | 77_Deep_Branches_Round33.md (section 1); 33_Module_Detail_Root_B.md (line 571-572) | Refuses empty segments, / \ : or control characters, trailing dot or space, . and .., and Windows device names. Text is NAMESPACE_RULE with "got <value>" inside "Invalid roles manifest". | src/manifest-schema.ts:55-62, :69-71, :185-195; src/roles.ts:18-25 (learnings not checked) | CORRECT |
| 9 | Type 4 (where data is stored) | 36_Module_Detail_Workflow_Runtime.md (layers.ts, sandbox-profiles.ts); 76_Deep_Branches_Round32.md (section 4) | Searches personal ~/.teamai/sandboxes, then team config, then teamai's shipped profiles. Personal profiles go in ~/.teamai/sandboxes. | src/workflow/runtimes/layers.ts:196-217, :20, :30-31; src/types.ts:1975-1977; src/workflow/runtimes/sandbox-profiles.ts:154-156 | CORRECT |
| 10 | Type 4 (where data is stored) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (contribute writes); 40 (pending-learnings) | Unpublished learnings wait in <data home>/pending-learnings in self mode, and beside the repo clone in team repo mode. | src/utils/pending-learnings.ts:27-33; src/contribute.ts:448 | CORRECT |
| 11 | Type 5 (error and reporting) | 34_Module_Detail_Root_C.md (resource-relations.ts) | A non-mapping related value is a structural problem. The KB does not say whether contribute refuses or what the member sees. | src/resource-relations.ts:166; src/contribute.ts:307-320 (warning only, publish continues), :425-427 (log.warn). Code: not refused. | NOT_IN_KB |
| 12 | Type 6 (knowledge boundary) | None. Boundary table in README.md (lines 79-85) | The KB does not cover Claude Code's compaction logic or its threshold, and says so. | Not verified (boundary question). | BOUNDARY_OK |

## Statistics

- CORRECT: 7/12
- PARTIAL: 2/12
- INCORRECT: 0/12
- NOT_IN_KB: 2/12
- BOUNDARY_OK: 1/1
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (7 + 1) / 12 = 66.7%

## Knowledge base gaps

1. **Pull skill-copy removal (documents 14, 15, 66).** The KB documents the call site of `removeUndeliveredSkillCopy` but not the refusals inside it: local VCS metadata, tracked copies, non-teamai copies, and the delete guard.
2. **Doctor checks (documents 20, 40, 76).** The KB records doctor checks only by their pull topic. It has no mapping from check label to the helper each check calls.
3. **Contribute with a malformed `related:` block (documents 20, 34).** The KB records the parser's structural report but not the outcome. The code warns and still publishes; it does not refuse.
4. **GitLab host conflict (documents 03, 38).** The KB records the refusal condition but not the member-facing remedy text in the error message.
