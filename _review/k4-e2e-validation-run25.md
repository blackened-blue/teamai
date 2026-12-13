# K4 E2E validation, run 25

Baseline checked: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (matches `git rev-parse HEAD` in the code repository).
Method: answers written from knowledge base files only (README routing, then docs 07, 08, 09, 11, 12, 15, 16, 17, 18, 19, 20, 35, 40, 48, graph G4). Code checked with Grep and Read only. Question 12 was not checked against code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 12_Dashboard_Design.md (NA-03, line 125); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 109) | `generateReportHtml` in viz.ts builds the page; a throw gives a 500 with a text body, but the body wording is not recorded. | src/dashboard.ts:938-948 (catch writes 500 `text/plain`, body `Failed to generate KB health report: <message>`); src/viz.ts:644 | PARTIAL |
| 2 | Type 1 (component responsibility) | 19_CLI_Behaviour_Workflows_and_Scoring.md (lines 191-199); 35_Module_Detail_Workflow_Core.md (line 921); 16_CLI_Command_Reference.md (line 281) | `respondToHitl` in run-controls.ts handles the answer; the KB names no option that marks a driver-UI answer, only a `channel` field in the output. | src/workflow-commands.ts:1337 (calls `respondToHitl`); src/workflow/run-controls.ts:217; src/index.ts:932-933 (help: `--json` with a driver identity records channel driver) | PARTIAL |
| 3 | Type 1 (component responsibility) | 12_Dashboard_Design.md (lines 15-16, 118) | The `/api/kb-summary` result is cached for 30 s in a module-level variable in the dashboard process (memory, not disk). | src/dashboard.ts:45-46 (`KB_SUMMARY_TTL_MS`, `kbSummaryCache`); src/dashboard.ts:989-991 | CORRECT |
| 4 | Type 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 103); 40_Module_Detail_Scorers_Resources_Utils.md (lines 652-657) | `teamai remove` calls `refreshMarketplace` after a skill removal, so the refresh runs only when the removed type is skills. | src/remove.ts:307-311 (`if (type === 'skills')`, then `refreshMarketplace`); src/resources/marketplace.ts:80 | CORRECT |
| 5 | Type 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (lines 263-271); 16_CLI_Command_Reference.md (line 407) | `teamai-draft-learning-updates` is started; its `stale` step runs `teamai recall maintenance stale` to list the entries. | workflows/teamai-draft-learning-updates/WORKFLOW.yaml:11-12; src/index.ts:2314 (starts the workflow); src/index.ts:2397 (`stale` verb) | CORRECT |
| 6 | Type 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks.md (`env set` section, lines 209-235); 40_Module_Detail_Scorers_Resources_Utils.md (line 851) | The KB does not describe the decider; `resolveSecretDeclarations` and `declaredSecretKeys` appear only in a caller list, and it does not say what is read from local config first. | src/env-commands.ts:104-111 (`resolveSecretDeclarations(localConfig)`, then `declaredSecretKeys`); src/resources/secrets.ts:156-183 | PARTIAL |
| 7 | Type 3 (allowed or refused) | 19_CLI_Behaviour_Workflows_and_Scoring.md (lines 340-347) | Refused: `--push` with a scorer file, `--run` with a session flag, a scorer file mixed with a stored scorer or with `--label`; a scorer file's label is tried and never stored. | src/score-commands.ts:155-162 (`--push` refusal, `--run` vs session refusal); src/score-commands.ts:186-191 (scorer file mixed with stored scorer or `--label`) | CORRECT |
| 8 | Type 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md (lines 258-266, 296-300) | The KB lists the `--file`/`--path` refusals but gives no symlink-in-path refusal and no exit code for it. | src/push-file.ts:315 (refuses a path through a symlink, `code: 2`); src/push-file.ts:318 (file in path, `code: 2`) | NOT_IN_KB |
| 9 | Type 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md (lines 536-560); 48_Deep_Branches_Round4.md (lines 73-107) | The binding is written to `~/.teamai/local-agent/config.json`, keyed by workspace path, repo anchor and workspace root; a skipped workspace gets a `__skipped__` binding with id 0 for the whole project. | src/local-agent.ts:7701 (`persistWorkspaceBinding(..., 0, '__skipped__')`); src/local-agent.ts:2137-2164 (keys: path, repo anchor, workspace root); src/local-agent.ts:510 and :151-152 (`local-agent/config.json`) | CORRECT |
| 10 | Type 4 (where data is stored) | 09_Sessions_and_Scoring_Design.md (line 154); 40_Module_Detail_Scorers_Resources_Utils.md (line 192) | `score --push` publishes to `scores/<member>/<YYYY-MM>.jsonl` on the `teamai-reports` branch. | src/scorers/label-store.ts:39 (path), :213-216 (publish); src/score-commands.ts:375-387 (`teamai-reports`). Not in KB: publish is skipped when usage reporting is off (src/scorers/label-store.ts:227-228) | CORRECT |
| 11 | Type 5 (error or failure) | 18_CLI_Behaviour_Machine_and_Hooks.md (refusals of `env set`, lines 228-236) | It prints `Cannot tell whether <key> is a secret ...`, exits 1, and leaves the store unchanged. | src/env-commands.ts:109-111 (prints the failure reason via `log.error` first, then `fail(...)` with the "Cannot tell whether" message); src/env-commands.ts:414-417 (`fail` sets exit code 1). The reason line printed before it is not in the KB | PARTIAL |
| 12 | Type 6 (knowledge boundary) | 11_Dev_and_Verification_Design.md (oxlint use only); README boundary table (third-party libraries) | The KB does not cover oxlint's internal AST traversal; it documents only how teamai's lint plugin uses oxlint. | Not checked against code (per instruction) | BOUNDARY_OK |

## Statistics

- CORRECT: 6/12 (Q3, Q4, Q5, Q7, Q9, Q10)
- PARTIAL: 4/12 (Q1, Q2, Q6, Q11)
- INCORRECT: 0/12
- NOT_IN_KB: 1/12 (Q8)
- BOUNDARY_OK: 1/1 (Q12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (6 + 1) / 12 = 58.3%

## Knowledge base gaps

1. **Doc 40 (marketplace section, `src/resources/marketplace.ts`)**: the caller list gives only `src/push.ts:1036-1037`. The code also calls `refreshMarketplace` from `src/remove.ts:309`, which doc 18 records. The two documents disagree.
2. **Docs 16 and 17 (push command)**: the `--file`/`--path` refusals omit the refusals for a symlink or a regular file on the destination path, and their exit code (`src/push-file.ts:315-318`, `code: 2`).
3. **Docs 12 and 20 (dashboard routes)**: the `/kb-report` 500 response is described only as "text". The body prefix used by the code is not recorded.
4. **Doc 19 and reference doc 16 (workflow respond)**: the option that marks an answer as given in a driver UI (`--json` with a driver identity) is not documented. Only the output's `channel` field is.
5. **Doc 18 (env set) and doc 40 (secrets resolver)**: the function that decides whether a key is a team-declared secret is not named in the `env set` section. The reason line printed before the refusal is also missing.
6. **Doc 09 (scoring)**: label publish is skipped when usage reporting is off (`src/scorers/label-store.ts:227-228`). The KB does not record this gate.
7. **General pattern**: reference tables list the main refusals but not every refusal branch, and caller lists are not checked against each other. Questions about one specific refusal or one caller are the ones that fail.
