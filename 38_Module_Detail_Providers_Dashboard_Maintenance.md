# 38. Module Detail: Providers, Dashboard, Maintenance, Token Usage
<!-- search-anchor: Module Detail: Providers, Dashboard, Maintenance, Token Usage, src/dashboard-collector.ts, src/dashboard/client.ts, src/dashboard.ts, src/providers/registry.ts, src/providers/cnb/cnb-cli.ts, src/providers/gitlab/mr-fetch.ts, src/dashboard/self-improvement.ts, src/token-usage/pricing.ts, src/providers/tgit/gf-cli.ts, src/models-cmd.ts, GITLAB_URL, RepoNotFoundError, httpsUrl, GITHUB_TOKEN, GH_TOKEN, createPullRequest, getDefaultEmailDomain, getProvider, TEAMAI_GITLAB_HOST, pullRequests, isInteractive, cloneRepo -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Internal detail for providers, dashboard, maintenance, token usage. |
| **Architecture layer** | As in the module index for the same files |
| **Upstream components** | Callers are listed per file where the code shows them |
| **Downstream components** | See each file's I/O notes |
| **Code entry** | Exports cited per file |
| **Core mechanisms** | Not applicable as a summary; see each file section |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per file |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



**Scope.** The 78 non-test files listed in [27_Module_Index_Providers_Dashboard_Maintenance.md](./27_Module_Index_Providers_Dashboard_Maintenance.md): all files under `src/providers/` (all subfolders), `src/dashboard/`, `src/maintenance/`, and `src/token-usage/` (all subfolders). `src/dashboard.ts` (top level) and the modules it imports are outside this scope. They appear only as callers.

**Commit.** `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read-only: no repository file was changed, no command wrote to `~/.teamai` or the team repo, and no remote API was called.

**How to read this.**

- Each file section gives, where the code shows them: the data it reads or writes, its environment and config names, constants and endpoints, invalid-input and failure paths, cache and state paths, and up to three callers.
- A citation is `path:line`. A bare `:line` refers to the file of the nearest heading. Line numbers refer to the commit above.
- Token values, secrets and environment values are not recorded. Only variable names appear.
- Chinese string literals in the code are shown as `[zh]` and cited by line. The text itself is not reproduced.
- Callers come from `grep -rn -w` for each export name over `src/`, excluding tests. Only the first few hits are listed.

**Verification.**

- Dashboard server files, the dashboard view files for Tokens, Judging, Session sharing, Harness, Charts, Handed-off runs, Member settings, Run branches and Run steps, and `src/token-usage/` were read with the Read tool. Providers and maintenance were read with `cat -n` and `sed -n`, which return the same line text. The remaining browser-code files (`client.ts`, the four `*-client.ts` pages, `layered-resources-view.ts`) were read through `grep -n` and short Read ranges, so their citations are line-level only where those reads show them.
- Twelve citations were re-checked with the Read tool, across providers, maintenance, token usage and dashboard. All matched.
- Read in full after the later revision: `src/token-usage/pricing.ts` (`:1-70`) and `src/dashboard/styles.ts` (`:1-211`, the whole CSS string).
- Format readers (the `FORMATS` targets): read in full with `cat -n`. They are defined in the tool packages (`packages/tool-core/src/formats/`, `packages/tool-pi/`, `packages/tool-muse/`, `packages/tool-opencode/`, `packages/tool-codebuddy/`, `packages/tool-agy/`), not in `@teamai/tool-definitions`, which only registers them. See "Format readers" under Token usage.
- `src/token-usage/model-prices.json` (1288 lines, about 149 KB): not read line by line. A read-only node script parsed all 1282 entries and reported structure, key shapes, tier counts and thresholds. Read with `sed` and `grep`: lines `:1-14`, `:16`, `:46-47`, `:51-52`, `:58`, `:73-74`, `:153`, `:288-289` and the last 12 lines. Rates were not compared with upstream.
- `src/dashboard/locales.ts` (1211 lines, about 74 KB): not read line by line. A read-only node script matched all 1208 `"key": "value"` pairs, with no duplicate keys, and found 1196 lines with CJK. Read with `sed`, `tail` and `grep`: `:1-3` and `:1209-1211`. The wording of the translations was not reviewed.
- Open tags: none remaining in this document.

**Table of contents**

| Group | Path | Files | Section |
|---|---|---|---|
| Providers | `src/providers/` (top level and 6 subfolders) | 31 | "Providers" below |
| Maintenance | `src/maintenance/` | 8 | "Maintenance" |
| Token usage | `src/token-usage/` (and `formats/`) | 5 | "Token usage" |
| Dashboard | `src/dashboard/` | 34 | "Dashboard" |

Total: 78 file sections, one per file. The `### ` headings give each file's path.

## Providers

### src/providers/index.ts

- Barrel only. Re-exports types (`src/providers/index.ts:1`), error classes (`:3`), registry functions (`:5`), and the provider classes (`:7`, `:9`, `:11`, `:13`, `:15`). It has no state, no I/O and no throw path.
- Callers (grep for `./providers/index.js`): `src/push.ts:18` (`getProvider`), `src/source.ts:10` (`detectProvider`, `getProvider`), `src/init.ts:12`.

### src/providers/types.ts

- Imports the `Provider` contract from `@teamai/provider-core/contract` (`src/providers/types.ts:1`) and `MRData` from `../types.js` (`:2`).
- Re-exports runtime values `endedRequest`, `mergedAs` and three error classes (`src/providers/types.ts:4-10`), and types `PullRequestLookup`, `PullRequestRecord`, `RepoInfo` and others (`:12-22`).
- `GitProvider` is the alias `Provider<MRData>` (`src/providers/types.ts:25`). The comment there calls it a compatibility name while concrete providers stay under `src/providers/`.
- No I/O, no environment reads, no cache.
- Callers: `src/providers/registry.ts:1` imports `GitProvider` and `PullRequestLookup` from this file.

### src/providers/registry.ts

- Host table `DEFINITIONS` (`src/providers/registry.ts:33-40`): `git.woa.com` to `tgit` (`:34`), `github.com` to `github` (`:35`), `cnb.cool` to `cnb` (`:36`), `gitlab.com` to `gitlab` (`:37`), `gitcode.com` to `gitcode` (`:38`), and the generic `git` with no hosts and `defaultEligible: false` (`:39`). `REGISTRY` is built at `:42`.
- Environment reads:
  - `TEAMAI_DEFAULT_PROVIDER` (`src/providers/registry.ts:54`). It is used only when it names a registered provider that is default-eligible (`:56`).
  - `TEAMAI_GITLAB_HOST` (`:181`) and `GITLAB_URL` (`:185`). `GITLAB_URL` is parsed with `new URL`, and a malformed value is ignored (`:187-193`).
- `getDefaultProvider()` (`src/providers/registry.ts:53-68`) returns, in order: the override (`:56`); `tgit` when the installed package name starts with `@tencent/` (`:59-61`); otherwise `github` (`:67`). A failure to read the package name is caught and falls through to `github` (`:58-65`). The package name comes from `getCurrentPackageName` (`:8`, `:59`).
- `detectProvider(input)` (`src/providers/registry.ts:84-118`):
  - an `http(s)://` URL takes its host (`:88-94`);
  - an `ssh://` URL takes its hostname through `new URL` (`:97-105`), and a parse failure returns `git` (`:102-103`);
  - an scp-style `user@host:path` takes its host (`:108-114`);
  - anything else, including a bare `owner/repo`, returns `getDefaultProvider()` (`:117`).
- `detectProviderForInit(input)` (`src/providers/registry.ts:125-140`): a non-`git` result is returned directly (`:128`). For `git`, it probes for a self-hosted GitLab (`:129`). When the probe finds one, it throws (`:131-137`) with a message telling the user to set `GITLAB_URL` and `GITLAB_TOKEN` and rerun `teamai init`.
- `resolveHostProvider(host)` (`src/providers/registry.ts:147-149`): a known platform host wins, then a configured self-hosted GitLab host, then `git`.
- `detectSelfHostedGitLabHost(host)` (`src/providers/registry.ts:165-175`) compares the host with and without its port. `configuredGitLabHosts()` (`:178-196`) lists the `TEAMAI_GITLAB_HOST` override first (`:181-183`), then the host of `GITLAB_URL` (`:185-193`).
- `getProvider(name?)` (`src/providers/registry.ts:204-215`) defaults to `getDefaultProvider()` (`:205`). An unknown name throws `Unknown git provider: "<name>". Available: ...` (`:208-211`).
- `getProviderFromUrl(url)` (`src/providers/registry.ts:220-224`) detects a name, then calls `getProvider`.
- `OriginProvider` (`src/providers/registry.ts:233-235`) is a union: `{ kind: 'provider', provider, pullRequests, repo, hostname }` or `{ kind: 'transport' }`.
- `providerForRemote(remoteUrl)` (`src/providers/registry.ts:243-258`) returns `transport` in three cases: the URL is not a hosting URL (`:246`); the provider has `pullRequests` set to `null` (`:249`); or `parseRepoInput` throws (`:255-256`). The comment at `:241` says the bare `owner/repo` default is for user input only, never for a remote.
- `hostingUrl(remote)` (`src/providers/registry.ts:261-276`) turns an scp or ssh remote into an `https://` URL. It rebuilds the URL from protocol, host and pathname (`:275`), so credentials, query and fragment are dropped. Any other form returns `undefined` (`:270`). `parsedUrl` (`:278-284`) returns `undefined` on a parse error.
- Callers, from grep: `src/push.ts:445` (`getProvider`), `src/source.ts:427-428` (`detectProvider`, `getProvider`), `src/init.ts:834` (`detectProviderForInit`), `src/push-file.ts:341` (`providerForRemote`), `src/workflow/pr-delivery.ts:248` (`providerForRemote`).

### src/providers/mr-threads.ts

- `TEAMAI_COMMENT_PREFIX = '<!-- teamai:'` (`src/providers/mr-threads.ts:9`, not exported).
- `TEAMAI_COMMENT_SIGNATURE` is the exported line `_Auto-generated by \`teamai ci extract-mr\`_` (`src/providers/mr-threads.ts:15`).
- `isTeamaiComment(body)` (`src/providers/mr-threads.ts:18-20`) is a substring test for either the prefix or the signature.
- `pruneThreads(threads)` (`src/providers/mr-threads.ts:26-32`) removes notes whose body is blank after `trim()` or that `isTeamaiComment` flags (`:28`). A thread left with no note is dropped (`:30`).
- No I/O, no environment reads, no throw path. The `MRThread` type comes from `../types.js` (`:1`).
- Callers: `src/providers/github/mr-fetch.ts:9` and `src/providers/gitlab/mr-fetch.ts:5` import `pruneThreads`. No caller outside `src/providers/` was found by grep.

### src/providers/git/index.ts

- Imports: `spawnSync` (`src/providers/git/index.ts:2`), `sanitizeGitUrl` from `@teamai/shared/redact` (`:5`), `longPathArgs` from `../../utils/git.js` (`:7`).
- `normalizeGitIdentity(value)` (`src/providers/git/index.ts:12-28`): NFKD normalization with combining marks removed (`:13-16`), characters outside `[A-Za-z0-9._-]` replaced by `-` (`:17`), trimmed of edge punctuation (`:18`), capped at 64 characters (`:20`). It returns `null` when nothing is left (`:23`). A Windows reserved name (`CON`, `NUL`, `COM1` and so on, regex at `:9`) gets a `user-` prefix (`:25`).
- `gitIdentity()` (`src/providers/git/index.ts:30-57`) runs `git config --get user.name` with a 10-second timeout (`:31-34`) and `windowsHide` (`:38`). It tries, in order, the configured name, `GIT_AUTHOR_NAME` (`:50`), and the OS username (`:44-45`, errors ignored at `:46-47`). It returns `git-user` when none is usable (`:56`).
- `GenericGitProvider` (`src/providers/git/index.ts:65-132`):
  - `name = 'git'` (`:66`) and `pullRequests = null` (`:68`).
  - `isAuthenticated()` returns `true` without checking (`:74-78`). The comment says clone, pull or push is the real credential test.
  - `authenticate()` returns `gitIdentity()` (`:80-82`).
  - `ensureInstalled()` runs `git --version` with a 10-second timeout (`:84-95`) and throws `git is required for generic Git repositories but was not found on PATH.` when it fails (`:92-94`).
  - `cloneRepo(repo, localPath)` (`:97-115`) takes the clone URL from `parseGenericGitRepoInput(repo).httpsUrl` (`:98`), so a plain `http://` input throws there. It runs `git clone -- <url> <path>` with a 180-second timeout (`:100-105`) and a 10 MB `maxBuffer` (`:106`). On failure it throws `git clone failed: <sanitized output>` (`:110-113`).
  - `createRepo()` (`:117-121`) and `createPullRequest()` (`:123-127`) always throw, which is the expected path for a generic host.
  - `getDefaultEmailDomain()` returns `null` (`:129-131`).
- The header comment (`:59-64`) says authentication is delegated to Git, so TeamAI reads and stores no token.
- Callers: `src/providers/registry.ts:7` (import) and `:39` (`create: () => new GenericGitProvider()`).

### src/providers/git/repo-url.ts

- `SUPPORTED_URL_HINT` (`src/providers/git/repo-url.ts:3-4`) and `invalidRepoUrl(reason?)` (`:6-10`) build the error `Invalid Git repo URL: <reason> (expected ...)`.
- `parsePath(rawPath)` (`src/providers/git/repo-url.ts:12-34`):
  - strips leading and trailing slashes (`:13-15`), then a trailing `.git` (`:17-19`);
  - throws when there are fewer than two segments, or a segment is `.` or `..`, or contains whitespace or a backslash (`:23-28`);
  - `repo` is the last segment and `owner` is the rest joined with `/` (`:30-31`), so nested groups are allowed.
- `buildRepoInfo(owner, repo, remoteUrl)` (`src/providers/git/repo-url.ts:36-45`) sets `httpsUrl` to the canonical clone URL, which may be ssh or scp (`:40-42`), and `projectId` to the URL-encoded `owner/repo` (`:43`).
- `parseGenericGitRepoInputWithOptions(input, options)` (`src/providers/git/repo-url.ts:51-113`):
  - plain `http://` throws unless `allowExistingInsecureOrigin` is set (`:55-57`);
  - for `http(s)://` and `ssh://`, `new URL` failure throws (`:62-66`);
  - credentials are rejected: an `http(s)` username or password (`:68`), or any password (`:70`), unless `allowExistingInsecureOrigin` is set. The message is `Do not embed credentials in the URL` (`:71-74`);
  - a query string or fragment throws (`:77-79`);
  - the canonical `remoteUrl` keeps an ssh login user (`:84`) and drops an http userinfo, since it is rebuilt from protocol, host and path (`:86`);
  - for scp, a colon in the user field is rejected as embedded credentials (`:96-103`), and a leading slash in the path is kept (`:106-107`);
  - any other input throws `invalidRepoUrl()` (`:112`).
- `parseGenericGitRepoInput(input)` (`src/providers/git/repo-url.ts:116-118`) is strict.
- `parseGenericGitExistingRemote(input)` (`src/providers/git/repo-url.ts:127-129`) allows plain `http://` and URL userinfo, to identify an existing self-mode origin. Its canonical URL drops http userinfo and never includes a password (`:84-86`). The ssh login user is kept (`:84`), so the doc comment's "strips userinfo" is true only for http.
- A `.git` suffix is removed only for `owner` and `repo` (`:17-19`). `fullPath` (`:13-15`) keeps it, so `httpsUrl` keeps the `.git` the user wrote.
- Callers: `src/providers/git/index.ts:6` and `:134` (re-export). From `src/init.ts:13` and `:1689`, `parseGenericGitExistingRemote` is called for an existing self-mode remote.

### src/providers/cnb/cnb-cli.ts

- Imports: `spawnCommandSync` from `@teamai/shared/exec` (`src/providers/cnb/cnb-cli.ts:2`), `log` and `spinner` (`:3`), `resolveCliPath` (`:4`), `isInteractive` (`:5`), `longPathArgs` (`:6`).
- Environment reads:
  - `TEAMAI_CNB_HOST` sets `CNB_HOST` (default `cnb.cool`) at module load (`src/providers/cnb/cnb-cli.ts:40`).
  - `CNB_TOKEN`, then `CNB_ACCESS_TOKEN`, through `getCnbToken()` (`:149-150`).
  - `CNB_USERNAME` as the last fallback for the account name (`:185`).
  - `cnbExec` passes a copy of `process.env` to the child (`:81`, `:72`).
- `cnbExec(args, options)` (`src/providers/cnb/cnb-cli.ts:52-95`):
  - resolves the `cnb` executable with `resolveCliPath` (`:61`). When it is missing, it returns `{ status: 127, stderr: 'cnb CLI not found on PATH' }` without throwing (`:63-66`);
  - with `inheritStdio`, stdio is inherited and only the status comes back (`:71-78`);
  - otherwise stdout and stderr are captured with a 10 MB `maxBuffer` (`:83`) and trimmed (`:91-92`).
- `assertCnbApiOk(out, action)` (`src/providers/cnb/cnb-cli.ts:103-113`) exists because the CLI exits 0 on an API 4xx or 5xx. It scans the printed `status:` (`:104`) and throws `cnb <action> failed (HTTP <code>)` for codes 400 and above (`:109-111`). With no status in the output it returns silently (`:106`).
- `ensureCnbInstalled()` (`src/providers/cnb/cnb-cli.ts:122-141`) runs `npm install -g @cnbcool/cnb-cli` with a 120-second timeout (`:132`). A failure is logged with a manual install hint (`:138`) and rethrown (`:139`).
- `cnbIsAuthenticated()` (`src/providers/cnb/cnb-cli.ts:154-164`) is true when a token env var is set (`:155`). Otherwise it runs `cnbExec(['status'])` and matches logged-in text in Chinese (`[zh]`) or English (`logged in`) (`:160`). The Chinese literal is an output matcher, not CLI output.
- `cnbWhoami()` (`src/providers/cnb/cnb-cli.ts:172-186`) runs `cnbExec(['users', 'get-user-info'])` and parses `username:` or `login:` (`:177`). It falls back to `CNB_USERNAME` (`:185`) and returns `null` when neither gives a name.
- `cnbLogin()` (`src/providers/cnb/cnb-cli.ts:198-203`) runs `cnb login --host <CNB_HOST>` with inherited stdio (`:200`) and throws `cnb login failed. Please try again.` on a non-zero status (`:202`).
- `ensureCnbAuthenticated()` (`src/providers/cnb/cnb-cli.ts:206-229`) returns the username when already logged in (`:207-210`). Without a terminal (`isInteractive()` false, `:215`) it throws a message that names `CNB_TOKEN` or `CNB_ACCESS_TOKEN` and `cnb login` (`:216-220`). It runs `cnbLogin()` otherwise (`:223`) and throws `CNB authentication failed` when no username results (`:226`).
- `CnbRepoNotFoundError` (`src/providers/cnb/cnb-cli.ts:233-238`).
- `cnbParseRepoInput(input)` (`src/providers/cnb/cnb-cli.ts:241-265`) strips an `https?://host/` prefix (`:243`) or a `git@host:` prefix (`:244`), then trailing slashes and `.git` (`:245-247`). It throws `Invalid CNB repo` with fewer than two segments (`:251-253`). `httpsUrl` is always `https://${CNB_HOST}/<owner>/<repo>.git` (`:262`), so a URL on another host is re-pointed at `CNB_HOST`.
- `cnbRepoClone(repo, localPath)` (`src/providers/cnb/cnb-cli.ts:282-320`):
  - when `CNB_TOKEN` or `CNB_ACCESS_TOKEN` is set, the clone URL embeds `cnb:<token>@` (`:287`). The token value is not recorded here;
  - otherwise it passes `-c credential.helper=!cnb git-credential` for one invocation (`:290`);
  - `git clone` runs with a 120-second timeout (`:293`);
  - a stderr or stdout matching `not found`, `does not exist`, `Repository not found` or `404` throws `CnbRepoNotFoundError` (`:296-298`);
  - any other failure throws `git clone failed:` with `cnb:***@` redacted (`:300-303`);
  - on the interactive path only, it runs `git config --local credential.helper '!cnb git-credential'` in the new checkout (`:308-314`). A failure logs a warning (`:317`) and does not throw.
- `cnbOrganizationCreateUrl()` and `cnbRepoCreateUrl()` return `https://<CNB_HOST>/new/groups` (`src/providers/cnb/cnb-cli.ts:323-325`) and `/new/repos` (`:328-330`).
- `cnbOrganizationExists(org)` (`src/providers/cnb/cnb-cli.ts:339-347`) runs `organizations get-group --group <org>`. It returns `true` on status 200 (`:343`), `false` on 404 or the Chinese text `[zh]` (`:345`), and throws `cnb get-group failed` otherwise (`:346`). The comment at `:333-338` says a transient error must not count as missing.
- `cnbCreateRepo(owner, repo)` (`src/providers/cnb/cnb-cli.ts:359-384`) runs `repositories create-repo --slug <owner> --name <repo>` (`:361`), then `assertCnbApiOk` (`:367`). A 404, `not found` or the Chinese text `[zh]` becomes `OrganizationNotFoundError` (`:371-373`). A 403, `scope`, `permission`, `forbidden` or the Chinese word `[zh]` becomes `RepoCreatePermissionError` (`:378-380`). Other errors are rethrown (`:382`).
- `cnbPullCreate(opts)` (`src/providers/cnb/cnb-cli.ts:404-435`) runs `pulls post-pull` with `--head`, `--base`, `--title` and an optional `--body` (`:405-413`). A non-zero exit throws `cnb post-pull failed` (`:417-419`), then `assertCnbApiOk` runs (`:421`). The URL comes from the output by regex (`:427-428`), or is built as `https://<CNB_HOST>/<repo>/-/pulls/<n>` from the number (`:431-433`). When neither matches, it throws `unexpected output` (`:434`).
- Chinese text in this file is matched against CLI output: `[zh]` (`:160`), `[zh]` (`:345`, `:371`) and `[zh]` (`:378`). AGENTS.md forbids Chinese in production code, and this file is an instance of that. The index already records `:160`.
- Callers: `src/providers/cnb/index.ts:3-15` imports the functions. Grep found no caller outside `src/providers/`.

### src/providers/cnb/index.ts

- `CNBProvider` (`src/providers/cnb/index.ts:21`) has `name = 'cnb'` (`:22`) and `pullRequests = null` (`:28`). The comment at `:23-27` says `post-pull` output and open-request lookup are unconfirmed, so workflow delivery pushes and opens no lookup.
- `parseRepoInput` delegates to `cnbParseRepoInput` (`src/providers/cnb/index.ts:30-32`).
- `isAuthenticated()` delegates to `cnbIsAuthenticated` (`:34-36`). `authenticate()` returns `cnbWhoami()` when that works, else `ensureCnbAuthenticated()` (`:38-46`).
- `cloneRepo` maps `CnbRepoNotFoundError` to the generic `RepoNotFoundError` (`src/providers/cnb/index.ts:52-62`). Other errors pass through.
- `createRepo` delegates to `cnbCreateRepo` (`:64-66`). `organizationExists` (`:68-70`) and `getOrganizationCreateUrl` (`:72-74`) delegate too.
- `createPullRequest` maps `PrCreateOptions` to `cnbPullCreate` (`:76-86`).
- `getDefaultEmailDomain()` returns `null` (`:88-91`).
- `CnbRepoNotFoundError` is re-exported (`:94`).
- Callers: `src/providers/registry.ts:36` (`create: () => new CNBProvider()`).

### src/providers/gitcode/gitcode-api.ts

- REST base is `https://api.gitcode.com/api/v5`, a fixed constant (`src/providers/gitcode/gitcode-api.ts:34`), returned by `gitcodeApiBase()` (`:36-38`). The file header (`:12-30`) gives the token order: `GITCODE_TOKEN`, then `GC_TOKEN`, then `~/.netrc`.
- Environment reads: `GITCODE_TOKEN` (`src/providers/gitcode/gitcode-api.ts:44`) and `GC_TOKEN` (`:44`). Each is trimmed, and an empty value is skipped (`:45-47`). If neither is set, `readNetrcToken()` runs (`:50`).
- `requireToken()` (`src/providers/gitcode/gitcode-api.ts:53-65`) throws `GitCode authentication unavailable. Set GITCODE_TOKEN ...` (`:57-61`) when no token resolves.
- `authHeaders(token)` (`:67-73`) sends `Authorization: Bearer <token>`. The header comment at `:211-212` says GitCode's git-over-HTTPS endpoint rejects Bearer, which is why the clone path uses a URL credential.
- Netrc storage:
  - `netrcPath()` is `<getUserHome()>/.netrc` (`src/providers/gitcode/gitcode-api.ts:81-83`).
  - `netrcReadPaths()` (`:98-113`) returns the current home first and `legacyUserHome()/.netrc` second when that exists (`:107-110`). It returns an empty list when no home resolves (`:101-105`).
  - `readNetrcToken()` (`:116-132`) matches `machine gitcode.com ... password <value>` (`:117-119`) with `readRegularFileSync` (`:123`). Read errors are skipped (`:126-127`), and the function returns `null` when nothing matches (`:131`).
  - `writeNetrcToken(token)` (`:138-163`) removes every existing `machine gitcode.com` line (`:148-151`), appends `machine gitcode.com login oauth2 password <token>` (`:154-155`), and writes the whole file with `mode: 0o600` (`:156`). It then runs `chmod 0600` best-effort (`:158-162`). Writes always go to the current home, not the legacy one (comment at `:91-92`).
- `gitcodeIsAuthenticated()` (`:168-170`) checks that a token resolves, with no network call.
- `gitcodeWhoami()` (`:173-191`) calls `GET <base>/user` with `redirect: 'manual'` (`:179-182`). It returns `null` on a non-OK response (`:184`), a parse failure or a fetch error (`:188-190`). The login is read with zod (`:185`).
- `GitCodeRepoNotFoundError` (`:195-200`).
- `cloneUrl(repo, token)` (`:216-222`) embeds `oauth2:<token>@` in the clone URL when a token exists (`:218`). The header comment (`:202-215`) says this persists into `.git/config`, so later push works. The comment says the token lives under `~/.teamai/team-repo`, which is the team-repo clone.
- `redactCloneOutput` (`:225-227`) replaces `oauth2:<value>@` with `oauth2:***@` and then applies `sanitizeGitUrl`.
- `gitcodeRepoClone(repo, localPath)` (`:233-258`) runs `git clone` with a 120-second timeout (`:236-240`). It throws `GitCodeRepoNotFoundError` (`:254`) when the output includes `not found`, `does not exist`, `Repository not found`, `could not be found`, or a bare `404` (`:247-253`). Any other failure throws `git clone failed:` with the output redacted (`:257`).
- `gitcodeCreateRepo(owner, repo)` (`:265-288`) uses `requireToken` (`:266`) and `gitcodeWhoami` (`:267`). When the owner differs from the login, or no login resolves, it posts to `/orgs/<owner>/repos` (`:269-272`). Otherwise it posts to `/user/repos` (`:273`). The body is `{ name, private: true, auto_init: true }` (`:275`). A non-OK response throws `Failed to create GitCode repo` (`:284-287`).
- `GitCodePullCreateOptions` (`:292-306`) and `GitCodePullCreateBody` (`:309-314`).
- `gitcodePullCreate(opts)` (`:321-357`) posts `{ title, head, base, body? }` to `/repos/<repo>/pulls` (`:324-338`). `spawnTimeoutMs` becomes an `AbortSignal.timeout` (`:337`). A non-OK response throws `Failed to create GitCode PR` (`:340-343`). The response is parsed leniently (`:346-349`). It returns `html_url` (`:351`), or builds `https://gitcode.com/<repo>/pull/<number>` (`:355`, singular `pull`). It throws when neither exists (`:356`).
- Open PR lookup:
  - `LOOKUP_PAGE = 100` (`src/providers/gitcode/gitcode-api.ts:361`).
  - `GitCodeOpenPullSchema` (`:364-369`) requires `state` to be `open`, `closed` or `merged`.
  - `gitcodeFindOpenPull({ repo, source, target, timeoutMs })` (`:377-403`) queries `state=open`, `head`, `base` and `per_page=100` (`:379`). It throws on a non-OK HTTP status (`:385`), on unreadable data (`:388`), and when a full page has no match (`:394-396`). A match needs the same branch names and the same repo on both sides, case-insensitively (`:389-392`). It throws when the URL is not on `gitcode.com` (`:400`). It returns `undefined` when no match is found on a short page (`:397`).
- Pull history:
  - `GitCodePullHistorySchema` (`:405-410`) extends the open schema with `title`, `created_at`, `closed_at` and `merged_at`.
  - `gitcodePullHistory` (`:416-436`) queries `state=all` (`:418`). It throws on HTTP errors (`:424`), unreadable data (`:427`) and a full page (`:429`). It throws on a URL on another host (`:433`). It returns `endedRequest(...)` records (`:435`), with `closedAt` taken from `merged_at` or `closed_at`.
- Callers: `src/providers/gitcode/index.ts:4-13` imports these functions. Grep found no caller outside `src/providers/` for them, including `writeNetrcToken`. `fetchGitCodeMR` is called from `src/import-mr.ts:44`.

### src/providers/gitcode/index.ts

- `GitCodeProvider` (`src/providers/gitcode/index.ts:29`) has `name = 'gitcode'` (`:30`) and `pullRequests` set to `{ findOpen: gitcodeFindOpenPull, history: gitcodePullHistory }` (`:31`). Unlike cnb, gitcode has PR lookups.
- `authenticate()` (`src/providers/gitcode/index.ts:49-93`):
  - with a token, it verifies with `gitcodeWhoami` (`:50-51`). A rejected token throws (`:54-58`). The message has a Chinese word, `[zh] / Settings` (`:57`).
  - without a token and without a terminal (`isInteractive()` false, `:61`), it throws a message that names `GITCODE_TOKEN` and `GC_TOKEN` (`:62-65`).
  - in a terminal, it logs a prompt that also contains the Chinese words `[zh] / Settings` (`:68-71`). It asks for the token with `askQuestion` (`:72`). An empty answer throws (`:74-76`).
  - it sets `process.env.GITCODE_TOKEN` in-process (`:81`) and verifies (`:82`). A rejected token deletes that variable and throws (`:84-87`). A valid token is saved with `writeNetrcToken` (`:89`) and logged (`:90`).
- `ensureInstalled()` is a no-op (`:95-97`). `cloneRepo` maps `GitCodeRepoNotFoundError` to `RepoNotFoundError` (`:99-109`). `createRepo` (`:111-113`) and `createPullRequest` (`:115-125`) delegate.
- `fetchMergeRequest` delegates to `fetchGitCodeMR` (`:127-129`). `listOrgRepos` delegates to `gitcodeListOrgRepos` (`:131-133`).
- `getDefaultEmailDomain()` returns `null` (`:135-137`).
- Re-exports `gitcodeIsAuthenticated` and `getGitCodeToken` (`:140`).
- Chinese text is at `:57`, `:70`. The index already records these as user-facing output that AGENTS.md forbids.
- Callers: `src/providers/registry.ts:38` (`create: () => new GitCodeProvider()`). `src/providers/index.ts:13` re-exports the class.

### src/providers/gitcode/repo-url.ts

- `GITCODE_HOST = 'gitcode.com'` (`src/providers/gitcode/repo-url.ts:9`). Self-hosted GitCode is out of scope (`:4-8`).
- `parseGitCodeRepoInput(input)` (`src/providers/gitcode/repo-url.ts:29-63`):
  - it strips an `ssh://host/` prefix (`:39`), an `http(s)://host/` prefix (`:40`), and a `git@host:` prefix (`:41`);
  - it takes the first two segments as owner and repo (`:44-48`), dropping a `.git` suffix from the repo (`:48`). Anything after is ignored (comment `:20-23`);
  - when fewer than two segments exist, or the owner or repo is empty, it throws `Unrecognized GitCode repo format` with the supported forms (`:55-62`).
- `buildRepoInfo(owner, repo)` (`src/providers/gitcode/repo-url.ts:65-73`) sets `httpsUrl` to `https://gitcode.com/<owner>/<repo>.git` (`:69`) and `projectId` to the plain `owner/repo` (`:72`).
- Callers: `src/providers/gitcode/index.ts:16` and `:33-34`. `src/providers/gitcode/gitcode-api.ts:6` and `mr-fetch.ts:5` import `GITCODE_HOST`.

### src/providers/gitcode/mr-fetch.ts

- `parseGitCodePRUrl(url)` (`src/providers/gitcode/mr-fetch.ts:21-39`) matches `https?://host/owner/repo/(pull|pulls|merge_requests)/<n>` (`:22-24`). It throws `Invalid GitCode PR URL` (`:26-28`) on no match. It drops a leading `www.` (`:30`) and throws `Refusing to fetch GitCode PR from ...` for any other host (`:32-36`). The comment at `:18` gives the reason: it stops a token from going to another host.
- The zod schemas are `GitCodePRSchema` (`src/providers/gitcode/mr-fetch.ts:42-47`), `GitCodeCommitsSchema` (`:50-53`) and `GitCodeFilesSchema` (`:56-59`).
- `fetchGitCodeMR(url)` (`src/providers/gitcode/mr-fetch.ts:76-143`):
  - it throws `GITCODE_TOKEN is not set.` when `getGitCodeToken()` returns nothing (`:78-82`). It does not check `GC_TOKEN` in the message, though the lookup does;
  - step 1 fetches `<base>/pulls/<n>` and throws `GitCode API error <status>` on a non-OK response (`:89-93`). The body is then parsed with `GitCodePRSchema.parse`, which throws on a mismatch (`:95`);
  - step 2 fetches `/commits?per_page=50` (`:101`). Any error is logged and `commits` stays empty (`:110-112`). Each message is trimmed to its first line (`:107`);
  - step 3 fetches `/files` (`:118`). The `patch` or `diff` fields are joined and truncated to 50000 characters (`:122-126`). Failures are logged and `diff` stays empty (`:127-131`).
  - it returns `MRData` with `title`, `description` (`body` or empty), `author`, `mergedAt`, `commits`, `diff` and `url` (`:134-142`).
- Chinese text is in comments (`:7`, `:15`, `:17`, `:41`, `:49`, `:55`, `:66`) and in debug log lines (`:111`, `:128`, `:131`). The debug lines are visible when debug logging is on.
- Callers: `src/providers/gitcode/index.ts:15` and `:128`.

### src/providers/gitcode/org.ts

- Constants: `DEFAULT_PER_PAGE = 100` (`src/providers/gitcode/org.ts:7`), `DEFAULT_MAX_REPOS = 200` (`:8`), `REQUEST_TIMEOUT_MS = 30_000` (`:9`).
- `GitCodeRepoApiItemSchema` (`src/providers/gitcode/org.ts:12-21`) reads optional fields with `.catch(undefined)`. Only `name` and `full_name` are required.
- `mapItem(item)` (`src/providers/gitcode/org.ts:25-38`) sets `url` to `html_url` or a constructed `https://gitcode.com/<full_name>.git` (`:29`). `archived` defaults to `false` (`:34`).
- `gitcodeListOrgRepos(org, opts)` (`src/providers/gitcode/org.ts:50-98`):
  - without a token it throws `GitCode token unavailable: set GITCODE_TOKEN (or GC_TOKEN).` (`:54-58`);
  - it pages through `GET /orgs/<org>/repos?per_page=100&page=N` (`:65-67`), with a 30-second timeout (`:69`);
  - a 404 throws `GitCode org <org> not found or no access` (`:71-73`), and another non-OK status throws `GitCode API HTTP <status>` (`:75-77`);
  - an empty or non-array body ends the loop (`:81`). Items that fail the schema throw `malformed repository list` (`:84`);
  - it stops at `maxRepos` (`:90`) or on a short page (`:93`).
- Callers: `src/providers/gitcode/index.ts:14` and `:131-133`.

### src/providers/github/gh-cli.ts

- Constant `GITHUB_API = 'https://api.github.com'` (`src/providers/github/gh-cli.ts:14`).
- Executable lookup: `getGhPath()` uses `resolveCliPath('gh')` (`:28-30`), not `which`. The comment at `:21-26` gives the Windows reason. `isGhInstalled()` (`:33-35`) is a null check on that lookup.
- `hitTimeout(result)` (`:45-49`) detects `error.code === 'ETIMEDOUT'`, so a deadline is not mistaken for a silent non-zero exit. The result is exposed as `timedOut` (`:57`, `:101`, `:122`).
- `ghExec(args, options)` (`:70-125`):
  - throws `gh CLI not found. Install it from https://cli.github.com/ or set GITHUB_TOKEN ...` when the lookup is null (`:80-86`);
  - with `inheritStdio`, stdio is inherited (`:90-104`);
  - otherwise stdout and stderr are captured with a 10 MB default `maxBuffer` (`:109`) and trimmed (`:117-118`);
  - the child environment is `process.env` merged with `options.env` (`:93`, `:107`).
- `ensureGhAvailable()` (`:133-153`) passes when gh is installed (`:134`) or `getGitHubToken()` is set (`:140`). It throws the install and token guidance otherwise (`:146-152`).
- Environment reads:
  - `getGitHubToken()` reads `GITHUB_TOKEN`, then `GH_TOKEN` (`src/providers/github/gh-cli.ts:161-163`).
  - `GH_PROMPT_DISABLED=1` and `GIT_TERMINAL_PROMPT=0` are set on the `gh api` calls used for lookups (`:798`).
- `ghGetOAuthToken()` (`:171-188`) returns the env token first (`:172-174`). Otherwise it runs `gh auth token` (`:179`) and returns `null` on failure (`:181`, `:186`).
- `ghIsAuthenticated()` (`:194-206`) is true for an env token (`:195`). Otherwise it runs `gh auth status` and checks exit 0 (`:200-202`).
- `ghFetchLogin(token)` (`:212-229`) calls `GET https://api.github.com/user` with a `Bearer` token and `X-GitHub-Api-Version: 2022-11-28` (`:214-218`). It returns `null` on failure (`:222`, `:226-227`).
- `ghAuthWhoami()` (`:235-255`) runs `gh api user -q .login` first (`:238`), then `ghFetchLogin` with the env token (`:251`).
- `ghAuthLogin()` (`:260-277`) runs `gh auth login --web --git-protocol https` with inherited stdio (`:270-272`). It throws `gh auth login failed. Please try again.` (`:275`) and throws earlier when gh is absent (`:261-266`).
- `ensureGhAuthenticated()` (`:283-309`) returns an existing user (`:284-286`). Without a terminal (`isInteractive()` false, `:291`) it throws and names `GITHUB_TOKEN` or `GH_TOKEN` (`:292-296`). Otherwise it runs `ghAuthLogin` (`:300`) and throws `GitHub authentication failed` when no login verifies (`:304-306`).
- `RepoNotFoundError` (`:314-319`) is the GitHub-specific class. `src/providers/github/index.ts:14` imports it under the alias `GhRepoNotFoundError`.
- `ghAuthHeader(token)` (`:326-330`) builds `Authorization: Basic base64("x-access-token:<token>")`.
- `GH_HELPER_KEY = 'credential.https://github.com.helper'` (`:333`). `GH_ENV_CREDENTIAL_HELPER` (`:336-337`) is a shell helper that echoes `GITHUB_TOKEN`, then `GH_TOKEN`, at run time. The token is not written to disk.
- `ghCredentialHelperFor(ghPath, hasEnvToken)` (`:371-375`) returns the env helper when an env token is set or gh is not found (`:372`). Otherwise it returns `!"<absolute gh path>" auth git-credential` (`:374`). The comment at `:364-370` gives the reason for the absolute path: git's non-login `sh -c` cannot see a login-shell PATH.
- `redactCredential(output, token)` (`:396-406`) replaces `x-access-token:<value>@` (`:397`), then the base64 form and the raw token with `***` (`:399-403`). The comment at `:378-395` explains the trace2 argv leak.
- `ghRepoClone(repo, localPath)` (`:431-491`):
  - the clone URL is hard-coded to `https://github.com/<repo>.git` (`:433`), so a GitHub Enterprise host is not reached from this path;
  - the token goes in as `-c http.extraHeader=...` (`:438-440`), so it is not in the URL;
  - `git clone` runs with a 120-second timeout (`:444-449`);
  - output containing `not found`, `does not exist` or `Repository not found` throws `RepoNotFoundError` (`:453-459`). This check runs before the status check, so a non-zero exit with that text is reported as not found;
  - a non-zero exit throws `git clone failed:` with redaction (`:461-464`);
  - on success with a token, it runs `git config --local --replace-all credential.https://github.com.helper ''` and then `--add` the helper (`:477-483`). A failure logs a warning (`:486-488`).
- `ghCreateRepo(owner, repo)` (`:499-538`) needs a token from `ghGetOAuthToken()` (`:500-506`). It compares the owner with the login from `ghFetchLogin` (`:515-516`). It posts to `/user/repos` or `/orgs/<owner>/repos` (`:518-520`) with `private: true` and `auto_init: false` (`:522-526`). A non-OK response throws `Failed to create GitHub repo` (`:534-536`).
- `GhPrCreateOptions` (`:542-561`).
- `ghPrCreate(opts)` (`:570-582`) prefers the CLI when gh is installed (`:571-573`). Otherwise it uses the API when `GITHUB_TOKEN` or `GH_TOKEN` is set (`:575-577`). It throws `Cannot create PR` otherwise (`:579-581`).
- `ghPrCreateViaCli` (`:584-621`) runs `gh pr create -R <repo> -B <target> -H <source> -t <title> -b <body>`, with `-r` for reviewers (`:585-607`). The body is the title when no description is given (`:601-602`). The URL is matched against `https://github.com/.../pull/<n>` (`:616`). A non-zero exit throws `gh pr create failed` (`:611-614`), and a missing URL throws `unexpected output` (`:620`).
- `ghPrCreateViaApi` (`:623-684`) posts to `/repos/<repo>/pulls` with the body defaulting to the title (`:637-648`). `spawnTimeoutMs` becomes an `AbortSignal.timeout` (`:642`). Reviewers are requested in a second call, and a failure there is ignored (`:663-677`). A missing `html_url` throws (`:679-681`).
- PR lookups:
  - `GhPullSchema` (`:688-693`) and `CheckRunsSchema` (`:713-716`) and `CombinedStatusSchema` (`:718`).
  - `FAILED_CONCLUSIONS` (`:721`) and `PASSED_CONCLUSIONS` (`:722`).
  - `ghFindOpenPull({ repo, source, target, timeoutMs })` (`:700-711`) queries `state=open`, `head=<owner>:<source>`, `base`, `per_page=100` (`:701-703`). It matches by branch and by repo on both sides, case-insensitively (`:709-710`). It returns `undefined` when nothing matches. It throws on unreadable data (`:705`).
  - `ghCommitChecks({ repo, commit, timeoutMs })` (`:729-749`) reads check-runs and the commit status in parallel (`:730-733`). It returns `pending` while anything runs or a list is partial (`:742-744`), `failed` on a failed conclusion or status (`:746`), `passed` when some conclusion passes (`:748`), and `none` otherwise.
  - `ghPullHistory({ repo, source, target, timeoutMs })` (`:775-791`) queries `state=all` (`:777`). A full page throws (`:782`). It maps merge state to `merged` when `merged_at` is set (`:788`), and sets `mergedAs` from the head and merge commit SHAs (`:789`).
- `OPEN_LOOKUP`, `HISTORY_LOOKUP` and `CHECKS_LOOKUP` (`:754-756`) name each lookup in errors. `unreadable(lookup)` (`:757`) builds the message.
- `ghApiGet(path, timeoutMs, lookup)` (`:794-826`):
  - with gh installed, it runs `gh api <path>` through `ghSpawn` (`:795-800`). A non-zero exit throws `gh could not ...` (`:800`);
  - without gh, it uses `GITHUB_TOKEN` or `GH_TOKEN` (`:809-811`) and `fetch` with `redirect: 'manual'` and `AbortSignal.timeout` (`:813-817`). A non-OK response throws (`:819`).
- `ghSpawn` (`:832-860`) runs gh asynchronously so the event loop is not blocked (comment `:828-831`). Its deadline kills the child with SIGKILL (`:847-853`) and resolves status 1 (`:848`).
- Callers: `src/providers/github/index.ts:4-15` imports these functions. `src/providers/github/mr-fetch.ts:10` imports `ghExec` and `getGitHubToken`. `src/providers/github/gh-org.ts:4` imports `ghExec`, `isGhInstalled` and `getGitHubToken`. Grep found no caller outside `src/providers/` for `ghGetOAuthToken` or `redactCredential`.

### src/providers/github/index.ts

- `GitHubProvider` (`src/providers/github/index.ts:19`) has `name = 'github'` (`:20`). `pullRequests` is `{ findOpen, history, checks }` (`:21`), all three bound to the gh-cli functions.
- `parseRepoInput` delegates to `parseGitHubRepoInput` (`src/providers/github/index.ts:23-25`).
- `authenticate()` (`:31-39`) returns the existing user when it can be read (`:32-35`). Otherwise it runs `ensureGhAuthenticated()` (`:38`).
- `ensureInstalled()` calls `ensureGhAvailable()` (`:41-43`).
- `cloneRepo` maps the gh-cli `RepoNotFoundError` to the generic class (`:45-55`).
- `createPullRequest` passes `reviewers` through (`:61-71`).
- `listOrgRepos` delegates to `ghListOrgRepos` (`:78-80`).
- `getDefaultEmailDomain()` returns `null` (`:74-76`).
- Callers: `src/providers/registry.ts:35` (`create: () => new GitHubProvider()`).

### src/providers/github/repo-url.ts

- `GITHUB_HOST = 'github.com'` (`src/providers/github/repo-url.ts:3`).
- `parseGitHubRepoInput(input)` (`src/providers/github/repo-url.ts:15-50`) tries three forms, in order:
  - `https://github.com/<owner>/<repo>(.git)` (`:18-24`);
  - `git@github.com:<owner>/<repo>(.git)` (`:26-32`);
  - a bare `owner/repo` with `[A-Za-z0-9_.-]` characters (`:35-41`).
  
  Anything else throws `Unrecognized GitHub repo format` (`:43-49`). No other host is accepted, so a GitHub Enterprise URL is rejected here.
- `buildRepoInfo` (`:52-59`) sets `httpsUrl` to `https://github.com/<owner>/<repo>.git` (`:56`).
- Callers: `src/providers/github/index.ts:17` and `:24`. `src/providers/github/mr-fetch.ts` does not import it.

### src/providers/github/gh-org.ts

- Constants: `REQUEST_TIMEOUT_MS = 30_000` (`src/providers/github/gh-org.ts:26`), `MAX_RESPONSE_BYTES = 50 MB` (`:88`), `perPage = 100` and default `maxRepos = 200` (`ghListOrgRepos`, `:181-182`).
- `GhRepoPageSchema` (`src/providers/github/gh-org.ts:9-18`): `clone_url` and `full_name` and `name` are required. Other fields are optional with `.catch(undefined)`.
- `isTimeoutError(cause)` (`:36-38`) matches `error.name === 'TimeoutError'`. `timeoutError(what)` (`:41-46`) builds the same name. The comment at `:28-35` says a deadline must not trigger the `/users` fallback.
- `ghApiPage(endpoint)` (`:60-79`) runs `gh api -H 'Accept: application/vnd.github+json' <endpoint>` with a 30-second timeout (`:61-68`). A timeout throws `timeoutError` (`:70-72`). A non-zero exit throws `gh api failed (<status>)` (`:74-76`). The JSON is parsed and validated (`:78`).
- `fetchApiPage(url, token)` (`:90-141`) calls the REST API directly with `redirect: 'manual'` (`:94-101`). A 3xx throws `Unexpected redirect` (`:104-106`). A non-OK response throws `GitHub API error <status>` (`:108-113`). The body is read in chunks and cancelled when it exceeds 50 MB (`:116-132`).
- `mapToOrgRepoInfo` (`:148-159`) sets `url` to `clone_url` (`:150`).
- `ghListOrgRepos(org, opts)` (`:177-281`):
  - it uses gh when `opts.apiBaseUrl` is unset and gh is installed (`:185`). Otherwise it reads `GITHUB_TOKEN` or `GH_TOKEN` and calls REST (`:228-236`). Without a token it throws `GitHub authentication unavailable` (`:233-235`);
  - it tries `/orgs/<org>/repos` first (`:222`, `:273`). An empty first page, or a non-timeout error on page 1, falls back to `/users/<org>/repos` (`:209-210`, `:200-203`, `:224-227`, `:275-277`). A deadline does not fall back (comment `:198-199`);
  - the API base is `https://api.github.com` unless `opts.apiBaseUrl` is set (`:238`);
  - results are capped at `maxRepos` (`:280`).
- Comment defect: the JSDoc for `fetchApiPage` sits above `MAX_RESPONSE_BYTES` (`:81-88`), so the constant has a wrong doc comment. Chinese comments are at `:22`, `:81-87`, `:115`, `:145-146`, `:163-175`, `:186`, `:209`, `:229`, `:244`, `:260`.
- Callers: `src/providers/github/index.ts:16` and `:78-80`.

### src/providers/github/mr-fetch.ts

- `parseGitHubPRUrl(url)` (`src/providers/github/mr-fetch.ts:25-33`) matches `github\.com/<owner>/<repo>/pull/<n>` without an anchor (`:26`). It does not check the host, unlike the GitLab and GitCode parsers. It throws `Invalid GitHub PR URL` on no match (`:28-30`).
- Schemas: `GhPRViewSchema` (`:38-44`) for `gh pr view --json`, `GitHubApiPRSchema` (`:47-52`), `GitHubApiCommitSchema` (`:55-58`), and the review, review-comment and issue-comment schemas (`:121-143`).
- `githubApiGet(path)` (`:65-104`) calls `https.request` to `api.github.com` (`:77`) with `User-Agent: teamai-cli` (`:70`). It sends `Authorization: Bearer` only when `GITHUB_TOKEN` or `GH_TOKEN` is set (`:67`, `:74`). A non-2xx status rejects with `GitHub API error <status>` (`:85-86`). A 30-second request timeout rejects with `GitHub API timeout` (`:101`).
- `ghApiGet(path)` (`:110-118`) runs `ghExec(['api', ...])` and throws `gh api error` on a non-zero exit (`:111-115`).
- `readPages(get, path, entry)` (`:149-165`) reads at most `MAX_LIST_PAGES = 10` pages (`:146`, `:152`) of 100 (`:153`). It stops early on a short page (`:161`). A page that is not an array throws (`:155-157`). A page beyond the tenth is not read, so a longer list is silently cut off.
- `fetchGitHubThreads(get, owner, repo, number)` (`:175-212`):
  - it reads review comments, reviews and issue comments (`:182-184`);
  - review comments are grouped by `in_reply_to_id ?? id` into threads (`:186-197`);
  - a review with an empty body or `PENDING` state is skipped (`:202`). Other reviews become single-note threads with a lower-cased verdict prefix (`:203-204`);
  - conversation comments become single-note threads (`:207-209`);
  - the result goes through `pruneThreads` (`:211`).
- `fetchGitHubPRViaApi(owner, repo, number)` (`:217-277`) is the REST fallback. It reads the PR (`:222`) and commits (`:225`). The diff comes from `https.request` with `Accept: application/vnd.github.v3.diff` (`:233-266`), truncated to 50000 characters (`:258`). The request times out after 30 seconds (`:264`).
- `fetchGitHubPR(url, opts)` (`:292-364`):
  - it first runs `gh pr view <n> --repo <owner/repo> --json title,body,author,mergedAt,commits` (`:303-311`), then `gh pr diff` with a 50 MB `maxBuffer` (`:319-322`). The diff is truncated to 50000 characters (`:342`);
  - when there are exactly 100 commits, it pages the commits through the API (`:331-332`), since `gh pr view` asks for 100 at most;
  - the `catch` at `:346` swallows any error from the gh path, including gh missing, and falls back to `fetchGitHubPRViaApi` (`:350`). The `get` for threads then becomes `githubApiGet` (`:351`);
  - review threads are read when `opts.discussions !== false` (`:355`). A failure logs a warning and leaves `discussions` unset (`:358-360`).
- Chinese text is in comments (`:12`, `:19-23`, `:60-63`, `:109`, `:167-172`, `:200-216`, `:224`, `:232`, `:279-291`, `:301`, `:347`, `:349`). Log lines are English (`:219`, `:296`, `:348`).
- Callers: `src/import-mr.ts:5` (import) and `:34` (`return fetchGitHubPR(url, opts)`). The provider class in `src/providers/github/index.ts` does not expose it.

### src/providers/gitlab/gitlab-api.ts

- Environment reads:
  - `GITLAB_URL` (`src/providers/gitlab/gitlab-api.ts:50`), validated in `resolveGitLabBaseUrl` (`:49-76`);
  - `GITLAB_API_PREFIX` (`:44`), default `api/v4`;
  - `TEAMAI_GITLAB_HOST` (`:84`), compared in `assertSameGitLabHost` (`:83-92`);
  - tokens `GITLAB_TOKEN`, `GITLAB_PRIVATE_TOKEN`, `GITLAB_PAT` in that order (`:99-103`). Blank values are skipped (`:104-106`). The comment at `:96-98` gives the reason: a trailing newline breaks undici.
- `gitlabBaseUrl()` (`src/providers/gitlab/gitlab-api.ts:32-34`) is resolved lazily, so a bad `GITLAB_URL` fails only the GitLab operation that uses it (comment `:27-30`).
- `resolveGitLabBaseUrl()` (`:49-76`):
  - an unparseable `GITLAB_URL`, or one whose protocol is not `http:` or `https:`, throws `Invalid GITLAB_URL` (`:57-68`);
  - `assertSameGitLabHost` runs next (`:70`);
  - the trailing slashes are stripped from the result (`:72`);
  - with no `GITLAB_URL`, it returns `https://<GITLAB_HOST>` (`:75`).
- `assertSameGitLabHost(gitlabUrl)` (`:83-92`) throws when `TEAMAI_GITLAB_HOST` names a different host from `GITLAB_URL`. The comment at `:79-82` says the token would otherwise go to the other instance.
- `gitlabApiBase()` (`:43-47`) joins the base and the prefix.
- `getGitLabToken()` (`:95-110`) and `requireToken()` (`:112-124`). `requireToken` throws a message naming `GITLAB_TOKEN` (`:116-120`).
- `authHeaders(token)` (`:126-132`) sends the token in the `PRIVATE-TOKEN` header (`:128`).
- `gitlabIsAuthenticated()` (`:137-139`) checks presence only.
- `gitlabWhoami()` (`:142-164`) calls `GET <apiBase>/user` with a 30-second timeout (`:148-155`). It returns `username` (`:158-160`), or `null` on a non-OK response or an error (`:157`, `:161-162`). The base URL is resolved outside the `try`, so a configuration error still throws (`:146-147`).
- `ensureGitLabAvailable()` (`:170-177`) only checks that a token exists.
- `GitLabRepoNotFoundError` (`:181-186`).
- `cloneUrl(repo)` (`:200-204`) builds `<gitlabBaseUrl>/<repo>.git` with no credentials (comment `:188-199`).
- `gitlabAuthHeaderArg(token)` (`:210-214`) builds `http.extraHeader=Authorization: Basic base64("oauth2:<token>")`.
- `gitlabRepoClone(repo, localPath)` (`:221-258`):
  - it passes the header with `-c` (`:227-229`), so the token is not in the URL;
  - `git clone` runs with a 120-second timeout (`:233-238`);
  - output containing `not found`, `does not exist`, `Repository not found` or `could not be found` throws `GitLabRepoNotFoundError` (`:246-253`);
  - any other failure throws `git clone failed:` with `redactGitCredentials` applied to the token and its base64 form (`:255-257`).
- `resolveNamespaceId(owner, token)` (`:267-277`) reads `GET /groups/<encoded owner>` with no timeout (`:268-271`). A non-OK response returns `null` (`:273`).
- `GitLabCreateProjectBody` (`:280-285`) and `gitlabCreateRepo(owner, repo)` (`:291-323`):
  - when the login differs from the owner (`:296`), it resolves the namespace and throws when none is found (`:299-307`). The comment at `:300-302` says a missing `namespace_id` would create the project under the wrong account;
  - `visibility` is `private` (`:283`, `:294`);
  - a non-OK response throws `Failed to create GitLab project` (`:319-322`).
- Merge requests:
  - `GitLabUsersSchema` (`:345`) and `GitLabMrCreateBody` (`:348-354`).
  - `resolveReviewerIds` (`:357-384`) looks up each reviewer by `username` (`:367-370`), takes an exact case-insensitive match (`:374`), and skips failures (`:377-380`). It rethrows only when the abort signal has fired (`:378`).
  - `gitlabMrCreate(opts)` (`:390-432`) uses `AbortSignal.timeout(spawnTimeoutMs ?? 30_000)` (`:395`) for the whole call. It posts to `/projects/<encoded repo>/merge_requests` (`:409`). A non-OK response throws `Failed to create GitLab MR` (`:417-420`). It returns `web_url` (`:428`), or builds `<base>/<repo>/-/merge_requests/<iid>` (`:430`). It throws when neither exists (`:431`).
- Open MR lookup:
  - `LOOKUP_PAGE = 100` (`:436`). `GitLabOpenMrSchema` (`:438-445`) requires `state`, branch names and project ids.
  - `gitlabFindOpenMr({ repo, source, target, timeoutMs })` (`:453-478`) queries `state=opened`, `source_branch`, `target_branch` (`:455`). A non-OK response throws (`:461`) and unreadable data throws (`:464`). A match needs equal source and target project ids (`:466-467`), which rejects forks. A full page with no match throws (`:470`). A `web_url` on another host throws (`:475`).
- Pipelines: `gitlabCommitPipelines({ repo, commit, timeoutMs })` (`:487-506`) reads the newest pipeline for the SHA (`:489-492`). `success` maps to `passed` (`:501`), `failed` to `failed` (`:503`), the running set `PIPELINE_RUNNING` (`:481`) to `pending` (`:505`), and anything else to `none` (`:505`).
- History: `gitlabMrHistory({ repo, source, target, timeoutMs })` (`:523-546`) queries `state=all` (`:525`). It throws on a full page (`:536`) and on a URL on another host (`:539`). `closedAt` is `closed_at`, then `merged_at`, then `updated_at` (`:543`). `mergedAs` takes the merge commit, then the squash commit, then the head SHA (`:544`).
- `hostOf(url)` (`:548-554`) returns the `host` (with port) of a URL or `undefined`.
- Callers: `src/providers/gitlab/index.ts:4-14` imports these functions. `src/ci/read-rejections.ts:13` imports `getGitLabToken`. `src/clone.ts:8` imports `getGitLabToken`, and `:213` and `:354` call it.

### src/providers/gitlab/index.ts

- `GitLabProvider` (`src/providers/gitlab/index.ts:26`) has `name = 'gitlab'` (`:27`). `pullRequests` is `{ findOpen: gitlabFindOpenMr, history: gitlabMrHistory, checks: gitlabCommitPipelines }` (`:28`).
- `authenticate()` (`:38-53`) returns the verified user when one exists (`:39-43`). Otherwise it calls `ensureGitLabAvailable()` (`:45`), then `gitlabWhoami()`. If no user comes back, it throws `GitLab authentication failed. Please run teamai init again.` (`:46-50`).
- `cloneRepo` maps `GitLabRepoNotFoundError` to `RepoNotFoundError` (`:59-69`).
- `createPullRequest` calls `gitlabMrCreate` with `reviewers` (`:75-86`).
- `fetchMergeRequest` calls `fetchGitLabMR` (`:88-90`). `listOrgRepos` calls `gitlabListOrgRepos` (`:92-94`).
- `getDefaultEmailDomain()` returns `null` (`:96-98`).
- Re-exports `gitlabIsAuthenticated` and `getGitLabToken` (`:101`).
- Callers: `src/providers/registry.ts:37` (`create: () => new GitLabProvider()`). `src/providers/index.ts:11`.

### src/providers/gitlab/repo-url.ts

- `GITLAB_HOST = resolveGitLabHost()` (`src/providers/gitlab/repo-url.ts:12`) is computed once at module load. The other GitLab functions re-read the env (see the lazy comment in `gitlab-api.ts:27-30`).
- `resolveGitLabHost()` (`src/providers/gitlab/repo-url.ts:14-32`) returns, in order: `TEAMAI_GITLAB_HOST` (`:15-17`); the host of `GITLAB_URL` (`:19-25`), with a malformed value ignored (`:26-28`); then `gitlab.com` (`:31`).
- `parseGitLabRepoInput(input)` (`:44-77`):
  - `stripGitLabRoutePath` cuts everything from `/-/` on (`:45`, `:88-92`);
  - it tries an `https?://host/...` form (`:48-52`), a `git@host:...` form (`:54-58`), and a short `group/subgroup/repo` form (`:61-67`). The short form uses `GITLAB_HOST` from module load (`:66`);
  - it throws `Unrecognized GitLab repo format` when none match (`:69-76`).
- `buildRepoInfo(host, owner, repo)` (`:94-101`) sets `httpsUrl` to `https://<host>/<owner>/<repo>.git` (`:98`). `projectId` is the URL-encoded path (`:99`).
- Callers: `src/providers/gitlab/index.ts:17` and `:31`. `src/providers/gitlab/mr-fetch.ts:7` imports `resolveGitLabHost`. `src/providers/gitlab/gitlab-api.ts:3` imports `GITLAB_HOST`.

### src/providers/gitlab/probe.ts

- Constants: `PROBE_TIMEOUT_MS = 3_000` (`src/providers/gitlab/probe.ts:3`), `MAX_RESPONSE_BYTES = 128 KiB` (`:4`).
- `webOrigin(input)` (`src/providers/gitlab/probe.ts:7-27`) turns an input into an origin:
  - an scp form is rewritten as `ssh://` (`:11-12`);
  - only `https:`, `http:` and `ssh:` pass (`:14`);
  - a password, or a username on a non-ssh URL, returns `null` (`:16`);
  - a query, hash or empty host returns `null` (`:18`);
  - fewer than two path segments, or a segment with whitespace or a backslash, returns `null` (`:19-21`);
  - an `ssh:` URL becomes `https://<host>` (`:23`), so the SSH port is dropped.
- `hasGitLabHeader(response)` (`:32-42`) checks the `x-gitlab-meta` header is JSON with non-empty `correlation_id` and `version` (`:30`, `:33-38`).
- `hasGitLabHtml(html)` (`:45-60`) needs an inline script with `gon.api_version = "v4"` (`:48-50`) and a `<meta property="og:site_name" content="GitLab">` outside scripts (`:53-58`). Comments are stripped first (`:46`).
- `probeSelfHostedGitLab(input, timeoutMs)` (`:68-131`):
  - it issues `GET <origin>/users/sign_in?auto_sign_in=false` with `credentials: 'omit'` and `redirect: 'manual'` (`:89-95`);
  - a status other than 200, 401 or 403 returns `null` (`:97`);
  - the `x-gitlab-meta` header is checked first (`:99`);
  - a body is read only for a 200 HTML response (`:101`), and it is cancelled above 128 KiB (`:114`);
  - a 3 second timer aborts and resolves `null` (`:80-85`). The `finally` cancels the reader (`:126-130`).
- Callers: `src/providers/registry.ts:9` and `:129` (through `detectProviderForInit`). `src/init.ts:14` and `:863`. `src/push.ts:496` and `:501`.

### src/providers/gitlab/org.ts

- Constants: `MAX_RESPONSE_BYTES = 50 MB` (`src/providers/gitlab/org.ts:7`), `DEFAULT_PER_PAGE = 100` (`:8`), `DEFAULT_MAX_REPOS = 200` (`:9`), `REQUEST_TIMEOUT_MS = 30_000` (`:10`).
- `GitLabProjectApiItemSchema` (`src/providers/gitlab/org.ts:13-23`) requires `id`, `name`, `path_with_namespace` and `http_url_to_repo`. The other fields read as absent when the type is wrong (`.catch(undefined)`).
- `mapItem(item)` (`src/providers/gitlab/org.ts:28-39`) sets `url` from `http_url_to_repo` (`:30`), `fullName` from `path_with_namespace` (`:31`), `archived` defaulting to `false` (`:35`), `stars` from `star_count` (`:36`) and `pushedAt` from `last_activity_at` (`:37`).
- `gitlabListOrgRepos(group, opts)` (`src/providers/gitlab/org.ts:56-144`):
  - without a token it throws `GitLab token unavailable: set GITLAB_TOKEN ...` (`:60-64`);
  - it pages `GET <apiBase>/groups/<encoded group>/projects?per_page=100&page=N&include_subgroups=true` (`:77-78`). The comment at `:75-76` says `include_subgroups` is needed because GitLab defaults it to false;
  - a redirect throws `Unexpected redirect from GitLab API` (`:82-84`), a 404 throws `GitLab group <group> not found or no access` (`:86-88`), and any other non-OK status throws `GitLab API HTTP <status>` (`:90-92`);
  - the body is read in chunks and cancelled above 50 MB (`:94-113`, `:106-108`);
  - an empty body ends the loop (`:117`). A body that is not JSON throws `returned a malformed project list` (`:120-125`), and so does a list that fails the schema (`:130`);
  - an empty or non-array list ends the loop (`:127`). The loop stops at `maxRepos` (`:136`) or on a short page (`:139`).
- Callers: `src/providers/gitlab/index.ts:15` (import) and `:92-94` (`listOrgRepos`).

### src/providers/gitlab/mr-fetch.ts

- Constants: `REQUEST_TIMEOUT_MS = 30_000` (`src/providers/gitlab/mr-fetch.ts:9`), `COMMIT_PAGE_SIZE = 50` (`:10`), `MAX_COMMIT_PAGES = 100` (`:11`), `MAX_DISCUSSION_PAGES = 20` (`:150`).
- `parseGitLabMRUrl(url)` (`src/providers/gitlab/mr-fetch.ts:31-82`) is exported for the CI comment path (comment `:28-30`):
  - the regex is `^(https?)://([^/]+)/(.+?)/-/merge_requests/(\d+)` (`:32`). A non-match throws `Invalid GitLab MR URL` (`:34-36`);
  - a project path without a `/` throws (`:42-44`);
  - the host must match the configured instance (`:52`), with `www.` removed and the comparison case-insensitive (`:84-97`). Otherwise it throws `Refusing to fetch GitLab MR from "<host>"` (`:53-57`). The comment at `:46-51` gives the reason: the token must not go to another host;
  - a GitLab base URL with a path prefix must match it (`:60-67`), or it throws (`:66`);
  - the API base takes its scheme from the MR URL (`:38`, `:78`), and its host from the URL (`:78`), not from `GITLAB_URL`. The host is checked to equal the configured one, but the scheme is not compared with `GITLAB_URL`.
- Schemas: `GitLabUserSchema` (`src/providers/gitlab/mr-fetch.ts:99`), `GitLabMRSchema` (`:102-107`), `GitLabCommitsSchema` (`:110-113`), `GitLabChangesResponseSchema` (`:116-118`).
- `authHeaders(token)` sends the token as `PRIVATE-TOKEN` (`src/providers/gitlab/mr-fetch.ts:121-123`).
- `GitLabDiscussionNoteSchema` (`:126-140`) reads `system`, `resolvable`, `resolved` and `position`. `GitLabDiscussionsSchema` (`:143-145`).
- `toThread(discussion)` (`src/providers/gitlab/mr-fetch.ts:153-164`) drops system notes (`:154`). The file and line come from the first note's `position` (`:159-160`). `resolved` is set only when a note is resolvable (`:161`).
- `fetchGitLabDiscussions(apiBase, enc, mrIid, headers)` (`src/providers/gitlab/mr-fetch.ts:172-197`) pages with `x-next-page` (`:193`), up to 20 pages of 100 (`:180`, `:182`). A non-OK response throws `GitLab API error <status>` (`:186-188`). The result goes through `pruneThreads` (`:196`).
- `fetchGitLabMR(url, opts)` (`src/providers/gitlab/mr-fetch.ts:215-318`):
  - it throws `GITLAB_TOKEN is not set.` when no token resolves (`:219-221`);
  - step 1 gets the MR (`:228-232`). A non-OK response throws (`:234-236`), and a schema mismatch throws (`:238`);
  - step 2 pages the commits (`:247-267`). A non-array page throws (`:258`), and `x-next-page` must step by one (`:263`). Failure is logged, and `commits` stays empty (`:271-273`). A page past 100 throws (`:269`);
  - step 3 reads `/changes` and joins the diffs, truncated to 50000 characters (`:279-286`). Failure is logged and `diff` stays empty (`:288`);
  - step 4 reads threads when `opts.discussions !== false` (`:297`). A failure logs a warning (`:301`) and leaves `discussions` unset;
  - `discussions` is attached only when it was read (`:315`).
- Chinese comments are at `src/providers/gitlab/mr-fetch.ts:13`, `:22`, `:101`, `:115`, `:120` and `:199-214`. Debug log lines are at `:272`, `:288` and `:291`.
- Callers: `src/import-mr.ts:6` (import) and `:52` (`return fetchGitLabMR(url, opts)`). `src/ci/read-rejections.ts:15` and `:204` and `src/ci/mr-comment.ts:15` import `parseGitLabMRUrl`.

### src/providers/tgit/gf-cli.ts

- Install location: `gfInstallDir()` is `<getTeamaiHomeDir()>/gf` (`src/providers/tgit/gf-cli.ts:18-20`). `gfBinPath()` is `gf/bin/gf` under it (`:22-24`).
- Download source: `GF_DOWNLOAD_BASE = https://mirrors.tencent.com/repository/generic/gongfeng-cli/files/channels/stable` (`src/providers/tgit/gf-cli.ts:27`). `getGfDownloadUrl()` (`:130-155`) selects `gf-<darwin|linux>-<x64|arm64>.tar.gz` and throws on other platforms (`:136-142`) or architectures (`:146-152`).
- `shellQuote(s)` (`src/providers/tgit/gf-cli.ts:35-37`) single-quotes each argument.
- `gfExec(args, options)` (`:53-93`) builds one `bash -c` string from the quoted binary path and arguments (`:62`), so the launcher is run through `bash` (`:73`, `:86`). The comment at `:58-61` gives the injection reason. Stdout and stderr are captured with a 10 MB `maxBuffer` (`:81`). Env is a copy of `process.env` (`:68`, `:79`).
- `getGfPath()` (`src/providers/tgit/gf-cli.ts:98-123`) prefers the managed binary when `test -x` passes (`:101-106`). It falls back to `which gf` (`:113`). It throws `gf CLI not found. Run teamai init to install it automatically.` (`:120-122`).
- `isGfInstalled()` (`:160-168`) is `getGfPath()` in a try block.
- `parseExpectedSha256(headerText)` (`src/providers/tgit/gf-cli.ts:180-194`) reads the last 64-hex token on a `location:` line (`:182-187`). It falls back to an `x-checksum-sha256` header (`:191-193`). It returns `null` when neither exists.
- `ensureGfInstalled()` (`:204-275`):
  - it returns early when gf is found (`:205-209`);
  - it writes a download to `<gf dir>/gf-download.<pid>-<random>.tar.gz` and a header dump to `...headers` (`:215-217`). Both names are unique per attempt (comment `:213-214`);
  - it creates the directory with `ensureDir(dir)` (`:221`), then runs `curl -fsSL -D <headers> -o <tarball> <url>` with a 120-second timeout (`:225-228`);
  - it fails closed when no SHA-256 is advertised (`:234-240`), and when the file's SHA-256 does not match (`:242-250`);
  - it runs `tar xz -f <tarball> -C <dir>` (`:253-255`) and checks the binary with `test -x` (`:258`);
  - the `finally` removes both temp files (`:266-273`);
  - the spinner text includes the Chinese words `[zh]` (`:218`).
- `AUTH_CWD = os.tmpdir()` (`src/providers/tgit/gf-cli.ts:292`). The comment at `:279-291` says gf scopes its auth check to the origin of the current repo, so a neutral directory is used.
- `gfIsAuthenticated()` (`:297-305`) runs `gf auth whoami` in `AUTH_CWD` (`:299`) and matches the Chinese string `[zh]` (`:301`).
- `gfAuthWhoami()` (`:311-325`) parses `[zh][[zh]:]\s*(\S+)` (`:319`). It returns `null` on a non-zero exit (`:315`) or no match (`:321`).
- `gfAuthLogin()` (`:331-338`) runs `gf auth login` with inherited stdio (`:333`). It throws `gf auth login failed. Please try again.` (`:336`).
- `ensureAuthenticated()` (`:344-379`) returns the existing user (`:346-350`). Without a terminal (`isInteractive()` false, `:359`) it throws a message that says `TGIT_TOKEN` cannot clone (`:360-365`). Otherwise it runs `gfAuthLogin()` (`:369`) and throws `Authentication failed. Please run teamai init again.` (`:374-376`) when no user verifies.
- `gfCreateRepo(owner, repo)` (`:393-427`):
  - it searches namespaces with `tgitFetch('/namespaces?search=<last segment>')` (`:398-399`);
  - a non-OK response throws (`:401-403`);
  - it matches `full_path` or `path` case-insensitively against the full owner (`:408-410`). When there is no match, the project is created without `namespace_id` (`:414-416`);
  - it posts to `/projects` (`:418-421`) and throws `Failed to create repo` on a non-OK response (`:423-426`).
- `RepoNotFoundError` (`src/providers/tgit/gf-cli.ts:430-435`).
- `gitOutputSaysRepoMissing(output)` (`:438-442`) matches `not found`, `does not exist` and `Repository not found`.
- `gfRepoClone(repo, localPath)` (`:458-496`):
  - the URL comes from `tgitGitCloneUrl` (`:459`). When an OAuth token exists, the clone runs `git clone` on `https://oauth2:<token>@git.woa.com/...` (`:461-467`). A missing-repo match throws `RepoNotFoundError` (`:471-473`). Other failures are sanitized with `oauth2:***@` (`:477`) and thrown (`:478`);
  - when there is no token (`:484`), it falls back to `gf repo clone <repo> <path>` (`:485`). It matches the Chinese strings `[zh]` and `[zh]` for not-found (`:489`). Other failures throw `gf repo clone failed` (`:493-495`).
- `GfMrCreateOptions` (`src/providers/tgit/gf-cli.ts:500-519`).
- `gfMrCreate(opts)` (`:525-566`) runs `gf mr create -R -s -T -t` with optional `-d` and `-r` (`:526-540`), with the spawn timeout (`:542`). It extracts the URL by regex (`:551`). Failing that, it matches `!<n>` and builds `https://git.woa.com/<repo>/-/merge_requests/<n>` (`:558-561`). Otherwise it throws `unexpected output` (`:565`).
- Open MR lookup:
  - `LOOKUP_PAGE = 100` (`:570`); `TGitOpenMrSchema` (`:572-579`).
  - `tgitFindOpenMr({ repo, source, target, timeoutMs })` (`:587-611`) calls `tgitFetch` for `/projects/<enc>/merge_requests?state=opened&source_branch&target_branch&per_page=100` (`:590-592`). A non-OK response throws (`:594`), and unreadable data throws (`:597`). A match accepts `opened` or `reopened` (`:599`), and requires equal project ids (`:600`). A full page with no match throws (`:603`). A URL that does not start with `https://git.woa.com/` throws (`:608`).
- `tgitMrHistory({ repo, source, target, timeoutMs })` (`:626-644`) queries `state=all` (`:627-631`). It throws on a full page (`:638`) and on a URL on another host (`:641`). `state` is passed through as is (`:643`).
- Chinese output matched by the code: `[zh]` (`:301`, `:309`), `[zh]` and `[zh]` (`:489`).
- Callers: `src/providers/tgit/index.ts:4-14` imports the functions. `src/providers/tgit/mr-fetch.ts` does not import from this file. `src/doctor.ts:866` imports `isGfInstalled` and `gfIsAuthenticated` through `providers/tgit/index.js`.

### src/providers/tgit/index.ts

- `TGitProvider` (`src/providers/tgit/index.ts:18`) has `name = 'tgit'` (`:19`). `pullRequests` is `{ findOpen: tgitFindOpenMr, history: tgitMrHistory }` (`:20`). TGit has no CI-check lookup.
- `authenticate()` (`:30-38`) returns `gfAuthWhoami()` when it succeeds (`:31-35`). Otherwise it calls `ensureAuthenticated()` (`:37`).
- `ensureInstalled()` calls `ensureGfInstalled()` (`:40-42`).
- `cloneRepo` maps the gf-cli `RepoNotFoundError` to the generic class (`:44-54`).
- `createPullRequest` calls `gfMrCreate` with reviewers (`:60-71`).
- `getDefaultEmailDomain()` returns `'tencent.com'` (`:73-75`), the only provider that does.
- `listOrgRepos` calls `gfListOrgRepos` (`:77-79`).
- Re-exports `gfIsAuthenticated` and `isGfInstalled` (`:83`) and `gfGetOAuthToken` (`:85`).
- Callers: `src/providers/registry.ts:34` (`create: () => new TGitProvider()`). `src/providers/index.ts:7`.

### src/providers/tgit/repo-url.ts

- `TGIT_HOST = 'git.woa.com'` (`src/providers/tgit/repo-url.ts:3`).
- `parseTGitRepoInput(input)` (`src/providers/tgit/repo-url.ts:13-51`) tries three forms, in order: `https://git.woa.com/<path>/<repo>(.git)` (`:17-23`); `git@git.woa.com:<path>/<repo>(.git)` (`:26-32`); and a short `group/subgroup/repo` (`:35-41`). Anything else throws `Unrecognized repo format` (`:43-50`).
- `buildRepoInfo` (`:53-60`) sets `httpsUrl` to `https://git.woa.com/<owner>/<repo>.git` (`:57`).
- Callers: `src/providers/tgit/index.ts:16` and `:23`.

### src/providers/tgit/oauth-token.ts

- `gfGetOAuthToken()` (`src/providers/tgit/oauth-token.ts:19-55`) reads `.netrc` only. Its candidates are `<getUserHome()>/.netrc` (`:26`), then `<legacyUserHome()>/.netrc` when that resolves (`:27-29`). A failure to resolve either returns `null` (`:30-31`).
- For each candidate, it skips a file that does not exist (`:40`), reads it with `readRegularFileSync` (`:41`), and matches `machine git.woa.com ... password <value>` (`:44-46`). An unreadable file falls through to the next candidate (`:49-50`). It returns `null` when nothing matches (`:54`).
- The token value is never logged in this file.
- Callers: `src/providers/tgit/rest-auth.ts:1` and `:47` and `:81`. `src/providers/tgit/index.ts:85` re-exports it.

### src/providers/tgit/rest-auth.ts

- `TGIT_API_BASE = 'https://git.woa.com/api/v3'` (`src/providers/tgit/rest-auth.ts:20`).
- Module state: `let cachedScheme: TGitAuthScheme | null = null` (`src/providers/tgit/rest-auth.ts:28`). It is set after a fallback retry succeeds (`:157`). It is never cleared. It lasts for the life of the process. A grep for `cachedScheme` in `src/` finds only `rest-auth.ts:28`, `:132` and `:157`, so nothing resets it.
- `getTGitToken()` (`src/providers/tgit/rest-auth.ts:40-57`):
  - `TGIT_TOKEN` (read at `:41`) is used first, with scheme `private-token` (`:43-45`);
  - otherwise `gfGetOAuthToken()` (`:47`), with scheme `bearer` (`:49-51`);
  - otherwise it throws `No TGit credentials found` (`:53-56`).
- `tgitGitCloneUrl(httpsUrl)` (`:80-88`) returns `null` without an OAuth token (`:81-85`). Otherwise it inserts `oauth2:<token>@` after `https://` (`:87`). The comment at `:63-79` says a `TGIT_TOKEN` must not replace the OAuth token for clone. The URL given to `git clone` is the origin URL that git keeps in `.git/config` (standard git behaviour, not tested here).
- `tryGetTGitToken()` (`:94-100`) returns `null` instead of throwing.
- `tgitAuthHeaders(token, scheme)` (`:109-115`) returns `Authorization: Bearer` or `PRIVATE-TOKEN`.
- `tgitFetch(path, init)` (`:130-166`):
  - it uses `cachedScheme` when set, else the resolved scheme (`:132`);
  - the URL is `TGIT_API_BASE + path` (`:133`);
  - a fresh `AbortSignal.timeout(15000)` is used when the caller gives no signal (`:139-143`);
  - a 401 or 403 retries once with the other scheme (`:151-154`), logging at debug level (`:153`);
  - a successful retry sets `cachedScheme` (`:157`);
  - when both fail, the first response is returned (`:165`).
- Callers: `src/providers/tgit/gf-cli.ts:13` (`tgitFetch`, `tgitGitCloneUrl`), `src/providers/tgit/gf-org.ts:4` (`getTGitToken`, `tgitAuthHeaders`), `src/providers/tgit/mr-fetch.ts:6` (`tgitFetch`). Outside the folder: `src/mr-hint.ts:8` and `:246` (`tgitFetch`), `:232` (`getTGitToken`). `src/ci/read-rejections.ts:12` and `:142` (`tgitFetch`). `src/clone.ts:10` and `:199` (`tgitGitCloneUrl`).

### src/providers/tgit/gf-org.ts

- Constants: `TGIT_API_BASE = 'https://git.woa.com/api/v3'` (`src/providers/tgit/gf-org.ts:7`, a second copy of the constant in `rest-auth.ts:20`), `DEFAULT_PER_PAGE = 100` (`:8`), `DEFAULT_MAX_REPOS = 200` (`:9`), `REQUEST_TIMEOUT_MS = 30_000` (`:10`), `MAX_RESPONSE_BYTES = 50 MB` (`:13`).
- `TgitProjectApiItemSchema` (`src/providers/tgit/gf-org.ts:16-26`), `TgitGroupSchema` (`:31-33`).
- `mapItem(item)` (`src/providers/tgit/gf-org.ts:40-51`).
- `gfListOrgRepos(group, opts)` (`src/providers/tgit/gf-org.ts:68-198`) has two strategies:
  - Strategy 1 pages `GET /groups/<group>/projects?per_page=100&page=N` (`:89-142`). It uses the same auth headers as `tgitAuthHeaders` (`:78-81`). A 404 switches to strategy 2 (`:97-101`);
  - Strategy 2 runs only when strategy 1 gave nothing (`:145`). It reads `GET /groups/<group>` and needs an embedded `projects` array (`:146-192`). A 404 or a missing `projects` throws `TGit group <group> not found or no access` (`:153-155`, `:190-192`).
  - A redirect throws `Unexpected redirect from TGit API` (`:93-95`, `:149-151`). Other non-OK statuses throw `TGit API HTTP` (`:103-105`, `:157-159`). The body is capped at 50 MB (`:118-120`, `:172-174`).
- Unlike the GitLab and GitCode listers, this one takes its token from `getTGitToken()` (`:72`), so a missing credential throws the `No TGit credentials` error from `rest-auth.ts:53-56`.
- Chinese text is in comments (`:12`, `:35-37`, `:54-59`, `:85`, `:98`, `:144`) and in a debug log (`:195`).
- Callers: `src/providers/tgit/index.ts:15` and `:78`.

### src/providers/tgit/mr-fetch.ts

- `parseTGitMRUrl(url)` (`src/providers/tgit/mr-fetch.ts:22-31`) matches `git\.woa\.com/<group>/<project>/merge_requests/<n>` without an anchor (`:24`). It does not check the scheme or host, so it throws only on no match (`:26-28`).
- Schemas: `TGitMRSchema` (`src/providers/tgit/mr-fetch.ts:36-46`) takes `iid` as a number or a string (`:38`). `FileDiffsSchema` (`:49`) and `TGitChangesResponseSchema` (`:51-54`) accept either `files` or `changes` (`:52-53`). `TGitNoteSchema` (`:57-63`).
- `fetchTGitThreads(enc, mrGlobalId)` (`src/providers/tgit/mr-fetch.ts:75-118`):
  - it reads `/projects/<enc>/merge_requests/<id>/notes` up to `MAX_NOTE_PAGES = 10` pages of 100 (`:66`, `:78-95`); a short page stops it (`:94`);
  - system notes are skipped (`:101`);
  - notes are grouped by `discussion_id` (`:103-115`). A note without an id becomes its own thread;
  - the result goes through `pruneThreads` (`:117`).
- `fetchTGitMR(url, opts)` (`src/providers/tgit/mr-fetch.ts:136-204`):
  - step 1 calls `GET /projects/<enc>/merge_requests?iid=<n>` (`:143`). It looks for the entry with that `iid` (`:156-157`). An entry that fails the schema is skipped (`:156`). No match throws `TGit MR !<n> [zh]` (`:159-161`);
  - step 2 calls `GET /projects/<enc>/merge_request/<id>/changes` (singular `merge_request`, `:167`). The diff is `files`, else `changes`, joined and capped at 50000 characters (`:171-172`). Failures are logged and leave `diff` empty (`:174`, `:176-178`);
  - step 3 reads threads when `opts.discussions !== false` (`:183-189`). A failure logs a warning (`:187`);
  - `commits` is always `[]` (`:196`). The function does not read commits;
  - `mergedAt` falls back from `merged_at` to `resolved_at` to `updated_at` (`:195`).
- Chinese text in production errors: `TGit API [zh]` and `[zh] MR [zh]` (`:146`, `:152`), and `[zh]` (`:160`). The code comments and debug lines are in Chinese too (`:23`, `:42`, `:48`, `:65`, `:69-71`, `:123`, `:142`, `:163`, `:174`, `:177`, `:180`).
- Callers: `src/import-mr.ts:7` (import) and `:38` (`return fetchTGitMR(url, opts)`).

## Maintenance

### src/maintenance/paths.ts

- `MaintenancePaths` (`src/maintenance/paths.ts:9-19`) carries `repoPath`, `votesDir` (`<reports dir>/votes`, `:117`), `learningsWriteDir` and `learningsReadDirs` (from `learningsRoots`, `:113`, `:118-119`).
- Three error classes:
  - `CheckoutLockedError` (`src/maintenance/paths.ts:27-36`) is raised for a locked reports or learnings checkout;
  - `CheckoutUnavailableError` (`:43-48`) is raised when a checkout cannot be set up;
  - `SyncLockedError` (`:54-59`) is raised when a pull or push holds the sync lock.
- `assertCheckoutReady(checkout, refreshed)` (`src/maintenance/paths.ts:62-76`) maps a refresh status to an outcome: `done` and `unfetched` pass (`:64-66`), `busy` throws `CheckoutLockedError` (`:67-68`), `failed` throws `CheckoutUnavailableError` (`:69-70`). The `default` branch is a compile-time exhaustiveness check (`:71-74`).
- `resolveMaintenancePaths(localConfig, { dryRun, holdsSyncLock })` (`src/maintenance/paths.ts:91-121`) has three paths:
  - a dry run on a branch-worktree repo reads both checkouts without refreshing them (`:95-100`, `readableReportsWorktree` and `learningsBranch.checkOwner`);
  - otherwise, on a branch-worktree repo, it refreshes under the sync lock (`:101-109`). The lock path comes from `syncLockPath` (`:102-103`). A lock that is not taken (`withFileLock` with one attempt, `:107`) throws `SyncLockedError` (`:108`);
  - it returns the paths (`:112-120`). `repoPath` is `getKnowledgeDir` (`:112`), and `votesDir` is `getReportsDir` plus `votes` (`:117`).
- `refreshCheckouts(localConfig)` (`:123-130`) refreshes the reports worktree with `pushIfCreated: false` (`:125`), then the learnings branch with the same flag (`:129`). Neither publishes a branch that is missing (comment `:126-127`).
- Callers: `src/maintenance/promotion-publish.ts:17` (import) and `:70`, `:124` (`holdsSyncLock: true`). Outside the folder: `src/index.ts:2667` and `:2671`.

### src/maintenance/index.ts

- Barrel only (`src/maintenance/index.ts:2-20`). It re-exports the confidence, prune, hot-cold, quality-update, promote and paths functions and their types. It has no state and no throw path.
- Callers: `src/index.ts` imports from `./maintenance/index.js` at lines 2333, 2349, 2386, 2404, 2421, 2436, 2544, 2595 and 2667.

### src/maintenance/hot-cold.ts

- `HOT_THRESHOLD = 0.5` (`src/maintenance/hot-cold.ts:4`) and `ZERO_EVIDENCE_WEIGHT = 0.8` (`:12`).
- `hotnessFor(confidence)` (`src/maintenance/hot-cold.ts:22-27`) gives `0.8 + 0.2 * min(1, evidence / 0.5)`. An `undefined` or non-finite confidence counts as 0 (`:23`). A negative value is clamped to 0 (`:23`).
- `annotateHotness(entries, confidenceMap)` (`:33-43`) sets `confidence` and `hotness` on each `SearchIndexEntry`, keyed by the filename without `.md` (`:38-41`).
- Callers: `src/utils/search-index.ts:1211-1212` (`annotateHotness`). `hotnessFor` has no caller outside this file.

### src/maintenance/confidence.ts

- `ConfidenceFactors` (`src/maintenance/confidence.ts:15-27`).
- `count(value)` (`:30-32`) returns a finite number of at least 0, else 0. This is the rule "a non-finite count reads as 0".
- `adoptionRatio(factors)` (`:42-51`) implements the formula in the doc comment (`:35-41`): `tool = upvoted − judge_upvoted`, `r = min(1, tool / max(1, sessions))`, `ratio = r + min(1, judge/judged) × (1 − r)`. `sessions` falls back from `recalledSessionCount` to `recalledCount` (`:45`).
- `computeConfidence(factors)` (`:65-93`):
  - `base = min(1, recalled × 0.1 + upvoted × 0.3)` (`:70`);
  - recency is 1 minus the days since the later of `lastRecalledAt` and `lastUpvotedAt` (`:73-76`), over 180 days (`:78-86`). With no timestamp, the days are 180, so recency is 0;
  - `score = base × 0.4 + recency × 0.3 + ratio × 0.3` (`:90`), rounded to two decimals (`:92`).
- `addVoteEntry(factors, entry)` (`:99-115`) sums one member's vote entry into the aggregate. A missing `recalled_session_count` counts as `recalled_count` (`:109`). The newest `last_upvoted_at` wins (`:101`).
- `aggregateConfidenceFactors(votesDir)` (`:118-136`) lists the directory (`:120`), reads only `.yaml` and `.yml` files (`:124`), and imports `readUserVotes` from `../votes.js` (`:119`). An unreadable file is logged at debug level and skipped (`:126-132`).
- `computeAllConfidence(votesDir)` (`:141-147`) maps each doc to its score.
- `writeBackConfidence(learningsDirs, confidenceMap, writeRoot?, options)` (`:155-207`):
  - it lists learning files (`:162`) and skips a file whose doc has no new score (`:168`);
  - it skips when the existing `confidence` frontmatter is within 0.05 of the new one (`:178`);
  - when the file is outside `writeRoot`, the new copy goes to `writeRoot` instead (`:187-189`). The comment at `:183-186` explains that an inherited file would be dropped on realign;
  - under `dryRun` it writes nothing but still returns the paths (`:191-194`);
  - each file is written with `writeFile` (`:193`). A frontmatter failure is logged and skipped (`:197-199`);
  - it logs the count (`:202-204`) with the English strings `[dry-run] Would update` or `Updated`.
- Callers: `src/maintenance/prune.ts:10` (`computeAllConfidence`), `src/maintenance/promote.ts:14` (`computeAllConfidence`), `src/utils/search-index.ts:419` and `:440` (`addVoteEntry`), `:419` and `:460` (`computeConfidence`), `src/index.ts:2336` (`writeBackConfidence`), `src/dashboard/improvement.ts:9` (`adoptionRatio`, `aggregateConfidenceFactors`). The barrel is `src/maintenance/index.ts:2`.

### src/maintenance/prune.ts

- `DEFAULT_THRESHOLD = 0.15` (`src/maintenance/prune.ts:27`) and `STALE_DAYS = 180` (`:28`).
- `findPruneCandidates(learningsDirs, votesDir, options)` (`src/maintenance/prune.ts:34-86`):
  - it computes all confidences from the votes directory (`:40`), then lists learning files (`:42`);
  - it reads each file's frontmatter `date` through `FrontmatterDateSchema` (`:54-55`). A parse error skips the file (`:56-57`);
  - a doc with no vote data is skipped (`:63`);
  - a confidence below the threshold is a candidate (`:66-73`);
  - otherwise a doc older than 180 days with confidence below 0.3 is a candidate (`:74-82`, the literal `0.3` at `:74`);
  - the result is sorted by ascending confidence (`:85`).
- `executePrune(learningsWriteDir, candidates, options)` (`src/maintenance/prune.ts:92-145`):
  - a dry run returns zero counts and logs `[dry-run] Would archive|remove` (`:101-104`);
  - a candidate outside the write root is not touched and is reported as inherited (`:113-116`, `:137-142`);
  - with `archive`, the file is copied to `<write root>/_archive/<filename>` (`:118-124`), then the original is removed (`:123`);
  - without `archive` it is removed (`:127`);
  - the removed and archived paths are returned in `changed` (`:124`, `:128`), which the comment at `:89-90` says is what a publish may stage.
- Deletion goes through `remove` from `../utils/fs.js` (`:6`, `:123`, `:127`). The `_archive` directory is created with `ensureDir` (`:121`).
- Callers: `src/index.ts:2349` and `:2368` (`findPruneCandidates`, `executePrune`), `src/viz.ts:30` and `:601` (`findPruneCandidates`).

### src/maintenance/promote.ts

- `PromotionCandidate` (`src/maintenance/promote.ts:19-29`) and `PromotionCandidatesQuery` (`:42-48`). The query takes `knowledgeCheckout` as an optional path (`:45`).
- `findPromotionCandidates(query)` (`src/maintenance/promote.ts:50-117`):
  - it reads confidences (`:51`), and per-doc votes through `aggregatePerDocVotes` (`:54`, defined at `:289-318`);
  - a learning is kept only when it passes `thresholds.min_confidence` (`:62`), has votes (`:66`), has at least `min_upvoted` upvotes (`:68`), and has at least `min_users` distinct voters (`:70`);
  - it reads `title`, `date` and `promoted_to` from frontmatter (`:81-84`). A parse error skips the file (`:85-87`);
  - it skips a learning younger than `min_age_days` (`:89-93`);
  - `promoted_to` excludes a learning only when `promotionTargetsInPlace` finds the target in the checkout (`:108`, `:112`);
  - each candidate gets `suggestedCategory` from keywords (`:113`).
  - The thresholds are read from the workflow's `params.yaml` by the caller (`src/maintenance/promotion-publish.ts:72`). The values are not in this file.
- `fetchPromotionRefs(knowledgeCheckout)` (`src/maintenance/promote.ts:124-136`) runs `git fetch --prune` for the default branch and every `teamai/push/*` review branch (`:129-135`) through `createGitWithBlockTimeout`. `PUSH_BRANCH_PREFIX` comes from `../utils/git.js` (`:10`, `:134`).
- `promotionTargetsInPlace(checkout, targets)` (`src/maintenance/promote.ts:144-161`):
  - with no checkout, or no targets, it returns every target as in place (`:145`);
  - otherwise it runs `git log -z --relative --name-only --format= origin/<default> --remotes=origin/<prefix>* -- <targets>` (`:150-153`);
  - when git fails, it logs at debug level and returns every target (`:156-159`). The comment at `:140-142` says the same.
- `PromotionCategorySchema` is the enum `skills`, `rules`, `docs` (`src/maintenance/promote.ts:164`).
- `promotionTarget(filename, category)` (`:169-175`): a skill becomes `skills/<name>/SKILL.md`, and the other categories keep the filename under their folder.
- `writePromotion(candidate, repoPath, options)` (`:181-216`):
  - it refuses a target outside the repo through `assertSafePath` (`:188`);
  - it throws `Promotion target already exists` when the target exists (`:190-192`);
  - a dry run logs and returns (`:194-198`);
  - the content is `options.content`, else the source file (`:200`). An unreadable source throws (`:202-204`);
  - for `skills`, it adds frontmatter through `withSkillFrontmatter` (`:206-210`);
  - it writes with flag `wx` (`:213`), so an existing file is never overwritten.
- `markPromoted(learning, relativePath, learningsWriteDir?)` (`src/maintenance/promote.ts:223-249`) sets `promoted_to` in frontmatter (`:235`). It writes to `learningsWriteDir` when the source lies outside it (`:238-241`), and returns the path it wrote (`:248`).
- `chooseCategory(choice)` (`:255-261`) picks, in order: the category the person gave (`:256`), then the AI's choice (`:258`), then the keyword suggestion (`:260`). Each returns a reason string.
- `categoryOf(text)` (`:263-269`) throws `Invalid promotion category "<text>". Use skills, rules, or docs.` (`:266`).
- `inferCategoryByKeywords(content, title)` (`:271-287`) scores three keyword lists (`:274-276`) and returns `rules` first on ties (`:282`), then `skills` (`:284`), else `docs` (`:286`).
- `aggregatePerDocVotes(votesDir)` (`:289-318`) uses `entry.recalled_count` and `entry.upvoted_count` and counts a user only when upvotes are above zero (`:309`). It duplicates the logic of `aggregateConfidenceFactors` in `confidence.ts:118-136` with a different shape. Unreadable files are skipped (`:312-314`).
- Callers: `src/index.ts:2544` (`chooseCategory`), `:2595` and `:2642` (`findPromotionCandidates` is called at `:2642` in the function that builds the listing for `recall promote` without an id; `fetchPromotionRefs` at `:2595`), `src/viz.ts:29` and `:595` (`findPromotionCandidates`); `src/maintenance/promotion-publish.ts:18` (imports `fetchPromotionRefs`, `findPromotionCandidates`, `markPromoted`, `writePromotion`). `src/maintenance/index.ts:14` and `:16`. `promotionTarget` has no caller outside this file.

### src/maintenance/promotion-publish.ts

- `promotionCandidate(candidates, learningId)` (src/maintenance/promotion-publish.ts:33-40) only finds the entry whose `docId` matches. It throws `Learning "<id>" not found or not eligible for promotion.` when none matches. The list it receives decides eligibility; this function does not check it.

- `PromotedContent` (`src/maintenance/promotion-publish.ts:21`) is `rewritten` or `as-written`.
- `assertCanPromote(localConfig)` (`src/maintenance/promotion-publish.ts:24-30`) refuses a read-only workspace (`assertNotReadOnly`, `:25`) and a pinned ref (`:27-29`, message `This workspace follows a pinned team ref`).
- `promotionCandidate(candidates, learningId)` (`:33-39`) throws `Learning "<id>" not found or not eligible for promotion.` (`:36`).
- `withSyncLock(localConfig, fn)` (`:42-54`) takes `SYNC_LOCK_FILENAME` under `getDataHome(localConfig)` (`:43`). It throws `Another teamai pull/push/migration is in progress` when `acquireLock` fails (`:45-47`). It releases the lock in `finally` (`:49-53`).
- `publish(learningId, localConfig, teamConfig, options)` (`:61-104`):
  - it refuses first with `assertCanPromote` (`:67`), then runs under `withSyncLock` (`:69`);
  - it resolves paths with `holdsSyncLock: true` (`:70`), fetches refs (`:71`), and reads the thresholds with `DefaultFolders.load` (`:72`);
  - it writes the promoted entry in a disposable worktree (`:79`, `withKnowledgeWorktree`, with `requireFreshBase: true`, `:102`), picks an unused branch (`:83`), commits without hooks (`:86`), and pushes `HEAD:refs/heads/<branch>` to origin (`:90`);
  - a `git` provider (no pull request, `getProvider(...).name === 'git'`, `:93`) returns `exit_code: 0` (`:96`). Other providers call `createPrWithFallback` from `../push.js` (`:101`);
  - an `as-written` content logs a warning (`:77`).
- `parsePublished(json)` (`:109-111`) validates the JSON with zod (`PublishedSchema`, `:106`), so a bad `publish` output throws.
- `mark(learningId, published, localConfig, options)` (`:117-141`):
  - it takes the sync lock (`:123`) and resolves paths (`:124`);
  - it throws `Learning "<id>" not found` when the learning is missing (`:127`);
  - it writes `promoted_to` with `markPromoted` (`:128`), then publishes the mark with `publishLearningsMaintenance` (`:129`);
  - exit code is 0 when the status is `published` or `already-present` (`:131-134`), else 1 (`:139`).
- `PromoteLearning` (`:144`) exports `publish`, `parsePublished` and `mark` as the steps of the `teamai-promote-learning` workflow.
- Callers: `src/index.ts:2515-2516` (`assertCanPromote`), `:2561` and `:2564` (`PromoteLearning.publish`), `:2583` and `:2586` (`PromoteLearning.mark`, `parsePublished`).

### src/maintenance/quality-update.ts

- `StaleEntry` (`src/maintenance/quality-update.ts:15-22`), `StaleGates` (`:25`), which comes from the `teamai-draft-learning-updates` workflow `params.yaml`.
- `findStaleEntries(votesDir, knowledgeDirs, gates)` (`src/maintenance/quality-update.ts:31-105`):
  - it sums each doc's recalled and upvoted counts over every member file (`:36-59`). A user counts only when `recalled_count` is above zero (`:53`);
  - it keeps a doc with `recalled >= gates.min_recalled` (`:65`), `upvoted <= gates.max_upvoted` (`:67`), and `users >= gates.min_users` (`:69`);
  - it resolves each doc to a file (`:71`). A doc that cannot be resolved is collected into `unresolved` (`:73-81`), not dropped silently. The comment at `:74-79` names issue #1735;
  - unresolved ids are logged as a warning with the first five (`:94-102`) and in debug (`:101`);
  - the result is sorted by recalled count (`:104`).
- `resolveEntry(docId, dirs)` (`src/maintenance/quality-update.ts:120-138`) tries `docs/<id>.md` and `rules/<id>.md` (`:126-131`). Then it tries skills (`:133-137`).
- `isSingleSegment(value)` (`:141-148`) rejects `.`, `..`, slashes, backslashes and NUL.
- `findSkillFile(skillsDir, skillName)` (`:160-184`) tries `skills/<name>/SKILL.md` (`:169-171`), then `skills/<namespace>/<name>/SKILL.md` for each directory listed under `skills/` (`:175-181`).
- `reportStaleEntries(entries)` (`:189-203`) prints the list with `log.info`.
- `findRelatedAdoptedLearnings(staleEntry, votesDir, learningsDirs, { limit, namespaces })` (`src/maintenance/quality-update.ts:215-277`):
  - it sums upvotes per doc over all vote files, skipping the stale entry itself (`:231`) and docs with no upvotes (`:233`);
  - it keeps only docs that map to a learning file (`:242-254`). The filter runs before the limit (comment `:247-249`);
  - it ranks by token overlap between the stale entry's topic tokens and the candidate's name tokens (`:260-266`), with a zero overlap dropped (`:265`). It then takes `limit` (`:266`);
  - it returns the content of each (`:268-276`).
- `entryTopicTokens(staleEntry)` (`src/maintenance/quality-update.ts:327-344`) uses the name, the `title` and the `tags` from frontmatter (`:333-341`). The body is deliberately excluded (comment `:322-326`).
- `DraftEntry` (`:357-364`).
- `stale(votesDir, repoPath, gates)` (`src/maintenance/quality-update.ts:370-381`) runs `findStaleEntries` with `${repoPath}/docs`, `/rules` and `/skills` (`:371`), with forward slashes in the path, then logs.
- `context(entry, votesDir, learningsDirs, options)` (`:387-399`) throws `... is empty or cannot be read` when the entry has no content (`:390`). It adds the adopted learnings to a prompt section (`:395-397`).
- `writeDraft(entryPath, draft)` (`:402-408`) writes `<entry>.draft.md`, using `DRAFT_SUFFIX` from `../utils/fs.js` (`:7`, `:403`).
- `parseResults(json)` (`:416-418`) validates the `draft` results with zod (`DraftResultsSchema`, `:410`).
- `report(items)` (`:424-431`) returns text and `exit_code` 1 when any entry failed (`:430`).
- `DraftLearningUpdates` (`:434`) exports `stale`, `context`, `writeDraft`, `parseResults` and `report`.
- Callers: `src/index.ts:2404`, `:2407`, `:2421`, `:2426`, `:2436` (`DraftLearningUpdates.*`), `src/index.ts:2386` and `:2389` (`findStaleEntries`), `src/viz.ts:31` and `:606`.
- Chinese text: none. A grep for CJK characters over `src/maintenance` matched no file.

## Token usage

### src/token-usage/index.ts

- `FORMATS` (`src/token-usage/index.ts:12-22`) maps seven format ids to readers taken from `BUILT_IN_TOOLS` in `@teamai/tool-definitions` (`:7`, `:13-21`): `claude-jsonl`, `codex-rollout`, `codebuddy`, `muse-session`, `agy-transcript`, `pi-session`, `opencode-db`.
- Two formats are wrapped to inject a store directory. `agy-transcript` (`:18`) and `opencode-db` (`:21`) call `sessionStoreDir(<tool>, { kind: 'recorded', toolRoots: undefined })` from `../locate.js` (`:10`). The comments at `:17` and `:20` say those tools keep usage in their own store.
- `HOST_PROCESSES` from `@teamai/shared/exec` (`:8`) is passed as the second argument to every reader (`:33`).
- `TokenFormatId` is `keyof typeof FORMATS` (`:25`). `isTokenFormatId(format)` (`:27-29`) uses `Object.hasOwn`, so an unknown id returns `false`.
- `readTokenUsage(format, source)` (`:32-34`) runs the reader. The doc comment says a missing or unreadable source reads as no usage. Each reader returns empty usage for a missing transcript or store, and the contract is at `packages/tool-core/src/tokens.ts:94-98`. `agy-transcript` (`packages/tool-agy/src/agy-transcript.ts:35`) and `opencode-db` (`packages/tool-opencode/src/opencode-db.ts:42`) throw when `storeDir` is absent; the wrappers at `:18` and `:21` always supply it.
- Caller: `src/dashboard-collector.ts:1216-1217` calls `isTokenFormatId` and `tokenReaders.readTokenUsage`. `src/dashboard-collector.ts:292` mentions the same function in a comment.

### Format readers

The readers are defined in the tool packages and wired into each family's `tokens` map (for example `packages/tool-claude/src/index.ts:9`, `packages/tool-codex/src/index.ts:8`). The shared contract is `packages/tool-core/src/tokens.ts`: `TokenSource` (`:59-65`), `TokenRequest` (`:68-83`), `TokenReading` (`:85-92`), `TokenFormat` (`:98`), and `forEachJsonLine` (`:108-158`), which skips missing, empty and over-50 MB files (`:121-125`, `INTERVENTION_SCAN_MAX_BYTES` at `:101`), warns and returns on an unreadable file (`:131-135`), and skips unparseable lines (`:145-147`).

- `claude-jsonl` (`packages/tool-core/src/formats/claude-jsonl.ts:57-103`, used by Claude, Qoder): one request per assistant message, keyed by `message.id`, else `requestId` (`:75-78`). `speed` is `fast` only for `usage.speed === 'fast'` (`:79`). The one-hour cache write comes from `cache_creation.ephemeral_1h_input_tokens` (`:80`, `:83`). `costUSD` becomes micro-dollars (`:85`). Each `usage.iterations` advisor call is its own request keyed `<key>:advisor:<index>` (`:87-91`). The model `<synthetic>` adds tokens but no request (`:9`, `:63-65`). Subagent transcripts under `<session>/subagents/` are read in sorted order (`:95-100`).
- `codex-rollout` (`packages/tool-core/src/formats/codex-rollout.ts:178-193`, used by Codex and JoyCode): `input` excludes both cache buckets, floored at 0 (`:30`). The tier maps `priority` and `fast` to `fast`, `flex` to `flex`, anything else to `standard` (`:44`). A `token_usage_record` (Codex 0.153 and later) is one request keyed by `response_id`, counted only when the thread matches and `input + output > 0` (`:102-110`). Older `token_count` events are keyed `token_count:<total>` and skipped when the cumulative total repeats (`:111-120`). The session total is preferred over the transcript total (`:122-128`). An unsettled read polls the file tail up to 7 times at 250 ms, then re-reads the whole file if the counters moved (`:133-134`, `:185-190`, `TAIL_BYTES` `:135`).
- `pi-session` (`packages/tool-pi/src/pi-session.ts:39-67`): assistant `message` entries, `model_usage` entries, and usage-only entries such as compaction (`:21-32`). A request needs an `id`, keyed `<id>:<timestamp>` (`:50`); entries without one add tokens but no request (`:50`, `:56-58`). `cost.total` is kept only when above zero (`:59-63`).
- `agy-transcript` (`packages/tool-agy/src/agy-transcript.ts:30-57`): the session id must be a UUID, else empty (`:33`). Without `storeDir` it throws (`:35`). It reads `PLANNER_RESPONSE` steps from `<store>/brain/<id>/.system_generated/logs/transcript.jsonl` (`:39`), in each store root from `agyStoreRoots` (`:37`). A step whose `input_tokens` is a string (agy 1.4.8) includes cache reads, so cache reads are subtracted (`:13`, `:42`, `:48`). The first store with steps wins, and the reading is session-scoped with no requests (`:45-53`).
- `muse-session` (`packages/tool-muse/src/muse-session.ts:77-112`): the log is found by session id under `$XDG_DATA_HOME/muse/sessions/YYYY/MM/DD/<id>/session.jsonl`, falling back to `~/.local/share` (`:18-36`), with the variable read live (`:20`). Each `model_completed` or `automated_review_completed` event is a request, keyed by `source_run_record_id` else its `id` (`:41-59`, `:89`). Cache read is the first non-zero of the three cache fields and cache write is capped by the remaining input (`:91-93`). A log with no such events falls back to `goal_usage_attribution` rollups, with no model (`:62-69`, `:102-111`). Subagent logs are not read (`:75`).
- `opencode-db` (`packages/tool-opencode/src/opencode-db.ts:38-107`): needs `storeDir` or throws (`:42`). It runs `sqlite3 -readonly` on `<storeDir>/opencode.db` with a 30 s timeout (`:43`, `:55`, `:64`). A missing `sqlite3` logs a warning and returns empty (`:47-53`), as does a non-zero exit (`:66-70`). It reads `message` and `session_message`, and a row in both is counted once (`:55-62`, `:73`, `:91`). Role comes from the `type` column or `data.role` (`:87`). Reasoning tokens are billed as output (`:93`). A reported cost above zero is kept (`:102`).
- `codebuddy` (`packages/tool-codebuddy/src/codebuddy-tokens.ts:168-184`): a transcript not named `index.json` is the CLI JSONL (`:173`), where each `providerData` item is a request keyed by `messageId` (`:78-83`, `:86`). The IDE `index.json` path retries up to 8 times at 250 ms until usage appears, unless the source is settled (`:161-162`, `:175-183`). The IDE model comes from the message blobs in reverse order, `<conversation>/messages/<id>.json`, with `custom-local:` stripped (`:110-116`, `:143-147`). A bad index logs at debug level and reads as absent (`:153-156`). An index file is ignored when empty or over the size cap (`:131`).

### src/token-usage/model-name.ts

- `canonicalModelName(model)` (`src/token-usage/model-name.ts:8-18`) applies these steps in order:
  - trims, lowercases and drops a trailing bracket suffix such as `[1m]` (`:9`);
  - keeps the part after the last `/` (`:10`);
  - drops a region or vendor prefix from the list `us|eu|apac|au|jp|global|us-gov` (`:13`) and an `anthropic.` prefix (`:14`);
  - drops a `-v<n>` or `-v<n>:<m>` version suffix (`:15`), and an 8-digit date suffix after `-` or `@` (`:16`);
  - turns a dot between digits into a dash (`:17`), so `opus-4.1` becomes `opus-4-1`.
- The header comment (`:2-7`) says `gpt-4o-2024-05-13` keeps its date. That holds because only the `[-@]\d{8}$` form is stripped (`:16`) and the `-2024-05-13` form has no eight digits in a row.
- Caller: `src/token-usage/pricing.ts:2` and `:55`. A grep found no caller outside `src/token-usage/`.

### src/token-usage/pricing.ts

- `TokenRates`, `TieredRates` and `ModelPrice` types (`src/token-usage/pricing.ts:9-15`). Rates are USD per million tokens (`:6`). A tier applies above a prompt size (`:11-12`).
- The catalog is imported as JSON (`src/token-usage/pricing.ts:3`) and typed as `CATALOG` (`:19`).
- `PRICE_CATALOG_VERSION = CATALOG.version` (`src/token-usage/pricing.ts:22`) is stored with each catalog-priced cost (`:68`). Its value in the bundled file is `litellm-2026-10-31-b264711` (`src/token-usage/model-prices.json:2`).
- `ratesFor(price, speed, promptTokens)` (`src/token-usage/pricing.ts:30-34`) picks `fast` or `flex` rates when asked (`:31`). It then takes the last tier whose threshold the prompt is over (`:33`, `findLast` with `promptTokens > tier.tokens`).
- `priceTokens(request, aliases?)` (`src/token-usage/pricing.ts:46-70`):
  - a `reportedCostMicros` from the tool wins, rounded, with `source: 'reported'` (`:50-52`);
  - the model is mapped through `aliases` (`:54`), then looked up by lowercase name and then by `canonicalModelName` (`:55`);
  - no price returns `null` (`:57`);
  - with `combinesCalls`, the prompt size is taken as 0, so standard rates apply (`:59`);
  - the one-hour cache write uses `cacheWrite1h`, falling back to `cacheWrite` (`:60`, `:65`);
  - the cost is the sum of each token class times its rate, rounded (`:63-66`).
- Details not covered above: `PricedTokens` (`:25-28`) is `{ costMicros, source: 'reported', priceVersion: 'reported' }` or `{ costMicros, source: 'catalog', priceVersion }`, and a catalog estimate carries `PRICE_CATALOG_VERSION` (`:68`). `ratesFor` uses the standard rates when the entry has no `fast` or `flex` block for the requested speed, and any other speed value is standard (`:31`, `:59`). A `cacheCreation1h` above `cacheCreation` is capped at `cacheCreation` (`:60`). With no `cacheWrite1h` rate, a one-hour write costs the five-minute rate (`:65`). The doc comment says subscription and enterprise discounts are not applied (`:43-44`).
- Callers: `src/dashboard-collector.ts:26` (import), and `:205`, `:206` and `:250` (calls). `src/dashboard/token-costs.ts:2` imports `PRICE_CATALOG_VERSION`, used at `:122`.
- The header comment (`:21`) says the version is stored so that a later catalog change does not rewrite an old cost.

### src/token-usage/formats/copilot-shutdown.ts

- Zod schemas: `Count` (`src/token-usage/formats/copilot-shutdown.ts:7`), `Bucket` (`:8`), `TokenDetails` (`:11`), `ModelUsage` (`:14`), and `Shutdown` (`:16-24`). The `Shutdown` schema requires `type` to be the literal `session.shutdown` (`:17`). Every field is optional or falls back through `.catch`.
- `fromDetails(details)` (`src/token-usage/formats/copilot-shutdown.ts:26-34`) reads `input`, `output`, `cache_read` and `cache_write` buckets. It returns `undefined` when none of them has a count (`:30`).
- `fromUsage(usage)` (`:36-43`) subtracts the cached part from `inputTokens` (`:40`). The schema comment at `:13` says `inputTokens` includes the cached part.
- `readCopilotShutdown(record)` (`src/token-usage/formats/copilot-shutdown.ts:51-71`):
  - a record that fails the schema returns `undefined` (`:52-54`);
  - each entry of `modelMetrics` becomes one request with `key` `<id>:<model>` (`:57-61`), `combinesCalls: true` (`:60`) and `speed: 'standard'`;
  - the session totals come from `tokenDetails` (`:63`). When there are no totals it returns `{ requests }` only (`:65`);
  - totals that no model claims become one request with an empty model name and key `<id>:session` (`:67-68`), so they have no price.
- The doc comment (`:45-50`) says finding the shutdown record stays with the dashboard collector.
- Caller: `src/dashboard-collector.ts:24` (import) and `:504` (`const shutdown = readCopilotShutdown(entry)`).

### src/token-usage/model-prices.json

- Data file. Its header has `version` (`src/token-usage/model-prices.json:2`, value `litellm-2026-10-31-b264711`) and `source` (`:3`), a link to the LiteLLM `model_prices_and_context_window.json` at a fixed commit.
- The `models` object starts at `:4`. Each entry has `input`, `output`, `cacheRead` and `cacheWrite`, and some have `fast`, `flex` or `above` tiers (`:5-12` show the flat form).
- Units: rates are USD per million tokens, so tokens times rate gives micro-dollars (`src/token-usage/pricing.ts:6`). Optional keys are `cacheWrite1h` (the one-hour cache write), `above` (a list of tiers with a `tokens` threshold), `fast` and `flex` (`pricing.ts:9-15`). A whole-file count (a read-only script, not line reads) finds 1282 entries. Each has numeric, non-negative `input`, `output`, `cacheRead` and `cacheWrite` rates. The optional keys occur as `fast` 164, `flex` 94, `above` 115 (114 with one tier and one with two) and `cacheWrite1h` 46. No model key has an uppercase letter, which fits the lowercased lookup at `pricing.ts:55`.
- Lookup (`priceTokens`, `pricing.ts:46-57`): a gateway alias maps the model name first (`:54`). Then the lowercased name, then `canonicalModelName` (`:55`). An unknown model returns null (`:57`). A cost the tool reported wins over the catalog (`:50-52`).
- Rate choice (`ratesFor`, `pricing.ts:30-34`): the `fast` or `flex` rates are used when the request's speed asks for them and the entry has them (`:31`), else the standard rates. The last `above` tier whose `tokens` the prompt exceeds is then used (`:33`). The prompt is `input + cacheRead + cacheCreation` (`:59`). Totals of several calls (`combinesCalls`) use the standard rates (`:59`).
- Structure checked by a read-only node script over all 1282 entries: every entry has numeric, non-negative `input`, `output`, `cacheRead` and `cacheWrite`; no key is uppercase; no name contains a `/`, a `digit.digit` pattern or an 8-digit date suffix; 111 names carry a `-v<n>` suffix. The `above` tiers have thresholds 32000, 100000, 200000, 256000, 272000 and 512000 tokens. Of the 115 entries with `above`, 114 have one tier and one has two. 46 entries carry a `cacheWrite1h` rate, which the one-hour cache write uses (`pricing.ts:60`, `:65`). The `fast` and `flex` blocks are per entry, and a `fast` entry can lack `flex`. Read with `sed` and `grep` at `:1-14`, `:16`, `:46-47`, `:51-52`, `:58`, `:73-74`, `:153` and `:288-289`. The rates were not compared with upstream, and the catalog is not checked for staleness, as the index already notes.
- Caller: `src/token-usage/pricing.ts:3` (import) and `:19`. `PRICE_CATALOG_VERSION` (`pricing.ts:22`) stores the `version` with each cost.

## Dashboard

### src/dashboard/http.ts

- `HttpError` (`src/dashboard/http.ts:12-17`) carries a status of `400`, `403` or `409` (`:13`). Other routes map it to that HTTP status.
- `MAX_JSON_BODY_BYTES = 64 * 1024` (`src/dashboard/http.ts:19`).
- `isLocalWrite(req, port)` (`src/dashboard/http.ts:31-48`) is true only when all of these hold:
  - `Content-Type` starts with `application/json` (`:34`);
  - `Host` is `localhost:<port>` or `127.0.0.1:<port>` (`:32`, `:36`);
  - when `Origin` is sent, it parses as an `http:` URL on that same local host (`:37-44`). A missing `Origin` passes (`:39`), and an unparseable one fails (`:45-46`).
  - The comment at `:26-30` gives the reason: a JSON body forces a preflight the server never grants.
- `readJsonBody(req)` (`src/dashboard/http.ts:51-77`):
  - it reads the stream chunk by chunk and throws `HttpError(400, 'Request body too large.')` above 64 KB (`:55-60`);
  - it throws `HttpError(400, 'Request body must be JSON.')` on a parse failure (`:66-70`);
  - it throws `HttpError(400, 'Request body must be a JSON object.')` when the value is not an object (`:74`).
- Callers: `src/dashboard.ts:22` (import), `:505` (`isLocalWrite`), `:236` and `:363` (`readJsonBody`).

### src/dashboard/delivery.ts

- `NAMESPACE_TYPES = ['skills', 'knowledge', 'agents', 'learnings']` (`src/dashboard/delivery.ts:14`). `pickNamespaces(resources)` (`:20-27`) copies each type, with an empty list when it is missing.
- `Delivery` (`src/dashboard/delivery.ts:29-44`). `namespaces` is `null` when no role or project filters the scope (`:30-31`). `heldSkills` (`:41`) holds skills a workspace keeps as installed because two members deliver different copies (`:37-40`).
- `resolveDelivery(config)` (`src/dashboard/delivery.ts:51-71`):
  - it loads the team config with `loadTeamConfig` (`:52`). When the team config is missing, it returns an empty delivery (`:54`);
  - it builds the role context (`:55`), then resolves skills and rules through `resources/desired.js` (`:56-57`);
  - `namespaces` comes from the active namespaces of the role context (`:61`);
  - a skill conflict is described with `describeDeliveryConflict` (`:68`).
- `everyNamespace(manifests, delivery)` (`src/dashboard/delivery.ts:79-92`) is the union of the namespaces that each role or project declares, and the delivered skill and rule namespaces. A rule namespace is the first segment of a rule name with a `/` (`:84`).
- `diffDelivery(before, after, manifests)` (`src/dashboard/delivery.ts:104-127`):
  - an unfiltered side compares with every namespace (`:106`);
  - when a skill conflict exists after, skills are reported as neither entering nor leaving (`:110`);
  - held skills are removed from the leaving list (`:123`).
- The module reads only. Its header (`:1-6`) says it never writes.
- Callers: `src/dashboard/distribution.ts:17` imports `diffDelivery`, `pickNamespaces`, `resolveDelivery` and `Delivery`. `resolveDelivery` and `diffDelivery` have no caller outside `src/dashboard/`.

### src/dashboard/distribution.ts

- Writes are limited to `saveScopeSelection` (`src/dashboard/distribution.ts:14`, called at `:235` and `:241`). The header comment at `:2-8` says nothing here runs pull or writes the team repo.
- `assertRolesEditable(ownConfig)` (`src/dashboard/distribution.ts:25-29`) throws `HttpError(409)` when `ownConfig.roleAssignment` is set. The message names `ROLE_ASSIGNMENTS_FILE` (`:27`).
- `revisionOf(config)` (`src/dashboard/distribution.ts:50-54`) is the first 16 hex characters of a SHA-256 over the scope, data home, project root and selection. The preview returns it (`:177`, `:221`), and a save must send it back (`assertRevision`, `:160-164`). A mismatch throws `HttpError(409)` (`:161-163`).
- `readManifest(kind, load, repoPath)` (`src/dashboard/distribution.ts:65-75`) separates `ok`, `missing` and `invalid`. The parser's message goes to debug log only (`:71`). The response gives a fixed text: `manifest/<kind>.yaml cannot be read or parsed.` (`:73`).
- `manifestOrConflict` (`:81-87`) throws `HttpError(409)` for a missing or invalid manifest (`:82`, `:84`).
- `deliveryOf(config)` (`:94-102`) returns the delivery, or `{ error: UNRESOLVED }` with the fixed text at `:91` (`:99-100`).
- `assertSafeId(kind, id)` (`:113-117`) rejects an empty id, a slash or backslash, `.` and `..` with `HttpError(400)`.
- `assertKnown(kind, ids, known)` (`:119-123`) rejects an id not in the manifest with `HttpError(400)`.
- `roleChange(repoPath, body)` (`:128-143`) validates `{ primaryRole, additionalRoles }` with zod (`:107`, `:129-133`). It removes the primary role from additional roles (`:139`), and returns the manifest version (`:142`).
- `projectChange(repoPath, body)` (`:146-158`) validates `{ projects }` (`:110`, `:147-149`). An empty list is allowed.
- `readDistribution(ownConfig)` (`:169-197`) reads both manifests and the children, and returns the selection, the revision, `rolesAssigned` (`:180`), the children (`:182`), and the effective delivery (`:195`).
- `previewDistribution(ownConfig, body)` (`:203-228`) writes nothing. It builds a candidate config from the body (`:207-213`) and diffs the delivery before and after (`:214-226`). A delivery error throws `HttpError(409, UNRESOLVED)` (`:217`).
- `saveRoles(ownConfig, body)` (`:231-236`) checks the roles are editable (`:232`) and the revision (`:233`). It writes `resourceProfileVersion` from the manifest version (`:235`).
- `saveProjects(ownConfig, body)` (`:239-242`) checks the revision (`:240`) and writes the projects (`:241`).
- Callers: `src/dashboard.ts:231` and `:256` (`readDistribution`), `:242` (`previewDistribution`), `:252` and `:253` (`saveRoles`, `saveProjects`).

### src/dashboard/benchmarks.ts

- Query parsing: `QuerySchema` (`src/dashboard/benchmarks.ts:24-27`) takes `window` (a number that must be one of `BENCHMARK_WINDOWS`, `:25`) and `suite` (1 to 256 characters, `:26`).
- `parseBenchmarkQuery(params)` (`src/dashboard/benchmarks.ts:30-43`) throws `HttpError(400)` with the list of offered windows when the query does not parse (`:37`). The default window is 90 days (`:38`).
- In-memory caches, both module-level and never cleared:
  - `reads` (`src/dashboard/benchmarks.ts:46`) maps a file path to its `mtime:size` stamp and the parsed input. A file is re-read only when its stamp changes (`:77-84`). Entries for a directory's files that disappeared are deleted at the start of each read (`:71`).
  - `commits` and `diffs` (`:159-160`) cache git results by clone and revision, or by clone and commit pair. A result that is `undefined` is removed, so it is asked again (`:172`, `:193`).
- `readRecord(file, source)` (`src/dashboard/benchmarks.ts:49-62`) parses the file as a `BenchmarkRunRecordSchema` record (`:53`). It rejects a record whose run id fails `isRunId` (`:55`), and returns `undefined` on any parse error (`:59-60`).
- `readFiles(dir, files, source)` (`:68-93`) keeps unreadable files out of the result. Those files are read again next time (comment `:65-66`).
- `readLocal(config)` (`:96-101`) lists run directories under `runsDir(config)` (`:97-100`), and reads `benchmarkRecordFile` in each (`:100`). Its `source` is `local`.
- `publishedBenchmarkRuns(config, { refresh })` (`:108-113`) refreshes the reports checkout only when `refresh` is set and the repo uses a branch worktree (`:115-119`). It drops any run still pending on this machine (`:112`, `pendingBenchmarkRuns`).
- `readReported(config)` (`:122-127`) reads the `.json` files under `<reports dir>/<BENCHMARK_RECORDS_DIR>` (`:123-125`) with source `reported`.
- `withTeamCommits(config, view)` (`:202-229`) runs `git log -1` for each team revision (`:165`) and `git diff --numstat` between consecutive revisions on the same tool and model (`:180`). Both use `GIT_TIMEOUT_MS = 10_000` (`:156`). The diff excludes `benchmarks/` (`:180`), and keeps at most 40 files (`:155`, `:189`).
- `benchmarkHistory(...)` (`:235-245`) is the page answer. `benchmarkRuns` (`:248-257`) takes local records, then adds reported ones whose run id is not already local (`:254-256`).
- `roleArmsOf(runs, window)` (`:260-272`) lists each suite arm that ran with a role in the window, newest run first (`:263`).
- Callers: `src/dashboard.ts:476-479` (`parseBenchmarkQuery`, `benchmarkHistory`), `src/benchmark/report.ts:112-114` (`publishedBenchmarkRuns`), `src/benchmark/start.ts:113-115` (`benchmarkRuns`).

### src/dashboard/judging-health.ts

- `DAYS = 7` (`src/dashboard/judging-health.ts:15`), `MISSING_LIMIT = 25` (`:19`).
- `judgingHealth(config, now)` (`src/dashboard/judging-health.ts:116-131`) reads, in parallel: local labels (`LabelStore.local`, `:120`), the run judging state (`RunJudging.of`, `:121`), the scope scoring settings (`scopeScoring`, `:122`), and the launches per local day (`Marks.launchesToday`, `:123`).
- The daily limit is set only when `scoring.ok` is true (`:128`).
- `weekOf(labels, since)` (`:50-66`) counts labels from the last seven days (`:53`). A label from the `workflow` source takes its `decidedBy` (`:47`), and a human judge counts as `hand` (`:45`). Judge tokens are summed only for model judges (`:59-62`).
- `unlabelledOfRuns` (`:92-114`) skips `not_sampled` scorers (`:104`) and counts the failed ones by code (`:102`).
- `missingLabel` (`:82-89`) parses the pass key as `step#pass` (`:83-84`).
- `lastDays(now)` (`:71-79`) gives noon of each of the last seven local days.
- Callers: `src/dashboard.ts:333-340` (`judgingHealth`).

### src/dashboard/member-settings.ts

- `MemberSettingsPanel` (`src/dashboard/member-settings.ts:12-14`) is `configured: false`, or the scope (`workspace`, `self` or `user`), the home directory, the machine config file path, the rows and the unread keys.
- `readMemberSettingsPanel(config)` (`src/dashboard/member-settings.ts:16-28`) loads the team config (`:17`), then reads the report and the unread keys in parallel (`:18`, `machineUnreadKeys` from `../member-settings-report.js`, `:7`).
- The scope is `user` when `config.scope` is `user` (`:22`), `self` in self mode (`:22`), else `workspace`.
- The home directory comes from `getUserHome()` (`:23`), and the machine file from `getUserConfigPath()` (`:24`).
- The module returns no values. It only names the file and the setting rows, as its header says (`:1-5`).
- Callers: `src/dashboard.ts:651-652` (`readMemberSettingsPanel`).

### src/dashboard/session-sharing.ts

- `SessionSharing` (`src/dashboard/session-sharing.ts:25-49`) is `configured: false`, or the run mode, the archive target (`teamai-reports` or `none`), the publish policies, the scoring state, problems, unread tools, the captured counts, the finish window, the step sessions waiting to archive, the pending labels, and `next`.
- `capturedHere(config, { now, idleMs }, publish)` (`src/dashboard/session-sharing.ts:58-100`) groups captured sessions by run mode, with an attended default (`:68`):
  - a session already recorded counts as archived and is skipped (`:70-73`);
  - a session whose file is gone is skipped (`:75`);
  - a finished session waits to be archived when that mode's publish policy is `auto` (`:77-79`), else it counts as finished;
  - otherwise an attended session is active (`:85`), and an unattended one is finished when drained, else waiting for a drain (`:88-89`).
- `stepsWaitingToArchive(config, publish)` (`:103-108`) counts only modes whose policy is `auto` (`:104`).
- `nextSteps(read, platform)` (`src/dashboard/session-sharing.ts:115-135`) decides the command per mode. On Windows it prefixes `$env:<RUN_MODE_ENV>` (`:130`), and it sets the variable on later commands once one is set (`:132`). Pending labels alone use this machine's mode (`:129`).
- `readSessionSharing(config, { env, platform, now })` (`:138-176`) reads scoring (`scopeScoring`, `:143`), the finish window (`:144`), the policies (`:147`), the sessions (`:149-154`), and the unpublished labels (`LabelStore.unpublished`, `:153`). The archive is `teamai-reports` when `sessionArchiveRoot(config)` is set (`:158`).
- The header (`:2-4`) says it returns policy names, setting names and counts only. The module does not read transcript bodies, as the fields it returns show.
- Callers: `src/dashboard.ts:631-634` (`readSessionSharing`).

### src/dashboard/token-costs.ts

- Constants: `DAY_MS = 86_400_000` (`src/dashboard/token-costs.ts:5`) and `TOP_SESSIONS = 10` (`:6`).
- `TokenCostSummary` (`src/dashboard/token-costs.ts:11-26`) is the `/api/tokens` answer. Its field `catalogVersion` is `PRICE_CATALOG_VERSION` (`:17`, `:122`).
- `summarizeTokenCosts(records, { days, now, scope })` (`src/dashboard/token-costs.ts:62-134`):
  - the window is `days` UTC days ending today (`:66-69`);
  - `previous` is the window before it (`:68`, `:87-91`). It is `null` when `days × 2` is above `REQUEST_LOG_RETENTION_DAYS` (`:124`), a constant imported from `../dashboard-collector.js` (`:1`);
  - a record is kept when its data home matches the scope, or, when the record has no data home key, when its session id is in the scope's session set (`:82-84`);
  - the totals count `reportedCostMicros` only for records whose cost source is `reported` (`:97`), and `cacheSavingsMicros` for priced records (`:99`);
  - a record with no tool is grouped as `unknown` (`:94`).
- The function reads no files. Its input is `LocalRequestRecord[]`.
- Callers: `src/dashboard.ts:24` (import) and `:617` (`summarizeTokenCosts`).

### src/dashboard/workspaces.ts

- Imports: `checkoutForRepoAnchor`, `resolveAnchors` from `../utils/git.js` (`src/dashboard/workspaces.ts:8`), `readConfigFrom` and `loadLocalConfigForScope` (`:9`), `projectCheckouts` from `../pull.js` (`:10`), and `dataHomeKey` from `../dashboard-collector.js` (`:11`).
- Reads under `<home>/.teamai/projects/<name>/anchor` (`src/dashboard/workspaces.ts:98-106`). An absolute path in the anchor file is added as a project (`:105`).
- Reads each data home's `config.yaml` through `configAt` (`:25-28`), which returns `null` on a parse error (`:26-27`).
- `dashboardWorkspaces(events)` (`src/dashboard/workspaces.ts:63-135`):
  - the user scope is loaded with `dryRun: true` (`:68`), so it does not adopt anything;
  - `add(anchor, dataHome, recordedRoot?)` (`:72-96`) skips an anchor already seen (`:73`), and requires the checkout root to be a directory (`:79-81`). It then reads the config (`:86`) and records the workspace (`:94-95`). The workspace id is the first 24 hex characters of a SHA-256 of the anchor (`:94`);
  - it also adds anchors from the events' `projectAnchor` (`:111-113`), and from git for the current directory and each unnamed event's cwd (`:117-123`), via `resolveAnchors` (`:118`);
  - an `unassigned` workspace is appended only when an event with a cwd is owned by no project (`:130-132`).
- `ownerOf(event, projects)` (`src/dashboard/workspaces.ts:37-60`): a `projectAnchor` match wins (`:38-40`). Without a cwd, the `dataHomeKey` is the only match (`:43-51`). Otherwise the project whose root holds the cwd, with the longest root winning (`:53-59`).
- `sessionOwners(events, workspaces)` (`:138-151`): the first event fixes a session's owner (`:146`). A later event with an owner overrides it (`:147`).
- `workspaceEvents` (`:153-157`) and `ownSessionEvents` (`:164-169`). The second gives a user scope every session no project owns (`:166`).
- Callers: `src/dashboard.ts:2` (import), `:73` (`dashboardWorkspaces`), `:84` and `:112` (`workspaceEvents`), `:403` (`ownSessionEvents`); `src/session-flow/session-cmd.ts:50` and `:113` (`dashboardWorkspaces`).

### src/dashboard/resources.ts

- `FrontmatterDescriptionSchema` (`src/dashboard/resources.ts:21`) reads the `description` field of a rule's frontmatter. A wrong type reads as absent (`.catch(undefined)`).
- `DashboardRule` (`src/dashboard/resources.ts:23-35`). `undeliveredReason` is `namespace`, `tags`, `replaced` or unset (`:34`).
- `ruleDescription(sourcePath)` (`src/dashboard/resources.ts:38-52`) reads the rule file with `readFileSafe` (`:39`) and parses frontmatter with `gray-matter` (`:44`). Damaged frontmatter returns `null` (`:48-51`).
- `collectRulesInventory(teamConfig, localConfig, roleContext)` (`src/dashboard/resources.ts:58-125`):
  - it lists the team's rule items through the rules handler (`:63`). An empty list returns `[]` (`:65`);
  - it takes delivered rules from `resolveDesiredRules` (`:66-67`), and marks a root rule as `replaced` when a namespaced rule or override stands for it (`:71-74`);
  - for each channel (each member of a workspace with children, or the scope itself, `:80-84`) it computes the namespace and tag filters (`:92-100`);
  - the reason is `replaced`, then `namespace`, then `tags`, else `replaced` (`:109-113`);
  - the result is sorted by name (`:124`).
- Reads: the rules directory listing through `listDirs` (`:90`), the tag catalog through `loadTagsConfig` (`:86`).
- Callers: `src/dashboard.ts:689` (`collectRulesInventory`), and `src/dashboard/layered-resources.ts:37` (import, used at `:584`). The `FrontmatterDescriptionSchema` export is also imported by `src/dashboard/resources-skills.ts:17`.

### src/dashboard/resources-skills.ts

- `DashboardSkill` (`src/dashboard/resources-skills.ts:24-52`) and `SkillsInventory` (`:96-105`). `undeliveredReason` takes `namespace`, `tags`, `replaced`, `shadowed`, `excluded` or unset (`:45`).
- `skillDescription(sourcePath)` reads `SKILL.md` through `TeamSkillSource.skillMd` (`src/dashboard/resources-skills.ts:55-69`). Damaged frontmatter returns `null` (`:65-67`).
- `skillContributors(sourcePath)` reads the `CONTRIBUTORS` file (`:72-78`): one non-empty trimmed line per name. A missing file returns `[]` (`:75`).
- `withSkillMdLocal(items)` (`:87-93`) keeps only items whose `sourcePath` exists (`pathExists`, `:90`).
- `collectSkillsInventory(teamConfig, localConfig, roleContext)` (`src/dashboard/resources-skills.ts:111-185`):
  - it resolves the desired skills (`:116`). On a conflict it still lists the whole repo, through the handler's `scanTeamForPull` (`:121-123`), and `skillConflict` is set (`:184`);
  - delivery is keyed by `relativePath` (`:128`);
  - the reason is `shadowed` (`:159`), `replaced` (`:160`), `tags` when the skill is catalogued (`:161`), `namespace` when a role context exists (`:162`), else `tags` (`:163`);
  - `excludedSkills` from the scope's config (`:135`) produces `excluded` (`:155`);
  - the result is sorted by name (`:184`).
- `installedAgentsFor(teamConfig, localConfig, skillName)` (`:188-205`) checks each tool's writable skills directory (`locate` and `writable`, `:197`) for a directory named like the skill (`:201`).
- `skillDetail(...)` (`:214-227`) picks an entry by name, and by `sourcePath` when given (`:224`). Without a source path it prefers a delivered copy (`:226`).
- `setSkillExclusion(teamConfig, localConfig, name, excluded, roleContext)` (`:240-266`) serializes writes per scope and project root through the `exclusionQueues` map (`:251-268`). The map is module-level and never cleared.
- `setSkillExclusionSerialized` (`:270-321`):
  - it reloads the config from disk (`:279`, `reloadLocalConfig`, `:324-332`);
  - an unknown skill name returns `{ ok: false, error: 'unknown_skill' }` (`:282-284`);
  - it writes the exclude list through `saveLocalConfigForScope` for a project scope (`:299-300`) or `saveLocalConfig` otherwise (`:302`). An empty list is stored as `undefined` (`:293`);
  - it clears `lastPullRev` in the scope state (`:308-310`), so the next pull does a full sync. A failure there is ignored (`:311-313`).
- Callers: `src/dashboard.ts:775-783` (`collectSkillsInventory`), `:814-822` (`skillDetail`), `:870-886` (`setSkillExclusion`). `src/dashboard/layered-resources.ts` does not import this file.

### src/dashboard/improvement.ts

- Constants: `WINDOW_DAYS = 30` (`src/dashboard/improvement.ts:15`), `HISTORY_DAYS = 180` (`:16`), `LIST_LIMIT = 200` (`:17`). `NOT_SKILLS` (`:20`) lists path segments the usage tracker may record as skill names.
- `readStats(statsDir)` (`src/dashboard/improvement.ts:110-126`) reads each `*.yaml` file in the stats directory (`:117`), validates it with `StatsFileSchema` (`:119`), and skips a failing file (`:121-122`). A missing directory returns `[]` (`:113`).
- `StatsObjectSchema` (`:62-70`) reads a member's `username`, `updatedAt`, `skills`, `interventions` and `daily`. Wrong types become absent. A YAML list is accepted as a file with no stats (`:75`).
- `docAdoption(votesDir)` (`:83-94`) uses `aggregateConfidenceFactors` and `adoptionRatio` from `../maintenance/confidence.js` (`:9`, `:84`, `:89`). It keeps docs with recalled sessions or upvotes, and caps the list at 200 (`:93`).
- `overriddenScorers(scope)` (`:97-102`) calls `defaultScorerRubric` for each default scorer name (`:99`, `DefaultScorers.NAMES`). It returns those flagged `overridden`. A call without a scope returns `[]` (`:98`).
- `buildImprovement(paths, maintenance, silent)` (`src/dashboard/improvement.ts:138-249`):
  - the window ends at the newest day with activity across members, not at now (`:148`, `:153`);
  - it builds 180 daily points (`:160-163`), sums `sessionsEnded`, `sessionsSucceeded`, `sessionsCorrected`, `promptTurns`, `durationMs`, `costMicros`, `pricedRequests`, `cacheReadTokens` and `cacheEligibleInputTokens` per day (`:171-187`);
  - friction totals come from `interventions` (`:189-195`);
  - skill usage counts a skill only when its `lastUsed` falls in the 30-day window (`:197-207`) and its name is not in `NOT_SKILLS` or a path (`:200`);
  - team skills are read through `readTeamSkills` (`:210`, `:129-131`). The `outside` list holds names not in the repo, not built-in, and used by at least two users (`:239`);
  - the built-in names come from `cli-skill-names.js` (`:7`, `:227`).
- Callers: `src/viz.ts:682-684` (`buildImprovement`). `src/dashboard.ts` does not call it.

### src/dashboard/workflow-runs.ts

- `RUN_LIMIT = 50` (`src/dashboard/workflow-runs.ts:46`), the newest runs each source lists.
- `RecordSchema` (`src/dashboard/workflow-runs.ts:81-102`) reads run records with the fields the page needs. `WebUrlSchema` (`:62-70`) lets only `https:` and `http:` URLs become links.
- `OPTIONAL_ROW_FIELDS` (`:218-220`) lists fields a row leaves out when undefined. `rowOf(record)` (`:223-248`) builds the row.
- `tokenTotal(steps)` (`:201-205`) sums input and output tokens over passes that reported them, and returns `undefined` when none did.
- `learningsOf(steps)` (`:207-215`) collects learning ids from step outcomes.
- `localRecord(run)` (`:309-316`) builds the record a run will publish, through `buildEndRecord` (`:310`). A running run drops `endedAt` and `durationMs` (`:313`).
- `listedRuns(config)` (`:355-361`) excludes private workflows (`:357`). It returns every running run, then settled runs up to 50 in total (`:360`).
- `listLocalRuns(config)` (`:364-369`) adds record states (`runRecordStates`, `:366`) and standings (`:366`).
- `standings(config, runs)` (`:337-344`) asks `PublishedRuns.standing` only for running runs (`:338`).
- `listReportedRuns(config)` (`:389-400`) refreshes the reports checkout through `readableReportsWorktree` when the repo uses a branch worktree (`:390-393`). It reads `<reports>/<RECORDS_DIR>/*.json` (`:395-397`). Unreadable records are skipped (`:375-383`).
- `listHandoffs(config)` (`:409-413`) calls `PublishedRuns.list` with a fixed taker `PERSON` (`:403`, `local` driver, `hasPerson: true`).
- `benchmarkOf(file)` (`:419-427`) turns a benchmark record into table cells (`benchmarkCells`, `:423`).
- `localRunDetail(config, runId)` (`:498-517`) returns `undefined` for a `missing` or `corrupt` run (`:501`). It reads held steps only for a running run this machine drives (`:514`).
- `workflowRunDetail(config, source, runId)` (`:561-590`): a `local` source goes to `localRunDetail`. A `reported` source reads `<reports>/<RECORDS_DIR>/<runId>.json` (`:572`). The reports checkout is checked with `dryRun: true` (`:569`), so it is not refreshed here.
- `withRuntimes(config, run, steps)` (`:528-558`) adds the step runtime and any login wait, read from the attempt directory (`:542`).
- `answerFromDashboard(config, body)` (`:608-619`):
  - `AnswerSchema` requires `run`, `step`, `pass` (a positive integer) and `choice` (`:592-598`). A bad body throws `HttpError(400)` (`:611`);
  - the answer is recorded with channel `dashboard` (`:613`) through `respondToHitl` (`:614`);
  - an engine refusal in `STALE_CODES` (`stale_response`, `repeated_response`, `not_waiting`, `run_settled`, `:601`) throws `HttpError(409)`, and any other refusal `HttpError(400)` (`:616`).
- Callers: `src/dashboard.ts:333-363` (`listLocalRuns`, `listHandoffs`, `workflowRunDetail`, `answerFromDashboard`), and `src/dashboard/self-improvement.ts:31` (`listLocalRuns`, `listReportedRuns`), `src/dashboard/judging-health.ts:13` (`listedRuns`).

### src/dashboard/scorers.ts

- `QuerySchema` (`src/dashboard/scorers.ts:34-42`) validates `window`, `scorer`, `cohort`, `groupBy`, `commit` (4 to 64 hex digits, `:39`), `group` and `failing` (`:41`).
- `parseScorerQuery(params)` (`src/dashboard/scorers.ts:45-78`) throws `HttpError(400)` on a bad value (`:52-54`). The default window is 30 days (`:58`).
- `publishedRecord(config, runId)` (`src/dashboard/scorers.ts:93-101`) reads `<reports>/<RECORDS_DIR>/<runId>.json` (`:95`).
- `runAgents(config, runId, { isLocal, team })` (`:107-126`) prefers the local run file (`readRun`, `:116`) and falls back to the published record (`:125`). It records whether the run was isolated (`:117`, `:122`), and a run with `isolated: true` is excluded from `readScorerLabels` (`:409`).
- `archivedNames(config)` (`:132-141`) reads session names from `SyncManager(dir).listAllSessions()` for the archive root, and the team clone too unless self mode (`:137`).
- `teamReadsCache` (`src/dashboard/scorers.ts:157`) is module-level. An entry is kept only while the reports and team clone heads are unchanged (`:186-196`). It is dropped on error (`:201`). Entries are never evicted for other directories.
- `headOf(dir)` (`:160-165`) runs `git rev-parse --verify HEAD` with a 10-second timeout (`:162`).
- `committedRubrics` (`:207`) caches per commit, scorer and source hash (`:285-297`). An unanswered lookup is removed so it is asked again (`:297`).
- `committedRubric(config, { scorer, sourceHash, teamRevision })` (`:214-259`) lists `scorers/` at the commit with `git ls-tree` (`:215`), then reads the matching file or folder with `git show` (`:223`). It returns the values of the rubric whose source hash matches (`:252-255`).
- `rubricLabelsOf(config, labels)` (`:266-303`) reads cached scorers first (`:267-268`). For a hand-labelled rubric it runs `committedRubric` in batches of 8 (`SPLIT_GIT_BATCH`, `:330`, `:282`).
- `sidesOf(config, commit, revisions)` (`:333-347`) runs `git merge-base --is-ancestor` for each revision (`:339`), in batches of 8 (`:337`). `saidYes` and `gitAnswer` classify the answer.
- `reminderInput(...)` (`:353-370`) reads the friction reminder decisions (`readReminderDecisions`, `:361`) for the member's sessions in the window, capped at `REMINDER_RECORD_DAYS` (`:354`).
- `readScorerLabels(config, { refresh })` (`:377-421`):
  - it refreshes the reports checkout when the repo uses a branch worktree (`:378-381`), with `dryRun: !refresh`;
  - it merges local labels (author `config.username`, or `unknown`, `:386`) and published labels (author = member, `:387`);
  - a session label takes its archived session name (`:396-402`); a workflow label takes its run agent (`:411`).
- `scorerResults({ config, query, now, events, refresh })` (`:427-453`) builds the Scorers page view. A `commit` in the query resolves through `resolveCommit` (`:317-327`), which throws `HttpError(400)` when the clone does not hold it (`:323`).
- Callers: `src/dashboard.ts:399-404` (`parseScorerQuery`, `scorerResults`). `src/digest-failures.ts:8` and `:30` (`readScorerLabels`, `rubricLabelsOf`). `src/dashboard/self-improvement.ts:30` imports `readScorerLabels`, `rubricLabelsOf` and `sidesOf`.

### src/dashboard/self-improvement.ts

- The file header (`src/dashboard/self-improvement.ts:1-12`) lists the loop: labels, queue, proposal, review, proof, landed, impact.
- Constants: `RUN_LIMIT = 10` (`src/dashboard/self-improvement.ts:122`), `CHANGE_DAYS = 180` (`:125`), `LOOKUP_TIMEOUT_MS = 15_000` (`:196`), `PROPOSAL_REFS` (`:193`, `refs/remotes/origin/<prefix>`).
- `histories` (`src/dashboard/self-improvement.ts:199`) is module-level. It keeps the last list of requests for each host, repository and branch (`:212`, `:217`). It is never cleared.
- `teamGit(config, args)` (`:128-132`) runs `git` in the team clone with a 20-second timeout (`:129`). A failure returns `undefined`.
- `landedChanges(config, { since, scorersOf, proposalOf })` (`:146-190`) reads first-parent history since 180 days ago (`:153`). It takes each added task file, matches its source to a failing scorer (`:170`), and picks the scorer the commit names, else the one most tasks failed (`:179`).
- `proposedChanges(config, { refresh })` (`:238-278`) fetches `teamai/self-improvement/*` branches when `refresh` is set (`:239`). It skips a proposal the default branch already holds (`:249`).
- `historiesOf(config, { scorers, target, refresh })` (`:205-226`) asks the host through `providerForRemote` (`:206`) and `origin.pullRequests.history` (`:215`, timeout 15 s). It returns `undefined` unless every scorer is answered (`:225`).
- `proofOf(runs, { revisions, tasks })` (`:288-311`) finds the newest benchmark run whose pulled arm has one of the revisions and that holds each added task (`:291-294`).
- `impactOf(config, ...)` (`:314-322`) computes the scorer's pass rate on each side of the commit (`sidesOf`, `:315`; `ScorerResults.of`, `:316`).
- `ciJobs(config)` (`:328-341`) reads `.github/workflows/*.yml` and `.gitlab-ci.yml` (`:333-336`) and finds the first file that matches `self-improvement run` and `benchmark run` (`:337-338`).
- `setupOf(config, workflow)` (`:343-356`) reads the workflow source (`default`, `team` or `missing`, `:347`) and the cached suites (`:344`).
- `loopRuns(config)` (`:359-371`) lists local and published runs of `SelfImprovement.WORKFLOW` (`:364`), newest 10 (`:366`).
- `selfImprovementView({ config, now, refresh })` (`src/dashboard/self-improvement.ts:390-492`):
  - it reads the digest (`DigestFailures.read`, `:391`) and labels (`:391`);
  - it asks the host for each scorer's requests (`:417`);
  - the change list is the proposed changes, then landed changes, then closed requests (`:483-487`), newest first;
  - `isReady` comes from `SelfImprovement.wouldImprove` (`:458`), which reads the workflow definition (`:458`).
- Callers: `src/dashboard.ts:443-445` (`selfImprovementView`). `src/dashboard/improvement.ts` does not import it. `SelfImprovement.pick` and `SelfImprovement.wouldImprove` are defined in `src/self-improvement.ts:80` and `:48` and used there (`:237`); the dashboard calls them through the `SelfImprovement` object (`src/dashboard/self-improvement.ts:446`, `:458`).

### src/dashboard/layered-resources.ts

- `LayeredResourceType` (`src/dashboard/layered-resources.ts:40`) is `workflows`, `hooks`, `mcp`, `benchmarks` or `rules`.
- `ResourceLayer`, `ResourcePlace`, `ResourceState`, `ResourceFolder`, `LayeredResource`, `LayeredResourceList`, `DefaultHookResource` and `LayeredResources` are the response types (`:43-136`).
- `inheritedFolderFiles(full, teamaiFull, marker)` (`src/dashboard/layered-resources.ts:151-164`) merges team and teamai files through `InheritedFolders.merge` (`:155`). It returns the teamai version from `getCurrentVersion` (`:162`).
- `folderFiles(full)` (`:167-172`) lists path, size and executable bit through `FolderFiles.read` (`:168`). It never returns file content.
- `activeNamespaces(config, 'workflows')` (`:175-183`) returns `legacy` when no manifest exists (`:179`), and `[]` when resolution throws (`:181`).
- `workflowList(config, sync)` (`:199-252`) surveys the workflow resolutions (`Resources.survey`, `:202`). It maps each definition to `in-force`, `replaced`, `inactive`, `conflict`, `refused`, `blocked` or `invalid` (`:207-233`). Its `fallback` is `kept`, `default` or `none` (`:230`).
- `workflowFolder(config, full, teamaiFull)` (`:258-275`) sets `limit` to `WorkflowFolder.MAX_BYTES` (`:269`). A pinned run copy is shown as `by: 'run'` (`:265`, `:270`).
- `HOOKS` (`src/dashboard/layered-resources.ts:296-306`) and `MCP` (`:308-322`) are the two entry types. Each has its own refusal check: `teamScriptRefusal` for hooks (`:304`) and `teamMcpRefusal` for MCP (`:320`). MCP still delivers a refused folder (`deliversRefused: true`, `:321`).
- `failurePaths(failure)` (`:325-337`) maps an entry failure to the paths it names.
- `entryList(config, teamConfig, spec)` (`src/dashboard/layered-resources.ts:344-462`) is shared by hooks and MCP. A failure in the resolution marks every definition `blocked` (`:385`), which keeps the installed copy. Per-definition states come from the resolver's notices (`:405-423`).
- `suiteList(config, sync)` (`:469-528`) lists suite folders through `suiteDirectories` (`:475`). A namespace suite with the same name as a root suite replaces it (`:510`).
- `recallResources(config, teamConfig)` (`:544-574`) handles the recall rule. `off` applies when `isRecallEnabled` is false (`:546`, `:558`).
- `ruleList(config, teamConfig)` (`:580-629`) lists rule folders. Each rule's `reads` lists the path each tool reads (`:600-604`), through `folderReachOf` (`:602`).
- `defaultHookList(config, language)` (`:632-651`) compares teamai's default hooks with the team's replacements through `DefaultFolders.compare` (`:639`, `:642`, `:649`).
- `collectLayeredResources(config, teamConfig)` (`:654-667`) runs `syncTeamDefinitions(config, { dryRun: true })` (`:660`), with logging silenced (`:657`, `:665`). It writes nothing (header `:653`).
- Callers: `src/dashboard.ts:712-721`. `src/dashboard/layered-resources.ts` imports `collectRulesInventory` from `./resources.js` (`:37`).

### src/dashboard/client.ts

- `dashboardClient` (`src/dashboard/client.ts:17`) is one script string, a closure that embeds every `*-view.ts` and `*-client.ts` file. It is inlined by `src/dashboard-html.ts:1` and `:14`.
- Browser storage, all wrapped in `try`/`catch`:
  - `read(key, fallback)` (`src/dashboard/client.ts:21`) and `save(key, value)` (`:22`) wrap `localStorage`;
  - keys: `teamai-dashboard-language` (`:23`, `:537`), `teamai-dashboard-theme` (`:539`, `:542`), `teamai-dashboard-workspace` (`:571`).
- Helpers: `json(url)` (`:480`) runs `fetch` with a 15-second timeout and throws `HTTP <status>` on a non-OK response. `postJson(route, body)` (`:488`) posts JSON the same way and reads `data.error` on failure. `toggleSkillExclude` posts to `/api/resources/skills/exclusions` (`:496`).
- `api(route)` (`:46`) adds `?workspace=<id>`. `apiQuery(route, params)` (`:47`) does the same with `URLSearchParams`.
- GET endpoints the client loads:
  - `/api/trends` (`:481`), `/api/outcomes` (`:482`), `/api/context` (`:483`), `/api/session-sharing` (`:484`), `/api/member-settings` (`:485`), `/api/resources/layered` (`:486`), `/api/resources/rules` (`:487`), `/api/distribution` (`:489`), `/api/workflows` (`:490`), `/api/resources/skills` (`:491`), `/api/sessions` (`:518`, `:600`), `/api/workspaces` (`:591`).
- POST endpoints: `/api/distribution/preview` (`:240`), `/api/distribution/roles` (`:241`), `/api/distribution/projects` (`:243`), `/api/workflows/run` (`:326`), `/api/workflows/respond` (`:333`), `/api/resources/skills/exclusions` (`:496`).
- Polling: trends and outcomes every 30 s (`:592`), session sharing every 30 s (`:593`), member settings every 30 s (`:594`), and workflow runs every 5 s while that page is open (`:596`). Sessions reconcile every 15 s (`:598-601`).
- The Workflow Runs page's helper `workflowRuns()` is defined in the same closure at `src/dashboard/client.ts:278`.
- Callers: `src/dashboard-html.ts:1` (`dashboardClient`).

### src/dashboard/benchmarks-client.ts

- `benchmarksClient` (`src/dashboard/benchmarks-client.ts:12`) is the Benchmarks page script, embedded at `src/dashboard/client.ts:1` and `:354`.
- It fetches `/api/scorers` for the production view (`src/dashboard/benchmarks-client.ts:92`, 30-second timeout) and `/api/benchmarks` (`:463`, 30-second timeout).
- Storage: `teamai-dashboard-benchmark-view` (`:14`, `:472`, `:489`) and `teamai-dashboard-benchmark-window` (`:18`, `:479`), through `read` and `save` from `client.ts`.
- Charts use `chartWidth` from `chart-fit-view.ts` (per the header, `:4`).
- Callers: `src/dashboard/client.ts:354`.

### src/dashboard/scorers-client.ts

- `scorersClient` (`src/dashboard/scorers-client.ts:36`) is the Scorers page script, embedded at `src/dashboard/client.ts:352`.
- It fetches `/api/benchmarks` for arm data (`src/dashboard/scorers-client.ts:93`, 30-second timeout) and `/api/scorers` for the page (`:231`, 30-second timeout).
- Storage: `teamai-dashboard-scorer-window` (`:43`, `:251`) and `teamai-dashboard-scorer-group` (`:43`, `:262`).
- Callers: `src/dashboard/client.ts:352`.

### src/dashboard/self-improvement-client.ts

- `selfImprovementClient` (`src/dashboard/self-improvement-client.ts:7`) is the Self-improvement page script, embedded at `src/dashboard/client.ts:353`.
- It fetches `/api/self-improvement` (`src/dashboard/self-improvement-client.ts:145`) with a 60-second timeout.
- Storage: `teamai-dashboard-loop-filter` (`:9`, `:155`), filter values `all`, `proposed`, `landed`, `closed`.
- Callers: `src/dashboard/client.ts:353`.

### src/dashboard/improvement-client.ts

- `improvementClient` (`src/dashboard/improvement-client.ts:6`) is the Improvement page script, embedded at `src/dashboard/client.ts:355`. Its data comes from `kb.improvement`, which `/api/context` answers (header `:4`).
- Storage: `teamai-dashboard-improvement-range` (`:7`, values 7, 30 or 90, default 30; saved at `:121`) and `teamai-dashboard-improvement-tab` (read with default `prune` at `:102`; saved at `:122`).
- Callers: `src/dashboard/client.ts:355`.

### src/dashboard/tokens-view.ts

- `tokensView` (`src/dashboard/tokens-view.ts:7`) renders the Tokens & cost page from `/api/tokens` with `days` 7, 30 or 90 (`src/dashboard/tokens-view.ts:15`, default `tokenDays = 7` at `:8`).
- Refetch rules: `sessionsChanged` (`:12`) refetches on a live update, in the page or the next time it is shown.
- The estimate note shows `catalogVersion` (`:72`), which comes from `PRICE_CATALOG_VERSION`.
- Callers: `src/dashboard/client.ts:14` and `:79`.

### src/dashboard/judging-view.ts

- `judgingView` (`src/dashboard/judging-view.ts:42`) embeds the English explanation texts for judge failure codes (`FAILED`, `:6-13`), scorer states (`STATE`, `:16-24`), and states that have a meaning line (`MEANS`, `:27-31`), each as JSON in the output (`:43`).
- `RESCORED` (`:34`) lists the states a person can act on with a named rescore (`lapsed`, `failed`, `not_sampled`, `expired`).
- `judgingHealthPanel(h)` (`:75-92`) renders `JudgingHealth` from `src/dashboard/judging-health.ts`.
- Callers: `src/dashboard/client.ts:9` and `:273`. `src/dashboard/run-steps-view.ts:16` names it as a dependency.

### src/dashboard/session-sharing-view.ts

- `sessionSharingView` (`src/dashboard/session-sharing-view.ts:5`) renders `/api/session-sharing` (`sessionSharingPanel`, `:52-58`).
- It maps run modes and states to English strings (`:6-13`, `:14-15`).
- Callers: `src/dashboard/client.ts:12` and `:78`. Data comes from `src/dashboard/session-sharing.ts`.

### src/dashboard/member-settings-view.ts

- `memberSettingsView` (`src/dashboard/member-settings-view.ts:5`) renders `/api/member-settings` (`memberSettingsPanel`, `:17-27`).
- Callers: `src/dashboard/client.ts:13` and `:80`.

### src/dashboard/handoff-view.ts

- `handoffView` (`src/dashboard/handoff-view.ts:9`) renders the Handed-off runs panel (`handoffPanel`, `:43-47`) from `/api/workflows`.
- `command(text)` (`:17`) builds a copyable command. The panel shows `teamai workflow resume --next`, `--claim` and `teamai workflow publish` as text (`:36-40`, `:45`).
- Callers: `src/dashboard/client.ts:5` and `:270`.

### src/dashboard/run-steps-view.ts

- `runStepsView` (`src/dashboard/run-steps-view.ts:22`) renders the Steps table of a run (`runStepsTable`, `:50-54`). It uses `HARNESS_CHANGED` labels (`:4-10`) and each pass's harness, runtime, login wait and judging.
- Callers: `src/dashboard/client.ts:10` and `:274`.

### src/dashboard/run-branches-view.ts

- `runBranchesView` (`src/dashboard/run-branches-view.ts:17`) renders the Branches section (`runBranchesHtml`, `:21-35`). `KEPT_BECAUSE` (`:4-9`) maps the four keep reasons to English labels.
- Callers: `src/dashboard/client.ts:11` and `:275`.

### src/dashboard/agent-harness-view.ts

- `agentHarnessView` (`src/dashboard/agent-harness-view.ts:10`) renders an `AgentHarness` as one line (`agentHarness`, `:22-26`). It shows the team revision cut to 7 characters (`:24`) and the full revision on hover (`:25`).
- Callers: `src/dashboard/client.ts:7` and `:272`.

### src/dashboard/chart-fit-view.ts

- `chartFitView` (`src/dashboard/chart-fit-view.ts:8`) keeps a per-chart width in `chartWidths` (`:9`). `fitCharts()` (`:11-16`) re-renders the page when a chart drawn at another width differs by more than 2 px (`:13`).
- Callers: `src/dashboard/client.ts:8` and `:351`.

### src/dashboard/layered-resources-view.ts

- `layeredResourcesView` (`src/dashboard/layered-resources-view.ts:9`) renders `/api/resources/layered` (`layeredResourcesPanel`, `:106`), and the Overview notice (`layeredResourcesNotice`, `:20`).
- Callers: `src/dashboard/client.ts:6` and `:271`.

### src/dashboard/shell.ts

- `dashboardShell` (`src/dashboard/shell.ts:1`) is the static markup for the sidebar and header. It is one template string and has no logic (3 lines).
- Callers: `src/dashboard-html.ts:3` and `:12`.

### src/dashboard/styles.ts

- `dashboardStyles` (`src/dashboard/styles.ts:2`) is one template string of CSS, which starts at `:2`.
- The dark tokens are declared on `:root` at `:3`, with `color-scheme: dark`. The light tokens are the `:root[data-theme="light"]` override at `:8`. The same line `:3` holds the breakpoints: 1500 px widens the padding of `main`, 1100 px narrows the sidebar and makes `.two` one column, and 760 px turns the sidebar into a top bar, makes `.cards` and `.board` one column, and sets `table` to a 620 px minimum width.
- Cascade: the file sets tokens in several `:root` blocks, and later blocks win. The block at `:7` adds sidebar, hover, selection and link colours. The Website brand block at `:124` redefines `--bg`, `--panel`, `--line`, `--text`, `--muted`, `--blue` and others for dark, and `:125` does the same under `[data-theme="light"]`. The values at `:3` and `:8` therefore hold only for names the later blocks do not set. Arm colours are at `:68-69` (Okabe-Ito palette, with a light variant), and series colours at `:136-137`.
- Theme: the attribute is written at run time by `src/dashboard/client.ts:541` (`document.documentElement.dataset.theme`), from the theme select; `system` resolves through `matchMedia`. The file has no `prefers-color-scheme` rule (grep count 0).
- Breakpoints across the whole file (grep counts): `min-width:1500px` once (`:3`); `max-width` 1280 px once (`:166`), 1100 px nine times, 1000 px three times, 900 px once (`:60`) and 760 px nineteen times. Container queries use `@container (max-width:760px)` (`:115`, `:172`) and `(max-width:420px)` (`:173`).
- `@supports (appearance:base-select)` (`:18-31`) styles native selects, with a fallback for browsers without it.
- The file is CSS text only: no code reads or writes state here. The rules were read, but individual class rules were not checked against the markup.
- Callers: `src/dashboard-html.ts:4` and `:11`.

### src/dashboard/locales.ts

- `dashboardMessages` (`src/dashboard/locales.ts:2`) is the message table keyed by English UI strings. Each entry is a `"key": "translation"` pair, one per line (`:3` is the first entry). It is injected into the page as `window.dashboardMessages` (`src/dashboard-html.ts:13`), with `<` replaced by the escape `<` so the inline script cannot close early (`src/dashboard-html.ts:13`, `.replace(/</g, '\\u003c')`). `client.ts:20` reads it into `messages`, and `t(key)` is used for the accessibility labels of the workspace, language, theme, repository and AI tool controls (`client.ts:532`).
- The file contains 1196 lines with CJK characters (counted with `grep -c` on the Han range). This is the Simplified Chinese locale that `AGENTS.md` rules on; the index already records it. A whole-file check (a read-only script, not line reads) finds 1208 `"key": "value"` pairs, with no duplicate keys and no empty values. Twelve values contain no CJK character: `Tokens`, `Trials`, `Arms`, `effort`, `HARNESS`, `': '`, `tokens`, `TOKENS`, `Hooks`, `HOOK`, `TEAMAI` and `of`. The file is `satisfies Record<string, string>` (`:1211`). `client.ts:25` returns the translation only when the UI language is `zh-CN` and the key exists, else the English text (`Object.hasOwn`). The wording of the translations was not reviewed.
- Callers: `src/dashboard-html.ts:2` and `:13`.

## Verified names (gap closure, 2026-12-04)

Facts checked against the source at `56fabd9e` while closing open gaps from the K4 runs. Each bullet is one verified name with its location.

- modelsList (src/models-cmd.ts:347) prints each team and local profile, or only the one named: its `From` source, the API key state (an environment variable name, `configured locally`, or missing, never the key value), the gateway, the models and the agents. With no profiles it logs `No model profiles found.` `printResults` (src/models-cmd.ts:329) prints the results of `modelsSwitch` and `modelsRestore` (src/models-cmd.ts:687, :703), not this listing.
- The alias precedence is documented at src/models/aliases.ts:25-27 as first match wins: the tool's extras `model`, then the member's local entry, then the team entry, then no model field, and it is implemented in `resolveAgentModel` (src/models/aliases.ts:656) and `resolveModelValue` (src/models/aliases.ts:678).
- `teamContext` (src/models-cmd.ts:72) returns `{ team: { version: 1, profiles: [] } }` when `autoDetectInit` throws `NotInitializedError` (src/models-cmd.ts:80-82); any other error from `autoDetectInit` is rethrown (src/models-cmd.ts:80).
- `modelsAdd` (src/models-cmd.ts:458) uses helpers defined in src/models-cmd.ts: `apiKeyFromOptions` (line 266), `parseProtocols` (line 242), `splitList` (line 221), `parseProfile` (line 412), `teamContext` (line 72), and the profile and input load and save functions, plus `addModelProtocol` (line 432) and `collectAgents` (line 225), which are defined in the same file.
- `parseProtocols` (src/models-cmd.ts:242-250) splits the value and returns one `ModelProtocol` per item. An item that is not a known protocol throws `Unknown protocol <item>. Use <the protocol names>.` (src/models-cmd.ts:246).
- The `--from-iwiki` branch of `teamai import` (src/import.ts:218-222) calls `ImportFromIwiki.start` (src/import-iwiki.ts:209, exported in the object at src/import-iwiki.ts:224) with source, dual, requireReview, all, output, resume, dryRun and command 'teamai import --from-iwiki'.
- `start` at src/import-from-mr.ts:406 is exported as `ImportFromMr.start` (src/import-from-mr.ts:441) and is called from the `--from-mr` branch of `teamai import` at src/import.ts:235.
- sendWebhook (src/webhook.ts:11) keeps the endpoints whose events include the event or '*' (lines 35-37) and returns without sending when none match; testWebhook filters by URL at :174.

## Dashboard session sharing labels and errors (gap closure, 2026-12-04)

Source commit: 56fabd9e. All paths are relative to /Users/blackened-blue/Desktop/codespaces/teamai-cli.

- Route: `src/dashboard.ts:627` matches `url.pathname === '/api/session-sharing'`. Inside `try` (`:630`), it dynamically imports `./dashboard/session-sharing.js` (`:631`) and awaits `readSessionSharing(workspace.config, { env: process.env, platform: process.platform, now })` (`:633-634`) when `workspace?.config` is set; otherwise the body is `{ configured: false }` (`:635`).
- `readSessionSharing` is defined at `src/dashboard/session-sharing.ts:138-176`. It has no `try`/`catch` of its own (no `catch` appears anywhere in `src/dashboard/session-sharing.ts`), so any throw from its awaited sub-calls propagates to the route.
- Success response: status 200, `Content-Type: application/json`, `Cache-Control: no-store`, body `JSON.stringify(sharing)` (`src/dashboard.ts:637-638`).
- Pending-label count: `readSessionSharing` awaits `LabelStore.unpublished(config)` in its `Promise.all` (`src/dashboard/session-sharing.ts:149-153`) and stores it as `pendingLabels` (`:166`). The field is documented as "Labels judged here that a drain publishes to teamai-reports" (`:45-46`).
- The count comes from the module `src/scorers/label-store.ts`, method `LabelStore.unpublished` (`:311-315`). It returns `0` first when usage reporting is off, via `isUsageReportEnabled(config, team)` (`:312`). Otherwise it returns `readPending(config).length` (`:313`).
- `readPending` (`src/scorers/label-store.ts:56-`) reads the outbox directory `pendingDir(config)` (`:21-22`, which is `scoresDir(config)/pending`). A missing directory is treated as empty (`:57`, `readdir(...).catch(() => [])`). Each `*.json` file is parsed inside its own `try`, and an unparsable or invalid file is dropped silently (`:60-65`). The count therefore counts only valid pending label files.
- Error path inside the route: the route's `catch (e)` (`src/dashboard.ts:639`) calls `log.debug(...)` with `dashboard: /api/session-sharing failed: <message>` (`:640`). It then writes status 500, `Content-Type: application/json`, and body `{"error":"Failed to load session sharing."}` (`:641-642`). The route's error body is a fixed string and does not include the cause.
- The cause is logged by `log` imported from `@teamai/shared/log` (`src/dashboard.ts:6`). `log.debug` (`packages/shared/src/log.ts:90-95`) always calls `writeToFile('DEBUG', msg)`, and prints to the console only when verbose is on and the output is not silent (`:93-94`). `writeToFile` appends to `~/.teamai/debug.log` (`packages/shared/src/debug-log.ts`, header comment lines 9 and 89-91). So the cause reaches the debug log on every failure, but not the console by default.
- The workspace lookup before the route is outside the route's `try`: `src/dashboard.ts:520-522` (`readEvents`, `getWorkspaces`, `find`) has no `try` around it (no `try` or `catch` between `:495` and `:530`). A throw there bypasses the route's `catch` and reaches the top-level handler.
- Top-level handler: `handleRequest(req, res).catch(...)` (`src/dashboard.ts:1014`). It calls `log.debug('dashboard: request error: <message>')` (`:1015`). If headers are not yet sent, it writes status 500 with body `{"error":"Internal error"}` (`:1018-1019`). That body differs from the route's own `Failed to load session sharing.` body.
- Unknown workspace: `src/dashboard.ts:524-527` returns 400 `{"error":"Unknown workspace"}` before the route runs, so a bad `workspace` query parameter never reaches `readSessionSharing`.

## Verified names (gap closure, run 97)

- `loadSharing` (embedded in the dashboard page script, `src/dashboard/client.ts`, around line 484) sets `sharingError` when the request fails, and the panel then shows `Could not load session sharing.` through `sharingSection` (`src/dashboard/client.ts:82`).

## Verified names (gap closure, round 2)

- The browser panel shows the fixed text 'Could not load session sharing.' and not the 500 body: json() throws 'HTTP <status>' on a non-OK response (src/dashboard/client.ts:480), loadSharing's catch sets sharingError (src/dashboard/client.ts:484), and sharingSection renders the fixed text (src/dashboard/client.ts:82).
- The reader of origin proposal branches is proposedChanges (src/dashboard/self-improvement.ts:238), which runs for-each-ref over PROPOSAL_REFS (src/dashboard/self-improvement.ts:240) and is called from src/dashboard/self-improvement.ts:407.

## Dashboard event compaction retention and lock (run 103 gap closure, 2026-12-04)

Source: /Users/blackened-blue/Desktop/codespaces/teamai-cli at commit 56fabd9e. Read from source only.

**Trigger and caller**
- `compactEvents` (`src/dashboard-collector.ts:2373`) is called at `src/dashboard-collector.ts:2829` (`compactEvents().catch(() => {})`), at the end of `dashboardReport` (`src/dashboard-collector.ts:2782`), after the hook event is appended. It runs detached on every dashboard hook event.
- Trigger is a line count, not a size. The pre-check (`src/dashboard-collector.ts:2392`) returns without taking the lock unless the file has at least `DASHBOARD_COMPACTION_THRESHOLD` non-blank lines (`5_000`, `src/types.ts:2476`) or a side file `events.pending-*.jsonl` exists. The check is repeated under the lock (`src/dashboard-collector.ts:2401`).
- Events file: `getEventsPath()` = `<getMachineDashboardDir()>/events.jsonl` (`src/dashboard-collector.ts:1375-1376`). `getMachineDashboardDir()` = `<teamai home>/dashboard` (`src/types.ts:2001-2002`).

**Lock**
- Lock file: `${eventsPath}.lock`, that is `events.jsonl.lock` beside the events file (`withEventsLock`, `src/dashboard-collector.ts:1541`). It is taken with `acquireLock` (`src/update.ts:729`), which uses an owner token, a `.sentinel` reclaim file, and reclaim of a stale lock.
- Compaction waits up to 100 tries x 50 ms, about 5 s (`EVENTS_REWRITE_LOCK_WAIT`, `src/dashboard-collector.ts:1533`). If still held, it logs at debug level: `dashboard: <events file name>.lock is still held after 5 s, so compaction is skipped` (`src/dashboard-collector.ts:2470`). A failure logs at error level: `dashboard: compaction failed: ...` (`src/dashboard-collector.ts:2472`).
- The append path takes the same lock file: `appendEvent` calls `withEventsLock(eventsPath, EVENTS_APPEND_LOCK_WAIT, () => fs.promises.appendFile(...))` (`src/dashboard-collector.ts:1685`). `EVENTS_APPEND_LOCK_WAIT` is 10 tries x 25 ms, about 250 ms (`src/dashboard-collector.ts:1530`). If the append cannot get the lock, it writes its line to a side file `events.pending-<uuid>.jsonl` (`src/dashboard-collector.ts:1698`). Any later lock holder folds side files in (`foldPendingEvents`, `src/dashboard-collector.ts:1581`) before its own work.

**File rewritten**
- The real file behind the events path (`fs.promises.realpath`, `src/dashboard-collector.ts:2398`) is replaced. The rewrite writes a temp file `<target>.<pid>.<12 hex>.tmp` with the same mode, then renames it over the target (`src/dashboard-collector.ts:2459`). Temp files left by a killed compaction are removed first (`removeOrphanTemps`, `src/dashboard-collector.ts:2397`).
- Corrupt lines are dropped by the read (`readLogRaw` skips lines that fail to parse, `src/dashboard-collector.ts:1700-1750`).
- Output order: kept events in their original file order, then the kept `session_outcome` lines appended at the end, verbatim (`src/dashboard-collector.ts:2449`). Outcome lines therefore move to the end of the file.
- The debug line `dashboard: compacted <N> → <K> events` (`src/dashboard-collector.ts:2465`) counts events only, not outcome lines.

**Which events are kept (active sessions)**
- `activeIds` = the sessions `rebuildSessions(chronological)` returns (`src/dashboard-collector.ts:2414-2415`). That includes sessions with last activity within `DASHBOARD_STALE_TIMEOUT_MS` = 30 min (`src/types.ts:2473`), and stopped sessions still inside `DASHBOARD_STOPPED_DISPLAY_MS` = 30 s (`src/types.ts:2479`, `src/dashboard-collector.ts:2011`).
- Sessions with a `monitorPid` whose process is alive are added (`src/dashboard-collector.ts:2418-2424`).
- Every event whose `sessionId` is in `activeIds` is kept (`src/dashboard-collector.ts:2447`).

**Rule for a session teamai launched (`launchedBy`)**
- `launchedFrom` = the first event of the session, in time order, that has `launchedBy` (`src/dashboard-collector.ts:2430-2434`).
- For each such session, `lastAt` = timestamp of its last event (any event).
- If `now - lastAt <= 30 min`, the whole session is active and every event is kept (`src/dashboard-collector.ts:2442`).
- Else, if `now - timestamp(first launched event) <= LAUNCHED_RESUMABLE_MS` (30 days, `src/dashboard-collector.ts:2363`), only that first launched event is kept (`src/dashboard-collector.ts:2443`). Its other events are dropped.
- Else nothing of the session is kept, except through `monitorPid`.
- Age is measured from the first launched event, not from the last activity.

Answers for the two cases (session idle more than 30 min, no live monitor):
- First launched event 10 days old: kept is that one first launched event. All other events of the session are dropped.
- First launched event 40 days old: no event of the session is kept. Its launched event and its other events are dropped.
- Exception for both: if the session's last event is within 30 min, all its events are kept, whatever the first event's age.

**Outcome retention**
- `session_outcome` lines are kept while their own `timestamp` is within `SESSION_OUTCOME_RETENTION_MS` = 30 days (`src/dashboard-collector.ts:1756`, filter at `src/dashboard-collector.ts:2448`). The rule is by the outcome line's time, not by the session's first event, and applies to every session, not only launched ones.
- The comment above the constant says "7 days at most", but the constant is 30 days. The constant is what the code uses.
