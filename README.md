# teamai-cli: Deep Knowledge Base
<!-- search-anchor: teamai-cli, teamai, knowledge base, architecture overview, quick navigation, component documents, cognitive boundary, retrieval routing, technical architecture, business architecture, deployment architecture, team resources, pull, workflows, hooks -->

> **AI reading guide**: this directory is an AI-native knowledge base for teamai-cli, a TypeScript CLI that syncs a team's AI agent resources from a git repo into each member's AI coding tools. Read this file first for the global picture and the cognitive boundaries. Then follow the routing rules to one document. **Do not read the whole directory at once.**

Repository: https://github.com/Tencent/teamai-cli | Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (branch `main`, version 0.22.0) | Generated: 2026-11-28 | Language: English

---

## Retrieval routing guide (for AI)

### Quick navigation by question type

| I want to know... | Read | Path |
|---|---|---|
| Overall architecture, layers, call chains, data stores | Technical Architecture | [teamai-cli-Technical-Architecture.md](./teamai-cli-Technical-Architecture.md) |
| What teamai does for a team (capabilities and user flows) | Business Architecture | [teamai-cli-Business-Architecture.md](./teamai-cli-Business-Architecture.md) |
| Where teamai runs, what it writes, which hooks and ports | Deployment Architecture | [teamai-cli-Deployment-Architecture.md](./teamai-cli-Deployment-Architecture.md) |
| Shared helpers: logging, spawn, home paths, redaction | Shared Utilities | [01_Shared_Utilities_Design.md](./01_Shared_Utilities_Design.md) |
| Teamai's own skills, workflows, drivers, scorers, hooks | Default Resources | [02_Default_Resources_Design.md](./02_Default_Resources_Design.md) |
| Git hosts (GitHub, GitLab, TGit, CNB, GitCode) | Git Providers | [03_Git_Providers_Design.md](./03_Git_Providers_Design.md) |
| Tool ids, descriptors, session readers, launch | Tool Adapters | [04_Tool_Adapters_Design.md](./04_Tool_Adapters_Design.md) |
| Step runtimes, runtime protocol, sandbox and T3 and Paseo runtimes | Runtimes | [05_Runtimes_Design.md](./05_Runtimes_Design.md) |
| `teamai import`, codebase facts, teamwiki evidence | Codebase Knowledge | [06_Codebase_Knowledge_Design.md](./06_Codebase_Knowledge_Design.md) |
| `teamai pull`, how each resource is delivered into tools | Resource Sync | [07_Resource_Sync_Design.md](./07_Resource_Sync_Design.md) |
| Where team skills, rules and workflows sit on a member's machine (git mode) | Deployment Architecture §7 | Clone at `~/.teamai/projects/<slug>/team-repo` (user scope: `~/.teamai/team-repo`; `src/init.ts:2276-2277`). Skills and rules go to each tool's home through `locate()` (`src/locate.ts:358`; `src/resources/skills.ts:243`; `src/resources/rules.ts:1751`). One generated skill per workflow goes to each tool's skills root (`src/workflow/discovery/workflow-skills.ts:202`). |
| Workflow runs, drivers, leases, shortcuts | Workflow Engine | [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md) |
| How a workflow step action (`command`, `prompt`, `answer`, `workflow`) is defined, and how a new action is added | Workflow Engine | [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md) |
| Which component owns an error code, and where to start debugging it | Error Code Component Map (G4) | [G4](./graph/G4_teamai-cli_Error_Code_Component_Map.md) |
| A rule that refuses an operation, or a precondition that spans components (state, tool, runtime, cache) | Business Rule Constraint Matrix (G9) | [G9](./graph/G9_teamai-cli_Business_Rule_Constraint_Matrix.md) |
| Where a run reads a team workflow definition (pulled cache, default fallback) | Workflow Engine | [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md) (`src/workflow/cache.ts:173`) |
| Session capture, scorers, benchmarks, token use | Sessions and Scoring | [09_Sessions_and_Scoring_Design.md](./09_Sessions_and_Scoring_Design.md) |
| Hook events, hook handlers, hook installation | Hooks | [10_Hooks_Design.md](./10_Hooks_Design.md) |
| Team-hook bridge reply format for an invalid team hook file (exit code, stdout, stderr) | Deep branches, round 23 | [67_Deep_Branches_Round23.md](./67_Deep_Branches_Round23.md) |
| `runtime-kit` primitives (journal, places) | Module Detail (Packages Core) | [41_Module_Detail_Packages_Core.md](./41_Module_Detail_Packages_Core.md), [05_Runtimes_Design.md](./05_Runtimes_Design.md) |
| Lint rules, verify world, tests, docs checks | Dev and Verification | [11_Dev_and_Verification_Design.md](./11_Dev_and_Verification_Design.md) |
| `teamai dashboard`, its 24 API routes | Dashboard | [12_Dashboard_Design.md](./12_Dashboard_Design.md) |
| The `teamai` command table, startup, errors | CLI Core | [13_CLI_Core_Design.md](./13_CLI_Core_Design.md) |
| The team role of a workflow copy (`checkout-roles.json`, `<data home>`) | Additional Modules, section 2 | [14_Uncovered_Modules_Design.md](./14_Uncovered_Modules_Design.md) (section 2, Checkout roles) |
| `teamai doctor`: context, check list, run and output | Module Detail (`doctor.ts`) | [32_Module_Detail_Root_A.md](./32_Module_Detail_Root_A.md), section `doctor.ts` (`resolveDoctorContext`, `buildChecks`, `runChecks`) |
| Exact CLI behaviour: flags, exit codes, files written (update, recall, skill, promote, contribute, score, models, env, mcp, uninstall) | CLI Behaviour | [17](./17_CLI_Behaviour_Sync_and_Setup.md), [18](./18_CLI_Behaviour_Machine_and_Hooks.md), [19](./19_CLI_Behaviour_Workflows_and_Scoring.md), [20](./20_CLI_Behaviour_Knowledge_and_Dashboard.md) |
| Codex hook trust, learnings promotion, extra modules outside the component documents | Additional Modules | [14_Uncovered_Modules_Design.md](./14_Uncovered_Modules_Design.md), [15_Additional_Modules_Design.md](./15_Additional_Modules_Design.md) |
| File-level detail for one module: exports, callers, reads and writes | Module Detail | [32](./32_Module_Detail_Root_A.md) to [43](./43_Module_Detail_Scripts_Plugin_Website.md), by module name (see the module index [21](./21_Module_Index_Root_A.md) to [31](./31_Module_Index_Scripts_Plugin_Website.md)) |
| Benchmark suites, plans and the suite cache | Benchmarks | [19_CLI_Behaviour_Workflows_and_Scoring.md](./19_CLI_Behaviour_Workflows_and_Scoring.md), [37_Module_Detail_WikiEngine_Benchmark_CI.md](./37_Module_Detail_WikiEngine_Benchmark_CI.md) |
| Graph of cross-component relations (G1 to G9) | Graph document set in `graph/` | Phase K3 Step 2. Start from `graph/README.md`; the nine documents are listed in the graph index section below |

### Routing rules (4)

1. **Rule 1, one component.** For a question about one component's internals, read that component's document. Start with its AI Quick Reference table.
2. **Rule 2, a call path or two components.** For a question about how a request, command or hook moves through the system, read Technical Architecture chapter 3, then the component documents for each hop.
3. **Rule 3, capability or deployment.** For what teamai does for a team, read Business Architecture. For where it runs and what it writes, read Deployment Architecture.
4. **Rule 4, a value, permission or "can it be done".** For a default value, limit or allowed operation, read the Configuration section of the component document. A refusal or precondition that spans components is in graph document G9. If the answer is marked open, or the topic is in the boundary below, say so and point to the source code at the baseline commit.

### Priority levels (4)

| Level | Source | Use for |
|---|---|---|
| P1 | This README and the three overview documents | Orientation, layer placement, next document to read |
| P2 | AI Quick Reference table of a component document | Responsibility, entry points, dependencies |
| P3 | Body of a component document, with its `path:line` citations | Mechanisms, flows, configuration, failure handling |
| P4 | The repository at commit `56fabd9e` | Anything P1 to P3 does not settle, or any answer that must match the current code |

Use the lowest level that answers the question. Move to a higher number when a claim is open, ambiguous, or conflicts with the code.

### Handling rules for low-confidence content

- **Rule 5, open claims:** content marked open must not be used for code generation until a human confirms it.
- **Rule 6, `[A]` (ambiguous) relations:** relations tagged `[A]` in the architecture map (`_review/k1-architecture-map.md`) must not be used for change-impact assessment until clarified.
- **Rule 7, source freshness:** the baseline commit is a snapshot. Before relying on an implementation claim for code that has changed since `56fabd9e`, check the current source and state the uncertainty.

---

## Cognitive boundary declaration (AI must read)

This section declares what this knowledge base does not know. When a question touches an area below, tell the user the answer is outside the knowledge base and point to the source code, the product guides, or the team that owns it. Do not infer or guess.

### Coverage

| Dimension | Coverage | Notes |
|---|---|---|
| Code baseline | `56fabd9e8e7493efc140133ed095131e6ef26f8f` (no tag points at this commit) | Changes after this commit are not covered |
| Generated at | 2026-11-28 (date only; no time recorded) | Time anchor between this knowledge base and the code |
| P0 components | CLI core, Resource sync, Workflow engine, Tool adapters | Deepest documentation and interface coverage |
| P1 components | Hooks, Git providers, Codebase knowledge, Sessions and scoring, Runtimes, Default resources, Shared utilities | Medium depth; core mechanisms covered |
| P2 components | Dashboard, Dev and verification | Architecture level and their own interfaces |
| Business and deployment | Business and Deployment Architecture documents | Built from the repo's user guides and code |

### Explicitly not covered (AI should not attempt to answer)

| Area | Reason |
|---|---|
| Internals of AI coding tools (Claude Code, Codex, Cursor, and the rest) | The knowledge base records only how teamai reads and writes each tool's files, not the tools' own code or behaviour |
| Third-party libraries and SDKs (`simple-git`, `web-tree-sitter`, `zod`, `commander`, and others) | Only how teamai calls them is recorded |
| The team repo's content (a team's skills, rules, workflows, scorers, learnings) | Each team owns its repo; teamai's defaults are covered, a team's files are not |
| Git host behaviour (GitHub, GitLab, TGit, CNB, GitCode APIs and their permissions) | Only teamai's calls to them are recorded |
| Runtime behaviour that was not verified by running the CLI | The architecture was derived by reading code. Counts such as CLI commands and dashboard routes are static. The CLI was not run against a real home directory |
| Performance, load and latency figures | The repo has no load-test data in these documents; benchmarks are described, not measured here |
| Historical architecture evolution | Only the current baseline is reflected |
| Product pricing, billing, roadmap, adoption figures | The repository documents none of these |
| Operations of the team's infrastructure (git hosting, CI, networks, proxies) | Outside a codebase knowledge base |
| Chinese-language documentation (`docs/guide/zh-CN/`) | Sources used are the English documents |

### Low-confidence areas (extra warning needed when answering)

| Area | Reason | Recommendation |
|---|---|---|
| Content marked open (open items are named in place) | Not traced to code in the verification pass | Say "this is not verified against code" |
| Relations tagged `[A]` in the architecture map | Read by grep, not traced end to end (for example, the link from workflow start to the local driver) | Say "this relation is uncertain" |
| Chain from `teamai init` to the team repo clone and hook installation | The clone callee and the hook installer were not fully traced | Say "partly verified" |
| Local agent's outbound endpoint | The configured target was not verified | Say "target not verified" |
| Team `http` repo mode | Not traced beyond the endpoint check | Say "not verified" |
| Tool families' per-family details (17 families) | Checked in aggregate, not one by one | Name the tool and check its entry in `TOOLS` (`src/tools.ts:67`) |
| Evidence figures from the codebase import (13,807 facts, 1,244 files, 40 call chains) | Not re-derived | Do not quote them |
| P2 auxiliary components' internal details | Limited depth | Add "based on limited documentation analysis" |

### Verification record

- Each component document was checked in two passes. The second pass logs are in `_review/verify-group-a.md`, `_review/verify-group-b.md` and `_review/verify-group-c.md`.
- Open markers: none remain after the closing pass; the earlier count (component documents 15 (01: 2, 03: 2, 05: 1, 07: 1, 08: 3, 09: 2, 10: 1, 12: 1, 13: 2); Technical Architecture 5 markers (11 occurrences in all; the other 6 describe the marker itself); Business Architecture 1; Deployment Architecture 5.
- The architecture map's corrections (`_review/k1-architecture-map.md`, "Corrections found during K2") override its body text.

### Known repository issues (not documentation issues)

- Some non-test production files contain CJK characters, against `AGENTS.md`. The K1 review found them in the Git providers and Shared utilities components (`_review/k1-architecture-map.md`, "Language rule"). No change was made to the repository.
- A stale comment at `src/hook-handlers.ts:1411` names `SUBAGENT_STOP_TOOLS`, which does not exist in `builtin-hooks.ts`.
- `getCacheRoot` is defined in both `repo-cache.ts` and `cache-index.ts`.

### Knowledge base update notes

- Rebuild after large code changes. The baseline in this README is the reference for every claim.
- For a repository that has moved on, check the claim against the current source before using it (Rule 7).

---

## Project introduction

teamai-cli (package `teamai-cli`, command `teamai`) keeps a team's skills, rules, agents, learnings, models, MCP and other agent resources in a git repo, and syncs them into each person's AI coding tools. A teammate initialises once; after that, the latest team resources sync at each session start (`README.md:24`, `README.md:98`). Its user-facing capabilities are in the Business Architecture document.

Main users: members of a team who use AI coding tools, and the team admins who own the team repo.

## Tech stack

| Category | Technology | Notes |
|---|---|---|
| Language | TypeScript (ESM), Node 20+ | `AGENTS.md` (top section); `tsup.config.ts:63` |
| Build | tsup | `tsup.config.ts` |
| Tests and lint | Vitest, oxlint with a custom `teamai` plugin | `AGENTS.md`; `oxlint-plugin-teamai/` |
| Schemas | zod | `AGENTS.md` ("Taste"); `packages/shared` |
| Git | `git` binary, `simple-git`, platform CLIs (`gh`, `gf`, `cnb`) | [03_Git_Providers_Design.md](./03_Git_Providers_Design.md) |
| Source parsing | web-tree-sitter with `tree-sitter-wasms` grammars | [06_Codebase_Knowledge_Design.md](./06_Codebase_Knowledge_Design.md) |
| Web UI | Local HTTP server on `127.0.0.1:3721`, plain browser JavaScript | [12_Dashboard_Design.md](./12_Dashboard_Design.md) |
| Database | None | State is files and git |
| Cache | None as a service; file caches only | [01_Shared_Utilities_Design.md](./01_Shared_Utilities_Design.md) |
| Message queue | None | `_review/k1-architecture-map.md` section 3 |

## Knowledge base document index

### Architecture-level documents

| Document | Type | Size | Notes |
|---|---|---|---|
| [teamai-cli-Technical-Architecture.md](./teamai-cli-Technical-Architecture.md) | Type-1 | about 46 KB | Architecture overview, call chains, component details, configuration, data, QA |
| [teamai-cli-Business-Architecture.md](./teamai-cli-Business-Architecture.md) | Type-2 | about 18 KB | Capabilities, usage reporting, lifecycles, user flows, naming |
| [teamai-cli-Deployment-Architecture.md](./teamai-cli-Deployment-Architecture.md) | Type-3 | about 18 KB | Install, scopes, repo modes, hooks, dashboard, what is written |

### Component design documents

| No. | Component | Layer | Priority | Document |
|---|---|---|---|---|
| 01 | Shared utilities (C12) | Foundation | P1 | [01_Shared_Utilities_Design.md](./01_Shared_Utilities_Design.md) |
| 02 | Default resources (C11) | L4 shipped data | P1 | [02_Default_Resources_Design.md](./02_Default_Resources_Design.md) |
| 03 | Git providers (C6) | L3 | P1 | [03_Git_Providers_Design.md](./03_Git_Providers_Design.md) |
| 04 | Tool adapters (C9) | L3 | P0 | [04_Tool_Adapters_Design.md](./04_Tool_Adapters_Design.md) |
| 05 | Runtimes (C10) | L3 | P1 | [05_Runtimes_Design.md](./05_Runtimes_Design.md) |
| 06 | Codebase knowledge (C7) | L3 | P1 | [06_Codebase_Knowledge_Design.md](./06_Codebase_Knowledge_Design.md) |
| 07 | Resource sync (C2) | L2 | P0 | [07_Resource_Sync_Design.md](./07_Resource_Sync_Design.md) |
| 08 | Workflow engine (C3) | L2 | P0 | [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md) |
| 09 | Sessions and scoring (C8) | L2 | P1 | [09_Sessions_and_Scoring_Design.md](./09_Sessions_and_Scoring_Design.md) |
| 10 | Hooks (C5) | L1 | P1 | [10_Hooks_Design.md](./10_Hooks_Design.md) |
| 11 | Dev and verification (C13) | Dev | P2 | [11_Dev_and_Verification_Design.md](./11_Dev_and_Verification_Design.md) |
| 12 | Dashboard (C4) | L1 | P2 | [12_Dashboard_Design.md](./12_Dashboard_Design.md) |
| 13 | CLI core (C1) | L1 | P0 | [13_CLI_Core_Design.md](./13_CLI_Core_Design.md) |

Layers: L1 entry, L2 orchestration, L3 adapters and execution, L4 shipped data and state, plus a foundation layer and a dev layer (`_review/k1-architecture-map.md` section 1).

### Bridge documents

Not generated. Type-5 to Type-7 documents need product documentation, which the repository does not provide. The repository's user guides are used as sources for the Business Architecture document instead.

### Supplementary module coverage

- [14 Uncovered modules](./14_Uncovered_Modules_Design.md): workflow leftovers, checkout roles, the team revision pin, `digest --json`, Codex project trust, the dry-run preview allowlist, the reserved `fleet` driver name, and delivered-file removal (`removeDelivered`). Written after an independent question set found these modules missing from the component documents.

- [15 Additional modules](./15_Additional_Modules_Design.md): recall ranking and auto-upvote, the env secret store and reserved env names, the MCP config writer, skill exclusion, owned-file removal, promotion status writes, and scorer delivery when a scorer refuses.

- [16 CLI command reference](./16_CLI_Command_Reference.md): every CLI command and option, with the implementing registration (file:line). Corrections against the generated reference are listed per section.

- [17 CLI behaviour: sync and setup](./17_CLI_Behaviour_Sync_and_Setup.md): what init, push, pull, status, list, skill, members, roles, projects and tags print, return and write.
- [18 CLI behaviour: machine, MCP and hooks](./18_CLI_Behaviour_Machine_and_Hooks.md): remove, packages, script, env, source, doctor, update, uninstall, stats, webhook, bind-project, mcp and hooks.
- [19 CLI behaviour: workflow, scoring and benchmark](./19_CLI_Behaviour_Workflows_and_Scoring.md): models, workflow, self-improvement, benchmark, score, session and digest.
- [20 CLI behaviour: dashboard, knowledge and CI](./20_CLI_Behaviour_Knowledge_and_Dashboard.md): dashboard, contribute, recall, import, codebase, review and ci.

### Module index (all source areas)

- [Module index: src root files a to e](./21_Module_Index_Root_A.md)
- [Module index: src root files f to p](./22_Module_Index_Root_B.md)
- [Module index: src root files q to z](./23_Module_Index_Root_C.md)
- [Module index: workflow core and drivers](./24_Module_Index_Workflow_Core.md)
- [Module index: workflow runtimes, steps and others](./25_Module_Index_Workflow_Runtime.md)
- [Module index: wiki engine, benchmark, CI and models](./26_Module_Index_WikiEngine_Benchmark_CI.md)
- [Module index: providers, dashboard and maintenance](./27_Module_Index_Providers_Dashboard_Maintenance.md)
- [Module index: sessions, scorers, resources and utils](./28_Module_Index_Session_Scorers_Resources_Utils.md)
- [Module index: packages a to r](./29_Module_Index_Packages_A.md)
- [Module index: packages s to z and runtime-tools](./30_Module_Index_Packages_B.md)
- [Module index: scripts, lint plugin and website](./31_Module_Index_Scripts_Plugin_Website.md)

### Module detail (internal behaviour per file)

- [Module detail: src files a to e](./32_Module_Detail_Root_A.md)
- [Module detail: src files f to p](./33_Module_Detail_Root_B.md)
- [Module detail: src files q to z](./34_Module_Detail_Root_C.md)
- [Module detail: workflow core and drivers](./35_Module_Detail_Workflow_Core.md)
- [Module detail: workflow runtimes and steps](./36_Module_Detail_Workflow_Runtime.md)
- [Module detail: wiki engine, benchmark, CI](./37_Module_Detail_WikiEngine_Benchmark_CI.md)
- [Module detail: providers, dashboard, maintenance](./38_Module_Detail_Providers_Dashboard_Maintenance.md)
- [Module detail: session flow and pkg](./39_Module_Detail_Session_Flow_Pkg.md)
- [Module detail: scorers, resources, utils](./40_Module_Detail_Scorers_Resources_Utils.md)
- [Module detail: core packages](./41_Module_Detail_Packages_Core.md)
- [Module detail: tool packages](./42_Module_Detail_Tool_Packages.md)
- [Module detail: scripts, lint plugin, website](./43_Module_Detail_Scripts_Plugin_Website.md)

### Deep branches (specific code paths)

- [Deep branches: workflow, usage limits, worktree, snapshot, child brief](./44_Deep_Branches_Workflow.md)
- [Deep branches: config, session stores, folders, benchmark cache, verify ledger](./45_Deep_Branches_Config_Stores_Ledger.md)

- [Deep branches, round 2 (guardian, placement, markers, init trust, conformance, hook filters, tool acceptances)](./46_Deep_Branches_Round2.md)

- [Deep branches, round 3 (review, checkout, iWiki, share-learnings, token check)](./47_Deep_Branches_Round3.md)

- [Deep branches, round 4 (init projects, local-agent bind, bind-project dry run, queue checks, update npm)](./48_Deep_Branches_Round4.md)

- [Deep branches, round 5 (env secrets, learnings publish, recall cleanup, hooksPath advice, recall state, progress writer)](./49_Deep_Branches_Round5.md)

- [Deep branches, round 6 (report builder, status and stats chains, release gates, self-improvement scope, deliver pr)](./50_Deep_Branches_Round6.md)

- [Deep branches, round 7 (wait budget, verify observer, models dry run, doctor exit, hooks list, gates, suite, pull on edited skill)](./51_Deep_Branches_Round7.md)

- [Deep branches, round 8 (Copilot hook reconcile, process lint scope, finished-sessions inputs, codebase manifests, push with no flags)](./52_Deep_Branches_Round8.md)

- [Deep branches, round 9 (marketplace refresh, teamwiki lock, score drain retry, Kiro ownership, push --file refusals)](./53_Deep_Branches_Round9.md)

- [Deep branches, round 10 (doctor scorer notes, uninstall plan, pull dry run, Claude event names, parser refusals, context 500)](./54_Deep_Branches_Round10.md)

- [Deep branches, round 11 (dashboard loading, scorer pinning, hooks dynamic import, Codex trust for internal tools)](./55_Deep_Branches_Round11.md)

- [Deep branches, round 12 (evidence layout, provider detection, per-tool paths, pull skip without teamai.yaml)](./56_Deep_Branches_Round12.md)

- [Deep branches, round 13 (freshness hash, status orphans, uninstall post-merge hook, enrich steps, missing sources)](./57_Deep_Branches_Round13.md)

- [Deep branches, round 14 (pending push pruning, scorer cache re-parse, parser action keys, markContributed, forced sync revisions, missing_needs)](./58_Deep_Branches_Round14.md)

- [Deep branches, round 15 (fetch timeout path, HTTP token files, skill get lookup, Codex trust in file 18)](./59_Deep_Branches_Round15.md)

- [Deep branches, round 16 (run and step deadlines, sync dry run side effects, user-scope docs default, empty teamai.yaml)](./60_Deep_Branches_Round16.md)

- [Deep branches, round 17 (dashboard scorers fields, push PR order, project hook scope, missing env advice)](./61_Deep_Branches_Round17.md)

- [Deep branches, round 18 (workflow input defaults, concurrent hook handlers, partitioned project config, migration trigger)](./62_Deep_Branches_Round18.md)

- [Deep branches, round 19 (budget and end_turn, header timeout diagnostic, exclude scope, score reasoning layout)](./63_Deep_Branches_Round19.md)

- [Deep branches, round 20 (roleDeclaration, remove-http, hooks retired loop, push docs directory, dashboard 404)](./64_Deep_Branches_Round20.md)

- [Deep branches, round 21 (self-mode marker, needs-only cycle, share-session hop, Codex trust dry run, kept-copy dry run, benchmark evidence)](./65_Deep_Branches_Round21.md)

- [Deep branches, round 22 (hook status with no entry, autoApply chain, self-mode rewrite guard, keep-settings fields, index paths, pull removal log)](./66_Deep_Branches_Round22.md)

- [Deep branches, round 23 (team-hook bridge reply formats, rescore step, failed pull deliveries, plain git provider)](./67_Deep_Branches_Round23.md)

- [Deep branches, round 24 (lapse definition, dashboard disconnect cleanup, refused delivery branch, doctor result)](./68_Deep_Branches_Round24.md)

- [Deep branches, round 25 (doctor --json packages condition, env add --url refusal order, Codex hook index file)](./69_Deep_Branches_Round25.md)

- [Deep branches, round 26 (push dirty-path conditions, teamai-adoption template refusal, user-scope recall path, on_limit error text)](./70_Deep_Branches_Round26.md)

- [Deep branches, round 27 (hook definition sources, empty --repo-root, runtime start refusal, retry warnings)](./71_Deep_Branches_Round27.md)

- [Deep branches, round 28 (child-input runtime check, skill-output block order, zero-count renderings)](./72_Deep_Branches_Round28.md)

- [Deep branches, round 29 (contribute namespace resolver, hooks remove dry-run refusal, plugin cooldown failure fields)](./73_Deep_Branches_Round29.md)

- [Deep branches, round 30 (default role key, OpenCode hook scope write and delete, dashboard no-config response)](./74_Deep_Branches_Round30.md)

- [Deep branches, round 31 (events payload builder, pull verbose output, drain side steps, session rename path, cursor rules no-op exits, drain conflict code)](./75_Deep_Branches_Round31.md)

- [Deep branches, round 32 (doctor source split, post-pull filter, workflow control and config hop, duplicate sandbox profile refusal, hooks base directory)](./76_Deep_Branches_Round32.md)

- [Deep branches, round 33 (namespace declaration push refusal, second writer of the team-hook file)](./77_Deep_Branches_Round33.md)

- [Deep branches, round 34 (adoption scorer rubric path end to end)](./78_Deep_Branches_Round34.md)

- [Deep branches, round 35 (removeUndeliveredSkillCopy refusals, doctor pending-learnings helper, host conflict remedy, contribute related block)](./79_Deep_Branches_Round35.md)

- [Deep branches, round 36 (contribute related-link warnings, learning roots search scope, answer step workspace values)](./80_Deep_Branches_Round36.md)

- [Deep branches, round 37 (installed hook command and fallback, refusal and warning texts, review-store path constant)](./81_Deep_Branches_Round37.md)

### Graph document set (Graph RAG)

Index: [graph/README.md](./graph/README.md). The graph documents are:

- [G1 Component dependency matrix](./graph/G1_teamai-cli_Component_Dependency_Matrix.md)
- [G2 Call chain overview](./graph/G2_teamai-cli_Component_Call_Chain_Overview.md)
- [G3 Data flow and storage dependencies](./graph/G3_teamai-cli_Data_Flow_and_Storage_Dependencies.md)
- [G4 Error code component map](./graph/G4_teamai-cli_Error_Code_Component_Map.md)
- [G5 Cross-component interaction scenarios](./graph/G5_teamai-cli_Cross_Component_Interaction_Scenarios.md)
- [G6 Knowledge graph triples](./graph/G6_teamai-cli_Knowledge_Graph_Triples.md)
- [G7 Architecture risks and impact analysis](./graph/G7_teamai-cli_Architecture_Risks_and_Impact_Analysis.md)
- [G8 Core config parameter index](./graph/G8_teamai-cli_Core_Config_Parameter_Index.md)
- [G9 Business rule constraint matrix](./graph/G9_teamai-cli_Business_Rule_Constraint_Matrix.md)

## Knowledge base quality overview

| Metric | Value | Status |
|---|---|---|
| Component documents | 13 | Complete |
| Overview documents | 3 (plus this index) | Complete |
| Claims in the component documents | 849 (review-log tally; not a machine count) | See the verification record |
| Open markers, component documents | 0 after the closing pass (was 15, 1.8% of the 849 tally) | Target under 15% per document |
| Interface coverage (non-NONE components) | 1 of 1 (Dashboard, 24 of 24 routes) | Met |
| Cross-document consistency check | Run 2026-12-10: 0 one-sided references, 0 direction conflicts, G1 reconciled | Complete (see `_review/k3-closeout-2026-12-10.md`) |

## Code baseline version

- **Commit**: `56fabd9e8e7493efc140133ed095131e6ef26f8f`
- **Tag**: none points at this commit
- **Package version**: 0.22.0 (`package.json:3`)
- **Generated at**: 2026-11-28 (date only)

> The knowledge base was generated from the code version above. After the code changes, check the affected claims against the source before relying on them.
