# Default Resources Internal Design
<!-- search-anchor: default resources, teamai defaults, C11, teamai-* defaults, shipped workflows, shipped drivers, shipped hooks, shipped scorers, RESOURCE_LAYOUTS, packageRoot, layered resolution, team replaces default, params.yaml, teamai-recall -->
> Project: teamai-cli | Repository: https://github.com/Tencent/teamai-cli | Architecture layer: L4 Shipped data and state (C11)
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f | Shipped folders: `skills/`, `workflows/`, `drivers/`, `runtimes/`, `sandboxes/`, `scorers/`, `hooks/`, `rules/`, `agents/` (listed in `package.json` `files`, `package.json:16-28`)
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.11 Default resources](./teamai-cli-Technical-Architecture.md#411-default-resources)

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | Ships teamai's default resources as plain files in the npm package (1 skill, 21 workflows, 7 drivers, 3 runtimes, 7 sandboxes, 3 scorers, 5 hooks, 1 rule, 1 agent) and gives the bottom layer that a team or namespace file of the same name replaces. |
| **Architecture layer** | L4 Shipped data → read by C2 resource sync (`src/resources/resolver.ts:120`), C3 workflow engine (`src/default-workflows.ts:88`), C8 scorers (`src/default-scorers.ts:50-51`), C5 hooks (`src/default-folders.ts:395`) and C1 built-in deployers (`src/builtin-rules.ts:205`, `src/builtin-agents.ts:226`, `src/builtin-skills.ts:272`) |
| **Upstream components** | C2 `Resources.list/resolve/survey` (`src/resources/resolver.ts:592-600`, `:528`); C3 `readDefault` (`src/default-workflows.ts:41`); C8 `shipped` (`src/default-scorers.ts:57`); C5 hook params (`src/default-folders.ts:395`); C1 `deployBuiltinRules` (`src/builtin-rules.ts:66`), `deployBuiltinAgents` (`src/builtin-agents.ts:226`), `deployBuiltinSkills` (`src/builtin-skills.ts:272`); C13 Dev and verification (reverse link from 11) |
| **Downstream components** | None at run time. The files are written by teamai maintainers and packaged by npm (`package.json:16-28`). The only code input is `packageRoot()` (`src/package-info.ts:38-49`) |
| **Code entry** | `src/resources/resolver.ts` → `RESOURCE_LAYOUTS` (`:120`) and `Resources.resolve()` (`:597`); `src/default-workflows.ts` → `readDefault()` (`:41`) with the bottom layer `layer` (`:88`); `src/default-scorers.ts` → `shipped()` (`:57`); `src/default-folders.ts` → `DefaultFolders.load()` (`:456`) |
| **Core mechanisms** | Layered lookup with teamai as the bottom layer (`src/resources/resolver.ts:97-114`); a team folder named like a default inherits the files it leaves out for `workflows`, `hooks` and `rules` (`resolver.ts:121`, `:122`, `:128`, `:35-40`); code-owned contracts for parameters and variables (`src/default-folders.ts:67-92`, `src/default-scorers.ts:23-27`) |
| **Mutual exclusion** | Not applicable to the files. Parse results are cached per process in plain maps (`src/default-workflows.ts:35`, `src/default-scorers.ts:54`), with no lock. A shipped default is pinned by hash in each run (`src/default-workflows.ts:74`) |
| **Data flow** | `<package>/workflows/*.yaml` and folders → `readRegularFile` / `FolderFiles.read` → parse and validate (zod, `WorkflowFolder.shipped`) → `ResourceTree.teamai` → resolved item used by pull, workflow runs, scorers, hooks |
| **Tech stack** | YAML (workflows, drivers, runtimes, sandboxes, hook manifests, `params.yaml`) + Markdown (skill, rules, agent, scorers, hook texts) + TypeScript loader + `zod` parameter schemas (`src/default-folders.ts:2`) |
| **Scheduled tasks** | None. The defaults only describe scheduled workflows, such as `teamai-finished-sessions` with `idle: 6h` (`workflows/teamai-finished-sessions/params.yaml`); teamai itself registers no timer for them in this component |

## 📋 Project Overview
1. Make teamai usable without a team repo: every default workflow, driver, runtime, sandbox, scorer, hook, rule and agent is a file in the package (`package.json:16-28`).
2. Keep each default's name prefixed `teamai-` so it is recognisable and pinned by name (`src/default-workflows.ts:29-30`, `:64`).
3. Let a team change a default by name: a file of the same name at the team root or in the active namespace replaces it (`src/default-workflows.ts:20-21`, `src/default-scorers.ts:16-18`).
4. Keep code-owned contracts for what a team may change in a default: parameter ranges (`src/default-folders.ts:67-92`), template variables (`src/default-scorers.ts:23-27`) and required lines in texts (`src/default-folders.ts:126`).
5. Refuse to run a broken default: a shipped file that does not parse throws, because it is a teamai bug (`src/default-workflows.ts:47-70`).

ASCII position in the architecture:
```
package root (npm)                       teamai code (C1-C8)
├── workflows/  drivers/  runtimes/      RESOURCE_LAYOUTS  (resolver.ts:120)
├── sandboxes/  scorers/  hooks/   ───►  Resources.resolve / list / survey (resolver.ts:592-600)
├── rules/  agents/  skills/            default-workflows.ts, default-scorers.ts,
                                        default-folders.ts, builtin-*.ts
                                              │
                    team root (team repo)  ──►│  replaces by name
                    namespace (roles)     ──►│  replaces by name
                                              ▼
                                   resolved definition used by a run or a pull
```

## 🏗️ Architecture Design
Shipped inventory (verified by listing the package directories):

| Folder | Content | Marker or form | Read by |
|---|---|---|---|
| `skills/teamai/SKILL.md` | the one shipped skill | `SKILL.md` (`src/folder-markers.ts:25`) | `src/skill-content.ts:248` (`packagedSkillRoots`) and `src/builtin-skills.ts:272` |
| `workflows/` | 21 workflows, each `<name>.yaml` or `<name>/WORKFLOW.yaml` (`teamai-codebase-deep-enrich/`, `teamai-draft-learning-updates/`, `teamai-finished-sessions/`, `teamai-import-from-mr/`, `teamai-import-from-repo/`, `teamai-promote-learning/` are folders) | `WORKFLOW.yaml` (`src/folder-markers.ts:20`) | `src/default-workflows.ts:41-88` |
| `drivers/` | 7 files: `teamai-claude`, `teamai-codex`, `teamai-local`, `teamai-opencode`, `teamai-paseo`, `teamai-sandbox`, `teamai-t3` | file `<name>.yaml` (`src/resources/resolver.ts:140`) | `src/default-driver.ts:23`, `src/default-drivers.ts:25` |
| `runtimes/` | 3 files: `teamai-paseo`, `teamai-sandbox`, `teamai-t3` | file `<name>.yaml` (`resolver.ts:141`) | `src/workflow/runtimes/definitions.ts` (`resolveDriver` at `:239`) |
| `sandboxes/` | 7 files: `teamai-bwrap`, `teamai-default`, `teamai-docker`, `teamai-podman`, `teamai-sbx`, `teamai-seatbelt`, `teamai-vercel` | file `<name>.yaml` (`resolver.ts:142`) | `src/workflow/runtimes/sandbox-profiles.ts:25` (`SANDBOX_MARKER`), `:154` (`locateSandboxProfile`) |
| `scorers/` | `teamai-routing.md`, `teamai-adoption.md`, `teamai-correctness.md`; `README.md` is notes | file `<name>.md` (`resolver.ts:126`) | `src/default-scorers.ts:57-65` |
| `hooks/` | 5 folders: `teamai-env-hint`, `teamai-friction-reminder`, `teamai-mr-hint`, `teamai-package-hint`, `teamai-todowrite-hint` | `HOOK.yaml` (`src/folder-markers.ts:21`) | `src/default-folders.ts:395-411`; hook registry `src/hook-handlers.ts:1354` |
| `rules/teamai-recall/` | the recall rule folder (`RULE.md`, `block.md`, `block-direct.md`, `*.en.md`) | `RULE.md` (`src/folder-markers.ts:22`) | `src/builtin-rules.ts:66`, `:205`, `:202` (`RECALL_RULE_NAME`) |
| `agents/teamai-recall.md` | the recall subagent, a single file | file | `src/builtin-agents.ts:160` (`shippedAgentRender`), `:226` (`deployBuiltinAgents`), `:42` (`RECALL_AGENT`) |

Layer model (what a default is compared with):

| Layer | Source | Precedence |
|---|---|---|
| teamai default | `packageRoot()` + type directory | bottom; used when nothing above exists (`src/resources/resolver.ts:97-100`, `src/default-workflows.ts:88`) |
| team root | `<team repo>/<type>/` | replaces the default by name (`resolver.ts:103-108`, `:78-85` `replaces`) |
| active namespace | `<team repo>/<namespace>/<type>/` | replaces the default by name; two active namespaces with the same name give a conflict (`resolver.ts:80-85`) |

The layout table that drives scanning:

```ts
// src/resources/resolver.ts:120-144 (excerpt)
export const RESOURCE_LAYOUTS = {
  workflows: { dir: 'workflows', marker: FOLDER_MARKERS.workflows.marker, inherits: true, ... },
  hooks:     { dir: 'hooks',     marker: FOLDER_MARKERS.hooks.marker,     inherits: true, ... },
  scorers:   { dir: 'scorers',   marker: FOLDER_MARKERS.scorers.marker, fileName: (f) => f.endsWith('.md') && f !== 'README.md' ? ... : null },
  rules:     { dir: 'rules',     marker: FOLDER_MARKERS.rules.marker,     inherits: true, ... },
  skills:    { dir: 'skills',    marker: FOLDER_MARKERS.skills.marker, ... },
  drivers:   { dir: 'drivers',   marker: FOLDER_MARKERS.drivers.marker, ... },   // no inherits
  runtimes:  { dir: 'runtimes',  ... }, sandboxes: { ... }, tools: { ... },
} as const satisfies Readonly<Record<string, ResourceLayout<unknown>>>;
```
Drivers, runtimes and sandboxes never inherit a default's files: what they run is accepted or recorded whole (`src/resources/resolver.ts:139` comment).

Package location: `packageRoot()` resolves the module path through `realpathSync`, so a global `npm i -g` symlink still points at the package (`src/package-info.ts:38-49`). `teamaiPackageDir()` does the same for drivers (`src/default-drivers.ts:11-22`).

Parameter and text contracts for hook and workflow folders (code-owned):

| Folder | Parameters (file `params.yaml`) | Contract source |
|---|---|---|
| `hooks/teamai-friction-reminder` | `min_tools`, `min_score`, `weights`, `tool_error_tiers`, `skill_bonus`, `diversity_bonus_max`, `knowledge_gap_bonus`, `low_quality_bonus`, `low_quality_threshold` | `src/default-folders.ts:69-79` |
| `hooks/teamai-mr-hint` | `lookback_days` (1-90), `max_mrs` (1-100) | `src/default-folders.ts:80` |
| `hooks/teamai-todowrite-hint`, `teamai-env-hint`, `teamai-package-hint`, `rules/teamai-recall` | none (`NoParamsSchema`) | `src/default-folders.ts:81-86` |
| `workflows/teamai-finished-sessions` | `idle` (duration 10m to 7d) | `src/default-folders.ts:89` |
| `workflows/teamai-codebase-deep-enrich` | `concurrency` (1-20) | `src/default-folders.ts:90` |
| `workflows/teamai-draft-learning-updates` | `min_recalled`, `max_upvoted`, `min_users`, `max_related`, ... | `src/default-folders.ts:91` |
| `workflows/teamai-promote-learning` | `min_confidence` (0-1), `min_upvoted`, `min_users`, `min_age_days` (0-3650) | `src/default-folders.ts:92` |

Scorer variables (the only template variables a team file may read):

| Default scorer | Variables | Source |
|---|---|---|
| `teamai-routing` | `skill.name` | `src/default-scorers.ts:24` |
| `teamai-adoption` | `doc.id`, `doc.path`, `doc.file` | `src/default-scorers.ts:25` |
| `teamai-correctness` | `task.prompt`, `task.successCriteria` | `src/default-scorers.ts:26` |

## 📊 Data Model
No database and no SQL. The data is the shipped file tree. Marker names that decide what a folder is:

```
workflows/<name>/WORKFLOW.yaml   hooks/<name>/HOOK.yaml         rules/<name>/RULE.md
skills/<name>/SKILL.md           scorers/<name>/SCORER.md      benchmarks/<name>/SUITE.yaml
mcp/<name>/MCP.yaml              tools/<name>/TOOL.yaml        agents/<name>/AGENT.md
drivers/<name>/DRIVER.yaml       runtimes/<name>/RUNTIME.yaml  sandboxes/<name>/SANDBOX.yaml
```
All twelve marker names are in `FOLDER_MARKERS`. File forms with no marker: `scorers/<name>.md`, `drivers/<name>.yaml`, `sandboxes/<name>.yaml`.
Source: `src/folder-markers.ts:19-31`; file forms `src/resources/resolver.ts:126`, `:140-142`.

Data flow of one default workflow:
```
workflows/teamai-finished-sessions/WORKFLOW.yaml
   │  WorkflowFolder.shipped(folder)          (src/default-workflows.ts:45)
   │  executable-bit check (refuses +x files) (:48-58)
   │  parseWorkflow(relativePath, content)     (:60)
   │  name must start with "teamai-"           (:64)
   │  resolveFolderFiles(...)                  (:66-68)
   ▼
CachedWorkflow { sourceHash = SHA-256 of folder files, definition, files }   (:72-80)
```

## 🔌 Interface Design
Interface check type: NONE. There is no HTTP, MQ or RPC surface. The interface is the module-level functions below.

| Function | Location | Returns | Callers (verified by grep) |
|---|---|---|---|
| `Resources.list(layout, tree)` | `src/resources/resolver.ts:592` | every resolved name for a type | `src/workflow/cache.ts:232`, `src/dashboard/layered-resources.ts:204` |
| `Resources.resolve(layout, name, tree)` | `src/resources/resolver.ts:597` | `resolved` / `conflict` / `missing` (`LayeredResolution`, `:78-85`) | `src/default-workflows.ts:151`, `src/builtin-rules.ts:232`, `src/workflow/handoff.ts:1473`, `src/workflow/discovery/workflow-skills.ts:59` |
| `Resources.survey(layout, tree)` | `src/resources/resolver.ts:528` | `ResourceSurvey` (`:515`): resolutions and diagnostics per name | `src/tool-instances.ts:318`, `src/resources/skills.ts:429`, `src/workflow/cache.ts:324`, `src/workflow/runtimes/layers.ts:141` |
| `loadCachedWorkflow(config, name)` / `listCachedWorkflows(config)` | `src/workflow/cache.ts:173`, `:218` | a workflow from the cache layer, with the teamai default as bottom layer | `src/workflow-commands.ts:587`, `src/status.ts:622`, `src/workflow/discovery/workflow-skills.ts:31` |
| `shippedAgentRender(stem, tool, scope)` | `src/builtin-agents.ts:160` | rendered agent file for one tool | `deployBuiltinAgents` (`:226`) |
| `deployBuiltinRules(...)` | `src/builtin-rules.ts:66` | writes the `teamai-recall` rule to each tool | pull (`src/pull.ts:2407`, `:3103`), recall toggle (`src/recall-toggle.ts:127`) |
| `deployBuiltinSkills(teamConfig, localConfig, options)` | `src/builtin-skills.ts:272` | count of deployed skills | `src/pull.ts:2413`, `src/pull.ts:3086`, `src/init.ts:3024`, `src/recall-toggle.ts:136` |
| `DefaultFolders.load(ref, scope)` | `src/default-folders.ts:456` | a default folder with parsed params and texts | `src/mr-hint.ts:529`, `src/hook-handlers.ts:976`, `src/hook-handlers.ts:1103`, `src/viz.ts:591` |
| `resolveDefaultDriver(config, team)` | `src/default-driver.ts:23` | `{ driver, text, file? }`, default `local` (`:39`) | `src/member-settings-report.ts:318`, `src/doctor-sandboxes.ts:9`, `src/default-driver.ts:81` |

Error diagnostics for a broken default (teamai bug, thrown, not shown as a team error):
- `teamai's default ${relativePath} is not a valid workflow folder` (`src/default-workflows.ts:47`).
- `ships ... as an executable file`: an npm install on Windows drops the executable bit, so the hash would differ (`src/default-workflows.ts:51-57`).
- `does not parse`, `is named ..., which does not start with teamai-`, `does not read its files` (`src/default-workflows.ts:62`, `:64`, `:70`).
- `teamai's default folder ${dir} cannot be read` (`src/default-folders.ts:399`, in `shipped` at `:395`).

## ⚙️ Core Flows
**Flow 1: pull resolves a name across layers (`Resources.resolve`, `src/resources/resolver.ts:597`)**
1. `resolve` builds the team layers from the team tree and the teamai layer from `packageRoot()` (`resolver.ts:482` `layer`, `src/default-workflows.ts:88`).
2. Conflicts are reported when two definitions sit in one layer (`duplicate`) or two active namespaces (`two-namespaces`) (`resolver.ts:80-85`).
3. A team definition with no default counterpart resolves on its own; a default with no team counterpart resolves to the teamai layer (`resolver.ts:78-85`, `:110-114`).

**Flow 2: a default workflow is read for a run (`src/default-workflows.ts`)**
1. `readDefault` parses once per process and caches the result (`:41-44`, `:82`).
2. The run records which default it ran and the teamai version (`RunOriginSchema`, `src/default-workflows.ts:106-109`; `originOf` at `:114-120`).
3. A default is never written to the cache or the team repo (`src/default-workflows.ts:21-23`).

**Flow 3: a default scorer is filled in (`src/default-scorers.ts`)**
1. `shipped(name)` reads `scorers/<name>.md` once with `readRegularFileSync` (`:57-65`).
2. The template renders with the variables in `VARIABLES` only (`:23-27`); a team file reading another variable is refused by the scorer sync, which pull runs through `syncWorkflows` and `syncTeamDefinitions` (`src/pull.ts:3745-3746`, `src/benchmark/suite-cache.ts:38-39`) (`ROOTS` at `:47`, error codes at `:35`).
3. Until a team file replaces it, the default runs (comment `:14-19`).

**Flow 4: default folders with parameters (`src/default-folders.ts`)**
1. `shipped(ref)` reads the package folder with `FolderFiles.read` and fails with a teamai-bug error when it is invalid (`:395-409`).
2. `params.yaml` is validated against the zod schema in `PARAMS` (`:67`, `:236` `paramProblems`).
3. Each text (`<text>.md`, optional `.en.md` / `.zh.md`) is checked against its `TEXTS` contract (`:103`, `:320` `readTexts`, `:307` `holdsEveryText`).

**Flow 5: default driver choice (`src/default-driver.ts:23-43`)**
1. The first config level that sets `workflows.driver` wins; the order is scope config, `~/.teamai/config.yaml`, team `teamai.yaml`, then `local` (`src/default-driver.ts:23-25`). The `--driver` flag is not read by this resolver (`src/default-driver.ts:20-22`).
2. `skill` and a host driver are refused as defaults with a warning (`:30`, `:32-34`).
3. No level set: `local` (`:39`).

## 🔧 Configuration
| Item | Default | Behaviour impact | Change risk | Activation | Read at |
|---|---|---|---|---|---|
| `workflows.driver` | `local` | Driver for `teamai score`, `--drain` and finished-sessions hook runs | 🟡 medium: a remote driver runs defaults elsewhere | next run | `src/default-driver.ts:23`, `:39` |
| `hooks/teamai-friction-reminder/params.yaml` `min_tools` | 15 (range 1-1000) | Minimum tool calls before a friction reminder can fire | 🟢 low | next hook run | `src/default-folders.ts:70` |
| `hooks/teamai-friction-reminder/params.yaml` `min_score` | 20 (range 1-1000) | Minimum friction score to fire | 🟢 low | next hook run | `src/default-folders.ts:71` |
| `hooks/teamai-friction-reminder/params.yaml` `low_quality_threshold` | 5.0 (range 0-100) | Score below which a low-quality bonus applies | 🟢 low | next hook run | `src/default-folders.ts:78` |
| `hooks/teamai-mr-hint/params.yaml` `lookback_days` | 7 (range 1-90) | Days of merged MRs the hint scans | 🟢 low | next hook run | `src/default-folders.ts:80` |
| `hooks/teamai-mr-hint/params.yaml` `max_mrs` | 10 (range 1-100) | MRs listed in the hint | 🟢 low | next hook run | `src/default-folders.ts:80` |
| `workflows/teamai-finished-sessions/params.yaml` `idle` | `6h` (range 10m to 7d) | How long a session must be idle before it is taken | 🟡 medium: sessions may be scored mid-work | next scheduled run | `src/default-folders.ts:89` |
| `workflows/teamai-codebase-deep-enrich/params.yaml` `concurrency` | 5 (range 1-20) | Parallel component runs | 🟡 medium: higher values raise AI load | next run | `src/default-folders.ts:90` |
| `workflows/teamai-promote-learning/params.yaml` `min_confidence` | 0.9 (range 0-1) | Confidence a learning needs before promotion | 🟡 medium: lower values promote weaker learnings | next run | `src/default-folders.ts:92` |
| `workflows/teamai-promote-learning/params.yaml` `min_users` | 2 (range 1-1000) | Distinct users before promotion | 🟢 low | next run | `src/default-folders.ts:92` |
| `workflows/teamai-promote-learning/params.yaml` `min_upvoted` | 5 (range 1-1000) | Upvotes from all members together before promotion (`src/maintenance/promote.ts`:68) | 🟢 low | next run | `src/default-folders.ts:92` |
| `workflows/teamai-promote-learning/params.yaml` `min_age_days` | 14 (range 0-3650) | Days since the learning's `date` before promotion; a learning with no `date` passes (`src/maintenance/promote.ts`:89-93) | 🟢 low | next run | `src/default-folders.ts:92` |
| `scorers/*.md` template variables | see scorer table | Only these variables may be read by a team replacement | 🔴 high if a team file reads other names: the scorer sync refuses it | next pull or workflow start, which both run the scorer sync (`src/pull.ts:3745-3746`, `src/workflow-commands.ts:877`) | `src/default-scorers.ts:23-27` |

Replacement is by file or folder name at the team root or in a namespace. Parameter files apply to the default folder of the same name; a team folder that omits a file inherits it for `workflows`, `hooks` and `rules` (`src/resources/resolver.ts:35-40`, `:121-128`).

## 📈 Monitoring and Alerting
None. No metric or alert is emitted by this component. Problems surface as thrown teamai-bug errors (see Interface Design) or pull diagnostics, not as metrics.

## 🐛 Common Issues and Troubleshooting
1. **A team replacement of a default is ignored.** Check the name matches exactly and that the marker file exists (`WORKFLOW.yaml`, `HOOK.yaml`, `RULE.md`, or the file form for scorers and drivers; `src/folder-markers.ts:19-31`, `src/resources/resolver.ts:126`, `:140-142`).
2. **A team scorer replacement is refused by the scorer sync.** Pull runs it through `syncWorkflows` and `syncTeamDefinitions` (`src/pull.ts:3745-3746`, `src/benchmark/suite-cache.ts:38-39`), and a workflow start runs it too (`src/workflow-commands.ts:877`). It reads a variable not in `VARIABLES` or does not fill in to a scorer (`src/default-scorers.ts:35`, `:23-27`).
3. **A hook parameter is rejected.** The value is outside the range in `PARAMS` (`src/default-folders.ts:67-92`); the message names the parameter and its range.
4. **"is not a valid workflow folder" or "does not parse" at run time.** A shipped default is broken. This is a teamai bug; the error is thrown on purpose (`src/default-workflows.ts:47-70`).
5. **Default workflow refused on another machine.** A default run records `teamaiVersion`; handoff refuses a default whose shipped file differs (`src/default-workflows.ts:22-26`, `:106-109`).
6. **Known inconsistency: agents are not in `RESOURCE_LAYOUTS`.** `agents/` is delivered by `src/builtin-agents.ts`, while `FOLDER_MARKERS.agents` exists for team folders (`src/folder-markers.ts:27`). The two paths meet only in `builtinAgentsReplacedByTeam` (`src/builtin-agents.ts:62`): a team `agents/` file of the same name replaces `teamai-recall` where it can reach a tool's directory (`src/builtin-agents.ts:47-61`; caller `src/resources/agents.ts:433`).
7. **Known inconsistency: README files in default folders.** `scorers/README.md` and `workflows/README.md` sit in type directories that code scans. Scorer and skill layouts exclude `README.md` by name (`src/resources/resolver.ts:126`, `:136`); the other layouts depend on the marker, not on the name.

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (package.json version 0.22.0)
