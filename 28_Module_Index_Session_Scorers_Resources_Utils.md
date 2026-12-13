# Module Index: Session Flow, Scorers, Resources, Utils, Pkg
<!-- search-anchor: Module Index: Session Flow, Scorers, Resources, Utils, Pkg, src/utils/search-index.ts, src/session-flow/scrub.ts, src/scorers/evidence.ts, src/resources/agent-format.ts, src/resources/agents.ts, src/utils/cache-index.ts, src/utils/dedup.ts, src/utils/git.ts, src/utils/hook-source.ts, src/utils/iwiki-client.ts, teamai-score, ADAPTER_REGISTRY, teamai-finished-sessions, scoringUnavailable, EVIDENCE_GAPS, EVIDENCE_MAX_CHARS, evidenceDirOf, teamai-try-scorer, NamedSubject, AgentsHandler, ResourceHandler, HooksHandler -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md) (chapter 4, components C1 to C13)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Files in src/session-flow, scorers, resources, utils and pkg. |
| **Architecture layer** | As assigned per file in the table |
| **Upstream components** | Callers are listed per module where the code shows them; see the component documents |
| **Downstream components** | See each file's role and export in the table |
| **Code entry** | The main export cited per row |
| **Core mechanisms** | Not applicable as a summary; see the file rows |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | See the component documents for each file's data |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



- **Scope:** non-test `.ts` files under `src/session-flow/` (including `adapters/`), `src/scorers/`, `src/resources/`, `src/utils/` and `src/pkg/` (all subfolders). `*.test.ts` and `__tests__/` are excluded.
- **Commit:** `56fabd9e8e7493efc140133ed095131e6ef26f8f` (baseline `main` at the time of writing).
- **Files covered:** 173 (session-flow 21, scorers 44, resources 41, utils 58, pkg 9). One row and one citation per file: 173. Rows left open: 0.
- **Components:** C1 CLI core, C2 Resource sync, C5 Hooks, C8 Sessions and scoring, C9 Tool adapters, C12 Shared utilities (ids from `_review/k1-architecture-map.md`).
- **Conventions:** paths are relative to the repository root. `Main exports` lists up to three exported symbols chosen as the file's central ones; it is not a full export list. `Citation` is the line of the first listed main export (`export * from` for index files).


## session-flow (21 files, C8 except the two adapter files, C9)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/session-flow/adapters/index.ts` | Registers each session platform's adapter in `ADAPTER_REGISTRY` and resolves one by platform name or store directory. | `ADAPTER_REGISTRY`, `getAdapter`, `listInstalledPlatforms` | C9 | `src/session-flow/adapters/index.ts:55` |
| `src/session-flow/adapters/platform-facts.ts` | Maps each session platform to its tool facts and builds the command that resumes a session on it. | `SESSION_PLATFORM_FACTS`, `isSessionPlatform`, `resumeCommand` | C9 | `src/session-flow/adapters/platform-facts.ts:6` |
| `src/session-flow/agent-session.ts` | Finds, lists, reads and copies agent sessions across tools and workspaces, never overwriting a target; the copy path the migration uses. | `AgentSession`, `AgentSessionCopy`, `AgentSessionFound` | C8 | `src/session-flow/agent-session.ts:594` |
| `src/session-flow/archive.ts` | Restores a session another machine archived into a workflow step, and pushes a session copy to the team archive. | `openSessionArchive`, `archiveSessions`, `pushSession` | C8 | `src/session-flow/archive.ts:59` |
| `src/session-flow/captures.ts` | Records what a session ran as (agent, checkout, versions) at its start and stop, so later pulls do not change what is read back. | `SessionCaptures`, `SessionCaptureSchema`, `SessionCapture` | C8 | `src/session-flow/captures.ts:521` |
| `src/session-flow/finished-sessions.ts` | Lists the finished sessions of one data home that `teamai-finished-sessions` archives and judges, and starts that workflow per scope. | `FinishedSessions`, `FinishedSession`, `ShareableSession` | C8 | `src/session-flow/finished-sessions.ts:503` |
| `src/session-flow/index.ts` | Public re-export surface of session-flow: session IR types, migrate, search, sync, filesystem helpers and adapters. | `re-exports` | C8 | `src/session-flow/index.ts:10` |
| `src/session-flow/migrate.ts` | Builds the fidelity report and migration preview for a session copy, degrading thinking blocks for targets that lack them. | `fidelityFromSession`, `degradeThinkingBlocks`, `previewMigration` | C8 | `src/session-flow/migrate.ts:32` |
| `src/session-flow/register-gate.ts` | Decides whether this process registers the `teamai session` subcommands (argv contains `session`, or command-table mode). | `shouldRegisterSessionFlowCommands` | C8 | `src/session-flow/register-gate.ts:2` |
| `src/session-flow/scoring.ts` | Resolves the finished session a scoring names: a session on this machine, or one a member pushed to the team archive. | `nativeSession`, `pushedSession`, `TeamSession` | C8 | `src/session-flow/scoring.ts:99` |
| `src/session-flow/scrub.ts` | Redacts secrets and local paths from a session's IR before it is migrated or archived (source comments include Chinese). | `scrubSession`, `textScrubber`, `titleSpellsLocalPath` | C8 | `src/session-flow/scrub.ts:314` |
| `src/session-flow/search.ts` | BM25 keyword search with time decay over migrated sessions, weighting title, conversation and tool output separately. | `SessionSearchEngine`, `tokenize`, `SearchHit` | C8 | `src/session-flow/search.ts:200` |
| `src/session-flow/session-cmd-shared.ts` | Shared helpers for the session subcommands: prompts, repo identity, archive roots and listing text. | `listedCounts`, `confirmUnredactedArchive`, `sessionArchives` | C8 | `src/session-flow/session-cmd-shared.ts:30` |
| `src/session-flow/session-cmd.ts` | Registers the `teamai session` subcommands (migrate, push, pull, list, resume, search and related verbs). | `registerSessionFlowCommands` | C8 | `src/session-flow/session-cmd.ts:322` |
| `src/session-flow/session-evidence.ts` | Collects a workflow step's `out/` evidence for the team archive: text files masked, other files listed by name, type, size and hash. | `SessionEvidence`, `ArchivedEvidenceSchema`, `EvidenceFile` | C8 | `src/session-flow/session-evidence.ts:165` |
| `src/session-flow/session-migrate-cmd.ts` | Registers the `session migrate` command and its preview and copy flow. | `registerMigrationCommand` | C8 | `src/session-flow/session-migrate-cmd.ts:693` |
| `src/session-flow/session-policy.ts` | Resolves the per-run-mode policy (off, ask or auto) for capturing, scoring and publishing a member's sessions. | `SessionPolicy`, `SessionPolicies`, `PolicySource` | C8 | `src/session-flow/session-policy.ts:150` |
| `src/session-flow/session-publish.ts` | Publishes captured and step sessions under `sessions.publish` auto to teamai-reports, once each, and records what was archived. | `SessionPublish`, `StepSessionsPublished` | C8 | `src/session-flow/session-publish.ts:292` |
| `src/session-flow/session-work.ts` | Builds a finished session's judge work: one redacted read, the transcript and first prompt, and the session scorers that apply. | `SessionWork`, `judgedTranscript`, `judgeSession` | C8 | `src/session-flow/session-work.ts:588` |
| `src/session-flow/sync.ts` | Team session sync engine: repo identity, session naming, and the `sessions/` storage layout and indexes in the team repo or reports branch. | `getRepoIdentity`, `canonicalizeRemote`, `generateSessionName` | C8 | `src/session-flow/sync.ts:176` |
| `src/session-flow/task-candidates.ts` | Lists past sessions a benchmark suite could take a task from, with a size for each and a reason for each one left out. | `TaskCandidates`, `LEFT_OUT` | C8 | `src/session-flow/task-candidates.ts:194` |

## scorers (44 files, C8)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/scorers/adoption.ts` | Generates adoption questions: one scorer per recalled doc a finished session never opened. | `adoptionQuestions`, `adoptionScorerName` | C8 | `src/scorers/adoption.ts:106` |
| `src/scorers/attempts-upgrade.ts` | Carries the judge attempts of an older teamai version over as marks on upgrade, keeping each entry's state. | `carriedMarks`, `CarriedMark` | C8 | `src/scorers/attempts-upgrade.ts:130` |
| `src/scorers/batch.ts` | Decides which scorers of one pass share a judge call, and builds the key that groups them. | `batchesScorers`, `judgeCallKey`, `JudgeAnswerSchema` | C8 | `src/scorers/batch.ts:13` |
| `src/scorers/cache.ts` | Caches valid scorer definitions from the team repo and computes each scorer's rubric source hash. | `scorerSourceHash`, `SyncScorerOptions`, `SyncScorerResult` | C8 | `src/scorers/cache.ts:38` |
| `src/scorers/check-run.ts` | Runs a scorer's check at one commit in a clone the agent's work never touched, restoring protected paths first. | `runCheckAt`, `restoreProtected`, `writeAdded` | C8 | `src/scorers/check-run.ts:67` |
| `src/scorers/check.ts` | Defines what a check is and how it can end (causes and verdicts), classified once from the check step's report. | `CHECK_CAUSES`, `CheckVerdict`, `CHECK_RESULTS` | C8 | `src/scorers/check.ts:16` |
| `src/scorers/definition.ts` | Parses a scorer file or scorer folder (frontmatter labels, passing score, prompt) into a scorer definition. | `isScorerFile`, `STAGES`, `Stage` | C8 | `src/scorers/definition.ts:17` |
| `src/scorers/engine-hooks.ts` | The only door through which the workflow engine reaches scoring: check placement, stage evidence and scoring availability. | `prepareCheckPlace`, `stageEvidence`, `scoringUnavailable` | C8 | `src/scorers/engine-hooks.ts:34` |
| `src/scorers/evidence-dir.ts` | Reads and writes a group's evidence directory: `group.json`, isolation, stage records and `labels.json`. | `GroupRecord`, `EvidenceOutput`, `rubricsOf` | C8 | `src/scorers/evidence-dir.ts:54` |
| `src/scorers/evidence.ts` | Gap codes that the evidence a judge reads may carry (`EVIDENCE_GAPS`), the size limits on that evidence (`EVIDENCE_MAX_CHARS`), and the evidence directory of an attempt (`evidenceDirOf`). | `EVIDENCE_GAPS`, `EVIDENCE_MAX_CHARS`, `evidenceDirOf` | C8 | `src/scorers/evidence.ts:10` |
| `src/scorers/failure-links.ts` | Links a failing label's subject to the benchmark task that names it as a regression, or to learnings that name the session. | `FailureLinks`, `LinkedLearning` | C8 | `src/scorers/failure-links.ts:23` |
| `src/scorers/folder.ts` | Defines a scorer folder: its marker file, safe support-file paths, and the bounded read of `SCORER.md` with its files. | `SCORER_MARKER`, `ScorerFolderFileSchema`, `ScorerFolderFile` | C8 | `src/scorers/folder.ts:18` |
| `src/scorers/generated-questions.ts` | Generates the routing and adoption questions for a finished session, each named `teamai:<family>:<item>`. | `GeneratedQuestion`, `QuestionSession`, `QuestionLookup` | C8 | `src/scorers/generated-questions.ts:27` |
| `src/scorers/home.ts` | Locates the scores directory of a data home, locks its labels and marks files, and says when this install cannot score. | `scoresDir`, `scoresLocked`, `scoringUnavailable` | C8 | `src/scorers/home.ts:6` |
| `src/scorers/isolation.ts` | Computes the strictest judge isolation required across team, scorer, scope and machine settings. | `requiredIsolation`, `scorerIsolationSource`, `IsolationSetting` | C8 | `src/scorers/isolation.ts:30` |
| `src/scorers/judge-model.ts` | Chooses the model a judge launches with: the scorer's alias on the first tool that maps it, or the tool default. | `chooseJudgeModel`, `scorerModelUnavailableText`, `JudgeModelChoice` | C8 | `src/scorers/judge-model.ts:39` |
| `src/scorers/judges-here.ts` | Checks which of a set of scorers this machine has a judge for, at the isolation each one requires. | `verifiedScorers`, `judgeUnavailable` | C8 | `src/scorers/judges-here.ts:21` |
| `src/scorers/judging-workflows.ts` | Names teamai's default workflows that judge (`teamai-score`, `teamai-finished-sessions`, `teamai-try-scorer`). | `SCORE_WORKFLOW`, `FINISHED_WORKFLOW`, `JUDGING_WORKFLOWS` | C8 | `src/scorers/judging-workflows.ts:7` |
| `src/scorers/label-store.ts` | The label store on this machine (`labels.jsonl`, reasoning files, outbox) and the delivery of labels to teamai-reports. | `reasoningPath`, `shareFailedLabelHint`, `LabelDelivery` | C8 | `src/scorers/label-store.ts:25` |
| `src/scorers/label.ts` | Schema and type of a score label: one judge's verdict on one subject under one rubric. | `RunSubjectSchema`, `RunSubject`, `SessionSubjectSchema` | C8 | `src/scorers/label.ts:14` |
| `src/scorers/marks.ts` | Judged-once marks per scorer and subject in `marks.jsonl`, appended under a lock, deciding whether automatic judging starts again. | `MARK_LAPSES`, `MARK_WINDOW_MS`, `DEMANDS` | C8 | `src/scorers/marks.ts:19` |
| `src/scorers/named-subject.ts` | Finds and checks the subject a person names to `teamai score` before a run starts, so an unlabellable subject starts nothing. | `NamedSubject`, `NamedPass`, `NamedSubject` | C8 | `src/scorers/named-subject.ts:34` |
| `src/scorers/pass-scoring.ts` | Starts one root `teamai-score` run per settled pass of a scored step, using start keys so a pass starts at most once. | `PassScoring`, `PassStarts`, `ScoredLabels` | C8 | `src/scorers/pass-scoring.ts:170` |
| `src/scorers/pin.ts` | A scorer as a run pinned it at start (file text), so a later pull that edits the rubric does not change that run's judging. | `PinnedScorerSchema`, `PinnedScorer`, `pinnedDefinition` | C8 | `src/scorers/pin.ts:9` |
| `src/scorers/results.ts` | Pass-rate statistics of score labels, one cohort at a time (scorer, rubric version, source, run mode, judge); pure counting. | `ViewedLabel`, `Cohort`, `Stats` | C8 | `src/scorers/results.ts:15` |
| `src/scorers/run-judging.ts` | Reports how judging stands for a run: the labels of each pass, and why each other scorer has none. Read only. | `RunJudging`, `PassJudging`, `Unlabelled` | C8 | `src/scorers/run-judging.ts:170` |
| `src/scorers/run-scorers.ts` | Lists the scorers a run's passes are judged by, read at the team revision the run started from. | `RunScorers`, `RunScorerPins` | C8 | `src/scorers/run-scorers.ts:97` |
| `src/scorers/sampling.ts` | Deterministic sampling: whether a scorer judges a subject at a given sampling rate, the same answer on every machine. | `isSampled`, `isKeySampled` | C8 | `src/scorers/sampling.ts:10` |
| `src/scorers/score-answer.ts` | Builds the answer `teamai score` prints once the local driver has run the `teamai-score` run it started. | `ScoreAnswer` | C8 | `src/scorers/score-answer.ts:224` |
| `src/scorers/score-attempt.ts` | Finds the leased attempt a score verb runs in, from the attempt marker and the run directory the engine gives a step. | `ScoreAttempt`, `ScoreInstance`, `ScoreAttemptRead` | C8 | `src/scorers/score-attempt.ts:109` |
| `src/scorers/score-labels.ts` | Implements `teamai score label`, `write` and `settle`: picks a group's labels, writes them locally and closes their marks. | `LABEL_CODES`, `LabelEntry`, `LabelOutput` | C8 | `src/scorers/score-labels.ts:78` |
| `src/scorers/score-override.ts` | Checks a team's `teamai-score.yaml` at pull against teamai's default, refusing changes that break the run's contract. | `ScoreOverride`, `ScoreOverrideCode` | C8 | `src/scorers/score-override.ts:260` |
| `src/scorers/score-plan.ts` | Implements `teamai score plan`: the groups a `teamai-score` instance labels its subject in, with sampling and mark opening. | `PlanGroup`, `PlanRequest`, `plannedSessionPins` | C8 | `src/scorers/score-plan.ts:37` |
| `src/scorers/score-stage.ts` | Implements `teamai score stage check|ci|protected`: decides one stage of a delivered pass and writes its record. | `StageRecordSchema`, `StageRecord`, `CHECK_TIMEOUT_MS` | C8 | `src/scorers/score-stage.ts:22` |
| `src/scorers/score-subjects.ts` | Implements `teamai score subjects`: lists the subjects a workflow starts `teamai-score` on, and the lapsed marks. | `ScoreSubjects`, `LapsedSubject` | C8 | `src/scorers/score-subjects.ts:111` |
| `src/scorers/scoring-evidence.ts` | Builds a subject's evidence plan (commit ranges and gaps) and the facts a label records: skills used, run mode, agent. | `evidencePlan`, `isDelivered`, `judgedFacts` | C8 | `src/scorers/scoring-evidence.ts:41` |
| `src/scorers/scoring-stages.ts` | The stages that decide a delivered pass before its judge runs: scorer check, then CI, then protected-path refusal. | `StageVerdict`, `CiVerdict`, `failingLabel` | C8 | `src/scorers/scoring-stages.ts:21` |
| `src/scorers/settings.ts` | Parses the team's `scorers/scoring.yaml` and resolves scoring settings: batching, isolation, session policies and daily limit. | `parseScoringFile`, `SESSION_DAILY_LIMIT`, `SessionScoring` | C8 | `src/scorers/settings.ts:55` |
| `src/scorers/skill-evidence.ts` | Builds a finished session's skills evidence from its captures: team skills as delivered and as loaded. | `skillsEvidence`, `AvailableSkill`, `SkillsEvidence` | C8 | `src/scorers/skill-evidence.ts:26` |
| `src/scorers/skill-routing.ts` | Generates the routing scorers `teamai:routing:<skill>` for each team skill a session's checkout held. | `ROUTING_PREFIX`, `isRoutingScorer`, `routingScorerName` | C8 | `src/scorers/skill-routing.ts:19` |
| `src/scorers/subject.ts` | Parses and formats the subject string of one `teamai-score` run (run pass, session or team session). | `Subject`, `TeamSessionSubject` | C8 | `src/scorers/subject.ts:14` |
| `src/scorers/team-sync.ts` | Pull's sync of team scorers, then workflows, checking each workflow step's scorer names against the valid scorers. | `syncScorersThenWorkflows`, `UnknownScorer`, `formatUnknownScorer` | C8 | `src/scorers/team-sync.ts:120` |
| `src/scorers/tried-file.ts` | Reads a scorer file named with `--scorer` the way pull reads it, for a trial run. | `TriedFile`, `refused`, `Refusal` | C8 | `src/scorers/tried-file.ts:17` |
| `src/scorers/try-scorer.ts` | Trial of a draft scorer file on a session and its control through `teamai-try-scorer`, storing no label. | `TryScorer`, `TryInputs` | C8 | `src/scorers/try-scorer.ts:199` |

## resources (41 files, C2)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/resources/agent-folders.ts` | Agent folders `agents/[<ns>/]<name>/AGENT.md` with their support files, rendered and delivered per tool. | `AgentFolders` | C2 | `src/resources/agent-folders.ts:139` |
| `src/resources/agent-format.ts` | Per-tool agent file extensions and formats used to write and clear agent files. | `AGENT_FILE_EXTENSIONS`, `ToolName`, `AgentFileExtension` | C2 | `src/resources/agent-format.ts:26` |
| `src/resources/agents.ts` | `AgentsHandler`: pull and push of agent resources, including model resolution and per-tool delivery (source comments include Chinese). | `AgentsHandler`, `selectAgentsForDirectory`, `resolveAgentsForDirectory` | C2 | `src/resources/agents.ts:201` |
| `src/resources/agy-plugin.ts` | Writes and removes the Antigravity plugin manifest that carries teamai's project MCP servers. | `ensureAgyPluginManifest`, `removeAgyPluginManifest` | C2 | `src/resources/agy-plugin.ts:19` |
| `src/resources/agy-rule.ts` | Converts a team rule to Antigravity's rule format and holds that tool's rule format descriptor. | `teamRuleToAgyRule`, `AGY_RULE_FORMAT` | C2 | `src/resources/agy-rule.ts:21` |
| `src/resources/base.ts` | Abstract `ResourceHandler` base class that every resource type's handler extends. | `ResourceHandler`, `PlacementRecords`, `ScanForPushOptions` | C2 | `src/resources/base.ts:36` |
| `src/resources/codebuddy-rule.ts` | Converts team rules to CodeBuddy and WorkBuddy rule files. | `teamRuleToCodebuddyRule`, `CODEBUDDY_RULE_FORMAT` | C2 | `src/resources/codebuddy-rule.ts:18` |
| `src/resources/copilot-instructions.ts` | Converts team rules to Copilot instructions and pushes the edited body back without replacing the team-owned `paths`. | `teamRuleToCopilotInstructions`, `mergeCopilotBodyIntoTeamMd`, `COPILOT_INSTRUCTIONS_FORMAT` | C2 | `src/resources/copilot-instructions.ts:12` |
| `src/resources/cursor-mdc.ts` | Converts team rules to Cursor's `.mdc` rule format with frontmatter. | `teamRuleToCursorMdc`, `CURSOR_MDC_FORMAT` | C2 | `src/resources/cursor-mdc.ts:73` |
| `src/resources/delivered-copies.ts` | Records what pull last wrote at each delivered skill, rule and agent file, and classifies a copy as teamai's or the member's. | `classifyCopy`, `DeliveredHashes`, `DeliveredFile` | C2 | `src/resources/delivered-copies.ts:56` |
| `src/resources/delivered-folders.ts` | Delivers hook, rule, agent and MCP folders to where the configuration that names them is kept, per scope. | `DeliveredFolderType`, `DeliveredFolderRef`, `PATH_VARIABLES` | C2 | `src/resources/delivered-folders.ts:34` |
| `src/resources/desired.ts` | Computes what a member should receive from the active namespaces (skills, agents, rules, claudemd), used by pull, doctor, the dashboard and other resource readers (recall and contribute do not call it). | `buildRolePullContext`, `filterRulesByKnowledgeNamespaces`, `DeliveryConflict` | C2 | `src/resources/desired.ts:47` |
| `src/resources/docs.ts` | Delivers the team docs bundle to its destination directory and maintains the docs search whitelist. | `resolveDocsDestination`, `keepDocsSearchWhitelist`, `removeDocsSearchWhitelist` | C2 | `src/resources/docs.ts:24` |
| `src/resources/env-key.ts` | The environment key shape that `env.sh` writes and parses, shared by both sides so they accept the same names. | `ENV_KEY_RE`, `envTable`, `envValue` | C2 | `src/resources/env-key.ts:10` |
| `src/resources/env-loader.ts` | Team env by directory: the env loader files, shell integration and the registry of which scope governs each directory. | `envLoaderPath`, `envExecBashEnvPath`, `writeEnvExecBashEnv` | C2 | `src/resources/env-loader.ts:29` |
| `src/resources/env.ts` | Reads `env.yaml` into env variables and writes the team env delivery. | `EnvYaml`, `EnvVariable`, `unknownEnvVariableKeys` | C2 | `src/resources/env.ts:57` |
| `src/resources/folder-files.ts` | Reads one resource folder's files (path, executable bit, bytes) and reports problems with them. | `FolderFiles`, `FolderFile`, `FolderFileProblem` | C2 | `src/resources/folder-files.ts:82` |
| `src/resources/hooks.ts` | `HooksHandler`: reads `hooks.yaml` and hook folders into team hook definitions and delivers them into tool configs. | `HooksHandler`, `parseTeamHooks`, `TeamHook` | C2 | `src/resources/hooks.ts:565` |
| `src/resources/index.ts` | Resource handler registry: `getHandler` returns the typed handler for each resource type. | `getHandler`, `getAllHandlers` | C2 | `src/resources/index.ts:36` |
| `src/resources/inherited-folders.ts` | Merges a team folder named like a teamai default with that default: the team folder holds only its changed files. | `InheritedFolders`, `InheritedFolder`, `Inheritance` | C2 | `src/resources/inherited-folders.ts:75` |
| `src/resources/joycode-rule.ts` | Converts team rules to JoyCode rule files and warns about quoted globs. | `teamRuleToJoycodeRule`, `joycodeQuotedGlobsWarning`, `JOYCODE_RULE_FORMAT` | C2 | `src/resources/joycode-rule.ts:24` |
| `src/resources/kiro-steering.ts` | Converts team rules to Kiro steering files, with the frontmatter Kiro reads when it loads them. | `teamRuleToKiroSteering`, `KIRO_STEERING_FORMAT` | C2 | `src/resources/kiro-steering.ts:20` |
| `src/resources/layered-entries.ts` | Resolves entry-list types (hooks, MCP servers) across the team root and namespaces, with per-entry keys and failure policy. | `LayeredEntryType`, `PlacedDefinition`, `PlaceFolderRead` | C2 | `src/resources/layered-entries.ts:33` |
| `src/resources/marketplace.ts` | Refreshes a marketplace file in the team repo, editing only the plugin entries it owns. | `refreshMarketplace` | C2 | `src/resources/marketplace.ts:80` |
| `src/resources/mcp-format.ts` | Per-tool MCP server formats: native server name rules, the DSH plugin patch identity and the server key layout. | `serverNameProblem`, `dshMcpPatchId`, `DSH_MCP_PLUGIN` | C2 | `src/resources/mcp-format.ts:37` |
| `src/resources/mcp.ts` | Reads `mcp.yaml` into team MCP server definitions and reports a file that does not parse, rather than treating it as absent. | `McpYamlSchema`, `TeamMcpServer`, `parseTeamMcpServers` | C2 | `src/resources/mcp.ts:53` |
| `src/resources/omp-rule.ts` | Converts team rules to Oh My Pi rule files with the frontmatter that tool buckets rules by. | `teamRuleToOmpRule`, `OMP_RULE_FORMAT` | C2 | `src/resources/omp-rule.ts:20` |
| `src/resources/opencode-config.ts` | Activates team rules in OpenCode's config, since OpenCode does not scan a rules directory on its own. | `opencodeRulesGlob`, `OpencodeRuleGlobs`, `opencodeProjectConfig` | C2 | `src/resources/opencode-config.ts:31` |
| `src/resources/places.ts` | Records where each tool took each resource at the last full pull of a checkout. | `PlacesRecord`, `PlacedResource`, `Places` | C2 | `src/resources/places.ts:12` |
| `src/resources/qoder-rule.ts` | Converts team rules to Qoder rule files. | `teamRuleToQoderRule`, `QODER_RULE_FORMAT` | C2 | `src/resources/qoder-rule.ts:23` |
| `src/resources/repo-resource.ts` | Scans and pushes repo resources, judging the author's shared-root copy against what an earlier push placed. | `scanRepoResourceForPush`, `placedCopy`, `pushRepoResourceItem` | C2 | `src/resources/repo-resource.ts:116` |
| `src/resources/resolver.ts` | Generic resolver: how a resource type lays out items in the team tree and in teamai's package, and how entry lists are read. | `ResourceLayout`, `EntryListRead`, `ResourceDiagnostic` | C2 | `src/resources/resolver.ts:13` |
| `src/resources/rule-folders.ts` | Rule folders `rules/[<ns>/]<name>/RULE.md` with their support files, delivered beside the one rule file a tool reads. | `RuleFolders` | C2 | `src/resources/rule-folders.ts:241` |
| `src/resources/rule-format.ts` | Per-tool on-disk format for rule files: the `RULE_FORMATS` table and rendering a team rule for a tool. | `RuleFormat`, `ruleFormatById`, `renderRuleForTool` | C2 | `src/resources/rule-format.ts:36` |
| `src/resources/rules.ts` | `RulesHandler`: pull and push of rules, including the legacy rule copies earlier pulls left behind and the team rule read. | `RulesHandler`, `readTeamRules`, `LegacyRuleCopies` | C2 | `src/resources/rules.ts:70` |
| `src/resources/secrets.ts` | Team secret declarations: env keys declared without a value in `env/secrets.yaml`, each member supplying the value locally. | `SECRETS_LAYOUT`, `SecretDeclaration`, `unknownSecretDeclarationKeys` | C2 | `src/resources/secrets.ts:49` |
| `src/resources/skills.ts` | `SkillsHandler`: pull and push of skills, per-tool skill targets, Codex shared skills, skill origin and frontmatter. | `SkillsHandler`, `readsCodexSharedSkills`, `mayDeleteSkillCopy` | C2 | `src/resources/skills.ts:1105` |
| `src/resources/team-rule.ts` | Parses the tool-neutral team rule: optional frontmatter and Markdown body. | `splitRuleFrontmatter`, `teamRuleData`, `teamRuleBody` | C2 | `src/resources/team-rule.ts:28` |
| `src/resources/team-skill-source.ts` | A team skill's source, either a folder with `SKILL.md` or a `skills/<name>.md` file, with name and file access. | `TeamSkillSource` | C2 | `src/resources/team-skill-source.ts:100` |
| `src/resources/trae-rule.ts` | Converts team rules to Trae rule files. | `teamRuleToTraeRule`, `TRAE_RULE_FORMAT` | C2 | `src/resources/trae-rule.ts:24` |
| `src/resources/workflows.ts` | `WorkflowsHandler`: team workflow files and folders (with `WORKFLOW.yaml`) as resource items. | `WorkflowsHandler` | C2 | `src/resources/workflows.ts:25` |

## utils (58 files, C12 except the hook helpers, C5)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/utils/agent-path.ts` | Normalizes file paths as agents write and recall print them, so they compare the same way on every OS. | `isAbsolutePath`, `resolvePath`, `pathKey` | C12 | `src/utils/agent-path.ts:14` |
| `src/utils/async.ts` | Races a promise against a timeout and clears the timer when the promise settles first. | `withTimeout` | C12 | `src/utils/async.ts:21` |
| `src/utils/branch-worktree.ts` | Generic publisher to a long-lived orphan branch through an isolated git worktree; reports and learnings are its two instances. | `BranchWorktreeSpec`, `PublishResult`, `isPublished` | C12 | `src/utils/branch-worktree.ts:47` |
| `src/utils/cache-index.ts` | Index of repo cache entries keyed by provider, owner and repo, with a size-capped read and garbage collection. | `CacheIndexEntry`, `CacheIndex`, `GcOptions` | C12 | `src/utils/cache-index.ts:26` |
| `src/utils/canonical-json.ts` | JSON with sorted keys and undefined fields dropped, so equal values give equal text. | `canonicalJson` | C12 | `src/utils/canonical-json.ts:3` |
| `src/utils/claudemd.ts` | Injects, replaces or removes a marker-delimited section in a CLAUDE.md file. | `injectClaudeMdSection`, `removeClaudeMdSection` | C12 | `src/utils/claudemd.ts:19` |
| `src/utils/data-branches.ts` | Publishes `deliver: publish` step patches to teamai-reports and teamai-learnings through persistent checkouts, keeping patches that cannot land yet. | `DataBranches` | C12 | `src/utils/data-branches.ts:177` |
| `src/utils/dedup.ts` | Extracts keywords from text and finds learnings whose keyword overlap suggests a duplicate. | `extractKeywords`, `overlapRatio`, `findOverlappingLearnings` | C12 | `src/utils/dedup.ts:28` |
| `src/utils/defined-fields.ts` | Drops undefined fields from an object while keeping the field order and absence its readers expect. | `definedFields` | C12 | `src/utils/defined-fields.ts:5` |
| `src/utils/duration.ts` | Parses duration text such as `30s` or `14d` into milliseconds, or undefined. | `durationMs` | C12 | `src/utils/duration.ts:5` |
| `src/utils/frontmatter.ts` | Zod schemas and types for YAML frontmatter values, keeping unquoted dates as dates. | `FrontmatterDateSchema`, `FrontmatterValue`, `FrontmatterData` | C12 | `src/utils/frontmatter.ts:6` |
| `src/utils/fs.ts` | Filesystem helpers: folder sync, ignored names, staged skill replacement and draft file suffixes. | `syncFolders`, `isIgnored`, `DRAFT_SUFFIX` | C12 | `src/utils/fs.ts:30` |
| `src/utils/git-answers.ts` | Remembers git answers under a repository stamp, for the rest of the run and on disk for later runs. | `GitAnswers` | C12 | `src/utils/git-answers.ts:17` |
| `src/utils/git-discovery.ts` | Finds the repository git would use from a directory, and computes the stamps that say when its answers could change. | `gitFindsNoRepository`, `repositoryStamp`, `linkedWorktreesStamp` | C12 | `src/utils/git-discovery.ts:42` |
| `src/utils/git-env.ts` | Environment for git child processes so that no git call can wait for a prompt. | `NON_INTERACTIVE_GIT_ENV`, `applyNonInteractiveGitEnv`, `GIT_REPOSITORY_ENV` | C12 | `src/utils/git-env.ts:30` |
| `src/utils/git-ref-files.ts` | Reads the fetched default-branch tip from git ref files without spawning git. | `readFetchedDefaultFromFiles`, `RefTip` | C12 | `src/utils/git-ref-files.ts:24` |
| `src/utils/git.ts` | Git wrapper: resolves the git binary, creates the simple-git instances and holds shared git helpers for checkouts (2,456 lines). | `createGit`, `gitBinary`, `disableGitTerminalPrompt` | C12 | `src/utils/git.ts:227` |
| `src/utils/glob.ts` | Small gitignore-style glob matcher for matching rule `paths:` to code page `source:`. | `matchGlob` | C12 | `src/utils/glob.ts:25` |
| `src/utils/hook-cwd.ts` | Resolves the project working directory from a hook payload, with the fallback for hosts that send none. | `resolveHookCwd` | C5 | `src/utils/hook-cwd.ts:13` |
| `src/utils/hook-output.ts` | Asks the model to relay a message when the host will not show it, and says which hosts show stop payloads. | `RELAY_TO_USER_PREFIX`, `hostShowsStopPayload`, `relayWhenHidden` | C5 | `src/utils/hook-output.ts:11` |
| `src/utils/hook-source.ts` | Checks whether an installed generated hook handler matches the expected one: the same source once each launcher's Node and entry paths are masked, the same number of launcher paths, runtimes named like node, and every launcher path an existing file (`hookSourceMatches`). | `hookSourceMatches` | C5 | `src/utils/hook-source.ts:9` |
| `src/utils/hook-stdin.ts` | Reads a hook's stdin once without blocking on hosts that never close it, and hands it to the full dispatch. | `readStdin`, `handOffHookStdin`, `takeHandedOffHookStdin` | C5 | `src/utils/hook-stdin.ts:28` |
| `src/utils/http-log.ts` | Debug logging of backend HTTP requests and responses, with header redaction. | `redactHeaders`, `logHttpRequest`, `logHttpResponse` | C12 | `src/utils/http-log.ts:28` |
| `src/utils/import-lock.ts` | Cross-process lock for team codebase imports, with a two-hour stale-lock TTL and reentrant counts in one process. | `acquireImportLock`, `isImportInProgress`, `ImportLockHeldError` | C12 | `src/utils/import-lock.ts:177` |
| `src/utils/iwiki-client.ts` | JSON-RPC 2.0 HTTP client for the iWiki MCP service: page tree traversal and document fetch (source comments are in Chinese). | `IWikiClient`, `IWikiPage`, `IWikiDocument` | C12 | `src/utils/iwiki-client.ts:83` |
| `src/utils/json.ts` | Parses JSON and JSON-with-comments, and edits such a document while keeping its comments. | `parseJsonAs`, `isPlainJson`, `editJsonText` | C12 | `src/utils/json.ts:21` |
| `src/utils/jsonl-store.ts` | Append-only JSON-lines file that concurrent hooks can write safely, with separate lock wait budgets for appends and rewrites. | `HOOK_LOCK_WAIT`, `REWRITE_LOCK_WAIT`, `LockWait` | C12 | `src/utils/jsonl-store.ts:36` |
| `src/utils/learnings-branch.ts` | The `teamai-learnings` orphan branch: the instance of the branch worktree where `teamai contribute` publishes. | `learningsBranch` | C12 | `src/utils/learnings-branch.ts:16` |
| `src/utils/learnings-mirror.ts` | Reconciles the machine-local learnings cache with the repo content selected for the pull. | `mirrorLearnings`, `addLearningToCache` | C12 | `src/utils/learnings-mirror.ts:47` |
| `src/utils/learnings-publish.ts` | Publishes queued learnings; the queue entry is removed by `dropPendingLearning` (`src/utils/pending-learnings.ts:291`); the one place that knows where a learning goes, called by contribute and by pull. | `publishQueuedLearnings`, `PublishQueueReport`, `syncLockPath` | C12 | `src/utils/learnings-publish.ts:65` |
| `src/utils/learnings-roots.ts` | Single accessor for the roots `learnings/` is read from and written to, so no caller builds its own path. | `learningsRoots`, `LearningsRoots`, `indexableLearningsRoots` | C12 | `src/utils/learnings-roots.ts:76` |
| `src/utils/markdown-links.ts` | Markdown link parser shared by `teamai review --branch` and resource relations, so both read links the same way. | `localLinkTargets` | C12 | `src/utils/markdown-links.ts:234` |
| `src/utils/mcp-manifest.ts` | Loads and saves the managed MCP manifest of a project. | `loadProjectMcpManifest`, `saveProjectMcpManifest` | C12 | `src/utils/mcp-manifest.ts:45` |
| `src/utils/partition.ts` | Per-project data partition identity: the project slug from the shared repo anchor and a case-insensitive filesystem probe. | `projectSlug`, `isCaseInsensitiveFs`, `resetCaseProbeCache` | C12 | `src/utils/partition.ts:221` |
| `src/utils/path-safety.ts` | Asserts that a resolved path stays inside the allowed root directories. | `assertSafePath`, `assertWithinRoot`, `resolveReal` | C12 | `src/utils/path-safety.ts:15` |
| `src/utils/pending-learnings.ts` | Durable queue of learnings written but not yet published, so no contribution depends on the network at write time. | `pendingLearningsDir`, `queueLockPath`, `queueHome` | C12 | `src/utils/pending-learnings.ts:27` |
| `src/utils/pending-push.ts` | Open-PR bookkeeping for `teamai push`: which resources already sit in an unmerged PR and must not look new again. | `isRecordedItem`, `recordedNamespace`, `openPrDestinations` | C12 | `src/utils/pending-push.ts:35` |
| `src/utils/powershell.ts` | Absolute path of Windows PowerShell, probing the usual install roots once per process before a PATH lookup. | `windowsPowerShell` | C12 | `src/utils/powershell.ts:12` |
| `src/utils/pre-push-sync.ts` | Syncs team repo updates into local tool directories before `teamai push` scans for changes. | `syncTeamUpdatesToLocal` | C12 | `src/utils/pre-push-sync.ts:60` |
| `src/utils/prompt.ts` | Single shared readline interface for prompts, interactivity check and environment flag parsing. | `isInteractive`, `envFlag`, `closePrompt` | C12 | `src/utils/prompt.ts:27` |
| `src/utils/repo-attribution.ts` | Attributes a session's working directory to a stable repo label, so usage can be broken down per project. | `attributeRepo`, `canonicalRepo`, `repoKeys` | C12 | `src/utils/repo-attribution.ts:57` |
| `src/utils/repo-cache.ts` | Cache directory paths for repos by provider, owner and repo, with filesystem-boundary checks (source comments are in Chinese). | `getRepoCacheDir`, `getRepoSlug`, `assertSafeRepoCachePath` | C12 | `src/utils/repo-cache.ts:44` |
| `src/utils/reports-branch.ts` | The `teamai-reports` orphan branch instance and the disposable worktree that stages knowledge pull requests. | `reportsBranch`, `EnsureReportsWorktreeOptions`, `ReportsWrite` | C12 | `src/utils/reports-branch.ts:44` |
| `src/utils/search-index.ts` | Drops and rebuilds the per-checkout search indexes after a pull or a source update (1,589 lines; source comments include Chinese). | `dropIndexesAfterRebuild`, `dropIndexesAfterSourceUpdate`, `dropCheckoutIndexes` | C12 | `src/utils/search-index.ts:53` |
| `src/utils/session-id.ts` | Derives a stable session ID for hook handlers from the environment and payload, in one priority order. | `agentSessionIdFromEnv`, `AGENT_SESSION_ENV`, `EnvAgentSession` | C12 | `src/utils/session-id.ts:52` |
| `src/utils/shell-command.ts` | Parses an agent's shell call into simple commands and reports which files the call read or searched. | `SimpleCommand`, `ShellOperator`, `Redirect` | C12 | `src/utils/shell-command.ts:24` |
| `src/utils/shell-profile.ts` | Detects the shell profile file that teamai's env block is injected into. | `detectShellProfile`, `SHELL_PROFILE_CANDIDATE_NAMES`, `envLoaderProfile` | C12 | `src/utils/shell-profile.ts:41` |
| `src/utils/tags.ts` | Loads `tags.yaml` from the team repo and filters resources by their tags. | `loadTagsConfig`, `filterByTags`, `TagFilterResult` | C12 | `src/utils/tags.ts:46` |
| `src/utils/team-codebase-paths.ts` | The team codebase subdirectory under `docs/` and the paths derived from it (source comments are in Chinese). | `TEAM_CODEBASE_DIR`, `getTeamCodebasePaths`, `TeamCodebasePaths` | C12 | `src/utils/team-codebase-paths.ts:5` |
| `src/utils/team-history.ts` | Proof helpers: finds the historical versions of a team file in git history, to tell teamai's copies from a member's. | `historicalVersions`, `HistoricalVersion`, `readBlob` | C12 | `src/utils/team-history.ts:37` |
| `src/utils/team-revision.ts` | The team commit a cached definition came from, when a remote-tracking ref of the team repo reaches that commit. | `remotelyReachableRevision`, `withoutStaleTeamRevision`, `ReachableRevision` | C12 | `src/utils/team-revision.ts:30` |
| `src/utils/teamwiki-root.ts` | Resolves the teamwiki directory an import writes and a codebase command reads, so `--output` means one directory everywhere. | `resolveTeamwiki`, `assertTeamwikiWritable`, `TeamwikiTarget` | C12 | `src/utils/teamwiki-root.ts:30` |
| `src/utils/tokenizer.ts` | Shared tokenizer for the search index and code-knowledge recall, using `Intl.Segmenter` word boundaries (source comments are in Chinese). | `tokenize`, `tokenCount`, `MAX_TOKENIZE_CHARS` | C12 | `src/utils/tokenizer.ts:28` |
| `src/utils/toml.ts` | Removes a UTF-8 byte order mark before TOML text is parsed. | `withoutTomlBom` | C12 | `src/utils/toml.ts:2` |
| `src/utils/tool-call.ts` | Classifies an agent's PostToolUse call: what it did, the files it read, and whether it succeeded. | `ToolCategory`, `ToolStatus`, `ToolCall` | C12 | `src/utils/tool-call.ts:29` |
| `src/utils/tool-names.ts` | Normalizes IDE-style tool and agent names (for example CodeBuddy) to the CLI-style names. | `normalizeToolName`, `normalizeAgentType`, `CodexToolId` | C12 | `src/utils/tool-names.ts:28` |
| `src/utils/warn-once.ts` | Warn, error and debug helpers that print each distinct message once per run. | `warnOnce`, `errorOnce`, `debugOnce` | C12 | `src/utils/warn-once.ts:11` |
| `src/utils/yaml.ts` | Applies changed top-level settings to a destination YAML document and keeps the rest of that document. | `mergeTeamConfig` | C12 | `src/utils/yaml.ts:6` |

## pkg (9 files, C1 except the hook hint, C5)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| `src/pkg/adapters/base.ts` | Abstract `PackageAdapter` contract (install context, command executor) that each package manager adapter implements. | `PackageAdapter`, `PackageInstallContext` | C1 | `src/pkg/adapters/base.ts:12` |
| `src/pkg/adapters/claude-plugin.ts` | Installs Claude Code plugins and marketplaces through the `claude` CLI and records them in the lock. | `ClaudePluginAdapter`, `marketplaceSourceLocation`, `ClaudeLockSection` | C1 | `src/pkg/adapters/claude-plugin.ts:96` |
| `src/pkg/adapters/npm.ts` | Installs npm and pnpm packages and reads their lock entries, finding a pnpm workspace root above the member. | `NpmAdapter`, `extractNpmLockEntries` | C1 | `src/pkg/adapters/npm.ts:131` |
| `src/pkg/commands.ts` | The install flow for `packages` and `install` (`pkgInstall`), and the package doctor report (`pkgDoctorReport`, also used by `doctor`). | `pkgInstall`, `pkgDoctorReport`, `PackageDoctorReport` | C1 | `src/pkg/commands.ts:216` |
| `src/pkg/env-detect.ts` | Probes the Node, npm and Claude Code versions available for package installs. | `detectPackageEnvironment`, `EnvironmentVersion` | C1 | `src/pkg/env-detect.ts:15` |
| `src/pkg/manifest.ts` | Paths of `teamai.yaml` (the manifest) and `teamai.lock` (the lock), and the data home that holds the lock. | `PACKAGE_MANIFEST_FILENAME`, `packageManifestPath`, `packageLockDir` | C1 | `src/pkg/manifest.ts:21` |
| `src/pkg/pkg-hint.ts` | Session-start hint output naming the packages the team declares that are not installed yet. | `computePackageHintOutput`, `buildPackageHintMessage`, `DeclaredPackageCounts` | C5 | `src/pkg/pkg-hint.ts:113` |
| `src/pkg/register-command.ts` | Registers the `packages` command and its `install` subcommand with the same options. | `registerPackagesCommand` | C1 | `src/pkg/register-command.ts:26` |
| `src/pkg/types.ts` | Zod schemas for the package manifest, npm specs, Claude marketplaces and plugins, and package scopes. | `PackageScopeSchema`, `NpmSpecSchema`, `PackageManifestSchema` | C1 | `src/pkg/types.ts:3` |

## Not verified

- **Full export lists:** only the first three exports per file are shown. Files such as `src/utils/git.ts` (79 exported names), `src/utils/search-index.ts` (17) and `src/resources/agent-format.ts` (51) have more.
- **Purposes:** taken from each file's leading comment or first lines, the `^export` list, and, for a few files, the bodies of named helpers. Function bodies were not traced end to end, so behaviour claims are as documented in the source, not confirmed by running code.
- **Unverified purposes:** none remain. `src/scorers/evidence.ts`, `src/utils/hook-source.ts` and `src/pkg/commands.ts` had no file-level comment; their roles now come from their doc comments, callers and the functions named in each row.
- **Citations:** each citation was checked by a script that opened the cited file and confirmed the cited line declares the export (or, for index files, the `export * from` line). Individual `Read` calls were not made for each of the 173 files.
- **Component assignment:** set by folder and by file header, not checked against the per-file call matrix (`_review/k1-work/matrix.json`). Cross-folder use (for example `utils` imported by most components) was not traced.
- **Repository language issue:** nine in-scope source files contain Chinese characters in comments or strings, against `AGENTS.md`: `src/resources/agents.ts`, `src/session-flow/scrub.ts`, `src/utils/cache-index.ts`, `src/utils/dedup.ts`, `src/utils/iwiki-client.ts`, `src/utils/repo-cache.ts`, `src/utils/search-index.ts`, `src/utils/team-codebase-paths.ts` and `src/utils/tokenizer.ts`. They were read for purpose only and not reproduced here. This is a repository issue; nothing was changed.
- **Test files:** `*.test.ts` and `__tests__/` were excluded by scope and not read.
- **Line counts:** the sizes quoted for large files (for example `utils/git.ts`, 2,456 lines) come from `wc -l` at the commit above.
- **Repository not changed:** no command wrote to the repository, `~/.teamai`, or the team repo.
