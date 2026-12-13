# K4 end-to-end validation, run 66

Scope: answers from the knowledge base only (no source repository read). Routing started at `README.md` (baseline `56fabd9e`, generated 2026-11-28). Questions: `_review/k4-questions-run66.md`. Code verification is left as "not checked" and results as "pending", per the run brief.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `13_CLI_Core_Design.md`, Flow B "teamai pull" and `notifyWebhook`; `18_CLI_Behaviour_Machine_and_Hooks.md`, "Other triggers" | The CLI entry `src/index.ts` (pull command at :269) dynamically imports `./pull.js` and calls `pull()` in `src/pull.ts:3777` (called at index.ts:283); the post-pull webhook `notifyWebhook('pull')` (index.ts:104) fires only after a completed run that is not `--silent` (index.ts:279-283). | not checked | pending |
| 2 | 1 (component responsibility) | `32_Module_Detail_Root_A.md`, section "default-driver.ts" ("Order of levels"); `08_Workflow_Engine_Design.md`, default-driver row; `09_Sessions_and_Scoring_Design.md`, `workflows.driver` row | `resolveDefaultDriver` (`src/default-driver.ts:23`) reads, in order, this scope's config, then `~/.teamai/config.yaml`, then the team's `teamai.yaml` (for `workflows.driver`), and falls back to `local`; the `--driver` flag is not read by the resolver. | not checked | pending |
| 3 | 1 (component responsibility) | `03_Git_Providers_Design.md`, "Host detection flow" and provider table row "git (generic)" | `detectProvider` (`src/providers/registry.ts:84`) calls `resolveHostProvider`, which returns the known platform, then a configured self-hosted GitLab, else the generic provider named `git` (registry.ts:147-150). | not checked | pending |
| 4 | 2 (call relationships) | `08_Workflow_Engine_Design.md`, Flow B "shortcut start (`runShortcut`)"; `teamai-cli-Technical-Architecture.md`, "No AI call outside a workflow" (lines ~120, ~525); `20_CLI_Behaviour_Knowledge_and_Dashboard.md`, `import --from-mr` | `runShortcut()` (`src/workflow-commands.ts:816`) starts the workflow run; the lint rule `teamai/launch-through-workflows` (`oxlint-plugin-teamai/rules/launch-through-workflows.js:7`, cited by the Technical Architecture document only) rejects an import of the launcher outside `src/workflow/`. | not checked | pending |
| 5 | 2 (call relationships) | `40_Module_Detail_Scorers_Resources_Utils.md`, "src/scorers/skill-routing.ts" and "defaultScorerRubric" (`:90-104`); `78_Deep_Branches_Round34.md`, section 1 "Default rubric resolution" | `routingScorers` (`src/scorers/skill-routing.ts:62-69`) uses the `teamai-routing` rubric, read through `defaultScorerRubric(config, name)` (`src/scorers/cache.ts:90-104`): the team file wins only when the last pull stored it and it passes `DefaultScorers.problems`, otherwise the shipped `scorers/<name>.md` is used. | not checked | pending |
| 6 | 3 (allowed or refused) | `12_Dashboard_Design.md`, BR-01, BR-02, NA-04, error table (403 rows) and "Common failures" item 2 | Refused: the request has a foreign `Origin`, so it fails the write guard and the server returns 403 with body `{"error":"Write requests must come from the local dashboard."}`; the decision is made by `isLocalWrite` (`src/dashboard/http.ts:31-45`), called from `src/dashboard.ts:505-509`. | not checked | pending |
| 7 | 3 (allowed or refused) | `18_CLI_Behaviour_Machine_and_Hooks.md`, section "teamai uninstall" (`--agent` bullet) and "What it removes" | Not removed: shared resources are removed only when the tool named by `--agent` is the last tool with teamai resources; the condition is in `src/uninstall.ts:3803-3812`, so with another tool still present, shared resources stay. | not checked | pending |
| 8 | 4 (where data is stored) | `08_Workflow_Engine_Design.md`, data model table ("Run record"); `teamai-cli-Deployment-Architecture.md`, scope table; `01_Shared_Utilities_Design.md`, data model (`partition.ts`) | One run record is `<dataHome>/workflows/runs/<runId>.json` (`src/workflow/store.ts:55`); the data home depends on scope: user scope uses `~/.teamai`, workspace scope uses `~/.teamai/projects/<slug>`, where slug = safe path prefix + `-` + first 16 hex of SHA-256 of the anchor (`src/utils/partition.ts:221-241`, `:274-275`). | not checked | pending |
| 9 | 4 (where data is stored) | `19_CLI_Behaviour_Workflows_and_Scoring.md`, `teamai score` (Writes) and `write` verb; `09_Sessions_and_Scoring_Design.md`, Labels row | Under the scores data directory (`<data home>/scores/`, `src/scorers/home.ts:6-8`): labels are appended to `labels.jsonl`, and a judge's reasoning for one label is written to `reasoning/<labelVersion>.md` (`src/scorers/label-store.ts:17-27`; the `write` verb names it `reasoning/<id>.md`, `:139`). | not checked | pending |
| 10 | 5 (error or failure) | `15_Additional_Modules_Design.md`, `syncScorerDefinitions()` ("What happens for one refused scorer"); `40_Module_Detail_Scorers_Resources_Utils.md`, `DefaultScorers` notes; `78_Deep_Branches_Round34.md`, section 3 | The refusal is by `DefaultScorers.problems()` in `src/default-scorers.ts` (variable check at :124-127, code `default_scorer_variable` at :134), recorded by the sync in `src/scorers/cache.ts:344-347` and logged as a warning (`:403-404`); the default still runs, because the refused override is deleted (`:398`) and `defaultScorerRubric` falls back to the shipped rubric (`:104`). | not checked | pending |
| 11 | 5 (error or failure) | `10_Hooks_Design.md`, "Error codes" section and "Exception handling" item 9 | Other handlers still run (each handler is isolated by `src/hook-dispatch.ts`); a timeout is rejected with `Handler "<name>" exceeded timeout of <ms>ms` (`hook-dispatch.ts:188`) and recorded as `timeout` (`:250`); the failure is logged by `src/hook-dispatch-cli.ts:442` to `~/.teamai/debug.log`, shown on the console only with `--verbose`, and the host sees no error code. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, "Explicitly not covered" (third-party libraries such as `commander`); `13_CLI_Core_Design.md`, `src/index.ts` row (global options :130, root `preAction` :133) | DECLINED: the knowledge base covers only how teamai calls `commander` (global options at `src/index.ts:130`, root `preAction` at :133), not commander's internal method that stores a global option or the order of its preAction hooks; consult the commander source in the installed package. | not checked | pending |

## KB gaps

1. **Q5:** the knowledge base traces `defaultScorerRubric` for `teamai-adoption` (round 34), not for the `teamai-routing` caller; the routing path is inferred from the shared function.
2. **Q8:** no function is named that chooses the data home from the run's scope; the workspace path is documented, but the selection call is not.
3. **Q9:** the reasoning filename is given as `<labelVersion>.md` in one document and `<id>.md` in another; the two were not reconciled.
4. **Q4:** the call from `src/import-from-mr.ts` into `runShortcut` is not traced explicitly; the lint rule's file is cited only in the Technical Architecture document.
5. **Q2:** the Workflow Engine and Sessions documents describe the driver levels only as "member scope and team config"; the exact order comes from the module-detail document alone.
6. **Q1:** the document does not define "completed run" for the webhook beyond the `--silent` condition.
7. **Q12:** third-party internals (commander) are outside the knowledge base by design.
8. **Freshness (all answers):** the baseline is `56fabd9e` (generated 2026-11-28); the run date is 2026-12-02, so each claim needs a source check under routing Rule 7.
9. **Code verification:** none performed, as the brief specifies; every result stays pending.

## Code verification (run 66, by the session that graded it, 2026-12-02)

Each answer was checked against the code at `56fabd9e`. Grades use the K4 scale.

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `src/index.ts:104` `notifyWebhook`, called at `:285` only when `!cmdOpts.silent && outcome.completed`. |
| 2 | CORRECT | `src/default-driver.ts:23` uses `resolveKeptSetting` (`src/workflow/kept-setting.ts:25-29`): scope config, then machine config `~/.teamai/config.yaml` (for non-user scope), then team `teamai.yaml`; falls back to `local` (`:39`). |
| 3 | CORRECT | `src/providers/registry.ts:147-148`: known host, then self-hosted GitLab, else `git`. |
| 4 | CORRECT | `runShortcut` at `src/workflow-commands.ts:816`; lint rule allows only the launcher's own folders (`oxlint-plugin-teamai/rules/launch-through-workflows.js:7`). |
| 5 | CORRECT | `src/scorers/skill-routing.ts:66` calls `defaultScorerRubric`; `src/scorers/cache.ts:90-104` uses the stored override only if it passes `DefaultScorers.problems`, otherwise the shipped file. |
| 6 | CORRECT | `src/dashboard/http.ts:31-47` `isLocalWrite` returns false for a foreign origin; `src/dashboard.ts:505-507` answers 403 with the quoted body. |
| 7 | PARTIAL | The conclusion is right: `includeShared = targetHasResources && !othersHaveResources` (`src/uninstall.ts:1589`). The answer cites `:3803-3812`, which is the sibling-checkout step, not the rule. |
| 8 | PARTIAL | The run path is right (`src/workflow/store.ts:55`). The data-home choice was not named: `getDataHome` (`src/types.ts:3876-3884`) returns the attached `dataHome`, else `getTeamaiHome(scope, projectRoot)`, which for project scope is `<projectRoot>/.teamai`, not `~/.teamai/projects/<slug>`. |
| 9 | CORRECT | `src/scorers/home.ts:6-7` (`<dataHome>/scores`), `labels.jsonl` (`label-store.ts:17-18`), and `reasoningPath(config, labelVersion(...))` writes `reasoning/<labelVersion>.md` (`:25-26`, `:139`). |
| 10 | CORRECT | `src/default-scorers.ts:131-134` refuses with `default_scorer_variable`; `src/scorers/cache.ts:344-347` records it; `:398` removes the refused override; `:404` logs the warning; `:104` falls back to the shipped rubric. The default still runs. |
| 11 | CORRECT | `src/hook-dispatch.ts:188` timeout message, `:250` records `timeout`; `src/hook-dispatch-cli.ts:442` logs at debug level (file), console only with `--verbose`. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 9/12, PARTIAL 2/12 (Q7, Q8), INCORRECT 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (9 + 1) / 12 = 83.3% (target at least 80%: met).

KB fixes made after this run: doc 18 (uninstall shared-resource rule cited at `src/uninstall.ts:1574-1589`), doc 08 (new row giving the data-home rule).
