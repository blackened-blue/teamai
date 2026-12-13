# 27. Module Index: Providers, Dashboard, Maintenance, Token Usage
<!-- search-anchor: Module Index: Providers, Dashboard, Maintenance, Token Usage, index.ts, repo-url.ts, mr-fetch.ts, src/dashboard.ts, src/providers/cnb/cnb-cli.ts, src/providers/gitcode/index.ts, src/providers/tgit/gf-cli.ts, src/dashboard/locales.ts, org.ts, client.ts, GitProvider, __tests__, getProvider, detectProvider, GenericGitProvider, parseGenericGitRepoInput, RepoInfo, GitCodeProvider, GitHubProvider, GitLabProvider, TGitProvider, computeConfidence -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md) (chapter 4, components C1 to C13)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Files in src/providers, dashboard, maintenance and token-usage. |
| **Architecture layer** | As assigned per file in the table |
| **Upstream components** | Callers are listed per module where the code shows them; see the component documents |
| **Downstream components** | See each file's role and export in the table |
| **Code entry** | The main export cited per row |
| **Core mechanisms** | Not applicable as a summary; see the file rows |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | See the component documents for each file's data |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Scope: non-test files under `src/providers/` (all subfolders), `src/dashboard/` (all files), `src/maintenance/`, and `src/token-usage/` (all subfolders). `src/dashboard.ts` (top-level) is out of scope.
Commit: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (read-only; nothing was executed).
Files covered: 78 (77 TypeScript modules, 1 JSON data file). Test files and `__tests__` folders excluded.
Components: providers = C6 Git providers; dashboard = C4 Dashboard (including dashboard files that read scorer or session data); maintenance and token-usage = C8 Sessions and scoring, per `09_Sessions_and_Scoring_Design.md` and `15_Additional_Modules_Design.md`. No file in this scope is assigned to C1.
Citations: each row cites the declaration line of the first name in its Main exports column (checked with Read). Open count: 0.

## src/providers (top level)

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| index.ts | Barrel that re-exports the provider types, registry functions and provider classes. | `getProvider`, `getProviderFromUrl`, `detectProvider` | C6 | src/providers/index.ts:5 |
| types.ts | Re-exports the provider-core contract and defines `GitProvider` as the provider interface over `MRData`. | `GitProvider`, `RepoNotFoundError`, `endedRequest` | C6 | src/providers/types.ts:25 |
| registry.ts | Detects which provider a repo input or remote URL belongs to, and returns that provider from the registry. | `getProvider`, `detectProvider`, `providerForRemote` | C6 | src/providers/registry.ts:204 |
| mr-threads.ts | Recognizes the comments teamai posts on merge requests and prunes them from review threads, so CI extraction does not read its own output. | `isTeamaiComment`, `pruneThreads`, `TEAMAI_COMMENT_SIGNATURE` | C6 | src/providers/mr-threads.ts:18 |

## src/providers/git

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| index.ts | `GenericGitProvider` for any plain Git remote; it opens no pull request (`pullRequests = null`). | `GenericGitProvider`, `normalizeGitIdentity`, `parseGenericGitRepoInput` | C6 | src/providers/git/index.ts:65 |
| repo-url.ts | Parses https, ssh and scp-style Git URLs into `RepoInfo`. | `parseGenericGitRepoInput`, `parseGenericGitExistingRemote` | C6 | src/providers/git/repo-url.ts:116 |

## src/providers/cnb

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| cnb-cli.ts | Thin wrapper over the cnb.cool OpenAPI CLI (`@cnbcool/cnb-cli`): install, login, clone, create repo, open pull request. | `cnbExec`, `cnbParseRepoInput`, `cnbPullCreate` | C6 | src/providers/cnb/cnb-cli.ts:52 |
| index.ts | `CNBProvider` class implementing `GitProvider` on top of the cnb wrapper. | `CNBProvider`, `CnbRepoNotFoundError` | C6 | src/providers/cnb/index.ts:21 |

## src/providers/gitcode

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| gitcode-api.ts | GitCode REST client and token lookup (including a netrc reader): clone, create repo, open, find and list pull requests. | `getGitCodeToken`, `gitcodePullCreate`, `gitcodePullHistory` | C6 | src/providers/gitcode/gitcode-api.ts:43 |
| index.ts | `GitCodeProvider` class implementing `GitProvider`. | `GitCodeProvider` | C6 | src/providers/gitcode/index.ts:29 |
| mr-fetch.ts | Fetches one GitCode pull request by URL and returns it as `MRData`. | `fetchGitCodeMR` | C6 | src/providers/gitcode/mr-fetch.ts:76 |
| org.ts | Lists the repositories of a GitCode organization, with a repo cap and request timeout. | `gitcodeListOrgRepos` | C6 | src/providers/gitcode/org.ts:50 |
| repo-url.ts | Fixes the host to gitcode.com (self-hosted GitCode is out of scope per its header) and parses GitCode repo input. | `parseGitCodeRepoInput`, `GITCODE_HOST` | C6 | src/providers/gitcode/repo-url.ts:29 |

## src/providers/github

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| gh-cli.ts | Wrapper over the `gh` CLI: install check, auth, clone, create repo, open pull request, commit checks and pull history. | `ghExec`, `ghPrCreate`, `ghCommitChecks` | C6 | src/providers/github/gh-cli.ts:70 |
| gh-org.ts | Lists GitHub organization repositories through the REST API, using the GitHub token. | `ghListOrgRepos` | C6 | src/providers/github/gh-org.ts:177 |
| index.ts | `GitHubProvider` class implementing `GitProvider`. | `GitHubProvider` | C6 | src/providers/github/index.ts:19 |
| mr-fetch.ts | Fetches a GitHub pull request by URL and returns it as `MRData`. | `fetchGitHubPR` | C6 | src/providers/github/mr-fetch.ts:292 |
| repo-url.ts | Parses `owner/repo`, HTTPS and SSH GitHub inputs into `RepoInfo`. | `parseGitHubRepoInput` | C6 | src/providers/github/repo-url.ts:15 |

## src/providers/gitlab

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| gitlab-api.ts | GitLab REST API v4 client and token lookup: clone, create repo, open, find and list merge requests, and commit pipeline status. | `getGitLabToken`, `gitlabMrCreate`, `gitlabCommitPipelines` | C6 | src/providers/gitlab/gitlab-api.ts:95 |
| index.ts | `GitLabProvider` class implementing `GitProvider`. | `GitLabProvider` | C6 | src/providers/gitlab/index.ts:26 |
| mr-fetch.ts | Parses a GitLab merge request URL into group, project and IID, and fetches it as `MRData`. | `parseGitLabMRUrl`, `fetchGitLabMR` | C6 | src/providers/gitlab/mr-fetch.ts:31 |
| org.ts | Lists the repositories of a GitLab group, with a response size cap and request timeout. | `gitlabListOrgRepos` | C6 | src/providers/gitlab/org.ts:56 |
| probe.ts | Best-effort anonymous check that a self-hosted host serves a GitLab web root; per its header it never sends a token to that host. | `probeSelfHostedGitLab` | C6 | src/providers/gitlab/probe.ts:68 |
| repo-url.ts | Resolves the GitLab host (default gitlab.com; `GITLAB_URL` or `TEAMAI_GITLAB_HOST` override) and parses GitLab repo input. | `resolveGitLabHost`, `parseGitLabRepoInput`, `GITLAB_HOST` | C6 | src/providers/gitlab/repo-url.ts:14 |

## src/providers/tgit

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| gf-cli.ts | Wrapper over the `gf` CLI for git.woa.com: install, auth, clone, create repo, open merge request, find and list merge requests. | `gfExec`, `gfMrCreate`, `tgitFindOpenMr` | C6 | src/providers/tgit/gf-cli.ts:53 |
| gf-org.ts | Lists the repositories of a git.woa.com organization through its REST API (v3). | `gfListOrgRepos` | C6 | src/providers/tgit/gf-org.ts:68 |
| index.ts | `TGitProvider` class implementing `GitProvider`. | `TGitProvider` | C6 | src/providers/tgit/index.ts:18 |
| mr-fetch.ts | Fetches a git.woa.com merge request by URL and returns it as `MRData`. | `fetchTGitMR` | C6 | src/providers/tgit/mr-fetch.ts:136 |
| oauth-token.ts | Reads the OAuth token that the `gf` CLI stored in `~/.netrc`. | `gfGetOAuthToken` | C6 | src/providers/tgit/oauth-token.ts:19 |
| repo-url.ts | Fixes the host to git.woa.com and parses TGit repo input. | `parseTGitRepoInput`, `TGIT_HOST` | C6 | src/providers/tgit/repo-url.ts:13 |
| rest-auth.ts | Chooses the TGit credential and auth scheme (private-token or bearer) and builds authenticated REST requests. | `getTGitToken`, `tgitFetch`, `tgitAuthHeaders` | C6 | src/providers/tgit/rest-auth.ts:40 |

## src/dashboard

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| agent-harness-view.ts | Browser code that draws an agent harness as one line: tool, model, effort, role and team revision. | `agentHarnessView` | C4 | src/dashboard/agent-harness-view.ts:10 |
| benchmarks-client.ts | Browser code for the Benchmarks page. | `benchmarksClient` | C4 | src/dashboard/benchmarks-client.ts:12 |
| benchmarks.ts | Server data for the Benchmarks page: reads benchmark records from run directories and team reports, re-parsing a file only when its size or mtime changes. | `parseBenchmarkQuery`, `publishedBenchmarkRuns`, `benchmarkHistory` | C4 | src/dashboard/benchmarks.ts:30 |
| chart-fit-view.ts | Browser code that sizes each chart to its box width and redraws it when the width changes. | `chartFitView` | C4 | src/dashboard/chart-fit-view.ts:8 |
| client.ts | The dashboard's browser application, one script string that tsup embeds in the standalone dashboard HTML. | `dashboardClient` | C4 | src/dashboard/client.ts:17 |
| delivery.ts | Read-only summary of what `pull` delivers to a scope, and a diff between two summaries. | `resolveDelivery`, `diffDelivery`, `pickNamespaces` | C4 | src/dashboard/delivery.ts:51 |
| distribution.ts | Reads, previews and saves the roles and projects a workspace selects; per its header it does not run pull. | `readDistribution`, `previewDistribution`, `saveRoles` | C4 | src/dashboard/distribution.ts:169 |
| handoff-view.ts | Browser code for the Handed-off runs panel. | `handoffView` | C4 | src/dashboard/handoff-view.ts:9 |
| http.ts | Request helpers for write routes: a same-origin check and a size-limited JSON body reader. | `isLocalWrite`, `readJsonBody`, `HttpError` | C4 | src/dashboard/http.ts:31 |
| improvement-client.ts | Browser code for the Improvement page. | `improvementClient` | C4 | src/dashboard/improvement-client.ts:6 |
| improvement.ts | Server payload for the Improvement Center: read-only aggregates over published member stats, team skills and maintenance candidates. | `buildImprovement` | C4 | src/dashboard/improvement.ts:138 |
| judging-health.ts | Server data for the Judging health panel: whether judging on this machine keeps up over the last seven days. | `judgingHealth`, `JudgingHealth` | C4 | src/dashboard/judging-health.ts:116 |
| judging-view.ts | Browser code for judging state, with an English explanation for each judge failure code. | `judgingView` | C4 | src/dashboard/judging-view.ts:42 |
| layered-resources-view.ts | Browser code for the layered resources panel and its Overview notice. | `layeredResourcesView` | C4 | src/dashboard/layered-resources-view.ts:9 |
| layered-resources.ts | Server data for the Resources page: which definition of each workflow, hook, MCP server, benchmark suite and rule applies. | `collectLayeredResources`, `LayeredResources` | C4 | src/dashboard/layered-resources.ts:654 |
| locales.ts | Simplified Chinese message table keyed by the English UI strings (the English keys are the default locale). | `dashboardMessages` | C4 | src/dashboard/locales.ts:2 |
| member-settings-view.ts | Browser code for the Member settings panel. | `memberSettingsView` | C4 | src/dashboard/member-settings-view.ts:5 |
| member-settings.ts | Server data for the Member settings panel: which level sets each member setting and which level wins. | `readMemberSettingsPanel`, `MemberSettingsPanel` | C4 | src/dashboard/member-settings.ts:16 |
| resources-skills.ts | Skills inventory for the Resources page: delivery state, personal exclusion and installed agents, metadata only. | `collectSkillsInventory`, `skillDetail`, `setSkillExclusion` | C4 | src/dashboard/resources-skills.ts:111 |
| resources.ts | Rules inventory for the Resources page: whether pull delivers each rule and which channel dropped the rest. | `collectRulesInventory`, `FrontmatterDescriptionSchema` | C4 | src/dashboard/resources.ts:58 |
| run-branches-view.ts | Browser code for the Branches section of a settled run's details. | `runBranchesView` | C4 | src/dashboard/run-branches-view.ts:17 |
| run-steps-view.ts | Browser code for the Steps table of a run's details, with the harness change for each pass. | `runStepsView` | C4 | src/dashboard/run-steps-view.ts:22 |
| scorers-client.ts | Browser code for the Scorers page. | `scorersClient` | C4 | src/dashboard/scorers-client.ts:36 |
| scorers.ts | Server data for the Scorers page: pass rates of score labels from team reports and this machine. | `scorerResults`, `readScorerLabels`, `parseScorerQuery` | C4 | src/dashboard/scorers.ts:427 |
| self-improvement-client.ts | Browser code for the Self-improvement page. | `selfImprovementClient` | C4 | src/dashboard/self-improvement-client.ts:7 |
| self-improvement.ts | Server data for the Self-improvement page: the loop from failing scorer labels through proposal, review, proof, landing and impact. | `selfImprovementView`, `SelfImprovementView`, `ScorerLoop` | C4 | src/dashboard/self-improvement.ts:390 |
| session-sharing-view.ts | Browser code for the Session sharing panel. | `sessionSharingView` | C4 | src/dashboard/session-sharing-view.ts:5 |
| session-sharing.ts | Server data for the Session sharing panel: whether sessions are published and scored in each run mode, with policy names and counts only. | `readSessionSharing`, `SessionSharing` | C4 | src/dashboard/session-sharing.ts:138 |
| shell.ts | Static HTML markup of the dashboard shell (sidebar, header, session drawer). | `dashboardShell` | C4 | src/dashboard/shell.ts:1 |
| styles.ts | CSS string for the dashboard: dark theme tokens with light-theme overrides and responsive layout. | `dashboardStyles` | C4 | src/dashboard/styles.ts:2 |
| token-costs.ts | Summarizes the cost and tokens of a member's requests over a window of days, for `/api/tokens`. | `summarizeTokenCosts`, `TokenCostSummary` | C4 | src/dashboard/token-costs.ts:62 |
| tokens-view.ts | Browser code for the Tokens and cost page. | `tokensView` | C4 | src/dashboard/tokens-view.ts:7 |
| workflow-runs.ts | Server data for the Workflow Runs page: local runs, published run records, handoffs, run detail, and answers to HITL prompts. | `listLocalRuns`, `workflowRunDetail`, `answerFromDashboard` | C4 | src/dashboard/workflow-runs.ts:364 |
| workspaces.ts | Builds the dashboard workspace list (user and project scopes) and attributes each event to its owning workspace. | `dashboardWorkspaces`, `workspaceEvents`, `ownSessionEvents` | C4 | src/dashboard/workspaces.ts:63 |

## src/maintenance

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| confidence.ts | Computes each learning's confidence from its recall, upvote and adoption factors, and writes it back to the learning. | `computeConfidence`, `computeAllConfidence`, `writeBackConfidence` | C8 | src/maintenance/confidence.ts:65 |
| hot-cold.ts | Maps a confidence score to the search weight a learning gets; a document with no evidence gets a near-neutral weight. | `hotnessFor`, `annotateHotness`, `HOT_THRESHOLD` | C8 | src/maintenance/hot-cold.ts:22 |
| index.ts | Barrel that re-exports the maintenance functions and types for other modules. | `computeConfidence`, `findPromotionCandidates`, `resolveMaintenancePaths` | C8 | src/maintenance/index.ts:2 |
| paths.ts | Resolves the maintenance paths (repo, votes, learnings write and read roots) and defines the checkout and sync lock errors. | `resolveMaintenancePaths`, `CheckoutLockedError`, `SyncLockedError` | C8 | src/maintenance/paths.ts:91 |
| promote.ts | Finds learnings that qualify for promotion, writes the promoted file, and marks the learning with `promoted_to`. | `findPromotionCandidates`, `writePromotion`, `markPromoted` | C8 | src/maintenance/promote.ts:50 |
| promotion-publish.ts | The publish, parse and mark steps of learning promotion; refuses read-only and pinned-ref checkouts; `mark` takes the sync lock. | `PromoteLearning`, `assertCanPromote`, `promotionCandidate` | C8 | src/maintenance/promotion-publish.ts:144 |
| prune.ts | Finds learnings to prune by confidence threshold (default 0.15) and staleness (180 days), with optional archive. | `findPruneCandidates`, `executePrune` | C8 | src/maintenance/prune.ts:34 |
| quality-update.ts | Finds stale learnings and the adopted learnings related to them, and prepares the context and results for drafting updates. | `findStaleEntries`, `findRelatedAdoptedLearnings`, `DraftLearningUpdates` | C8 | src/maintenance/quality-update.ts:31 |

## src/token-usage

| File | Role | Main exports | Component | Citation |
|---|---|---|---|---|
| index.ts | Reads a tool's session token usage in the format its `TOOLS` entry names, through a table of format ids to readers. | `readTokenUsage`, `TokenFormatId`, `isTokenFormatId` | C8 | src/token-usage/index.ts:32 |
| model-name.ts | Canonicalizes model spellings (vendor and region prefixes, bracket suffixes) to one pricing name. | `canonicalModelName` | C8 | src/token-usage/model-name.ts:8 |
| model-prices.json | Price catalog data: per-million-token rates by model, with the LiteLLM source and version in its header. Data, not a module; `pricing.ts` imports it as `CATALOG`. | (JSON data, no exports) | C8 | src/token-usage/model-prices.json:2 |
| pricing.ts | Prices a request's tokens from the catalog, including tiered, fast and flex rates, and exposes the catalog version. | `priceTokens`, `PRICE_CATALOG_VERSION`, `ModelPrice` | C8 | src/token-usage/pricing.ts:46 |
| formats/copilot-shutdown.ts | Parses the Copilot `session.shutdown` record into token totals and per-request usage. | `readCopilotShutdown` | C8 | src/token-usage/formats/copilot-shutdown.ts:51 |

## Observations for maintainers

These are facts seen while indexing, not reviewed changes. Each is a question for the maintainers against `AGENTS.md`.

- Chinese text in user-facing output: bilingual prompt text in `src/providers/gitcode/index.ts:57` and `:70`, and a spinner message in `src/providers/tgit/gf-cli.ts:218`. `AGENTS.md` requires English CLI output.
- Chinese text used as a parser match on tool output: `src/providers/cnb/cnb-cli.ts:160`. This is matching, not output, but it depends on the CLI's Chinese output text.
- Chinese text by design: `src/dashboard/locales.ts:2` is the Simplified Chinese locale table (about 1,200 lines contain CJK). A maintainer ruling is needed against the "No Chinese in production code" rule.
- Chinese code comments also appear in several provider files (for example `gitlab/org.ts`, `tgit/mr-fetch.ts`, `github/gh-org.ts`).

## Not verified

- Function bodies and control flow were not traced. Each role comes from the file header, export names and the first 8 to 25 lines. It describes what the code states, not tested behaviour.
- Citations were checked with Read at the declaration line only.
- Test files and `__tests__` folders were excluded, so coverage was not assessed.
- Embedded browser code (`*-view.ts`, `*-client.ts`, `client.ts`, `shell.ts`, `styles.ts`, `locales.ts`) was not parsed or executed, and its embedded JavaScript was not syntax-checked.
- Component assignment is a mapping from the design documents (providers = C6, dashboard = C4, maintenance and token-usage = C8). It was not checked against the call graph. No file here is mapped to C1.
- Consumers were not traced except where a header or design document names them.
- `model-prices.json`: version and source come from its header. The rates were not compared with the upstream LiteLLM file, and staleness was not checked.
- External tool behaviour (`gh`, `gf`, `cnb`, GitLab and GitCode REST APIs) was not checked against current versions of those tools.
- The content of the Chinese locale table was not reviewed; only its line count was checked.
- Build, typecheck, lint and tests were not run (read-only task).
- Outside this scope: `src/dashboard.ts` and the modules the dashboard imports (for example `dashboard-collector.ts`, `agent-observation.ts`).
