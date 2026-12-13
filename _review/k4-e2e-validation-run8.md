# K4 E2E validation, run 8

Baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (checked with `git rev-parse HEAD` in the teamai-cli checkout; clean status). Step A used knowledge base files only. Step B used Grep-equivalent searches and Read on the repository; nothing was modified.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md, teamai remove section (lines 73-106) | Self mode and dry run use a knowledge worktree or preview checkout decided in src/remove.ts:52-60; the entry (remove.ts:16-82) validates input and maps failures to exit 1, and removeCore (93-399) does the removal and PR. | src/remove.ts:52-60 (self mode and dry run branch; withKnowledgeWorktree at :60); entry validation :21-42; error mapping :62-76; core starts :93. Helper lives in src/utils/reports-branch.ts:301. | CORRECT |
| 2 | Type 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md, section 7.2 (lines 482-496) | src/skill-content.ts resolves, renders and refuses skill content (skillGet, skillPath, notFound, refuseBlocked); src/index.ts:332-359 only registers the commands and options and delegates. | src/index.ts:332-350 (registration and delegation); src/skill-content.ts:464-469 (notFound), :499 (skillGet), :578 (stdout), :588 (skillPath). | CORRECT |
| 3 | Type 1 (component responsibility) | 12_Dashboard_Design.md (API-23, line 16) and 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 110) | The route owns the per-scope 30 s cache, coalesces concurrent requests per scope, and returns 200 or a 500 JSON error; building the context is delegated to getDashboardContext in src/viz.ts. | src/dashboard.ts:88 (contextRequests), :957-967 (coalescing), :45 (KB_SUMMARY_TTL_MS = 30_000), :975-998 (200 and 500 responses); src/viz.ts:678 (getDashboardContext). | CORRECT |
| 4 | Type 2 (call relationships) | 09_Sessions_and_Scoring_Design.md, Flow C (lines 124-127); 19_CLI_Behaviour_Workflows_and_Scoring.md, score --drain | score --drain goes through src/score-commands.ts:252-258 to drainHere in score-drain.ts, which starts teamai-finished-sessions on workflows.driver; the KB attributes label publishing only to score --push and the publish verb. | src/score-commands.ts:252-258; src/score-drain.ts:1-5 (header), :326-330 (publishRunRecords via publishPendingRecords, src/workflow/records.ts:560), :346-350 (publishLabels via LabelStore.publish). | PARTIAL |
| 5 | Type 2 (call relationships) | 10_Hooks_Design.md (Code entry, IF-09, line 146); teamai-cli-Deployment-Architecture.md (line 187) | The git hook runs `teamai hook-dispatch post-checkout --tool git`, which src/index.ts:1473 hands to hookDispatchCli (hook-dispatch-cli.ts:461); post-checkout handlers are at hook-handlers.ts:1444-1445. | src/git-hook.ts:53, :62, :70 (generated hook line with --tool git); src/index.ts:1473; src/hook-dispatch-cli.ts:461; src/hook-handlers.ts:1444-1445. | CORRECT |
| 6 | Type 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks.md, teamai bind-project section (lines 536-557) | bind-project --skip goes from index.ts:1571-1581 into the local-agent bind logic, which records __skipped__ and saves the binding; the KB gives line numbers but not the intermediate function names. | src/index.ts:1571-1581 (action calls bindCurrentProject); src/local-agent.ts:7685-7702 (bindCurrentProject, skip branch); :2137-2163 (persistWorkspaceBinding, with saveLocalAgentConfig at :2163). | PARTIAL |
| 7 | Type 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md, teamai remove section (lines 88-91) | Refused: --role applies only to teamai remove mcp; the command logs an error and exits 1 without removing anything. | src/remove.ts:37-42 (error text and exitCode 1); src/index.ts:417-421 (--role option, mcp only in help text). | CORRECT |
| 8 | Type 3 (allowed or refused) | 19_CLI_Behaviour_Workflows_and_Scoring.md, models configure (lines 101-104) | A member can set the API key of a team profile locally but cannot edit its name, protocol, base URL or models; that refusal is "Team model profiles are read-only; only their API key can be configured locally." | src/models-cmd.ts:509-511 (refusal, only when a field option is given); :551 (lock for the local key write). | CORRECT |
| 9 | Type 4 (data stored or written) | 19_CLI_Behaviour_Workflows_and_Scoring.md, models add (lines 87, 94-98) | The profile is saved to <teamai home>/models/models.yaml and the API key is stored in <teamai home>/models/values.json under local:<id>. | src/models-cmd.ts:487-490 (values[`local:${id}`], saveModelInputs, saveLocalProfiles); src/models/profile.ts:194-200 (getLocalProfilesPath, getLocalValuesPath). KB cites 486-488; code is 487-488 (one-line drift). | CORRECT |
| 10 | Type 4 (data stored or written) | 18_CLI_Behaviour_Machine_and_Hooks.md, bind-project (lines 553-557) | --skip records __skipped__ for the project, worktrees included, in ~/.teamai/local-agent/config.json under workspaceBindings keyed by workspace path, repository anchor and workspace root. | src/local-agent.ts:7701 (__skipped__ call); :2137-2147 (keys: resolvedPath, repoAnchor, workspaceRoot); :509-511 (getLocalAgentHome); :541-543 (getConfigPath, config.json). | CORRECT |
| 11 | Type 5 (error and exit code) | 17_CLI_Behaviour_Sync_and_Setup.md, section 7.2 (line 490) | For an unknown skill name, skill get prints "Skill not found: <name>" with an Available list on stderr and exits 1. | src/skill-content.ts:464-469 (notFound writes to stderr and sets process.exitCode = 1); :578 (stdout only on success). | CORRECT |
| 12 | Type 6 (knowledge boundary) | README.md, cognitive boundary, "Explicitly not covered" (third-party libraries) | The knowledge base does not cover Commander.js internals and records only how teamai calls it; no parser path is stated. | Not verified in code (boundary question; per instructions, no code check). | BOUNDARY_OK |

## Statistics

- CORRECT: 9/12 (Q1, Q2, Q3, Q5, Q7, Q8, Q9, Q10, Q11)
- PARTIAL: 2/12 (Q4, Q6)
- INCORRECT: 0/12
- NOT_IN_KB: 0/12
- BOUNDARY_OK: 1/1 (Q12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT 9 + BOUNDARY_OK 1) / 12 = 10/12 = 83.3%

## Knowledge base gaps

1. 09_Sessions_and_Scoring_Design.md, Flow C (lines 124-127): does not say that drain itself publishes pending labels and run records (src/score-drain.ts:326-356), nor name the run-record publisher (src/workflow/records.ts:560). Q4 is PARTIAL for this reason.
2. 18_CLI_Behaviour_Machine_and_Hooks.md, teamai bind-project (lines 536-557): gives file:line only, with no intermediate function names (bindCurrentProject, persistWorkspaceBinding, saveLocalAgentConfig). Q6 is PARTIAL for this reason.
3. 18_CLI_Behaviour_Machine_and_Hooks.md, line 106: the self-mode knowledge worktree claim is tagged [not verified] for the directory, and the helper withKnowledgeWorktree (src/utils/reports-branch.ts:301) is not named.
4. 10_Hooks_Design.md, IF-09 and code entry: never names src/git-hook.ts, which generates the actual git hook line (git-hook.ts:53, :62, :70). The exact git command is only inferred from the generic `--tool <tool>` form.
5. 19_CLI_Behaviour_Workflows_and_Scoring.md, models add (line 98): cites the key write as models-cmd.ts:486-488; the code is at 487-488. Minor line drift only.

Repository was not modified. No runtime command was run against ~/.teamai or the team repo.
