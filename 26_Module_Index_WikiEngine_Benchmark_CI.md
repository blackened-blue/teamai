# 26. Module Index: wiki-engine, benchmark, ci, repo-list, models
<!-- search-anchor: Module Index: wiki-engine, benchmark, ci, repo-list, models, benchmark/history.ts, benchmark/start.ts, benchmark/suite.ts, benchmark/table.ts, wiki-engine/knowledge-reconciler.ts, wiki-engine/code-knowledge/ast/walk.ts, wiki-engine/code-knowledge/extractors/scala.ts, ci/mr-comment.ts, models/aliases.ts, models/profile.ts, routerTemplate, indexTemplate, graphReadmeTemplate, detectCodeIncrementalChanges, loadFactsCache, mergeInterfaceInventories, TEAMAI_SKIP_AST, switchModelProfile, restoreModelProfiles, liveModelSwitches, teamai-ci-extract-mr, teamai-score -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md) (chapter 4, components C1 to C13)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Files in src/wiki-engine, benchmark, ci, repo-list and models. |
| **Architecture layer** | As assigned per file in the table |
| **Upstream components** | Callers are listed per module where the code shows them; see the component documents |
| **Downstream components** | See each file's role and export in the table |
| **Code entry** | The main export cited per row |
| **Core mechanisms** | Not applicable as a summary; see the file rows |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | See the component documents for each file's data |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



**Scope:** non-test source files under `src/wiki-engine/` (all subfolders), `src/benchmark/`, `src/ci/`, `src/repo-list/` and `src/models/` in the teamai-cli repository. Test files (`*.test.ts`, `__tests__/`) are excluded.
**Commit:** `56fabd9e8e7493efc140133ed095131e6ef26f8f` (matches `main` HEAD at the time of indexing).
**Files covered:** 64 (wiki-engine 35, benchmark 19, models 4, ci 4, repo-list 2).
**Citations:** `src/<path>:<line>` points at the first main export of each file. Each cited line was checked to contain the named export.
**Components:** C7 Codebase knowledge, C8 Sessions and scoring, C1 CLI core.

Method: for each file, the leading doc comment or the first code lines of the file (imports filtered out) were read, plus the `^export` list from grep. Roles are one sentence and only state what the file's comments, names and signatures support. Files whose purpose could not be fully confirmed say so in their row.

## benchmark/ (19 files, C8)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| benchmark/agent-match.ts | Decides whether a trial ran as its arm (tool, team revision, role, concrete model) or deviated from it. | compareAgent, compareJudge, COMPARISONS | C8 | src/benchmark/agent-match.ts:22 |
| benchmark/arm-workflow.ts | Pins an arm's team workflow and its sub-workflows as hashed copies for a plan, refusing ones a trial cannot run unattended. | pinArmWorkflow, PinnedArmWorkflow | C8 | src/benchmark/arm-workflow.ts:43 |
| benchmark/calibration.ts | Selects trials whose failed check makes a correctness judge's label a calibration candidate, sampled by rate. | calibrationSubjects, isCalibrationCandidate, isCalibrationSampled | C8 | src/benchmark/calibration.ts:42 |
| benchmark/conformance.ts | Holds protocol-level conformance scenarios for benchmark trials (which driver is leased a trial). | benchmarkConformanceScenarios | C8 | src/benchmark/conformance.ts:43 |
| benchmark/estimate.ts | Estimates judge calls and run cost before a benchmark starts, from the newest comparable earlier run. | estimateOf, judgeCallsOf, formatEstimate | C8 | src/benchmark/estimate.ts:54 |
| benchmark/history.ts | Builds the dashboard's Benchmarks history per suite, pooling runs of the suite's current version. | BenchmarkHistory, regressionOf, armKey | C8 | src/benchmark/history.ts:885 |
| benchmark/pairing.ts | Decides which two trials compare; excludes pairs whose task or judge changed. | comparePair, compareTrials, splitPairs | C8 | src/benchmark/pairing.ts:41 |
| benchmark/plan.ts | Freezes a benchmark plan and compiles it into the workflow the run executes. | freezePlan, compileBundle, BENCHMARK_PLAN_SCHEMA_VERSION | C8 | src/benchmark/plan.ts:249 |
| benchmark/report.ts | Implements `teamai benchmark report`, the run's finally step that writes its record. | reportBenchmark, BenchmarkReport | C8 | src/benchmark/report.ts:49 |
| benchmark/result.ts | Turns ended run steps and scorer verdicts into trial results and the benchmark record. | benchmarkRecord, BenchmarkRecordSchema, TRIAL_RESULTS | C8 | src/benchmark/result.ts:167 |
| benchmark/run-plan.ts | Locates the plan a run measures and whether its trials run with unattended permissions. | planOfRun, trialsUnattended, plannedJudgesOf | C8 | src/benchmark/run-plan.ts:42 |
| benchmark/start.ts | Shell for `teamai benchmark plan` and `try`; refuses suites that cannot be planned before a run exists. | planBenchmark, planStep, tryBenchmarkTask | C8 | src/benchmark/start.ts:80 |
| benchmark/suite-cache.ts | Syncs team benchmark suites and caches the valid ones for later reads. | syncTeamDefinitions, loadCachedSuite, listCachedSuites | C8 | src/benchmark/suite-cache.ts:38 |
| benchmark/suite.ts | Parses suite and task files into domain types with zod, once, at sync time. | parseSuite, TaskSourceSchema, taskSourceOf | C8 | src/benchmark/suite.ts:606 |
| benchmark/table.ts | Builds the results and usage tables and the task-by-arm matrix from a record. | benchmarkTable, observedTrials, dominanceOf | C8 | src/benchmark/table.ts:275 |
| benchmark/team-without.ts | Checks that an arm's `team: without` paths change what pull delivers to its trials. | withoutRefusal, coveredDelivery, teamFilesAt | C8 | src/benchmark/team-without.ts:54 |
| benchmark/terms.ts | Zod schemas for benchmark names, arm team values, skill changes and trial limits. | ArmTeamSchema, BENCHMARK_NAME, SkillChangesSchema | C8 | src/benchmark/terms.ts:16 |
| benchmark/trial.ts | Check-step handling: prepares check places, turns check exit codes into reports, commits check files. | commitCheckFiles, prepareCheckPlace, decideCheckReport | C8 | src/benchmark/trial.ts:44 |
| benchmark/verdicts.ts | Records how each trial scorer ended: labelled and by whom, or unscored and why. | TrialVerdicts, TrialVerdictSchema, isDecidedByCheck | C8 | src/benchmark/verdicts.ts:321 |

## wiki-engine/ top level (6 files, C7)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| wiki-engine/adapters/index.ts | Public re-export surface of the wiki engine for its adapters (collect, extract, graph, scan). | collectCode, extractCodeFacts, buildCodeGraph | C7 | src/wiki-engine/adapters/index.ts:6 |
| wiki-engine/adapters/templates.ts | Markdown templates for the wiki router (`routerTemplate`, title `# Team Wiki Router`), the wiki index (`indexTemplate`) and the graph README (`graphReadmeTemplate`). | routerTemplate, indexTemplate, graphReadmeTemplate | C7 | src/wiki-engine/adapters/templates.ts:21 |
| wiki-engine/call-chain-tracer.ts | Traces dependency paths from entry points through layers (entry, orchestration, service, data), up to depth 4. | traceCallChains, CallChain, CallChainStep | C7 | src/wiki-engine/call-chain-tracer.ts:81 |
| wiki-engine/code-graph-overlay.ts | Adds index-hub overlay edges from the evidence index to kind pages when AST is unavailable. | buildIndexHubOverlay | C7 | src/wiki-engine/code-graph-overlay.ts:9 |
| wiki-engine/interface-scanner.ts | Scans collected files for HTTP, MQ and RPC patterns and groups matches per component. | scanInterfaces, InterfaceInventory, InterfaceType | C7 | src/wiki-engine/interface-scanner.ts:69 |
| wiki-engine/knowledge-reconciler.ts | Proposes MAPS_TO relations between team docs or rules and code pages, and reports conflicts. | reconcileKnowledge, RelationCandidate, ReconcileResult | C7 | src/wiki-engine/knowledge-reconciler.ts:347 |
| wiki-engine/manifest-schema.ts | Codebase output manifest v1 and v2 types: the contract between the wiki skill and the compiler. | CodebaseOutputManifest, CodebaseOutputManifestV2, isManifestV2 | C7 | src/wiki-engine/manifest-schema.ts:87 |
| wiki-engine/reconciler-v2-types.ts | Numeric confidence model and reconciler v2 types (factors, label from score). | buildConfidence, labelFromScore, NumericConfidence | C7 | src/wiki-engine/reconciler-v2-types.ts:27 |

## wiki-engine/core/ (2 files, C7)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| wiki-engine/core/graph-index.schema.ts | Defines the `team-wiki.graph-index.v1` schema: node, edge and relation types, and graph constructors. | GRAPH_INDEX_SCHEMA_VERSION, GraphIndex, createGraphIndex | C7 | src/wiki-engine/core/graph-index.schema.ts:16 |
| wiki-engine/core/wiki-protocol.ts | Shared wiki vocabulary: categories, confidence, review and page status, evidence types. | WikiCategory, WikiEvidence, WIKI_CATEGORIES | C7 | src/wiki-engine/core/wiki-protocol.ts:3 |

## wiki-engine/code-knowledge/ top level (5 files, C7)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| wiki-engine/code-knowledge/code-collector.ts | Collects code files from a tree or several repos, with commit and clean-tree state. | collectCode, SourceManifestSchema, collectMultiRepo | C7 | src/wiki-engine/code-knowledge/code-collector.ts:103 |
| wiki-engine/code-knowledge/code-extractors.ts | Defines the CodeFact type and dispatches collected files to the language extractors. | extractCodeFacts, CodeFact, isMetadataRelation | C7 | src/wiki-engine/code-knowledge/code-extractors.ts:32 |
| wiki-engine/code-knowledge/code-fact-kind.ts | Code fact kinds and the evidence type each one maps to. | CodeFactKind, CodeEvidenceType, mapKindToEvidenceType | C7 | src/wiki-engine/code-knowledge/code-fact-kind.ts:2 |
| wiki-engine/code-knowledge/code-graph.ts | Builds a GraphIndex from code facts: one node per fact, DEPENDS_ON edges from relations. | buildCodeGraph | C7 | src/wiki-engine/code-knowledge/code-graph.ts:17 |
| wiki-engine/code-knowledge/code-incremental.ts | Detects added, changed and deleted code files against a manifest (`detectCodeIncrementalChanges`), and loads, saves and merges the fact and interface caches (`loadFactsCache`, `mergeInterfaceInventories`). | detectCodeIncrementalChanges, loadFactsCache, mergeInterfaceInventories | C7 | src/wiki-engine/code-knowledge/code-incremental.ts:16 |

## wiki-engine/code-knowledge/ast/ (11 files, C7)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| wiki-engine/code-knowledge/ast/adapt-code-facts.ts | Converts structural AST edges and unresolved imports into code facts and extraction gaps. | structuralEdgesToCodeFacts, unresolvedImportsToGaps | C7 | src/wiki-engine/code-knowledge/ast/adapt-code-facts.ts:7 |
| wiki-engine/code-knowledge/ast/call-resolver.ts | Resolves call sites to symbols through per-file import bindings. | resolveCallSites, buildImportBindingsForFile, callResolutionWeight | C7 | src/wiki-engine/code-knowledge/ast/call-resolver.ts:55 |
| wiki-engine/code-knowledge/ast/import-bindings.ts | Parses import statements into named, default and namespace bindings, per language. | parseImportBindings, normalizeImportSpecifier, isExportedSymbol | C7 | src/wiki-engine/code-knowledge/ast/import-bindings.ts:9 |
| wiki-engine/code-knowledge/ast/import-resolver.ts | Resolves import specifiers to files, including tsconfig paths and Python and Go module names. | resolveImportSpecifier, loadTsconfigPaths, buildFileExistenceChecker | C7 | src/wiki-engine/code-knowledge/ast/import-resolver.ts:95 |
| wiki-engine/code-knowledge/ast/index.ts | Checks tree-sitter availability (honours `TEAMAI_SKIP_AST`) and extracts the structural graph. | astAvailable, extractStructuralGraph, extractStructuralGraphAsFacts | C7 | src/wiki-engine/code-knowledge/ast/index.ts:19 |
| wiki-engine/code-knowledge/ast/merge-edges.ts | Merges AST facts with heuristic facts; AST wins on duplicate keys. | mergeCodeFacts | C7 | src/wiki-engine/code-knowledge/ast/merge-edges.ts:11 |
| wiki-engine/code-knowledge/ast/module-scope.ts | Swift module-scope keys and a symbol index, following SwiftPM target boundaries. | swiftModuleScope, buildSwiftModuleSymbolIndex, findSwiftModuleSymbol | C7 | src/wiki-engine/code-knowledge/ast/module-scope.ts:30 |
| wiki-engine/code-knowledge/ast/parser-registry.ts | Loads tree-sitter WASM parsers and compiled queries for each grammar variant. | ensureAstReady, grammarForExtension, getParser | C7 | src/wiki-engine/code-knowledge/ast/parser-registry.ts:41 |
| wiki-engine/code-knowledge/ast/queries.ts | Tree-sitter query sources for TypeScript, Python, Go and Swift. | TS_AST_QUERY_SOURCE, PYTHON_AST_QUERY_SOURCE, GO_AST_QUERY_SOURCE | C7 | src/wiki-engine/code-knowledge/ast/queries.ts:3 |
| wiki-engine/code-knowledge/ast/types.ts | Types for AST symbols, imports, call sites, structural edges and extraction stats. | AstSymbol, AstImport, StructuralGraphResult | C7 | src/wiki-engine/code-knowledge/ast/types.ts:6 |
| wiki-engine/code-knowledge/ast/walk.ts | Walks one parsed file to collect its symbols, imports and call sites. | walkFile, FileWalkResult, isAstParseableFile | C7 | src/wiki-engine/code-knowledge/ast/walk.ts:49 |

## wiki-engine/code-knowledge/extractors/ (9 files, C7)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| wiki-engine/code-knowledge/extractors/config.ts | Extracts config facts from TOML, INI and CONF files, and from SQL files. | extractToml, extractSql | C7 | src/wiki-engine/code-knowledge/extractors/config.ts:13 |
| wiki-engine/code-knowledge/extractors/go.ts | Go extractor: structs, funcs, interfaces, HTTP handlers, configs, errors, imports. | extractGo | C7 | src/wiki-engine/code-knowledge/extractors/go.ts:9 |
| wiki-engine/code-knowledge/extractors/index.ts | Dispatches files to the language extractor and lists the supported languages. | extractForLanguage, ExtractorContext, supportedLanguages | C7 | src/wiki-engine/code-knowledge/extractors/index.ts:48 |
| wiki-engine/code-knowledge/extractors/java.ts | Java extractor: classes, Spring annotations, interfaces, controllers, imports. | extractJava | C7 | src/wiki-engine/code-knowledge/extractors/java.ts:9 |
| wiki-engine/code-knowledge/extractors/python.ts | Python extractor: classes, functions, ABC interfaces, route decorators, imports. | extractPython | C7 | src/wiki-engine/code-knowledge/extractors/python.ts:10 |
| wiki-engine/code-knowledge/extractors/rust.ts | Rust extractor: structs, impls, modules, traits, HTTP handlers, use relations. | extractRust | C7 | src/wiki-engine/code-knowledge/extractors/rust.ts:9 |
| wiki-engine/code-knowledge/extractors/scala.ts | Scala extractor, with wildcard and declaration relation markers. | extractScala, SCALA_WILDCARD_PREFIX, SCALA_DECL_PREFIX | C7 | src/wiki-engine/code-knowledge/extractors/scala.ts:36 |
| wiki-engine/code-knowledge/extractors/swift.ts | Swift extractor: types, protocols, functions, conformances, imports. | extractSwift | C7 | src/wiki-engine/code-knowledge/extractors/swift.ts:9 |
| wiki-engine/code-knowledge/extractors/typescript.ts | TypeScript and JavaScript extractor: components, types, configs, errors, relations. | extractTypescript | C7 | src/wiki-engine/code-knowledge/extractors/typescript.ts:9 |

## ci/ (4 files, C1)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| ci/extract-mr.ts | Runs the `teamai ci` extract-mr verbs: posts an MR learning, and writes it to the team repo or an output directory. | CiExtractMr, CiExtractMrOptions | C1 | src/ci/extract-mr.ts:425 |
| ci/gitlab-paginate.ts | GitLab REST pagination that never follows redirects and never truncates silently. | paginateGitLab | C1 | src/ci/gitlab-paginate.ts:25 |
| ci/mr-comment.ts | Formats and idempotently posts MR or PR comments on GitHub, GitLab and TGit. | postOrUpdateMrComment, formatComment, parseMrUrl | C1 | src/ci/mr-comment.ts:436 |
| ci/read-rejections.ts | Reads reviewer reactions on knowledge suggestions: reject or approve. | readRejections, extractMarkerId, shouldWrite | C1 | src/ci/read-rejections.ts:274 |

## models/ (4 files, C1)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| models/agy-gateway.ts | Writes the `agy-env.sh` file that gives Antigravity CLI its key and endpoint. | agyGatewayOf, agyKeyFunction, agyGatewayEnv | C1 | src/models/agy-gateway.ts:45 |
| models/aliases.ts | Resolves model aliases (a kind of model per tool) from `aliases.yaml` across the team and namespace layers. | resolveModelValue, loadModelAliases, resolveAgentModel | C1 | src/models/aliases.ts:678 |
| models/profile.ts | Schemas and routing for model profiles: protocols, agents, and team or local profile sources. | ModelProfileSchema, ModelProfilesFileSchema, profileRoutes | C1 | src/models/profile.ts:75 |
| models/switch.ts | Switches each tool's config to a model profile (`switchModelProfile`), restores it (`restoreModelProfiles`), and reports which agents a switch still controls (`liveModelSwitches`). | switchModelProfile, restoreModelProfiles, liveModelSwitches | C1 | src/models/switch.ts:1515 |

## repo-list/ (2 files, C7)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| repo-list/schema.ts | Zod schemas for repo-list entries and org batch entries. | RepoListFileSchema, RepoListEntrySchema, isOrgEntry | C7 | src/repo-list/schema.ts:26 |
| repo-list/store.ts | Loads and validates a repo-list YAML file, with a 10 MB size cap. | loadRepoList | C7 | src/repo-list/store.ts:20 |

## Not verified

- **Bodies not read.** Only the leading comment or first code lines of each file, plus the `^export` list (first 12 per file), were read. Large files (`models/switch.ts` 1980 lines, `models/profile.ts` 913, `benchmark/history.ts` 934, `benchmark/table.ts` 954, `ci/mr-comment.ts` 789, `benchmark/start.ts` 771, `benchmark/suite.ts` 760, `models/aliases.ts` 784, `wiki-engine/core/graph-index.schema.ts` 679, `wiki-engine/knowledge-reconciler.ts` 669, `wiki-engine/code-knowledge/extractors/scala.ts` 469, `wiki-engine/code-knowledge/ast/walk.ts` 519) were not read end to end.
- **Callers and data flow.** Which commands or workflows call each module was not traced; no caller-side behaviour is stated.
- **Component assignment.** C8 for benchmark follows the adjacency note in the Sessions and Scoring design page. C1 for `ci/` and `models/`, and C7 for `repo-list/`, are judgment calls, not checked against an existing assignment.
- **Citations.** Each citation was checked by reading the cited line and confirming it names the export (sed line read, not the Read tool). Line numbers reflect commit 56fabd9e.
- **Language.** `repo-list/` source comments are in Chinese; the roles above are English summaries written from the code and were not checked against the authors' intent.
- **Behaviour.** No build, typecheck, test or real-CLI run was performed; roles describe declared intent, not verified runtime behaviour.
- **Workflow names cited in comments** (for example `teamai-ci-extract-mr`, `teamai-score`, `teamai-benchmark`) were not checked against the workflow files in the repository.
- **Tests excluded.** Test coverage for these modules was not assessed.
