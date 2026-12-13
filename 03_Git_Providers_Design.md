# Git Providers Internal Design
<!-- search-anchor: git providers, C6, GitHub, GitLab, TGit, git.woa.com, CNB, cnb.cool, GitCode, generic git, detectProvider, getProvider, providerForRemote, createPullRequest, self-hosted GitLab -->
> Project: teamai-cli | Repository: https://github.com/Tencent/teamai-cli | Architecture layer: L3 Adapters and execution (C6)
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f | Code roots: `src/providers/` (provider subfolders plus registry, types and mr-threads, about 6,454 lines) and `packages/provider-core/src/` (contract and registry, 176 lines, plus one test file)
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.6 Git providers](./teamai-cli-Technical-Architecture.md#46-git-providers)

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | Hides five Git hosting platforms (GitHub, GitLab, TGit, CNB, GitCode) and a transport-only generic git behind one `Provider` contract: detect a host from a URL, create or clone a repo, create a PR/MR, look up open PRs and their history, read CI checks, fetch an MR. |
| **Architecture layer** | L3 Adapters and execution: called from L2 (push, workflow PR delivery) and L1 (init, import, bootstrap). Built on `packages/provider-core` (contract and registry) |
| **Upstream components** | C1 CLI core: `src/init.ts:1681`, `src/bootstrap.ts:126`, `src/import-repo.ts:214`, `src/import-org.ts:164`, `src/source.ts:428`, `src/push-file.ts:341`. C2 resource sync: `src/push.ts:445`, `src/push.ts:474`. C3 workflow engine: `src/workflow/pr-delivery.ts:165`, `:235`, `:248`. C4 dashboard: `src/dashboard/self-improvement.ts:206`; C7 Codebase knowledge (reverse link from 06) |
| **Downstream components** | Platform CLIs by process spawn: `gh` (`src/providers/github/gh-cli.ts`), `gf` (`src/providers/tgit/gf-cli.ts:525` and `:73` `bash -c`), `cnb` (`src/providers/cnb/cnb-cli.ts:404`), and the `git` binary (`src/providers/git/index.ts:31`). REST over `fetch` or `node:https` to platform APIs (section 5). C12 shared utilities: `spawnCommand` (`src/providers/github/gh-cli.ts:2`); C1 CLI core (19 root-level import lines from `src/`, Known inconsistency 8; `src/providers/registry.ts:8`) |
| **Code entry** | `src/providers/registry.ts` → `detectProvider()` (`:84`) and `getProvider()` (`:204`); `packages/provider-core/src/registry.ts` → `makeProviderRegistry()` (`:18`); `src/providers/github/index.ts` → `GitHubProvider.createPullRequest()` (`:61`) → `ghPrCreate()` (`src/providers/github/gh-cli.ts:570`) |
| **Core mechanisms** | One ordered definition list builds the host, name and default lookups (`packages/provider-core/src/registry.ts:18-44`); host-to-provider with a self-hosted GitLab override from `GITLAB_URL` or `TEAMAI_GITLAB_HOST` (`src/providers/registry.ts:147-194`); CLI-first with REST fallback for GitHub PRs (`gh-cli.ts:570-582`); PR lookup is an optional capability, `pullRequests` is `null` for CNB and generic git (`packages/provider-core/src/contract.ts:74-89`) |
| **Mutual exclusion** | None at component level. Each call is stateless. One shared-state write exists: `process.env.GITCODE_TOKEN` is set during authentication and deleted after (`src/providers/gitcode/index.ts:81-85`) |
| **Data flow** | Remote URL or repo input → `detectProvider` → provider instance → platform CLI (spawn) or REST (`fetch`) → typed result (`PullRequestRecord`, `RepoInfo`, `MRData`) → caller (push, pr-delivery, init, import) |
| **Tech stack** | TypeScript + `zod` parsing of platform responses (`gh-cli.ts:688` `GhPullSchema`) + Node `child_process` (`spawnSync`, `execSync`, `spawnCommandSync`) + global `fetch` and `node:https` + platform CLIs `gh`, `gf`, `cnb` + the `git` binary |
| **Scheduled tasks** | None. Lookups carry a timeout (`timeoutMs` in `PullRequestRef`, `packages/provider-core/src/contract.ts:21-26`); no timer or cron is registered |

## 📋 Project Overview
1. Choose the provider for a repository URL, a short `owner/repo` input, or the configured remote (`src/providers/registry.ts:84-118`, `:243-258`).
2. Create or clone a repository on the chosen platform (`Provider.createRepo`, `cloneRepo`; `packages/provider-core/src/contract.ts:80-81`).
3. Create a pull or merge request with a title, body, reviewers and a working directory (`contract.ts:82`, `PrCreateOptions` at `:10-19`).
4. Find an open PR for a source and target branch, read its history, and read commit CI status where the platform supports it (`contract.ts:36-40`).
5. Fetch a full MR for CI extraction, dropping teamai's own comments (`src/providers/mr-threads.ts:18-31`; `Provider.fetchMergeRequest` at `contract.ts:84`).
6. Refuse operations a host cannot do, with a message that names the host (`src/providers/git/index.ts:117-128`).

ASCII position in the architecture:
```
 init / import / bootstrap (C1)     push (C2)                 workflow pr-delivery (C3)
           │                             │                              │
           └──────────────┬──────────────┴──────────────┬───────────────┘
                          ▼                             ▼
                 src/providers/registry.ts   detectProvider · getProvider · providerForRemote
                          │
          ┌───────────────┼────────────────┬──────────────┬─────────────┬──────────────┐
          ▼               ▼                ▼              ▼             ▼              ▼
   GitHubProvider   GitLabProvider    TGitProvider   CNBProvider   GitCodeProvider  GenericGitProvider
   gh CLI / REST    REST + git        gf CLI         cnb CLI       REST             git only
          │               │                │              │             │
          ▼               ▼                ▼              ▼             ▼
   api.github.com   self-hosted or   git.woa.com   cnb.cool       api.gitcode.com   any host
                    gitlab.com       (gf, REST)    (cnb CLI)      /api/v5
```

## 🏗️ Architecture Design
**Contract** (`packages/provider-core/src/contract.ts`):

```ts
// contract.ts:74-89 (abridged)
export interface Provider<TMergeRequest = unknown> {
  readonly name: string;
  parseRepoInput(input: string): RepoInfo;
  isAuthenticated(): boolean;
  authenticate(): Promise<string>;
  ensureInstalled(): Promise<void>;
  cloneRepo(repo: string, localPath: string): void;
  createRepo(owner: string, repo: string): Promise<void>;
  createPullRequest(opts: PrCreateOptions): Promise<string>;
  readonly pullRequests: PullRequestLookup | null;
  fetchMergeRequest?(url: string): Promise<TMergeRequest>;
  listOrgRepos?(org: string, opts?: { maxRepos?: number }): Promise<OrgRepoInfo[]>;
  organizationExists?(org: string): boolean;
  getOrganizationCreateUrl?(): string | null;
  getDefaultEmailDomain(): string | null;
}
// contract.ts:36-40
export interface PullRequestLookup {
  findOpen(ref: PullRequestRef): Promise<string | undefined>;
  history(ref: PullRequestRef): Promise<PullRequestRecord[]>;
  checks?(ref: CommitRef): Promise<CiStatus>;   // CiStatus = 'passed' | 'failed' | 'pending' | 'none' (:34)
}
```

Per-provider capability matrix (from each `index.ts`):

| Provider | Hosts (registry) | `pullRequests` | PR creation mechanism | `fetchMergeRequest` | `createRepo` | `defaultEligible` |
|---|---|---|---|---|---|---|
| `github` | `github.com` (`registry.ts:35`) | `findOpen`, `history`, `checks` (`src/providers/github/index.ts:21`) | `gh pr create` if `gh` installed, else REST with `GITHUB_TOKEN` (`gh-cli.ts:570-582`) | not on the class; `fetchGitHubPR` exists at `src/providers/github/mr-fetch.ts:292` | `ghCreateRepo` (`gh-cli.ts:499`) | yes |
| `gitlab` | `gitlab.com` (`registry.ts:37`) plus configured self-hosted host (`registry.ts:178`) | `findOpen`, `history`, `checks` (`src/providers/gitlab/index.ts:28`) | REST `POST /projects/<id>/merge_requests` (`src/providers/gitlab/gitlab-api.ts:390`, `:409`) | `fetchGitLabMR` (`src/providers/gitlab/mr-fetch.ts:215`, called at `index.ts:89`) | yes (`index.ts:71`) | yes |
| `tgit` | `git.woa.com` (`registry.ts:34`) | `findOpen`, `history` (no `checks`) (`src/providers/tgit/index.ts:20`) | `gfMrCreate` through the `gf` CLI (`src/providers/tgit/gf-cli.ts:525`) | `fetchTGitMR` (`src/providers/tgit/mr-fetch.ts:136`), not exposed by `TGitProvider`; `src/import-mr.ts:38` calls it directly | yes (`index.ts:56`) | yes |
| `cnb` | `cnb.cool` (`registry.ts:36`); host override `TEAMAI_CNB_HOST` (`src/providers/cnb/cnb-cli.ts:40`) | `null` (`src/providers/cnb/index.ts:28`) | `cnbPullCreate` through the `cnb` CLI (`src/providers/cnb/cnb-cli.ts:404`) | none | yes (`index.ts:64`) | yes |
| `gitcode` | `gitcode.com` (`registry.ts:38`) | `findOpen`, `history` (`src/providers/gitcode/index.ts:31`) | REST `POST /repos/<repo>/pulls` (`src/providers/gitcode/gitcode-api.ts:321`, `:332-333`) | `fetchGitCodeMR` (`index.ts:127`, `src/providers/gitcode/mr-fetch.ts:76`) | yes (`index.ts:111`) | yes |
| `git` (generic) | any other host (`registry.ts:39`) | `null` (`src/providers/git/index.ts:68`) | throws (`src/providers/git/index.ts:123-127`) | none | throws (`:117-121`) | no |

Host detection flow (`src/providers/registry.ts:84-118`):
- `https://host/...` → `resolveHostProvider(host)` (`:88-94`).
- `ssh://host/...` → `new URL(...).hostname` (`:97-105`).
- scp form `user@host:path` → `resolveHostProvider(host)` (`:108-114`).
- bare `owner/repo` → `getDefaultProvider()` (`:117`).
- `resolveHostProvider` = known platform host, then configured self-hosted GitLab, then `git` (`:147-150`).

Default for bare input (`src/providers/registry.ts:53-68`): `TEAMAI_DEFAULT_PROVIDER` if it names a default-eligible provider; else `tgit` when the installed package name starts with `@tencent/`; else `github`.

Registry construction (`packages/provider-core/src/registry.ts:18-56`): duplicate provider names or hosts throw (`:32`, `:41`); `nameForHost` lowercases the host (`:52`); `create(name)` calls the definition's factory and returns `undefined` for an unknown name (`:54`).

Self-hosted GitLab detection: `configuredGitLabHosts()` returns `TEAMAI_GITLAB_HOST` first, then the host of `GITLAB_URL` (`src/providers/registry.ts:178-194`). `detectSelfHostedGitLabHost` compares with and without a port (`:165-176`). `detectProviderForInit` probes an unknown host and asks the member to set `GITLAB_URL` before it continues (`:125-140`; probe at `src/providers/gitlab/probe.ts:68`).

Shared types: `RepoInfo` (`contract.ts:1-8`), `PullRequestRecord` as a discriminated union on `state` (`contract.ts:42-46`), `OrgRepoInfo` (`contract.ts:62-71`). `GitProvider` is `Provider<MRData>` (`src/providers/types.ts:25`), and `MRData` lives in `src/types.ts` (imported at `src/providers/types.ts:2`).

Error classes (`contract.ts:91-120`): `RepoNotFoundError`, `OrganizationNotFoundError` (carries `createUrl`), `RepoCreatePermissionError` (carries `createUrl`). The GitHub adapter maps its own `GhRepoNotFoundError` to `RepoNotFoundError` (`src/providers/github/index.ts:45-56`).

## 📊 Data Model
No database. Persisted by this component: nothing under `~/.teamai` is written by the provider modules. Data shapes it returns:

```ts
// contract.ts:42-46
type PullRequestRecord = { url: string; title: string; openedAt: string } & (
  | { state: 'open' }
  | { state: 'closed'; closedAt: string }
  | { state: 'merged'; closedAt: string; merge?: MergedAs }   // MergedAs = { head, commit } (:48)
);
```

Platform responses are validated with `zod` at the boundary, for example the GitHub pull schema (`src/providers/github/gh-cli.ts:688`) and check-run schemas (`:713-718`).

Side effects written into a member's repository by a clone (CNB and GitHub):
```
git clone (interactive path)  ──►  git config --local credential.helper '!cnb git-credential'   (cnb-cli.ts:308-309)
token path                    ──►  token baked into remote.origin.url                         (cnb-cli.ts:306-307 comment)
```
The GitHub write happens only when a token is present: `gitConfigLocal` (`src/providers/github/gh-cli.ts:409`) resets the github.com helper list and adds `credential.https://github.com.helper` (`gh-cli.ts:478-482`). Nothing under `src` unsets either helper.

## 🔌 Interface Design
Interface check type: NONE for teamai's own interface (the CLI invokes these functions in-process). External interfaces this component calls:

| Platform | Transport | Endpoint or command | Location |
|---|---|---|---|
| GitHub | `gh` CLI, then REST | `gh pr create`, `gh pr list`, check runs; REST `https://api.github.com` | `src/providers/github/gh-cli.ts:14`, `:570`, `:700`, `:729`; `src/providers/github/gh-org.ts:238` |
| GitHub MR fetch | `node:https` | `https.request` | `src/providers/github/mr-fetch.ts:2`, `:76`, `:243` |
| GitLab | REST | base from `GITLAB_URL`, prefix `GITLAB_API_PREFIX` (default `api/v4`); `POST /projects/<id>/merge_requests`, list MRs, pipelines | `src/providers/gitlab/gitlab-api.ts:32`, `:44`, `:409`, `:457`, `:491`, `:527` |
| GitLab org and probe | `fetch` | `/projects`, `/users/sign_in` probe | `src/providers/gitlab/gitlab-api.ts:312`, `src/providers/gitlab/probe.ts:89` |
| TGit | `gf` CLI | `gf` subcommands via `bash -c` | `src/providers/tgit/gf-cli.ts:73`, `:86`, `:525` |
| TGit REST | `fetch` | `https://git.woa.com/api/v3` | `src/providers/tgit/rest-auth.ts:20`, `:139`; `src/providers/tgit/gf-org.ts:7`, `:91`, `:147` |
| TGit CLI download | `curl` via `execSync` | mirror `https://mirrors.tencent.com/...` | `src/providers/tgit/gf-cli.ts:27`, `:225` |
| CNB | `cnb` CLI | `cnbPullCreate`, clone | `src/providers/cnb/cnb-cli.ts:404`, `:75`, `:88` |
| GitCode | `fetch` | `https://api.gitcode.com/api/v5` (`/user`, `/repos/<repo>/pulls`) | `src/providers/gitcode/gitcode-api.ts:34`, `:179`, `:277`, `:332`, `:381`, `:420` |
| Any host | `git` binary | `git clone`, `git config`, `git --version` | `src/providers/git/index.ts:31`, `:85`; `src/providers/gitlab/gitlab-api.ts:233`; `src/providers/gitcode/gitcode-api.ts:236` |

Count of outbound `fetch(` call sites in `src/providers` (non-test): 32 in 11 files. Plus `https.request` in `src/providers/github/mr-fetch.ts` (2 sites).

Authentication inputs (environment, verified):

| Platform | Variables (first wins where several) | Location |
|---|---|---|
| GitHub | `GITHUB_TOKEN`, then `GH_TOKEN` | `src/providers/github/gh-cli.ts:162` |
| GitLab | `GITLAB_TOKEN`, `GITLAB_PRIVATE_TOKEN`, `GITLAB_PAT` | `src/providers/gitlab/gitlab-api.ts:17`, `:96-102` |
| GitCode | `GITCODE_TOKEN`, then `GC_TOKEN` | `src/providers/gitcode/gitcode-api.ts:44` |
| TGit | `TGIT_TOKEN`, otherwise the `gf` CLI login | `src/providers/tgit/rest-auth.ts:41` |
| CNB | `CNB_TOKEN`, then `CNB_ACCESS_TOKEN`; user from `CNB_USERNAME` | `src/providers/cnb/cnb-cli.ts:150`, `:185` |

Error messages a member sees (English, thrown):
- `Cannot create PR: gh CLI is not installed and GITHUB_TOKEN is not set.` (`src/providers/github/gh-cli.ts:570-582`).
- `GitLab authentication unavailable. Set GITLAB_TOKEN ...` (`src/providers/gitlab/gitlab-api.ts:117-119`, `:175`).
- `Automatic repository creation is not supported for generic Git hosts. Create the repository first.` (`src/providers/git/index.ts:117-121`).
- `Detected self-hosted GitLab at <url>. Set GITLAB_URL=<url> ...` (`src/providers/registry.ts:131-137`).
- `gf CLI download integrity check failed (mirror advertised no SHA-256 digest)` (`src/providers/tgit/gf-cli.ts:238`, and the digest mismatch at `:248`; fail closed).

## ⚙️ Core Flows
**Flow 1: PR creation during push (`src/push.ts:445-474`)**
1. `getProvider(localConfig.provider ?? teamConfig.provider)` (`push.ts:445`).
2. When `reuseExisting` is set and the provider has `pullRequests`, `findOpen({ repo, source, target, timeoutMs })` runs first (`push.ts:462-463`).
3. If no open PR is found, `createPullRequest({ repo, source, target, title, ... })` runs (`push.ts:474`).

**Flow 2: PR delivery for a workflow run (`src/workflow/pr-delivery.ts`)**
1. The checkout's origin is resolved with `providerForRemote(remote.stdout)` (`pr-delivery.ts:248`) from `remote.origin.url` (`src/providers/registry.ts:243-250`).
2. A remote with no hosted provider or no `pullRequests` returns `{ kind: 'transport' }` (`registry.ts:246-250`).
3. CI status uses `origin.pullRequests.checks` only when present (`pr-delivery.ts:235-238`); otherwise the result is `unsupported`.
4. The PR itself is opened through `provider.createPullRequest` (`pr-delivery.ts:165`).

**Flow 3: GitHub PR creation (`src/providers/github/gh-cli.ts:570-582`)**
1. `isGhInstalled()` → `ghPrCreateViaCli` (`:584`).
2. Else `getGitHubToken()` → `ghPrCreateViaApi` (`:623`).
3. Else throw the message in Interface Design.

**Flow 4: PR lookup with timeouts**
- `findOpen` and `history` receive `timeoutMs` in `PullRequestRef` (`contract.ts:21-26`).
- GitLab's REST request uses `AbortSignal.timeout(opts.spawnTimeoutMs ?? 30_000)` (`src/providers/gitlab/gitlab-api.ts:395`).
- A PR history record is normalised by `endedRequest` and `mergedAs` (`contract.ts:50-60`): `opened`, `reopened` and `open` map to `open`; `merged` keeps its merge commit.

**Flow 5: MR fetch for CI extraction**
1. `Provider.fetchMergeRequest(url)` dispatches to the platform reader (GitLab `index.ts:88`, GitCode `index.ts:127`).
2. Teamai's own comments are removed before the threads are used: a comment is dropped when it carries the `<!-- teamai:` prefix or the signature line (`src/providers/mr-threads.ts:9-20`, `pruneThreads` at `:26`). The file comment says this stops extraction from feeding its own output back in (`:4-7`).

**Flow 6: TGit CLI installation (`src/providers/tgit/gf-cli.ts:218-256`)**
1. A spinner runs; its label is user-visible (see Common Issues).
2. `curl -fsSL` downloads the tarball and dumps response headers (`:225-229`).
3. The SHA-256 is read from the redirect target or `x-checksum-sha256` (`:171-191`); a mismatch or missing digest aborts before extraction (`:238`, `:248`).
4. `tar xz` extracts into the install directory (`:253`).

**Flow 7: CNB CLI installation (`src/providers/cnb/cnb-cli.ts:130-140`)**
1. `npm install -g @cnbcool/cnb-cli` runs with a 120-second timeout (`:132`).
2. Success requires `isCnbInstalled()` (`:134`); failure logs a manual install hint and rethrows (`:136-139`).

**Exception handling**
- Missing platform CLI: `ensureGhAvailable()` checks `gh` and points to install instructions (`src/providers/github/gh-cli.ts:133-160`).
- Non-interactive run: `isInteractive()` is false under `CI` or `TEAMAI_NONINTERACTIVE` (`src/utils/prompt.ts:27-30`); auth prompts then fail rather than block.
- Malformed `GITLAB_URL` is ignored by the host lookup and reported later by the GitLab client (`src/providers/registry.ts:187-191`).

## 🔧 Configuration
| Item | Default | Behaviour impact | Change risk | Read at |
|---|---|---|---|---|
| `TEAMAI_DEFAULT_PROVIDER` | unset | Provider for bare `owner/repo`; must be default-eligible (`git` is not) | 🟡 medium: changes which host bare names resolve to | `src/providers/registry.ts:54-56` |
| Package name prefix `@tencent/` | `github` for `teamai-cli` | `tgit` default for the internal distribution | 🟢 low, set by the publish pipeline | `src/providers/registry.ts:61` |
| `GITLAB_URL` | unset | Self-hosted GitLab host and API base | 🟡 medium: a wrong host sends tokens to another instance | `src/providers/registry.ts:178-194`, `src/providers/gitlab/gitlab-api.ts:32` |
| `TEAMAI_GITLAB_HOST` | unset | Override for the self-hosted host (takes precedence over `GITLAB_URL`) | 🟡 medium | `src/providers/registry.ts:181-183` |
| `GITLAB_API_PREFIX` | `api/v4` | API path prefix for GitLab | 🟢 low | `src/providers/gitlab/gitlab-api.ts:44`, `src/providers/gitlab/mr-fetch.ts:75` |
| `GITHUB_TOKEN` / `GH_TOKEN` | unset | GitHub REST fallback and auth | 🔴 high: a token of the wrong account opens PRs as that account | `src/providers/github/gh-cli.ts:161-163` |
| `GITLAB_TOKEN` / `GITLAB_PRIVATE_TOKEN` / `GITLAB_PAT` | unset | GitLab REST token | 🔴 high | `src/providers/gitlab/gitlab-api.ts:96-102` |
| `GITCODE_TOKEN` / `GC_TOKEN` | unset | GitCode token | 🔴 high | `src/providers/gitcode/gitcode-api.ts:44` |
| `TGIT_TOKEN` | unset | TGit REST token | 🔴 high | `src/providers/tgit/rest-auth.ts:41` |
| `CNB_TOKEN` / `CNB_ACCESS_TOKEN` / `CNB_USERNAME` | unset | CNB auth | 🔴 high | `src/providers/cnb/cnb-cli.ts:150`, `:185` |
| `TEAMAI_CNB_HOST` | `cnb.cool` | CNB host | 🟡 medium | `src/providers/cnb/cnb-cli.ts:40` |
| `spawnTimeoutMs` | per call | Deadline for a platform CLI or request | 🟢 low | `packages/provider-core/src/contract.ts:18`, `:25` |
| `GITCODE_API_BASE`, `TGIT_API_BASE`, `GF_DOWNLOAD_BASE` | constants | Hard-coded hosts; changing one needs a code change | 🟡 medium | `src/providers/gitcode/gitcode-api.ts:34`, `src/providers/tgit/rest-auth.ts:20`, `src/providers/tgit/gf-cli.ts:27` |

Activation: all values are read per call, so a changed variable applies to the next command.

## 📈 Monitoring and Alerting
None. The component emits no metrics. Failures are thrown errors, and lookup failures are swallowed by callers that treat PR lookup as optional (`src/push-file.ts:345` `.catch(() => undefined)`).

## 🐛 Common Issues and Troubleshooting
1. **"Cannot create PR: gh CLI is not installed and GITHUB_TOKEN is not set."** Install `gh` or export `GITHUB_TOKEN` (`src/providers/github/gh-cli.ts:570-582`).
2. **"Detected self-hosted GitLab at ..."** during init. Set `GITLAB_URL` to the instance base and `GITLAB_TOKEN`, then run init again (`src/providers/registry.ts:131-137`).
3. **Bare `owner/repo` goes to the wrong host.** Check `TEAMAI_DEFAULT_PROVIDER` and the installed package name (`src/providers/registry.ts:53-68`).
4. **"Automatic pull/merge request creation is not supported for generic Git hosts."** The remote is not a known host. Open the PR by hand, or use a supported host (`src/providers/git/index.ts:123-127`).
5. **gf CLI install fails with an integrity error.** The mirror did not advertise a SHA-256 digest, or the digest did not match. The install is refused on purpose (`src/providers/tgit/gf-cli.ts:238`, `:248`).
6. **A cloned CNB repo prompts for credentials on later pushes.** The interactive clone writes a credential helper into the repo's local config (`src/providers/cnb/cnb-cli.ts:308-309`). Check `git config --local credential.helper` in that repo.
7. **Known inconsistency: user-visible Chinese text.** The TGit install spinner label is in Chinese (`src/providers/tgit/gf-cli.ts:218`). AGENTS.md requires English CLI output. Other user-visible Chinese text exists: `src/providers/gitcode/index.ts:57` and `:70` (sign-in messages), and thrown errors at `src/providers/tgit/mr-fetch.ts:146`, `:152` and `:160`. The 170 CJK lines in 11 files are mostly comments; the other 22 include the lines above, regex matchers and debug-log messages.
8. **Known inconsistency: layering.** Providers import 19 root-level import lines from `src/`: 7 from `src/types.ts` (for `MRData` and `MRThread`), 11 from `src/utils/{git,prompt,fs}.ts`, 1 from `src/package-info.ts` (`src/providers/registry.ts:8`). A grep of `src/providers` for `'../../types.js'`, `'../../utils/{git,prompt,fs}.js'` and `'../package-info.js'` reproduces this split, in 13 non-test files. The architecture map listed 10 edges; this count is import lines, not files.
9. **Known inconsistency: shell strings.** TGit calls `bash -c` with a built command string (`src/providers/tgit/gf-cli.ts:73`, `:86`) and `execSync` with interpolated paths (`:225-229`, `:253`). Paths are quoted but built by string concatenation. No team or member-typed value reaches these strings: the download URL is built from the OS and architecture names (`src/providers/tgit/gf-cli.ts:130-154`), and the paths sit under the teamai home (`:18-24`). Because they are double-quoted (`:101`, `:225`, `:253`), a home path containing `$`, a backtick or `"` would expand or break the command; `gfExec` shell-quotes its arguments (`:35`, `:62`).
10. **Known inconsistency: process-wide token.** GitCode authentication writes `process.env.GITCODE_TOKEN` and deletes it afterwards (`src/providers/gitcode/index.ts:81-85`). Any concurrent read in the same process sees the token during that window.

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (package.json version 0.22.0)
