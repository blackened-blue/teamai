# Deep Branches, Round 19
<!-- search-anchor: Deep Branches, Round 19, src/workflow/parse.ts, src/workflow/engine.ts, src/scorers/label-store.ts, src/exclude.ts, src/config.ts, src/workflow/requirements.ts, src/workflow/limits.ts, src/workflow/scope.ts, src/index.ts, src/utils/duration.ts, on_limit, budget_exceeded, loadLocalConfig, end_turn, settleScope, budgetSpent, durationMs, reasoningPath, labelVersion, appendOne, for_each, max_turns -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: budget and on_limit end_turn, header timeout diagnostic, exclude scope resolver, score reasoning file layout |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Commit: 56fabd9e8e7493efc140133ed095131e6ef26f8f (teamai-cli). All paths are relative to the repository root. Every `file:line` below was read in this round. Items that could not be traced name what was searched.

## 1. Budget and on_limit end_turn

**Rule.** A `budget` on a step that sets `on_limit: end_turn` never fails that step with `budget_exceeded`. On a prompt step the budget ends the agent's turn, and the step succeeds with the limit it reached. On a workflow step the budget becomes an allowance that the prompts inside spend, and spending it stops what is still pending under that step, which is not a failure. A `for_each` step cannot carry `on_limit`, so its budget keeps failing it.

**Parse-time rules.**
- `on_limit` accepts only `end_turn` or `fail` (`src/workflow/parse.ts:1981-1983`, `src/workflow/requirements.ts:39`).
- On a prompt step, `on_limit` needs a `timeout`, `max_turns` or `budget` to end the turn at (`src/workflow/parse.ts:1993-1994`).
- On a workflow step, `on_limit` needs a `timeout` or `budget`, which its prompts spend (`src/workflow/parse.ts:1995-1996`).
- On a for_each step, `on_limit` is rejected (`src/workflow/parse.ts:1991-1992`).
- A step `budget` is allowed only on a workflow step, or on a prompt step with `on_limit: end_turn`. Any other `budget` is a diagnostic (`src/workflow/parse.ts:754-755`). A prompt step with a budget and no `on_limit` therefore fails to parse.

**Result by step kind.**
- Prompt step: `turnLimits` sets `limits.budget = { tokens }` when the step is `end_turn` (`src/workflow/limits.ts:261-276`). The lease carries it (`src/workflow/engine.ts:1726`, `src/workflow/engine.ts:1743`). When the turn reaches the limit, the driver reports `limit: budget`, and the step succeeds (`src/workflow/requirements.ts:43-44`, `src/workflow/engine.ts:3464-3473`, `src/workflow/engine.ts:3651`). The step state records the limit (`src/workflow/step-state.ts:127-128`).
- Workflow step: `ownBudget` returns undefined when `onLimit === 'end_turn'` (`src/workflow/scope.ts:103-104`), so the step's own budget is not a scope budget (`src/workflow/scope.ts:125`, `src/workflow/scope.ts:136`). Instead `allowancesOf` adds `{ step, timeoutMs, tokens }` to the scope's allowances (`src/workflow/scope.ts:57-67`). The allowance is spent by prompt turns that end at a limit, and spent allowances stop pending steps without failing the run (`src/workflow/engine.ts:1293-1294`, `src/workflow/engine.ts:3651`, `src/workflow/limits.ts:305-310`).
- For_each step: `settleItems` fails the step with `budget_exceeded` once the items together spend more than the budget (`src/workflow/engine.ts:1186-1194`). Because `on_limit` is rejected there (`src/workflow/parse.ts:1991-1992`), this path never runs under end_turn.

**Ways an end_turn budget can still fail a step.**
1. The workflow file's own top-level budget. `childScope` adds `definition.budget` (`src/workflow/scope.ts:136`). `settleScope` fails the scope with `budget_exceeded` when `budgetSpent` exceeds it, and stops the steps under its prefix. The failure falls on the run, or on the step that runs the file (`src/workflow/engine.ts:1282-1291`). `budgetSpent` subtracts the limits-from offset (`src/workflow/limits.ts:143-145`).
2. An enclosing workflow's budget counts the tokens spent by end_turn steps inside it. `spentTokens` sums every step whose id starts with the scope's prefix (`src/workflow/limits.ts:45-48`, `src/workflow/limits.ts:72`). The enclosing `settleScope` check (`src/workflow/engine.ts:1284-1291`) then uses that sum.
3. Unmeasured tokens. A prompt step that succeeds under a budget with no token report fails with `budget_unmeasured`, unless the report carries `limit` or the step is interactive. The condition is at `src/workflow/engine.ts:3601`, the uncounted exception at `src/workflow/engine.ts:3604`, and the failure at `src/workflow/engine.ts:3607-3615`. A turn that ended at a limit is therefore not failed for missing tokens, but a turn that ended normally is.
4. A driver that cannot end the turn. `negotiate` records `on_limit` as unenforced and withholds the limits (`src/workflow/requirements.ts:577-578`). The lease then carries no budget, so the budget is not enforced by the lease. The step still runs. The gap is recorded as a best-effort requirement (`src/workflow/requirements.ts:132-133`).
5. A driver that reports no tokens and is held. A budgeted, non-interactive prompt is held when the driver has no `can.tokens` (`src/workflow/requirements.ts:549`). The budgeted flag is `step.prompt !== undefined && scope.budgeted` (`src/workflow/engine.ts:1739`). Hold is not failure, but the step does not run.

**Drivers that end the turn.** The local driver declares `end_turn: true` (`src/workflow/drivers/local/local-driver.ts:539`). The children session-host profile declares `end_turn: false` and `tokens: false` (`src/workflow/drivers/skill/session-host-profiles.ts:44`). On that profile a budgeted prompt is held (rule 5), and an unbudgeted one runs without turn limits (rule 4).

**Lease timeout under end_turn.** `turnTerms` gives a driver that can end the turn what is left of the step's own deadline. It does not add a budget (`src/workflow/engine.ts:1822-1836`).

**Not verified.**
- A driver stops a tool at its budget through the step launch. It meters each output line, and when the metered tokens exceed the budget it stops the tool (`packages/tool-launch/src/run-step-launch.ts:393`, `stopAt` at `:423-426`). The budget comes from the lease (`packages/runtime-tools/src/step.ts:123`), and the stop is reported as `stoppedBy: 'budget'`.
- An unenforced `on_limit` is recorded, not printed. `src/workflow/requirements.ts:577` adds it to `unenforced` and withholds the limits (`:578`). The run snapshot publishes the list (`src/workflow/snapshot.ts:293`), and benchmark results show it as a deviation (`src/benchmark/result.ts:304`). A grep found no printed message that names it.
- Nested steps are stored under prefixed ids. A child's step id is `${child.prefix}${inner.id}` (`src/workflow/engine.ts:1020`, `:1783`), and its pending entries are added the same way (`:3337`). `src/workflow/limits.ts:95` then reads the entries that fall under a prefix.

## 2. The invalid header timeout diagnostic

**Condition.** `parseTimeout` pushes a diagnostic when `durationMs` of the value's scalar text returns undefined (`src/workflow/parse.ts:1956-1960`). `durationMs` trims the text and matches `^(\d+)(ms|s|m|h|d)$` (`src/utils/duration.ts:1`). It returns undefined unless the product of the amount and unit is positive and a safe integer (`src/utils/duration.ts:4-10`). So `0s`, `1.5s`, `30` with no unit, `10 min`, and a non-scalar value all fail. A valid value such as `30s` is returned as milliseconds (`src/workflow/parse.ts:1957`, `src/utils/duration.ts:9`).

**Exact message.** `${field} must be a positive duration, such as 500ms, 30s, 10m, 2h, or 14d` (`src/workflow/parse.ts:1960`). The header passes `field = 'timeout'`, so the header message reads exactly:

`timeout must be a positive duration, such as 500ms, 30s, 10m, 2h, or 14d`

The header call site is `src/workflow/parse.ts:338-339`, and the stored value is `src/workflow/parse.ts:388`.

**Step call site.** A step's `timeout` passes `${field}.timeout` (`src/workflow/parse.ts:722-723`). The stored value is `src/workflow/parse.ts:1118`. The message then begins with that field path.

**Effect.** The diagnostic is an error. `parseWorkflow` returns `ok: false` whenever any diagnostic exists (`src/workflow/parse.ts:369`, `src/workflow/parse.ts:236-239`). The step's timeout is not stored, so the workflow is rejected rather than run without it.

**Not verified.**
- A step's `field` is `${at}${list}[${index}]` (`src/workflow/parse.ts:478`), where `list` is `steps` or `finally`. So a top-level step's timeout field is `steps[<index>].timeout` (the template at `:723` appends `.timeout`), and a nested step's field starts with its parent's path.

## 3. The exclude scope resolver

**Scope resolved.** `resolveExcludeScope` returns the `LocalConfig` that exclude commands read and write (`src/exclude.ts:12-16`).

**How.**
1. It first calls `detectProjectConfig(undefined, undefined, options)` (`src/exclude.ts:13`). That reads the project config for `process.cwd()` (`src/config.ts:1198`), resolving git anchors and the partition config first (`src/config.ts:1204-1206`). The result passes through `resolveLegacyRole` (`src/config.ts:1190`).
2. If no project config is found, it falls back to `requireInit(options)` and uses its `localConfig` (`src/exclude.ts:15`). `requireInit` loads through `loadLocalConfig` and throws if the config is missing or invalid (`src/config.ts:875-878`). `loadLocalConfig` reads the user config path, or an ephemeral config when `EPHEMERAL_CONFIG_ENV` is set (`src/config.ts:708-711`).

**Callers.**
- `excludeList` (`src/exclude.ts:36-38`) passes `dryRun: true`, so the read does not persist a migration.
- `excludeAdd` (`src/exclude.ts:52-53`) and `excludeRemove` (`src/exclude.ts:80-81`) pass the global options, which include `dryRun`.
- The CLI wires `exclude`, `exclude list`, `exclude add <skills...>`, and `exclude remove <skills...>` to these functions (`src/index.ts:362-368`, `src/index.ts:372-377`, `src/index.ts:379-386`, `src/index.ts:388-395`). The bare `exclude` command runs the list.

**Write side.** `saveExcludeScopeConfig` saves to the project scope when `localConfig.scope === 'project'`, and otherwise saves the local config (`src/exclude.ts:18-23`). It then clears `lastPullRev` in the state so the next pull does not take the unchanged-revision fast path (`src/exclude.ts:25-30`).

**Not verified.**
- `loadLocalConfig` (`src/config.ts:708`) reads `getUserConfigPath()` expanded (`src/config.ts:713`), which is `<teamai home dir>/config.yaml` (`src/types.ts:1988-1989`). An ephemeral config named by the run environment returns first (`src/config.ts:712`), so the file is not read in that case.

## 4. The score reasoning file

**Layout.** The label store header says the judge's reasoning lives at `reasoning/<labelVersion>.md` under the scores directory (`src/scorers/label-store.ts:2-3`). The path builder is `reasoningPath`, which returns `path.join(scoresDir(config), 'reasoning', `${id}.md`)` (`src/scorers/label-store.ts:25-27`). `scoresDir` is `path.join(getDataHome(config), 'scores')` (`src/scorers/home.ts:6-7`). So the path pattern is:

`<getDataHome(config)>/scores/reasoning/<labelVersion>.md`

**The name is labelVersion, not labelId.** The parameter of `reasoningPath` is named `id`, but both callers pass `labelVersion`:
- `appendOne` writes the reasoning file at `reasoningPath(config, version)` where `version = labelVersion(label)` (`src/scorers/label-store.ts:137`, `src/scorers/label-store.ts:139`).
- `score-answer` reads the path with `reasoningPath(config, labelVersion(label))` (`src/scorers/score-answer.ts:164`).

**labelVersion.** `labelVersion` is the sha256 hex digest of `canonicalJson(label)` (`src/scorers/label.ts:220-221`). Its doc comment says it names the reasoning file so a newer label never overwrites an older one's reasoning (`src/scorers/label.ts:216-219`). By contrast, `labelId` is the sha256 of the logical key (`src/scorers/label.ts:212-213`), and it names the pending outbox file (`src/scorers/label-store.ts:141`).

**Write rule.** The reasoning file is written only when `reasoning !== undefined` (`src/scorers/label-store.ts:139`). The label itself is appended to `labels.jsonl` in the same function (`src/scorers/label-store.ts:142`).

**Human labels.** A label whose judge is `human` returns before any reasoning path is shown (`src/scorers/score-answer.ts:158-161`).

**Not verified.**
- A model or stage label always carries reasoning, so its file exists. A model judge's answer requires a `reasoning` string (`src/scorers/batch.ts:46`), and a stage decision requires one (`src/scorers/score-stage.ts:23`, `src/scorers/score-labels.ts:177-178`). `appendOne` writes the file whenever `reasoning` is set (`src/scorers/label-store.ts:135-141`). Only a hand label lacks it.
- `getDataHome` (`src/types.ts:3876`) returns `localConfig.dataHome` when it is set, else `getTeamaiHome(scope, projectRoot)` (`:3883`). The reasoning files go under `<dataHome>/scores/reasoning` (`src/scorers/label-store.ts:25-27`, `src/scorers/home.ts:6-8`).
