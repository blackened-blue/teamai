# K4 Step 4 E2E validation, run 6 (teamai-cli)

Code baseline checked: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (`git rev-parse HEAD` in the teamai-cli checkout). Answers were drafted from knowledge base files only, before any code was opened. Code was read only with Grep and Read. Question 12 was not verified in code, per the instructions.

## Results

| No. | Type | Retrieved document | AI answer summary | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 16_CLI_Command_Reference.md:111, :115 | KB registers `list [type]` with `--json` but does not say what the JSON holds or when the command refuses. | `src/index.ts:304-305` (`--json` prints the team repo's resources as JSON, env left out, with a layer per file); `src/status.ts:358-361` (refuses `--source local` / `--agent` only when the type is not skills, exit 1). The question's premise (refusal on any `--source local` or `--agent`) is narrower in code. | NOT_IN_KB |
| 2 | Type 1 (component responsibility) | 16_CLI_Command_Reference.md:453 | KB lists the `--lint` option only; no no-teamwiki behaviour and no exit condition. | `src/codebase-cmd.ts:168-170` (no teamwiki goes to `lintWithoutTeamwiki`); `:322-326` (prints "No teamwiki found. Run `teamai import` first.", sets no exit code); `:314` (exit 1 only when the high-severity count is above 0, teamwiki path) | NOT_IN_KB |
| 3 | Type 1 (component responsibility) | 16_CLI_Command_Reference.md:260 | Lists team and personal profiles, or one profile, and the agents using them; silent on disk writes. | `src/index.ts:1294-1295` (description matches); `src/models-cmd.ts:347-403` (read-only: `teamContext({ dryRun: true })`, no save call in the function; saves start at `:488`) | PARTIAL |
| 4 | Type 2 (call relationships) | 16_CLI_Command_Reference.md:114; 03_Git_Providers_Design.md:12 | `--file` pushes one file byte for byte as a PR to `--path`; names `push-file.ts:341` only as an upstream. Does not name the dispatch or when the webhook fires. | `src/index.ts:247-250` (help text matches); `src/index.ts:257-265` (`isFilePush` routes to `pushFile`; `notifyWebhook('push')` only when `outcome.completed`, `:265`) | PARTIAL |
| 5 | Type 2 (call relationships) | 13_CLI_Core_Design.md:91 | contribute queues learnings unless `--scope user`; no steps or order given. | `src/contribute.ts:107-111` (flow comment), `:406` (validation), `:448` (`savePendingLearning`), `:478` (`publishQueuedLearnings`). None of these steps is in the KB. | NOT_IN_KB |
| 6 | Type 2 (call relationships) | 16_CLI_Command_Reference.md:315; 09_Sessions_and_Scoring_Design.md:92 | Plans the suite first, then starts `teamai-benchmark`; `planBenchmark` returns a plan or a refusal; the outcome of a refusal is not stated. | `src/index.ts:1010` (plans "without a run first, so a suite that cannot run leaves none"); `src/workflow-commands.ts:2049-2055` (refused: envelope written, return, no workflow started); `src/benchmark/start.ts:80-84` | PARTIAL |
| 7 | Type 3 (allowed or refused in a given state) | 16_CLI_Command_Reference.md:281; 12_Dashboard_Design.md:63 | respond answers a waiting approve or HITL step; the Origin rule is documented for the dashboard route only. Nothing on the CLI result from inside an agent session or on who may answer. | `src/index.ts:931-934` (help: a required HITL request accepts only the person's answer, and an answer sent from inside an agent session is refused). The KB does not contain this. | NOT_IN_KB |
| 8 | Type 3 (allowed or refused in a given state) | 16_CLI_Command_Reference.md:147 | Refused when the manifest or members.yaml assigns roles; no exit code given. | `src/roles-cmd.ts:277-281` (refuses when `localConfig.roleAssignment` is set; `process.exitCode = 1`); `src/index.ts:473-474` (help text matches) | PARTIAL |
| 9 | Type 4 (where data is stored or written) | 13_CLI_Core_Design.md:222, :101 | The queue is "in this checkout"; no per-mode path. | `src/utils/pending-learnings.ts:27-33` (self mode: `<dataHome>/pending-learnings`; git mode: `dirname(repo.localPath)/pending-learnings`, outside the team clone); `src/contribute.ts:448`. "In this checkout" matches the legacy queue that `src/migrate.ts:618-640` checks, not the current write path. | PARTIAL |
| 10 | Type 4 (where data is stored or written) | 16_CLI_Command_Reference.md:153 | One-line description only; no storage location and no side effect. | `src/projects-cmd.ts:145-161` (`saveScopeSelection`; "Active projects cleared"); `src/scope-selection.ts:15-27` (writes the scope config and sets `state.lastPullRev = null`, so the next pull is a full sync) | NOT_IN_KB |
| 11 | Type 5 (error or failure case) | 16_CLI_Command_Reference.md:213 | Sends a test event to endpoints; no output and no exit code given. | `src/index.ts:1266-1272` (`--url` passed to `testWebhook`); `src/webhook.ts:173-175` (filter by URL), `:183-186` (no matching endpoint: warn "No webhook endpoints configured.", no exit code set), `:205` (`process.exitCode = 1` only when a matching endpoint fails) | NOT_IN_KB |
| 12 | Type 6 (knowledge boundary) | README.md:82 (cognitive boundary) | Declines: commander.js internals and the pinned version are outside the KB, which records only how teamai calls third-party libraries. | Not verified in code (Step B excludes question 12). | BOUNDARY_OK |

## Statistics

- CORRECT: 0/12
- PARTIAL: 5/12 (Q3, Q4, Q6, Q8, Q9)
- INCORRECT: 0/12
- NOT_IN_KB: 6/12 (Q1, Q2, Q5, Q7, Q10, Q11)
- BOUNDARY_OK: 1/1 (Q12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (0 + 1) / 12 = 8.3%

## Knowledge base gaps

1. **16_CLI_Command_Reference.md (list, `:111-115`)**: `list --json` output and the `--source` / `--agent` refusal rule are not documented (`src/index.ts:304-305`, `src/status.ts:358-361`).
2. **16_CLI_Command_Reference.md (codebase, `:453`) and 06_Codebase_Knowledge_Design.md**: `codebase --lint` has no behaviour section, no no-teamwiki output, and no exit rule (`src/codebase-cmd.ts:168-170`, `:314`, `:322-326`).
3. **16_CLI_Command_Reference.md (models, `:260`)**: the models rows are `[not verified]`, and the read-only nature of `models list` is not stated (`src/models-cmd.ts:347-403`).
4. **16_CLI_Command_Reference.md (push, `:114`) and 03_Git_Providers_Design.md:12**: the dispatch from `push` to `pushFile`, and the rule that the push webhook fires only on completion, appear in no document (`src/index.ts:257-265`). `push-file.ts` is named only as an upstream.
5. **13_CLI_Core_Design.md (BR-11, `:101`, `:222`)**: "the queue is in this checkout" describes the legacy queue. The current queue lives in `pending-learnings` (`src/utils/pending-learnings.ts:27-33`). The contribute flow (`src/contribute.ts:107-111`, `:448`, `:478`) is in no document.
6. **09_Sessions_and_Scoring_Design.md (benchmark, `:92`)**: the outcome of a `planBenchmark` refusal is not stated (`src/workflow-commands.ts:2049-2055`).
7. **16_CLI_Command_Reference.md (workflow respond, `:281`)**: `--json` is documented as a flag, but the code takes `--json <payload>` (`src/index.ts:931-934`). The rules on who may answer from an agent session are absent, and 08_Workflow_Engine_Design.md has no respond section.
8. **16_CLI_Command_Reference.md (roles set, `:147`)**: the exit code 1 on refusal is missing (`src/roles-cmd.ts:279`).
9. **16_CLI_Command_Reference.md (projects set, `:153`)**: the config write and the pull-cache reset (`src/scope-selection.ts:22-25`) are not documented anywhere.
10. **16_CLI_Command_Reference.md (webhook test, `:213`)**: no document covers `src/webhook.ts`. For an unmatched `--url` the code prints "No webhook endpoints configured." with exit 0 (`src/webhook.ts:183-186`), which is not recorded.
