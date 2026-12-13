# 56 Deep Branches, Round 12
<!-- search-anchor: Deep Branches, Round 12, src/types.ts, src/locate.ts, src/source.ts, src/codebase-extract.ts, src/pull.ts, src/providers/registry.ts, teamai.yaml, src/import-repo.ts, src/enrich-with-ai.ts, src/deep-enrich.ts, scopedToolPaths, toolRoots, ensureSourceRepo, pullForScope, toolPaths, userScope, sourceAdd, buildEvidencePages, writeEnrichResult, sourceAddLocked, getDefaultProvider, httpsUrl -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: evidence folder layout, detectProvider in source setup, per-tool path values, pull skip when teamai.yaml is missing |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (read-only). Every `file:line` below was opened with Read or a line-range print unless the text marks it as a grep-only hit. Lines that were searched for and not traced say so.

Premise notes (where the brief did not match the code):
- Item 2: the `detectProvider` call at `src/source.ts:427` sits in `ensureSourceRepo`, not in `sourceAdd`. `sourceAdd` reaches it through `ensureSourceRepo` at `src/source.ts:504`.
- Item 3: `scopedToolPaths` does not take `locate()` output as input. The dependency runs the other way: `locate` calls `scopedToolPaths` for user scope.
- Item 4: the skip has no per-scope condition in code. Every `pullForScope` call hits the same block; the scope only changes the label in the message.

---

## 1. Code evidence folder layout under teamwiki/evidence/code/<project>

**Rule.** The evidence directory for a codebase is `<wikiRoot>/evidence/code/<project>`. Each file below is written by the named writer and read by the named readers.

**Result.**

| Entry | Writer(s) | Content |
|---|---|---|
| `dependency-paths.md` | `buildEvidencePages` (`src/codebase-extract.ts:301`, `:328`) | Static dependency paths, first 20 chains. Written only when `callChains` is non-empty. In incremental mode the previous file is reused (`src/codebase-extract.ts:1069`, `:1100-1106`). |
| `index.md` (project) | `buildEvidencePages` (`src/codebase-extract.ts:331-370`), written with the other pages (`:1108-1110`) | Fact count, page count, interface table, and links to the other pages in the directory. |
| `overview.md` | Deterministic writer `src/codebase-extract.ts:1174-1176` (`buildOverview`, `:501`). An AI narrative is appended by `writeRepoNarrative` in `src/import-repo.ts:385-400`, under the heading `## AI Architecture Narrative` (`src/import-repo.ts:389`). | Architecture overview. The narrative block is replaced on each import (`src/import-repo.ts:391-398`). |
| `modules/<top-dir>.md` | `buildModuleSummaries` (`src/codebase-extract.ts:375-395`, summary key at `:491`), written to `evidence/code/<project>/modules/` (`src/codebase-extract.ts:1165-1172`) | One summary per top-level directory with 5 or more non-relation facts (`src/codebase-extract.ts:395-396`). |
| `_manifest.json` | (a) Fallback manifest from `buildFallbackManifest`, written to `evidenceDir` when it has components (`src/codebase-extract.ts:1151-1157`). (b) AI manifest: `CodebaseEnrich.write` (`src/enrich-with-ai.ts:449-459`, path at `:457`) calls `writeEnrichResult` (`src/enrich-with-ai.ts:305-306`). The `enrich-write` verb reaches it at `src/index.ts:2153-2154`. Shared writer: `writeManifest` writes `<dir>/_manifest.json` (`src/enrich-with-ai.ts:531-536`). | Components (module slug, responsibilities, facts). |
| `_domains.json` | `writeEnrichResult` writes `{domain, description, keywords, components}` (`src/enrich-with-ai.ts:308-315`). `writeExplicitDomain` in `src/import-repo.ts:420-429` overwrites `domain` from `--domain`, or creates `{domain}` when the file is absent. | Domain classification for the codebase. |

Readers, for orientation: `loadContext` reads `_manifest.json`, `index.md`, `dependency-paths.md`, `overview.md`, and every `modules/*.md` (`src/deep-enrich.ts:137-170`). The team-wiki index rebuild reads `overview.md`, `index.md`, `_manifest.json`, `_domains.json` and `dependency-paths.md` per project (`src/rebuild-wiki-index.ts:58-134`). `deep-enrich` reads `_domains.json` for the router entry (`src/deep-enrich.ts:988-996`).

Files that are not in the evidence folder, which a reader can confuse with it:
- `<wikiRoot>/index.md` is written by `src/codebase-extract.ts:1196`, `src/rebuild-wiki-index.ts:250`, and the navigation block in `src/deep-enrich.ts:1011-1019`. It is not under `evidence/code/`.
- `<wikiRoot>/router.md` and `hot.md` are written at `src/codebase-extract.ts:1194-1195`.
- `source-manifest.json` is checked at `src/codebase-extract.ts:815-820`. Files of that name are also read in `src/codebase-freshness.ts:172-190`. The files that contain the name together with a write call are `src/codebase-extract.ts`, `src/enrich-with-ai.ts`, `src/import-repo.ts` and `src/import-codebase.ts` (grep). Which of them writes the checked file is outside this note.

**Not verified.** Whether `modules/` is always non-empty. It depends on the fact counts (`src/codebase-extract.ts:395-396`), which I did not trace for real repos.

---

## 2. The detectProvider call in source add (src/source.ts:427-435)

**Rule.** The call is made in `ensureSourceRepo`, the function that clones a source repo on its first use. `sourceAdd` uses it to check access.

**Steps.**
1. `sourceAdd(repoUrl, options)` loads local and team config, checks that the team repo is editable, and runs `sourceAddLocked` under a lock (`src/source.ts:454-458`).
2. `sourceAddLocked` returns early for a dry run (`src/source.ts:497-501`). Otherwise it calls `ensureSourceRepo({ name, repo: repoUrl }, true)` (`src/source.ts:504`). `force` is `true`, so the clone runs even when a cache exists (`src/source.ts:401` is the cache branch that `force` skips). A null result refuses the add (`src/source.ts:506-510`).
3. `ensureSourceRepo` takes the first-time path when the cache directory does not exist (`src/source.ts:421-422` comment, `:423-427`).
4. Input: `source.repo`, the raw URL the member typed (`src/source.ts:427`).
5. `detectProvider(input)` trims the input (`src/providers/registry.ts:84-85`).
   - HTTPS or HTTP URL: the host is taken from `^https?://([^/]+)/` and resolved (`src/providers/registry.ts:88-94`).
   - `ssh://` URL: host from `new URL(...).hostname`; a parse failure returns `'git'` (`src/providers/registry.ts:97-105`).
   - scp-style `user@host:path`: host from `^[^@\s]+@([^:\s]+):` (`src/providers/registry.ts:108-114`).
   - Anything else (bare `owner/repo`): `getDefaultProvider()` (`src/providers/registry.ts:117`).
6. `resolveHostProvider(host)` returns `REGISTRY.nameForHost(host) ?? detectSelfHostedGitLabHost(host) ?? 'git'` (`src/providers/registry.ts:147-149`). `nameForHost` lowercases the host and looks it up in the definitions (`packages/provider-core/src/registry.ts:52`). Known hosts are `git.woa.com`, `github.com`, `cnb.cool`, `gitlab.com`, `gitcode.com` (`src/providers/registry.ts:33-40`). The `git` definition has no hosts (`src/providers/registry.ts:39`), so an unknown host falls through to `'git'`.
7. `getProvider(providerName)` creates the provider from the registry (`src/providers/registry.ts:204-213`).
8. `provider.parseRepoInput(source.repo)` returns the repo info (`src/source.ts:429`).
9. Clone URL choice (`src/source.ts:431-433`):
   - If `provider.name === 'git'` (the generic transport provider): `cloneTarget = repoInfo.httpsUrl`.
   - Otherwise: `cloneTarget = "<owner>/<repo>"`.
10. `provider.cloneRepo(cloneTarget, repoDir)` runs (`src/source.ts:435`). The method returns `void`, so it is not awaited. It throws on failure.
    - Generic git: re-parses its input and clones the `httpsUrl` (`src/providers/git/index.ts:97-98`).
    - GitHub: calls `ghRepoClone(repo, localPath)` and maps a not-found error to `RepoNotFoundError` (`src/providers/github/index.ts:45-47`).
    - GitLab and tgit dispatch to their own clone helpers (`src/providers/gitlab/index.ts:59-61`, `src/providers/tgit/index.ts:44-46`).
11. Success: `recordSourcePull` and return the repo dir (`src/source.ts:436-440`). Any throw is caught, logged, and `null` is returned (`src/source.ts:441-444`). The caller then refuses the add (`src/source.ts:506-510`).

**Notes.**
- For the generic `git` provider, `httpsUrl` may hold an SSH URL, not an HTTPS one. The comment at `src/providers/git/repo-url.ts:40-42` says the field stores "the canonical clone URL, which may use HTTPS or SSH". `parseGenericGitRepoInput` (`src/providers/git/repo-url.ts:116-118`) is the parser.
- `getDefaultProvider` depends on the TEAMAI_DEFAULT_PROVIDER env var and the package name (`src/providers/registry.ts:53-58`, `:26-27` comment). A bare `owner/repo` therefore resolves to a different provider in the public and internal packages.

**Not verified.**
- `ghRepoClone` (`src/providers/github/gh-cli.ts:431-439`) clones `https://github.com/<repo>.git`, so `owner/repo` names the same repo the URL does.
- Whether `parseGenericGitRepoInput` is idempotent on a value that is already a clone URL is outside this note.

---

## 3. Per-tool path values: scopedToolPaths, team toolPaths, and locate()

**Rule.** Two things produce a tool's path. `scopedToolPaths` (`src/types.ts:3717-3759`) applies the team's `toolPaths` with scope rules. `locate` (`src/locate.ts:358`) answers "where does tool X take resource R" and gets its input from `scopedToolPaths` (user scope) or from the raw team `toolPaths` (project scope).

**Inputs.** `deliveryPlaceOf(team, local)` sets `toolPaths: team.toolPaths` and `toolRoots: local.toolRoots ?? {}` (`src/locate.ts:60-61`). The team value is the team repo's `toolPaths`. `toolRoots` comes from the member's config.

**scopedToolPaths, in order** (`src/types.ts:3717-3759`):
1. WorkBuddy live-root swap first: `applyWorkBuddyLiveRoot(teamConfig.toolPaths, localConfig, at0)` (`src/types.ts:3722-3723`). Its rule is in `src/types.ts:3636-3666`: it acts only when the team's WorkBuddy `skills` is the default `.workbuddy/skills` (`:3643`), and only when the launch check says the new root is live (`:3660`). In project scope it swaps `skills` (`:3662-3664`).
2. Project scope returns at this point (`src/types.ts:3725`). User-scope overrides and member `toolRoots` do not apply there.
3. User scope: `applyToolRoots(liveRootAdjusted, localConfig.toolRoots, at)` (`src/types.ts:3726`). For each tool the member listed in `toolRoots`, every path under the tool's root is re-rooted (`src/types.ts:3514-3539`). Inside that, `userScope` paths are re-rooted too (`src/types.ts:3486-3497`).
4. User scope: for `userScope` present, the fields `skills, rules, settings, agents, hooks, claudemd` are copied over the base value when defined (`src/types.ts:3739-3743`). `rules: null` removes `rules` (`src/types.ts:3745-3747`).
5. Copilot user hooks are forced to `hooks/<basename>` (`src/types.ts:3751-3753`).
6. WorkBuddy swap applied again after the user merge (`src/types.ts:3758`).

**locate, per resource** (`src/locate.ts:612-684`):
- `rootsOf` takes `paths` from `scopedToolPaths(install, {scope:'user', toolRoots}, at)[tool]` in user scope (`src/locate.ts:625-626`). In project scope it takes the raw `install.toolPaths[tool]` (`src/locate.ts:627`). `scopedToolPaths` is never called for project scope from `locate`.
- `configured(field)` (`src/locate.ts:671-684`) resolves the relative path:
  - Project scope: `join(projectRoot, relative)` (`src/locate.ts:676`).
  - User scope, WorkBuddy live leaf: the live root wins (`src/locate.ts:678-680`, leaf check `:659-665`). The live root is computed only for user scope (`src/locate.ts:653`).
  - User scope, otherwise: Copilot uses its home (`src/locate.ts:683`), and every other tool uses `underHome(relative)` (`src/locate.ts:683`, `:577-584`). `underToolHome` re-roots a `$HOME`-relative path under the tool's home dir when it falls under that home's root (`src/locate.ts:577-581`). The home dir comes from `toolHomeOf` (`src/tool-home.ts:330-339`), which returns an instance home or the tool's default home.
- Skills example: `locateSkills` reads `roots.configured('skills')` (`src/locate.ts:1006`). For WorkBuddy it swaps to the live root only when the path is the default (`src/locate.ts:1019-1024`).

**Which value wins.**
- User scope, a path a tool declares: the team value is the start. A member `toolRoots` entry re-roots it (`src/types.ts:3726`). A `userScope` value replaces it (`src/types.ts:3739-3743`). `locate` then takes a WorkBuddy live leaf if one applies (`src/locate.ts:678-680`), and otherwise re-roots the result under the tool home (`src/locate.ts:683`). The home dir can be recorded or set by env (`src/tool-home.ts:330-339`).
- Project scope: the team's `toolPaths` value wins, joined to the project root (`src/locate.ts:627`, `:676`). `userScope` and `toolRoots` do not apply (`src/types.ts:3725`). The WorkBuddy skills swap in `locateSkills` (`src/locate.ts:1019-1024`) is the only project-scope live-root step seen in `locate`.

**Not verified.**
- `workbuddyLaunchedFrom` (`src/types.ts:3586`) decides which WorkBuddy is running (`src/types.ts:3625` comment). The swap at `src/types.ts:3654-3664` was read for `skills` only; the other fields are outside this note.
- The launch check `workbuddyLaunchedFrom` (`src/types.ts:3586`) decides the swap condition; the swap is read at its call site (`:3654`).

---

## 4. Pull skip per scope when teamai.yaml is missing (src/pull.ts:2021-2029)

**Rule.** Inside `pullForScope`, after the refresh step, the team config is loaded with `loadTeamConfig(localConfig.repo.localPath, localConfig)` (`src/pull.ts:2019-2021`). A null result stops that scope's sync (`src/pull.ts:2023-2029`).

**Result, when the config is null:**
1. `result.resourceSyncFailed = true` and `result.delivery = 'failed'` are set when a `result` object was passed (`src/pull.ts:2024`).
2. A warning is logged: `[<scopeLabel>] Team config (teamai.yaml) not found. Skipping.` (`src/pull.ts:2026`). `scopeLabel` is `installScopeName(localConfig.scope)` (`src/pull.ts:1890`). That maps `project` to `workspace` and `user` to `user` (`src/types.ts:108-110`).
3. The function returns. No resource, env, or hook work runs for that scope (`src/pull.ts:2028`).

**Scopes it applies to.** `pullForScope` is called from three places, and each one reaches this block:
- Inherited user scope in a workspace: `src/pull.ts:4016-4019`, with `result` (`syncResult`).
- Active user scope: `src/pull.ts:4030`, with `syncResult`.
- Workspace (project) scope, only when `projectConfig` is set: `src/pull.ts:4049`, `:4060`.

The skip does not change pull as a whole. Each scope returns on its own, and the later steps still run where they check their own conditions.

**Two behaviours the brief did not ask for, found while reading the same path:**
- `loadTeamConfig` returns null for an invalid file too. It logs `Invalid teamai.yaml: ...` at error level and returns null (`src/config.ts:318-325`). `pull` then logs "not found" as well (`src/pull.ts:2026`). A member with a broken YAML sees both messages.
- The same function returns null when the file is absent, and logs only at debug level (`src/config.ts:309-316`, debug at `:313`). `loadTeamConfigIfPresent` (`src/config.ts:933-939`) throws for an invalid file instead. `pull` does not use it at this point.

**Related but separate skip.** Workspace pull with user-scope inheritance off logs `workspace scope detected, skipped user scope` and does not load user scope at all (`src/pull.ts:4001-4002`). This is not the teamai.yaml skip.

**Not verified.**
- Whether anything before the refresh in `pullForScope` skips on `teamai.yaml` is outside this note. The start (`src/pull.ts:1866-1890`) was read.
