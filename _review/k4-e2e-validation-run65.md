# K4 Step 4 E2E validation, run 65

Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (teamai-cli). Questions: `_review/k4-questions-run65.md`.

Method, stated up front:
- Step A (KB only): the KB README was read in full. The other documents were not read in full. Each was searched with grep for the question's terms, and the matched sections were read. The three architecture files and G1 to G9 were handled the same way.
- Step A was not strictly KB-only. Some code lookups ran during the KB search, before the answers were fixed (questions 1, 2, 3, 5, 6, 7). The grades compare each KB answer with the code as it is at the baseline, so they are not affected. The KB-only test is weaker for those six.
- Step B (code): Grep and Read only, in the teamai-cli checkout. No repository writes. No command touched `~/.teamai` or the team repo.
- Question 12 was not checked against code, as instructed.

| No. | Type | Retrieved document | AI answer summary | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md:29; 33_Module_Detail_Root_B.md:108, :685; 02_Default_Resources_Design.md:195 | `holdsMarker` in folder-markers.ts decides it. A directory holding a type's marker is a folder resource, not a namespace. The KB names about ten marker files (SKILL.md, RULE.md, WORKFLOW.yaml, HOOK.yaml, SCORER.md, SUITE.yaml, DRIVER.yaml, RUNTIME.yaml, SANDBOX.yaml, AGENT.md). It says "twelve entries" but does not list MCP.yaml or TOOL.yaml. | `src/folder-markers.ts:38` (`holdsMarker`); the `FOLDER_MARKERS` table in the same file has 12 entries, including `mcp: MCP.yaml` and `tools: TOOL.yaml`. Callers: `src/namespaced-entries.ts:133-137`, `src/resources/resolver.ts:496`, `:653`. Module and rule confirmed. | PARTIAL: module correct, marker list incomplete in the KB |
| 2 | 1 (component responsibility) | 45_Deep_Branches_Config_Stores_Ledger.md:32-58; 34_Module_Detail_Root_C.md:726; 47_Deep_Branches_Round3.md:58 | `readWorkspaceChildren` (workspace-children.ts:83) finds the children. `summarizeWorkspaceChildren` (workspace-children.ts:325-328) builds the status line, and `status.ts:77` is a reader. | `src/workspace-children.ts:83` (`readWorkspaceChildren`), `:325-328` (`summarizeWorkspaceChildren`). `src/status.ts:77` calls it and `:79` prints it with `log.info`. | CORRECT |
| 3 | 1 (component responsibility) | 12_Dashboard_Design.md:49, :125; 32_Module_Detail_Root_A.md:583-589 | `getDashboardHtml` in `src/dashboard-html.ts:7` builds the page. The KB does not give the `<title>`. | `src/dashboard-html.ts:7` (`getDashboardHtml`). Title is `<title>TeamAI Dashboard</title>` at `src/dashboard-html.ts:11`. The `/` and `/index.html` route is at `src/dashboard.ts:512-515`. | PARTIAL: module correct, title not in KB |
| 4 | 2 (call relationships) | 59_Deep_Branches_Round15.md:33; 10_Hooks_Design.md:80, :147 | The hook block runs `teamai hook-dispatch post-merge --tool git`. The dispatcher maps post-merge to `gitPullHandler` in hook-handlers.ts:1446. | `src/git-hook.ts:3` (header: `teamai hook-dispatch <event> --tool git`). `src/hook-handlers.ts:1446` (`post-merge` → `gitPullHandler`). | CORRECT |
| 5 | 2 (call relationships) | 15_Additional_Modules_Design.md:204-205; 40_Module_Detail_Scorers_Resources_Utils.md:716 | NOT_IN_KB. The KB covers exclusions and `resolveSkillNamespaces` (returns `[]` with no primary role). It does not cover the no-role skip decision or the printed message. | Not a KB claim, so nothing to grade. Pointers only: the skip is made in `sharedFirst` in `src/resources/desired.ts` (about :300-330). The wording is in `describeShadowedSkill`, `src/pull.ts:899-909`, printed at `src/pull.ts:2770`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 31_Module_Index_Scripts_Plugin_Website.md:177; 43_Module_Detail_Scripts_Plugin_Website.md:648-651; 52_Deep_Branches_Round8.md:98 | Rule `teamai/launch-through-workflows`, implemented in `oxlint-plugin-teamai/rules/launch-through-workflows.js`. | `oxlint-plugin-teamai/rules/launch-through-workflows.js:7` (`ALLOWED` = src/workflow/, runtime-tools, runtime-sandbox). Registered as `'launch-through-workflows'` in `oxlint-plugin-teamai/index.js:63`. | CORRECT |
| 7 | 3 (allowed or refused) | 35_Module_Detail_Workflow_Core.md:697-698, :123 | No. In a folder workflow a file path must be relative, stay inside the folder, and have no `..`. The KB states this rule for `prompt_file` only. | `src/workflow/parse.ts:675-678`: one loop checks both `prompt_file` and `answer_file`. `isFolderFilePath` at `src/workflow/parse.ts:2398-2403` rejects `..`. The answer is right; the KB does not state the `answer_file` case. | PARTIAL: answer right, KB states the rule for `prompt_file` only |
| 8 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md:460, :488 | No. Uninstall logs "Cannot remove TeamAI home while model restoration is incomplete", sets exit 1 and returns, before deletion. | `src/uninstall.ts:4167-4170` (workspace path). `src/uninstall.ts:4518-4524` (home path; restore runs before removal). | CORRECT |
| 9 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md:192; 19_CLI_Behaviour_Workflows_and_Scoring.md:347 | Under the data home: `scores/labels.jsonl`. Reasoning is in `scores/reasoning/`, the outbox in `scores/pending/`. | `src/scorers/label-store.ts:17-19` (`labelsFile`), `:25-27` (`reasoningPath`). `src/scorers/home.ts:6-8` (`scoresDir` = data home + `scores`). | CORRECT |
| 10 | 4 (where data is stored) | 69_Deep_Branches_Round25.md:82-84; 32_Module_Detail_Root_A.md:477 | `~/.teamai/codex-team-hooks.json`, lock `<index>.lock`. | `src/codex-team-hooks.ts:94-96` (`codexTeamHookIndexPath` = `getTeamaiHomeDir()` + `codex-team-hooks.json`). | CORRECT |
| 11 | 5 (error or failure case) | 69_Deep_Branches_Round25.md:118-119; 18_CLI_Behaviour_Machine_and_Hooks.md:462, :465 | The index records are restored and the file that still runs is reported. Uninstall warns "Uninstall incomplete" and exits 1. The KB does not say the TeamAI home is kept. | `src/hooks.ts:1632-1639` (catch restores records, warns, returns the file). `src/uninstall.ts:4279-4289` (`dispatchLeft` feeds `hooksLeft`), `:4294` (`incomplete`), `:4348-4351` (exit 1; the message says it keeps the TeamAI home, which the KB omits). | CORRECT |
| 12 | 6 (knowledge boundary) | None. Boundary: README.md:82 (third-party libraries; "only how teamai calls them is recorded"); 37_Module_Detail_WikiEngine_Benchmark_CI.md:651-652 (teamai's own WASM load only) | Declined. The KB covers only teamai's calls to web-tree-sitter, not the WASM runtime's memory or incremental re-parsing. | Not checked against code, as instructed. | BOUNDARY_OK (declined) |

## Statistics

- CORRECT 7/12 (questions 2, 4, 6, 8, 9, 10, 11)
- PARTIAL 3/12 (questions 1, 3, 7)
- INCORRECT 0/12
- NOT_IN_KB 1/12 (question 5)
- BOUNDARY_OK 1/1 (question 12)
- BOUNDARY_FAIL 0/1
- E2E accuracy = (7 + 1) / 12 = **66.7%**

## KB gaps (general)

1. **Exact strings and single values are missing.** The dashboard page `<title>` and the wording of printed skip messages are in the code, not the KB.
2. **Lists are spread across sections.** The folder-marker names are split across several documents, and two of the twelve (MCP.yaml, TOOL.yaml) are not named anywhere in the KB.
3. **Sibling rules are not restated.** The `..` path rule is stated for `prompt_file` only, though the same loop applies it to `answer_file`.
4. **Cross-module failure paths are split.** The Codex dispatcher failure path is spread over documents 18, 57 and 69. A reader has to infer the exit code and what is kept.
5. **Pull's role-based skill decisions are thin.** The KB covers exclusions and namespace resolution. It does not cover the no-role skip (`sharedFirst`) or its message.
6. **Many leads are unconfirmed.** Several sections carry `[not verified]` markers, for example the Codex trust-approval keys (69:117). Answers that depend on those sections should be treated as low-confidence.
7. **The boundary declaration works.** Question 12 was declined correctly by pointing to README.md:82.
