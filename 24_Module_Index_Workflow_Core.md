# 24. Module Index: Workflow Core (src/workflow)
<!-- search-anchor: Module Index: Workflow Core (src/workflow), src/workflow/admission.ts, src/workflow/attempt-marker.ts, src/workflow/attempt-result.ts, src/workflow/cache.ts, src/workflow/cli-start.ts, src/workflow/clone.ts, src/workflow/confined-launch.ts, src/workflow/confined-place.ts, src/workflow/confined-step.ts, src/workflow/delivery-ledger.ts, readDiagnostics, for_each, read_only_dirty -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md) (chapter 4, components C1 to C13)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | The top-level files of src/workflow and its drivers, with their roles and main exports. |
| **Architecture layer** | As assigned per file in the table |
| **Upstream components** | Callers are listed per module where the code shows them; see the component documents |
| **Downstream components** | See each file's role and export in the table |
| **Code entry** | The main export cited per row |
| **Core mechanisms** | Not applicable as a summary; see the file rows |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | See the component documents for each file's data |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



**Scope:** every non-test file directly in `src/workflow/` (59 files) and in `src/workflow/drivers/local/` and `src/workflow/drivers/skill/` (15 files). Total: **74 files**.
**Excluded:** `conformance-interpreter.ts`, `limits-conformance.ts` and the `conformance/` folder (conformance tests); the subfolders `discovery/`, `fleet/`, `place/`, `runtimes/` and `steps/` (outside this index's scope). No `*.test.ts` file exists under `src/workflow/`.
**Commit:** `56fabd9e8e7493efc140133ed095131e6ef26f8f`
**Repo root for citations:** `/Users/blackened-blue/Desktop/codespaces/teamai-cli/`
**Generated:** 2026-11-28

Citations are repo-relative `file:line` and point at the main export's declaration line. Each was checked with a Read at that line. Component IDs follow the [Workflow Engine design](./08_Workflow_Engine_Design.md) numbering (C3 = Workflow engine, C8 = Sessions and scoring, C10 = Runtimes).

## Index

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| src/workflow/admission.ts | Decides what a run admits before it runs: a cached workflow, or a `from` step's workflow output, with secret values kept out and delivery checked. | admitWorkflow, Candidate, Admitted | C3 | src/workflow/admission.ts:43 |
| src/workflow/attempt-marker.ts | Reads and writes the attempt marker (`<run>/<attempt>`) in the environment, and the evidence that tells a process which attempt or nested run it belongs to. | markedAttempt, attemptEnv, nestedStart | C3 | src/workflow/attempt-marker.ts:20 |
| src/workflow/attempt-result.ts | Writes and masks an attempt's result file so the copy kept on disk carries no run secret. | AttemptResult, AttemptResultBody | C3 | src/workflow/attempt-result.ts:60 |
| src/workflow/cache.ts | Syncs the team's workflow definitions and folders from the pulled checkout into the local workflow cache, and loads cached workflows by name. | syncWorkflowDefinitions, loadCachedWorkflow, listCachedWorkflows | C3 | src/workflow/cache.ts:298 |
| src/workflow/cli-start.ts | Starts a workflow as one of the CLI's own automatic starts, recorded with no agent evidence and as started by `cli`. | startAsCli | C3 | src/workflow/cli-start.ts:11 |
| src/workflow/clone.ts | Zod schemas for the clone place a step opens with `workspace: { clone }`: commit, team selection and clone place. | ClonePlaceSchema, TeamSelectionSchema, CloneTeamSchema | C3 | src/workflow/clone.ts:64 |
| src/workflow/confined-launch.ts | Runs a prompt confined to one readable directory on the member's machine: which confined tools are installed, their levels, and the env and home a run gets. | runConfined, confinedOffers, installedConfinedTools | C10 | src/workflow/confined-launch.ts:195 |
| src/workflow/confined-place.ts | Checks the directory a `workspace: { confined }` step runs in, under `$TEAMAI_RUN_DIR`, and reads the `confined.json` in it that sets the level. | decideConfined, ConfinedFileSchema, checkConfinedDir | C3 | src/workflow/confined-place.ts:197 |
| src/workflow/confined-step.ts | Runs a confined lease of a step on the first of its tools that resolves a model, on a driver or a step runtime that answers confined prompts. | runConfinedStep, runConfinedStepOnRuntime, ConfinedStepEnd | C3 | src/workflow/confined-step.ts:137 |
| src/workflow/delivery-ledger.ts | Holds the run's delivery bookkeeping (next delivery, unresolved create, completion) apart from locks and network calls. | nextDelivery, completeDelivery, resolveCreate | C3 | src/workflow/delivery-ledger.ts:46 |
| src/workflow/delivery-schema.ts | Zod schemas for the delivery data a run file and snapshot keep: commit ids, delivery receipt and unresolved create. | DeliveryReceiptSchema, UnresolvedCreateSchema, CommitIdSchema | C3 | src/workflow/delivery-schema.ts:9 |
| src/workflow/describe.ts | Describes a workflow for a start: its inputs, which steps need an AI tool, and the gates and facts a driver must answer. | describeWorkflow, needsAiTool, WorkflowDescription | C3 | src/workflow/describe.ts:159 |
| src/workflow/driver-name.ts | Parses a driver name from `--driver` or `workflows.driver` into a reserved driver, a host driver or an external definition. | parseDriver, DriverNameSchema, LOCAL_DRIVER | C3 | src/workflow/driver-name.ts:32 |
| src/workflow/engine.ts | The workflow engine's run lifecycle: starts runs, leases steps to drivers, takes their reports and settles runs. No file header; role read from the exported entry points. | startRun, leaseNext, reportAttempt | C3 | src/workflow/engine.ts:1534 |
| src/workflow/ephemeral-scope.ts | Builds a temporary config and data home for a run started where no `teamai init` serves the directory, and removes it when the run ends. | EphemeralScope | C3 | src/workflow/ephemeral-scope.ts:59 |
| src/workflow/expression.ts | The workflow expression language: parses and evaluates `if` conditions and template reads over inputs, steps and items, with JSON type helpers. | evaluateExpression, parseExpression, jsonType | C3 | src/workflow/expression.ts:829 |
| src/workflow/failure-codes.ts | The list of every failure code teamai sets on a step or run, which run records keep only when listed here. | FAILURE_CODES, FailureCode, isFailureCode | C3 | src/workflow/failure-codes.ts:11 |
| src/workflow/fan-out.ts | Rules for `for_each` steps: the items a step runs, how item instances are added, and the step's settled result. | expandItems, addItems, itemsSettled | C3 | src/workflow/fan-out.ts:48 |
| src/workflow/folder.ts | Reads a workflow folder (`workflows/<name>/WORKFLOW.yaml` and its files) as hashed, size-limited text, and pins and prunes such folders. | WorkflowFolder, WORKFLOW_MARKER | C3 | src/workflow/folder.ts:228 |
| src/workflow/handoff.ts | Moves a run between installs through teamai-reports: publishes a run's state, claims or takes over an offered run, and reconciles copies taken over. No file header; role read from export names. | publishRun, claimRun, resumeRun | C3 | src/workflow/handoff.ts:266 |
| src/workflow/judge-work.ts | Lists a run's passes that a judge can judge, and which of them this install judges for the scorers their steps list. | judgeablePasses, scoredPasses, ScorablePass | C3 | src/workflow/judge-work.ts:27 |
| src/workflow/kept-setting.ts | Resolves a `workflows` member setting (`retention`, `driver`) level by level, skipping a wrong value with a warning. | resolveKeptSetting, KeptValue | C3 | src/workflow/kept-setting.ts:15 |
| src/workflow/lease-wire.ts | Zod schema for the lease `next` answers with, which every driver parses with one schema. | LeaseWireSchema, ConfinedLeaseSchema, LeaseIdSchema | C3 | src/workflow/lease-wire.ts:25 |
| src/workflow/leftovers.ts | Finds and deletes the git branches, worktrees and kept refs a settled run leaves behind, according to `workflows.retention`. | sweepLeftovers, cleanUpSucceededRun, restoreRecordedBranches | C3 | src/workflow/leftovers.ts:679 |
| src/workflow/limits.ts | Computes the deadlines of a run, its steps and their leases, and the token budgets they spend against. | ownDeadline, runDeadline, startLimits | C3 | src/workflow/limits.ts:32 |
| src/workflow/loop.ts | Rules for `loop` on steps and workflows: loop ranges, the loop problems pull rejects, and the round decisions the engine applies. | stepLoops, loopProblems, decideRound | C3 | src/workflow/loop.ts:53 |
| src/workflow/member-tools.ts | Returns the AI tools a member names for a scope (TEAMAI_AI_TOOL, then project and machine `ai.tool`), most specific first. | memberTools, MemberTool, CallError | C3 | src/workflow/member-tools.ts:21 |
| src/workflow/output.ts | The output schema shorthand a step declares, and the check that a reported output matches it. | outputMismatch, OutputSchemaSchema, BundleSchema | C3 | src/workflow/output.ts:22 |
| src/workflow/parse-context.ts | YAML and diagnostic helpers shared by the parser modules: the ParseContext, node location, and diagnostics for unknown or undeclared keys. | ParseContext, locate, WorkflowFiles | C3 | src/workflow/parse-context.ts:50 |
| src/workflow/parse-hitl.ts | Normalizes an `approve` or `choose` declaration into one HITL request, with YAML-key diagnostics. | parseHitl | C3 | src/workflow/parse-hitl.ts:7 |
| src/workflow/parse-roles.ts | Checks a workflow file's roles (`defaults.role` and step role): where they reach a copy, with problems reported at the step. | roleDiagnostics | C3 | src/workflow/parse-roles.ts:181 |
| src/workflow/parse.ts | Parses a workflow YAML file into a definition or diagnostics, including its folder files and its expression reads. | parseWorkflow, formatDiagnostic, workflowFolderName | C3 | src/workflow/parse.ts:236 |
| src/workflow/part-of-step.ts | Records a run started inside a `command` step's attempt as part of that step, so stopping the attempt also finds the run. | commandStepPart, recordPart, partsOf | C3 | src/workflow/part-of-step.ts:30 |
| src/workflow/pr-delivery.ts | Pull request delivery for a step: reads the branch and host, creates or finds the PR, and returns the outcome without writing to the run. | deliverPr, findDelivered, deliveredCi | C3 | src/workflow/pr-delivery.ts:89 |
| src/workflow/pr-url.ts | Zod schema for a pull request URL that is safe to store: https, no credentials, query or fragment, at most 512 characters. | PrUrlSchema, sanitizePrUrl, PrUrl | C3 | src/workflow/pr-url.ts:9 |
| src/workflow/protocol.ts | The workflow protocol in process: the calls behind `workflow start`, `next`, `report`, `respond`, `retry` and `cancel`, for every driver. | WorkflowClient, inProcessClient, StartedRunSchema | C3 | src/workflow/protocol.ts:74 |
| src/workflow/reads.ts | Parse-time diagnostics for what each `if` and template reads, checked against the declared inputs, the steps it needs and the declared output fields (`readDiagnostics`, with its doc comment at lines 129 to 132). | readDiagnostics, splitReads, conditionDiagnostics | C3 | src/workflow/reads.ts:133 |
| src/workflow/records.ts | Builds and publishes privacy-preserving run records on teamai-reports, one per run at start and at end, from an allowlist of fields. | publishRunRecords, buildStartRecord, WorkflowRunRecord | C3 | src/workflow/records.ts:386 |
| src/workflow/requirements.ts | The `requires:` block on steps and in `defaults`, and the negotiation that matches a step's needs to a driver's offer. | RequirementsSchema, negotiate, mergeRequirements | C3 | src/workflow/requirements.ts:24 |
| src/workflow/reserved-drivers.ts | The driver names teamai keeps for its own use (local, skill, none, fleet, host), written in one place. | RESERVED_DRIVERS, isReservedDriver | C3 | src/workflow/reserved-drivers.ts:7 |
| src/workflow/retention.ts | `workflows.retention`: parses how long a settled run's leftovers stay and resolves the value across config levels. | resolveRetention, parseRetention | C3 | src/workflow/retention.ts:58 |
| src/workflow/run-controls.ts | Answers a HITL question, cancels a run, retries a step and ends runs that are part of an attempt, for callers that supply provenance. No file header; role read from export names. | respondToHitl, cancelRun, retryStep | C3 | src/workflow/run-controls.ts:217 |
| src/workflow/run-location.ts | Finds a run's config and an attempt's run across this machine's project partitions. | projectPartitions, findRunConfig, findAttemptRun | C3 | src/workflow/run-location.ts:19 |
| src/workflow/scope.ts | The workflows inside a run and the step instances directly in each: the Scope type, top and child scopes, and step definitions. | Scope, topScope, childScope | C3 | src/workflow/scope.ts:15 |
| src/workflow/session-apps.ts | The coding-agent apps (Paseo, T3 Code) whose sessions can start a workflow on the app's own driver, and how to detect one from env. | SESSION_APPS, sessionAppOf, SessionApp | C8 | src/workflow/session-apps.ts:6 |
| src/workflow/shell-command.ts | Runs a command step's shell command in its own process group, with timeout and signal handling, and reports how it exited. | runShellCommand, startGroupedCommand, shellArgv | C3 | src/workflow/shell-command.ts:33 |
| src/workflow/snapshot.ts | The run state one install hands to another on teamai-reports: its schema, parser, projection and definition hash. | parseSnapshot, projectRun, snapshotPath | C3 | src/workflow/snapshot.ts:178 |
| src/workflow/step-model.ts | Resolves which model a prompt step runs on: its own `model`, the tool's deployed agent model, `defaults.model`, or the tool default. | chooseStepModel, StepModelSchema, loadDeployedAgent | C3 | src/workflow/step-model.ts:94 |
| src/workflow/step-path.ts | Parses a step instance path such as `a.b[2].c` into its segments. | parseStepPath, INDEX | C3 | src/workflow/step-path.ts:15 |
| src/workflow/step-state.ts | Schemas for a step's state inside a run file, and the transitions that lease, start, succeed, fail, cancel or settle a step. | StepStateSchema, start, settled | C3 | src/workflow/step-state.ts:288 |
| src/workflow/store.ts | The run store on disk: run ids, the paths of run, attempt and lock files, and reading and updating run state under a lock. | readRun, updateRun, takeRunLock | C3 | src/workflow/store.ts:504 |
| src/workflow/team-pin.ts | The team revision a run starts from (newest pushed team commit, plus a patch for local edits), so the run reads team files at a fixed pin. | TeamPin, PinRead | C3 | src/workflow/team-pin.ts:20 |
| src/workflow/template.ts | Parses and renders `{{ ... }}` templates in prompts, env values and `with` values, reading inputs, steps, with, run and item. | parseTemplate, renderValue, stepExpressions | C3 | src/workflow/template.ts:143 |
| src/workflow/types.ts | The workflow and run type definitions: WorkflowDefinition, RunState, WorkflowFailure and the admitted-workflow types. Header calls it the "v1alpha1 local-driver subset" (not checked against current code). | WorkflowDefinition, RunState, WorkflowFailure | C3 | src/workflow/types.ts:358 |
| src/workflow/usage-limits.ts | Handles a step that stops on its tool's usage limit: the capped wait for the reset, the book of kept limits, and handing the run on. | UsageLimits, UsageLimitBook, WhenIdle | C3 | src/workflow/usage-limits.ts:294 |
| src/workflow/whole-workflow.ts | Decides whether a `workflow:` step can go to one runtime whole as one attempt, and which of its steps run a command or prompt. | wholeFit, WholeRun, wholeRunDefinition | C3 | src/workflow/whole-workflow.ts:27 |
| src/workflow/workspace.ts | Plans a step's workspace (branch names, copy and clone contracts, which steps write which branch). Runs no git; a driver creates the worktree. | planWorkspace, resolvedRoleOf, deliveryProblem | C3 | src/workflow/workspace.ts:895 |
| src/workflow/worktree.ts | Git worktrees and git calls for workflow steps under `.teamai/workflow-worktrees`: ensures a step's worktree, commits and pushes its work. | ensureWorktree, commitWork, git | C3 | src/workflow/worktree.ts:891 |
| src/workflow/writes.ts | Checks a command step's `writes` paths, so changes under them in a read-only checkout are kept rather than failing with `read_only_dirty`. | Writes | C3 | src/workflow/writes.ts:56 |
| src/workflow/drivers/local/local-driver.ts | The local driver: runs a workflow on this machine by leasing steps, launching their commands, prompts and runtimes, and reporting back. | runLocalDriver, LocalDriverOptions, LocalHitl | C3 | src/workflow/drivers/local/local-driver.ts:491 |
| src/workflow/drivers/skill/child-brief.ts | Writes the brief a child agent works one prompt step from, and reads the result it leaves for the attempt's report. | writeChildBrief, readChildResult, ChildResult | C3 | src/workflow/drivers/skill/child-brief.ts:46 |
| src/workflow/drivers/skill/child-model.ts | Picks the model the child of a prompt step runs on, for the session's tool. | pickChildModel | C3 | src/workflow/drivers/skill/child-model.ts:13 |
| src/workflow/drivers/skill/engine-replies.ts | Parses the engine's envelopes (answers to next, respond and report) into the reply each transition row takes, and reads a lease. | engineReply, readLease, startedOf | C3 | src/workflow/drivers/skill/engine-replies.ts:90 |
| src/workflow/drivers/skill/job.ts | Saves and reads each runner's job file: its attempt's lease, masked, kept beside the attempt. | readJob, writeJob | C3 | src/workflow/drivers/skill/job.ts:25 |
| src/workflow/drivers/skill/journal.ts | Appends the `runs/<run>/journal.jsonl` line for each skill-driver call a session makes, holding ids and codes only. | journalCall | C3 | src/workflow/drivers/skill/journal.ts:151 |
| src/workflow/drivers/skill/literals.ts | Every command line the skill driver prints, built only in this module, and the permission patterns that pre-approve them. | startLiteral, invocationOf, generatedStartPatterns | C3 | src/workflow/drivers/skill/literals.ts:54 |
| src/workflow/drivers/skill/preflight.ts | Before a run starts: what describe asks the person, and whether a start carries every answer it needs. | checkStartAnswers, needsTool, StartAnswer | C3 | src/workflow/drivers/skill/preflight.ts:110 |
| src/workflow/drivers/skill/session-host-profiles.ts | The session host question's options, and the profile each host runs steps with (children, who makes places, child agents). | SESSION_HOST_PROFILES, SESSION_HOST_CHOICES, sessionOffers | C3 | src/workflow/drivers/skill/session-host-profiles.ts:41 |
| src/workflow/drivers/skill/skill-driver.ts | Entry of the skill driver: parses each `workflow start`, `next` and `report --driver skill` call and runs it against the run. | runSkillCall, parseSkillCall, skillContext | C3 | src/workflow/drivers/skill/skill-driver.ts:460 |
| src/workflow/drivers/skill/skill-runner.ts | The detached runner of one attempt: prepares its place, runs its command or offers its prompt, reports it, and holds `runner.lock` for its life. | runRunner, detachedRunners | C3 | src/workflow/drivers/skill/skill-runner.ts:94 |
| src/workflow/drivers/skill/skill-state.ts | Reads and writes `runs/<run>/skill.json`, the skill driver's state between calls. | readSkillState, writeSkillState, newSkillState | C3 | src/workflow/drivers/skill/skill-state.ts:326 |
| src/workflow/drivers/skill/tick.ts | The shell around the transitions: takes the run lock, reads and saves skill.json, calls the protocol for each effect and feeds answers back. | runTick, foreground, poll | C3 | src/workflow/drivers/skill/tick.ts:149 |
| src/workflow/drivers/skill/transitions.ts | The skill driver's state machine as rows: each row takes one kind of input and returns the new state and the effects to apply. | TRANSITIONS, judgedBy, TransitionRow | C3 | src/workflow/drivers/skill/transitions.ts:35 |
| src/workflow/drivers/skill/turn.ts | What the skill driver prints: a describe reply, a turn, or an error that names the literal to run instead. | turnOf, errorOf, SkillError | C3 | src/workflow/drivers/skill/turn.ts:498 |

## Not verified

- **Purpose source:** each Role comes from the file's header comment or its first 28 lines, plus its export names. Function bodies were not read.
- **Non-main exports:** the Main exports column lists names only. Only the Citation line was checked with Read.
- **No file header:** `engine.ts`, `cache.ts`, `handoff.ts`, `run-controls.ts`, `drivers/local/local-driver.ts`, `output.ts` and `reads.ts` have no header comment in their first 28 lines. Their roles come from export names. `reads.ts` is described by the doc comment on `readDiagnostics` (lines 129 to 132).
- **types.ts header:** the phrase "v1alpha1 local-driver subset" was copied from the header and not checked against the current code.
- **Component assignment:** a judgement call. `confined-launch.ts` is put in C10 and `session-apps.ts` in C8. Files that call git providers or the tool layer (`pr-delivery.ts`, `worktree.ts`, `confined-step.ts`, `member-tools.ts`) stay in C3.
- **Header references not checked:** the `docs/dev/workflow-engine.md` pointers and the lint rule names (for example `teamai/workflow-failure-codes`) in file headers were not followed.
- **Exclusions:** the conformance files and subfolders listed in the scope note were not indexed. Their contents are not described here.
- **Commit:** the index describes the tree at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. The working tree was not compared to it beyond the file list.
