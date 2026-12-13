# teamai-cli Business Architecture
<!-- search-anchor: teamai business, capabilities, team sync, resource distribution, workflows, share learnings, team context, recall, codebase knowledge graph, scorers, benchmarks, dashboard, usage reporting, roles, namespaces, projects, onboarding, product rules -->

> Project: teamai-cli 0.22.0 (`package.json:3`) | Repository: https://github.com/Tencent/teamai-cli | Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f` | Generated: 2026-11-28
> Type-2 overview: what teamai does for a team, as a member or an admin sees it. How it is built: [teamai-cli-Technical-Architecture.md](./teamai-cli-Technical-Architecture.md). Where it runs and writes: [teamai-cli-Deployment-Architecture.md](./teamai-cli-Deployment-Architecture.md). Index: [README.md](./README.md).

Sources are the repository's user documents (`README.md`, `docs/product-overview.md`, `docs/guide/`), cited by path and line. Where a user document and the code disagree, this document follows the code and says so. Code citations are `path:line` at the baseline commit.

Scope note: the template's billing sections (pricing modes, refunds, renewals) do not apply. teamai has no billing model. Its only price data is a shipped token price list for the dashboard's cost estimates (`docs/dev/model-prices.md:3`). Section 2 therefore covers usage reporting and member settings instead.

---

## Reader navigation guide

| Reader | Read | Why |
|---|---|---|
| Team admin deciding whether to adopt teamai | Sections 1, 4 (flows B1, B4), 5 | Capabilities, how a team starts, how resources are controlled |
| Member onboarding to a team | Section 4 (flows B2, B3) | Join, daily sync, what changes on the machine |
| Member sharing a skill or learning | Section 4 (flows B4, B5) | The review path and what recall does with a learning |
| Product or docs writer | Sections 1 and 5 | Capability names and the naming rules |
| AI agent answering "can teamai do X" | Section 1 (capability matrix), then its Sub-capability's document | Find the capability, then the user guide page |

---

## 1. Product capability matrix

The product has three layers (`docs/product-overview.md:9-16`): Team Execution, Team Context (beta) and Team Improvement (beta). The matrix lists each capability, the code that implements it, and the user guide page that explains it.

| Capability domain | Sub-capability | What a member gets | Implementing code (component) | User guide |
|---|---|---|---|---|
| Team Execution | Resource sync (skills, rules, agents, docs, env, hooks, MCP, models, workflows, culture) | Every AI session gets the team's current resources without a manual sync (`README.md:98`) | `src/pull.ts:3777` (4.2) | `docs/guide/distribution.md`, `docs/guide/sharing.md` |
| Team Execution | Sharing a resource to the team | A resource pushed becomes a branch and a pull request on the team repo (`docs/guide/getting-started.md:63-84`) | `src/push.ts` (4.2) | `docs/guide/getting-started.md` "Share with the team" |
| Team Execution | Distribution to roles and projects | A resource under a namespace reaches only the roles and projects that declare it (`docs/product-overview.md:45`, `docs/guide/distribution.md:158-170`) | `src/resources/layered-entries.ts:160` (4.2) | `docs/guide/distribution.md` |
| Team Execution | Hooks in each AI tool | Team hooks and teamai's built-in hooks run in each tool the member uses (`docs/guide/tool-support.md:11`) | `src/hooks.ts:4059` (4.5) | `docs/guide/tool-support.md` |
| Team Execution | Workflows | A multi-step AI task (command steps, prompt steps, pull requests) that a team can write and replace (`docs/guide/workflow.md:5`) | `src/workflow-commands.ts:505` (4.3) | `docs/guide/workflow.md`, `docs/guide/workflow-advanced.md` |
| Team Execution | Sandboxed and external runs | Steps run in a container or an external runner (`docs/guide/workflow.md:7-9`) | `src/workflow/runtimes/` (4.10) | `docs/guide/runtime-sandbox.md`, `docs/guide/runtime-t3.md`, `docs/guide/runtime-paseo.md` |
| Team Execution | Tool coverage | Claude Code, Codex, Cursor, CodeBuddy, OpenCode and others receive the same resources (`README.md:124`) | `src/tools.ts:17` (4.9) | `docs/guide/tool-support.md` |
| Team Context (beta) | Learnings (recall) | An agent searches the team's lessons before a task, if the team turns recall on (`docs/guide/knowledge.md:146-157`) | `src/code-knowledge-recall.ts` (4.7); learnings helpers in `src/utils/learnings-roots.ts` (4.12) | `docs/guide/knowledge.md` "Searching knowledge" |
| Team Context (beta) | Sharing a learning | A lesson from a session is contributed to the team repo; a session's end can suggest it (`docs/product-overview.md:55`) | session flow (4.8) | `docs/guide/knowledge.md` "Contributing knowledge" |
| Team Context (beta) | Codebase knowledge graph | `teamai import` puts code facts for a repository into the team's `teamwiki/` (`docs/guide/knowledge.md:238-243`) | `src/import.ts:96` (4.7) | `docs/guide/knowledge.md` "Codebase Knowledge Graph" |
| Team Improvement (beta) | Usage reporting | A member's usage is reported to the team when reporting is on (`docs/guide/reporting.md:1-10`) | `src/token-usage/` (4.8) | `docs/guide/reporting.md` |
| Team Improvement (beta) | Scorers | A scorer is a team rubric that judges a step or a finished session (`docs/guide/scorers.md:5`) | `src/score-commands.ts:252` (4.8) | `docs/guide/scorers.md` |
| Team Improvement (beta) | Benchmarks | A suite compares tools or models on the team's own tasks (`docs/guide/benchmarks.md:9`) | `src/benchmark/` (4.8) | `docs/guide/benchmarks.md` |
| Team Improvement (beta) | Self-improvement | A scorer that keeps failing points at a missing skill, rule or agent, and a change is proven on a regression suite (`docs/guide/self-improvement.md:5`) | scorer code (4.8) | `docs/guide/self-improvement.md` |
| Visibility | Dashboard | A local web view of sessions, tokens, workflow runs, scorers, benchmarks, distribution and resources (`docs/guide/dashboard.md:1-13`) | `src/dashboard.ts:52` (4.4) | `docs/guide/dashboard.md` |
| Visibility | Digest | A weekly team digest, from `teamai digest` (`docs/product-overview.md:60`) | `src/digest.ts` (C1, 4.1) | `docs/product-overview.md` |
| Administration | Team repo on any supported git host | GitHub, GitLab, GitCode, CNB, TGit, or a private git service (`docs/product-overview.md:17`) | `src/providers/registry.ts:84` (4.6) | `docs/guide/providers.md` |
| Administration | Uninstall | Remove the resources and hooks teamai installed (`docs/guide/faq.md:9`) | `src/index.ts:775` (4.1) | `docs/guide/faq.md` |

The digest row is in C1 CLI core, since no separate component document covers it.

---

## 2. Usage reporting and member settings

This section replaces the template's billing model.

### 2.1 Reporting

- Reporting is off by default. The team turns it on with `usageReport` in `teamai.yaml` (`docs/guide/reporting.md:11`). A member's sessions are reported by run mode, and their deliveries are listed (`docs/guide/reporting.md:89-105`).
- Reporting can be disabled. Disabling keeps the local data; a retained usage file alone does not mean reporting failed (`docs/guide/reporting.md:25-26`).
- The dashboard prices tokens from a shipped list (`docs/dev/model-prices.md:3`). The prices are estimates for display, not a bill.

### 2.2 Member settings

Member settings are read from the machine config and the team config in a fixed order (`docs/guide/reference.md:103-105`). Some settings act on the whole machine (`updatePolicy`, `updateOtherInstallations`, `autoCompactTokens`), and the rest belong to one install (`docs/guide/reference.md:108`).

### 2.3 Feature switches

| Switch | Default | Effect | Source |
|---|---|---|---|
| Recall | Off until the team turns it on | Agents search team learnings; `TEAMAI_RECALL_DISABLED=1` forces it off | `docs/guide/knowledge.md:146-162` |
| Update policy | `skip` | Whether teamai updates itself | `docs/guide/diagnostics.md:39` |
| Workflow driver | Local | Which driver runs scorer and finished-session runs | `src/default-driver.ts:2-4` |

---

## 3. Core entity lifecycles

### 3.1 A shared resource

```
  authored by a member            pushed                     merged                  delivered
  (in a tool's home)  --push-->  branch + PR  --review+merge-->  in team repo  --pull-->  each member's tools
                                                                     |
                                                                     v
                                              later pull: unchanged files update;
                                              a file the member changed is left alone (docs/guide/member-guide.md:65)
                                                                     |
                                                                     v
                                              uninstall removes what teamai installed (docs/guide/faq.md:9)
```

Sources: `docs/guide/getting-started.md:63-84` (push, review, next session pulls), `docs/guide/member-guide.md:61-67` (auto-sync), `docs/guide/faq.md:9` (uninstall).

### 3.2 A workflow run

Workflow runs follow the engine's own states: a run starts, a driver grants a lease for one attempt, the attempt runs on a step runtime, and the run ends when its steps finish or an end step stops them (`docs/dev/glossary.md:186-206`, terms "Attempt", "Lease", "Place"). Details: [08_Workflow_Engine_Design.md](./08_Workflow_Engine_Design.md).

### 3.3 A session

A coding session is captured through hooks at its start. When it finishes, it is archived and scrubbed. It may then be scored, shared as a learning, or turned into a benchmark task (`docs/guide/benchmarks.md:469`, "Turn a session into a task"). Details: [09_Sessions_and_Scoring_Design.md](./09_Sessions_and_Scoring_Design.md).

---

## 4. Core business flows

Each flow lists the user's goal, its preconditions, the steps, and what happens on failure.

### B1. Set up a team

- **Goal:** a team repo that holds the team's resources, and the first member set up.
- **Preconditions:** an empty repo on a supported git host; teammates can push branches; the default branch is protected (`docs/guide/getting-started.md:13`).
- **Steps:** create the repo; run `teamai init <repo URL>` in the project; `init` detects the host, signs in if needed, registers the member, installs a session-start hook in the tools it finds, and pulls (`docs/guide/getting-started.md:25`). Check with `teamai doctor` (`docs/guide/getting-started.md:26-29`). Publish one resource so the first pull is not empty (`docs/guide/getting-started.md:31`).
- **Exceptions:** `doctor` names a missing hook, a tool it did not detect, or an unset token and prints a fix (`docs/guide/getting-started.md:88`).
- **Code:** `src/init.ts:2073` (4.1). Detail: [13_CLI_Core_Design.md](./13_CLI_Core_Design.md) flow C.

### B2. Join a team

- **Goal:** a member gets the team's resources in their tools.
- **Preconditions:** the repo URL. Scope is a choice: a workspace (default) or user scope (`docs/guide/getting-started.md:36-52`).
- **Steps:** `teamai init <repo URL>` in the project (or `--scope user`); check with `teamai doctor` and `teamai list` (`docs/guide/getting-started.md:52-58`).
- **Exceptions:** a nested repo or linked worktree has its own workspace root (`docs/guide/getting-started.md:52`).

### B3. Daily sync

- **Goal:** the member never runs a sync by hand.
- **Steps:** a session start runs a background pull (`docs/guide/member-guide.md:61-63`). For git teams, a successful refresh is reused for 60 seconds (`docs/guide/member-guide.md:63`). `teamai pull` runs one on demand (`docs/guide/member-guide.md:67-70`).
- **Exceptions:** a failed fetch is not counted as a refresh, so the next start retries it (`docs/guide/member-guide.md:63`). A tool with no session-start hook needs `teamai pull` by hand (`docs/guide/member-guide.md:63`).
- **Code:** `src/hook-handlers.ts:121`, `src/pull.ts:3777` (4.2, 4.5).

### B4. Share a resource with the team

- **Goal:** a skill, rule, agent or MCP server reaches teammates.
- **Steps:** `teamai push` (or `/teamai` in the tool) picks up the resource, fills missing frontmatter, pushes a branch and opens a pull request (`docs/guide/getting-started.md:63-84`).
- **Review:** a reviewer on the team repo merges it. The next session on a teammate's machine pulls it.
- **Exceptions:** a team can set branch permissions and a protected default branch (`docs/guide/getting-started.md:13`). Pull never overwrites a file the member changed locally (`docs/guide/member-guide.md:65`).

### B5. Share a learning and search it

- **Goal:** a lesson from one session helps the next agent on the team.
- **Steps:** the lesson is contributed to the team repo; with recall on, an agent searches the team's lessons before a task (`docs/product-overview.md:47-55`; `docs/guide/knowledge.md:11`, "Contributing knowledge"). A session end with repeated corrections suggests sharing (`docs/product-overview.md:55`).
- **Preconditions:** recall is on for the team (`docs/guide/knowledge.md:146-157`).
- **Exceptions:** recall off on a machine, or `TEAMAI_RECALL_DISABLED=1`, turns retrieval off (`docs/guide/knowledge.md:162`).

### B6. Build codebase knowledge

- **Goal:** agents know how a repository is built.
- **Steps:** `teamai import --dir <path>` extracts code facts into the team repo's `teamwiki/evidence/code/<slug>/`; an AI workflow writes narrative over them (`docs/guide/knowledge.md:238-245`; [Technical Architecture 3.4](./teamai-cli-Technical-Architecture.md#3-core-call-chains)).
- **Options:** `--incremental` re-extracts only changed files; `--max-files` caps the run (`docs/guide/knowledge.md:244-245`).
- **Exceptions:** a slug already holding another source's evidence is refused, not overwritten (`src/import-codebase.ts:236-245`).

### B7. Judge and compare

- **Goal:** the team knows whether its AI work is good, and whether a tool or model does better.
- **Steps:** a scorer judges a step or a finished session (`docs/guide/scorers.md:5`). A benchmark suite runs the same tasks across arms (`docs/guide/benchmarks.md:9`). A failing scorer proposes a change that is then proven on a regression suite (`docs/guide/self-improvement.md:5`).
- **Preconditions:** a scorer file in the team repo or the shipped default; for benchmarks, a sandbox machine (`docs/guide/benchmarks.md:9`).
- **Exceptions:** a finished-session run reads the team's `scoring` setting; a machine setting never turns judging on where the team says `off` (`docs/guide/reference.md:181`).

### B8. Review the team's AI usage

- **Goal:** a person sees sessions, token use, runs and resource layers.
- **Steps:** `teamai dashboard` serves the local UI at `http://localhost:3721` (`docs/guide/dashboard.md:12`). The sidebar groups Execution, Context and Improvement (`docs/guide/dashboard.md:12`).
- **Scope:** sessions and trends come from this machine; the Knowledge Base and Improvement Center read the team repo (`docs/guide/dashboard.md:12`).
- **Code:** `src/dashboard.ts:52` (4.4).

### B9. Stop using teamai

- **Goal:** remove what teamai installed, and keep the rest.
- **Steps:** `teamai uninstall` removes the agent resources teamai installed. Files the member created stay (`docs/guide/faq.md:9`). A preview lists hooks kept for other installs (`docs/guide/faq.md:21`).
- **Exceptions:** uninstall is refused while a driver runs a workflow on this machine; the message names the run (`docs/guide/faq.md:16`). `--dry-run` previews and names such runs.

---

## 5. Product specification system

### 5.1 Naming rules

| Name | Rule | Source |
|---|---|---|
| Teamai default | A resource teamai ships, named `teamai-<name>`. A team replaces it with a folder of the same name at the team root | `docs/dev/glossary.md:83-85` |
| Team root | The top of the team repo, outside any namespace | `docs/dev/glossary.md:91` |
| Active namespace | The namespace the member's role selects. A later layer replaces an earlier one with the same name | `docs/dev/glossary.md:79`, `:95` |
| Role | A member's job, such as frontend. A role receives the resources it lists | `docs/guide/distribution.md:158-160` |
| Project | The service the member works on. A project receives the resources it lists | `docs/guide/distribution.md:162-164` |
| Resource folder | A resource written as a directory with a marker file | `docs/dev/glossary.md:63`, `:67` |
| Scope | Workspace (default) or user. Independent of the team repo mode | `docs/dev/glossary.md:117` |
| Team repo mode | `git`, `http` or `self` | `docs/dev/glossary.md:109` |

### 5.2 Where a resource lives in the team repo

| Resource | Location | Source |
|---|---|---|
| Skills | `skills/<name>/SKILL.md` | `docs/product-overview.md:31` |
| Rules | `rules/*.md` | `docs/product-overview.md:32` |
| Shared instructions | `claudemd/*.md` or `agentsmd/*.md` | `docs/product-overview.md:33`, `docs/guide/distribution.md:106` |
| Agents | `agents/<name>.yaml` | `docs/product-overview.md:34` |
| Team culture, env, hooks, MCP, models | `culture.md`, `env/env.yaml`, `hooks/hooks.yaml`, `mcp/mcp.yaml`, `models/models.yaml` | `docs/product-overview.md:35-39` |
| Learnings, codebase knowledge | `learnings/`, `teamwiki/` | `docs/product-overview.md:42-43` |

A resource under a `<namespace>/` subdirectory goes only to members with that namespace active (`docs/product-overview.md:45`).

### 5.3 Support rules

- Each AI tool is a supported target with a documented delivery matrix (`docs/guide/tool-support.md`). A tool marked with a footnote, such as "rules stay on, not limited by path", is a documented exception.
- Git hosts are listed in `docs/guide/providers.md`. A private host not covered there uses the generic git provider (`docs/guide/providers.md:48`).

---

## Appendix A. Capability names used in the product

| Name in the product | Meaning | Where it is defined |
|---|---|---|
| `/teamai` skill | The entry point that lets an AI tool run teamai on the user's behalf | `docs/guide/skill.md` |
| Shortcut | A feature command that starts its default workflow | `AGENTS.md` (Rules) |
| Recall | The agent's search of team learnings | `docs/guide/knowledge.md` |
| Teamwiki | The team repo folder holding codebase knowledge and learnings | `docs/guide/knowledge.md:238` |
| Scorer | A team rubric that judges AI work | `docs/guide/scorers.md:5` |
| Benchmark suite | A set of the team's tasks run across arms | `docs/guide/benchmarks.md:9` |

## Appendix B. Items outside this document

- Pricing, contracts and support terms: the repository documents none. Open: whether any commercial terms exist outside the repository.
- Adoption figures and team sizes: not in the repository.
- The product's roadmap: the repository documents beta status for Team Context and Team Improvement (`docs/product-overview.md:47`, `:57`) and no roadmap.
