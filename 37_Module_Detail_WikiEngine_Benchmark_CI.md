# 37. Module Detail: wiki-engine, benchmark, ci, repo-list, models
<!-- search-anchor: Module Detail: wiki-engine, benchmark, ci, repo-list, models, src/models/profile.ts, src/models/switch.ts, src/benchmark/start.ts, src/models/aliases.ts, src/ci/extract-mr.ts, src/benchmark/suite.ts, src/ci/mr-comment.ts, src/benchmark/suite-cache.ts, src/benchmark/report.ts, src/benchmark/plan.ts, invalid_arguments, withTeamRevision, isDecidedByCheck, buildConfidence, readRegularFile, dryRun, agyGatewayEnv, liveModelSwitches, splitPairs, planOfRun, loadCachedSuite, collectCode -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Internal detail for wiki engine, benchmark, CI, repo-list, models. |
| **Architecture layer** | As in the module index for the same files |
| **Upstream components** | Callers are listed per file where the code shows them |
| **Downstream components** | See each file's I/O notes |
| **Code entry** | Exports cited per file |
| **Core mechanisms** | Not applicable as a summary; see each file section |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per file |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



**Scope:** every non-test `.ts` file under `src/wiki-engine/` (all subfolders), `src/benchmark/`, `src/ci/`, `src/repo-list/` and `src/models/` (64 files). The file list is the one in [26 Module Index](./26_Module_Index_WikiEngine_Benchmark_CI.md). Test files (`*.test.ts`, `__tests__/`) are excluded from scope but are named where they are the only caller.

**Commit:** `56fabd9e8e7493efc140133ed095131e6ef26f8f` (teamai-cli `main` at baseline).

**Method:** read-only. Each factual line cites `src/<path>:<line>`, and each cited line was opened with the Read tool. Caller lists come from `grep -rw <export>` over `src/`, with test files excluded, and each caller line was then read. Nothing was built, run or imported, and no command touched `~/.teamai` or a team repo. Anything that could not be traced says what was searched. Callers list at most six sites.

**Coverage revision (second pass).** Every range the completion log lists as unread is now read with the Read tool, so each section states its facts with Read-verified citations. That covers the seven extractor files, all of `extractors/scala.ts` (`:1-469`) and `ast/walk.ts` (`:1-519`), and the whole of `ast/index.ts`, `import-resolver.ts`, `merge-edges.ts`, `adapt-code-facts.ts`, `call-resolver.ts`, `import-bindings.ts`, `module-scope.ts` and `parser-registry.ts`. The benchmark items are read too: the `BenchmarkRunRecordSchema` reader (`src/dashboard/benchmarks.ts:49-62`), the three `workflow-commands.ts` call sites (`:1999`, `:2049`, `:2139`) and the `report` branch of `suite-cache.ts:191-206`. Read later in the same pass: `isDecidedByCheck` (`src/benchmark/verdicts.ts:251-253`), whether `withTeamRevision` catches a throw (`src/workflow/cache.ts:1063-1064`, it returns `failed`), the callers of `coveredSkillName` and `armSources` (`src/benchmark/start.ts:333`, `:352`; `src/benchmark/team-without.ts:173`), and the wiki-engine callers (`buildConfidence`, `collectMultiRepo`, `supportedLanguages`, `buildIndexHubOverlay`), which are listed in their sections below.

**Conventions:** "throws" means a JavaScript `throw` in the cited code. "returns failure" means a value such as `{ ok: false }`, `{ failure }` or `{ refused }` is returned instead. Line numbers are for the baseline commit. Inside a section, a bare `(:<line>)` or `file.ts:<line>` refers to that section's own file.

## Table of contents

1. ci/ (4 files): `extract-mr.ts`, `gitlab-paginate.ts`, `mr-comment.ts`, `read-rejections.ts`
2. repo-list/ (2 files): `schema.ts`, `store.ts`
3. models/ (4 files): `agy-gateway.ts`, `aliases.ts`, `profile.ts`, `switch.ts`
4. benchmark/ (19 files): `terms.ts`, `agent-match.ts`, `calibration.ts`, `conformance.ts`, `estimate.ts`, `pairing.ts`, `run-plan.ts`, `result.ts`, `plan.ts`, `verdicts.ts`, `table.ts`, `history.ts`, `report.ts`, `trial.ts`, `start.ts`, `suite-cache.ts`, `team-without.ts`, `arm-workflow.ts`
5. wiki-engine/ (35 files): `core/`, top level, `adapters/`, `code-knowledge/` (incl. `ast/` and `extractors/`)

Facts that span files:

- Every persistent file the group writes lives under the user's teamai home, the team checkout, or the knowledge `.indices/` folder. The exact paths are in each section.
- Locks are sidecar `<file>.lock` files taken with `acquireLock` / `releaseLock` (`src/models/switch.ts:95-109`, `src/models/profile.ts:719-732`). Both retry 100 times, 50 ms apart.

---

## ci/ (4 files)

### src/ci/extract-mr.ts

- **Exports:** `CiExtractMrOptions` (src/ci/extract-mr.ts:27), `CiExtractMr` (src/ci/extract-mr.ts:425, an object of `WORKFLOW`, `start`, `comment`, `write`, `artifacts`). The `write` verb calls `writeKnowledgeToRepo` (src/ci/extract-mr.ts:125), which writes the learning file into `<teamRepo>/learnings/` (`:145-152`), configures the git user, pushes with `pushRepoDirectly` (`:165-166`), and on a push failure logs a warning `Push failed: ...; the files are written locally` and returns (`:168-170`); the learning file stays on disk and the step does not fail.
- **Reads:** the `--learnings` JSON array, parsed with a zod schema (src/ci/extract-mr.ts:41); the drafted learning's file via `readRegularFile` (src/ci/extract-mr.ts:53); the merged checkout (`process.cwd()`) through `git diff`/`git show` (src/ci/extract-mr.ts:182-186, 190-193); `tgitFetch`, GitHub and GitLab user endpoints for git identity (src/ci/extract-mr.ts:79-82, 91-92, 101).
- **Writes:** `<teamRepo>/learnings/<YYYY-MM-DD>-<safeTitle>.md` (src/ci/extract-mr.ts:145-152). `safeTitle` replaces every character outside ASCII letters, digits, `_`, `-` and U+4E00 to U+9FFF with `-`, collapses repeated `-`, and cuts the result to 50 characters (src/ci/extract-mr.ts:139-142). The teamwiki update targets `<teamRepo>/teamwiki` (src/ci/extract-mr.ts:245). `artifacts` writes `<dir>/learning.md` (src/ci/extract-mr.ts:372-373). `dryRun` skips every write (src/ci/extract-mr.ts:150, 159).
- **Config and constants:** `WORKFLOW = 'teamai-ci-extract-mr'` (src/ci/extract-mr.ts:23); `mode` is `'comment' | 'write' | 'both'` and `writeMode` is `'direct' | 'pending-review'` (src/ci/extract-mr.ts:29, 32); `discussions` defaults to true (src/ci/extract-mr.ts:414); `DEFAULT_COMMENT_MARKER = '<!-- teamai:ci-extract -->'` (src/ci/extract-mr.ts:382); the learning language is read from the team's `teamai.yaml` through `loadTeamConfig` and falls back to `'zh'` when no team repo is given or it sets no language (src/ci/extract-mr.ts:401-402); API timeouts of 8000 ms for the git-identity lookup (src/ci/extract-mr.ts:81, 101); a 10 s timeout for each diff command (src/ci/extract-mr.ts:192).
- **Invalid input and failures:**
  - No learning in `--learnings`: throws `ImportInputError` (src/ci/extract-mr.ts:51).
  - `write` or `both` mode without a team repo: `start` throws `Error('write mode requires --team-repo')` (src/ci/extract-mr.ts:391-393).
  - `--write-mode pending-review`: logs that it has no effect; the learning is written as `direct` (src/ci/extract-mr.ts:395-397).
  - Team repo inside the source checkout: `importMergedCheckout` warns and returns `false`, so no teamwiki update runs (src/ci/extract-mr.ts:227-232).
  - Teamwiki import failure or an unfinished import: warns "non-blocking" and returns `false` (src/ci/extract-mr.ts:251-259).
  - Push failure: logged as a warning; the files stay written locally (src/ci/extract-mr.ts:166-169).
  - Git identity lookup failure: falls back to `teamai-ci` / `teamai-ci@noreply` (src/ci/extract-mr.ts:71-72, 109-111).
  - Every diff attempt fails or no source file changed: `changedSourceFiles` returns `[]` (src/ci/extract-mr.ts:198-206). Source files are matched by extension (src/ci/extract-mr.ts:196).
  - The provider is inferred from the URL text: `github.com` gives `github`, `git.woa.com` gives `tgit`, anything else gives `gitlab` (src/ci/extract-mr.ts:161-163).
  - Graph extraction in `comment` is wrapped in a try/catch that logs at debug level (src/ci/extract-mr.ts:288-315).
- **Cache and state:** no cache of its own. `importMergedCheckout` saves and restores `process.exitCode` in a `finally` (src/ci/extract-mr.ts:235, 263). The `write` verb is gated on any changed source file, not on added graph nodes, so deletions still prune the teamwiki (src/ci/extract-mr.ts:341-343).
- **Callers:** `src/index.ts:2204` (`start`), `src/index.ts:2218` (`comment`), `src/index.ts:2231` (`write`), `src/index.ts:2241` (`artifacts`). The workflow `workflows/teamai-ci-extract-mr.yaml` runs the verbs as `teamai ci comment`, `teamai ci write` and `teamai ci artifacts` (workflows/teamai-ci-extract-mr.yaml:36, 49, 61).

### src/ci/mr-comment.ts

- **`parseMrUrl(url)`** (src/ci/mr-comment.ts:55-66) returns `{ provider, owner, repo, number }`. GitHub URLs match `/pull/<n>`, and `git.woa.com` URLs match `/merge_requests/<iid>`, where the group may span several path levels.
- **`postIndividualComments`** (src/ci/mr-comment.ts:557) builds each comment body with `formatIndividualComment` for the parsed provider (src/ci/mr-comment.ts:568-590). Per provider: GitHub finds the existing comment by its marker and updates it, or posts a new one (src/ci/mr-comment.ts:606-618). GitLab posts a plain conversation note, updating the existing one by marker (src/ci/mr-comment.ts:619-633). TGit posts a code review comment anchored on the first file of the source-to-target compare diff, falling back to `README.md` (src/ci/mr-comment.ts:634-696).

- **Exports:** `githubApiUrl` (src/ci/mr-comment.ts:32), `CommentResult` (src/ci/mr-comment.ts:38), `parseMrUrl` (src/ci/mr-comment.ts:55), `formatComment` (src/ci/mr-comment.ts:97), `postOrUpdateMrComment` (src/ci/mr-comment.ts:436), `formatIndividualComment` (src/ci/mr-comment.ts:502), `postIndividualComments` (src/ci/mr-comment.ts:557), `postCodebaseGraphComment` (src/ci/mr-comment.ts:745).
- **Reads and writes:** only HTTP. GitHub: issue comments (src/ci/mr-comment.ts:178, 194, 215). TGit: MR list by iid, then the MR's global id, notes, and the compare API for the anchor file (src/ci/mr-comment.ts:266-284, 292, 306, 653-656). GitLab: notes under `parseGitLabMRUrl`'s API base (src/ci/mr-comment.ts:354-357, 370). No local files. `dryRun` prints the body with `console.log` and makes no API call (src/ci/mr-comment.ts:447-452, 596-604, 753-758).
- **Config and constants:** `DEFAULT_MARKER` (src/ci/mr-comment.ts:22); `API_TIMEOUT_MS = 15_000` (src/ci/mr-comment.ts:23); `MAX_NOTE_PAGES = 20` (src/ci/mr-comment.ts:26); the GitHub API root from `GITHUB_API_URL` with a trailing-slash trim, else `https://api.github.com` (src/ci/mr-comment.ts:33); `CODEBASE_GRAPH_MARKER` (src/ci/mr-comment.ts:700); the summary caps at 20 added and 10 removed nodes (src/ci/mr-comment.ts:712, 726); the TGit anchor file defaults to `README.md` (src/ci/mr-comment.ts:645).
- **Invalid input and failures:**
  - Unrecognised MR URL: `parseMrUrl` throws `Cannot parse MR URL` (src/ci/mr-comment.ts:89). The GitHub pattern is `github.com/{owner}/{repo}/pull/{n}`, TGit is `git.woa.com/.../merge_requests/{iid}`, and GitLab is any scheme and host with `/-/merge_requests/{iid}` (src/ci/mr-comment.ts:57, 65, 73).
  - Missing GitHub token: throws (src/ci/mr-comment.ts:143). Missing GitLab token: throws (src/ci/mr-comment.ts:363-367).
  - Non-2xx responses on post or update throw with the status and body text (src/ci/mr-comment.ts:201, 223, 314, 334, 403, 414). A TGit MR lookup failure or missing MR also throws (src/ci/mr-comment.ts:273, 280).
  - A failed TGit inline review-comment post falls back to a plain note (src/ci/mr-comment.ts:683-686). If the compare call fails, the anchor stays `README.md` (src/ci/mr-comment.ts:658-666).
  - GitLab's `redirect: 'manual'` stops a 3xx from forwarding the token (src/ci/mr-comment.ts:378).
- **Cache and state:** no cache. Idempotence comes from a marker found in the existing comments: GitHub by `includes(marker)` (src/ci/mr-comment.ts:184), GitLab by an exact line match (src/ci/mr-comment.ts:384, 395), TGit by `includes(marker)` (src/ci/mr-comment.ts:298). GitLab searches with `order_by=updated_at&sort=desc` (src/ci/mr-comment.ts:389). An existing match is updated, otherwise a new comment is posted (src/ci/mr-comment.ts:462-468, 474-480, 488-494).
- **Callers:** `postOrUpdateMrComment` from `src/ci/extract-mr.ts:282`; `postIndividualComments` from `src/ci/extract-mr.ts:279`; `postCodebaseGraphComment` from `src/ci/extract-mr.ts:309`; `parseMrUrl` from `src/ci/extract-mr.ts:332` and `src/ci/read-rejections.ts:11`; `githubApiUrl` from `src/ci/read-rejections.ts:11`. `formatComment` has no caller outside this file; it is used by `postOrUpdateMrComment` (src/ci/mr-comment.ts:444).

### src/ci/read-rejections.ts

- **GitLab award decision:** `isThumbsdownAward` (`src/ci/read-rejections.ts:28-30`) counts `thumbsdown` and `thumbsdown_tone*` as a rejection.

- **Exports:** `RejectionResult` (src/ci/read-rejections.ts:34), `extractMarkerId` (src/ci/read-rejections.ts:50), `readRejections` (src/ci/read-rejections.ts:274), `shouldWrite` (src/ci/read-rejections.ts:301).
- **Reads:** the marker comments on the MR, then the reactions or awards on each marker comment. GitHub: issue comments, then comment reactions (src/ci/read-rejections.ts:86-100). TGit: MR global id, then notes; the reject signal is `comments[].comment === 8` on the note itself (src/ci/read-rejections.ts:145-152, 164-169, 178). GitLab: notes, then award emoji per note (src/ci/read-rejections.ts:229-251).
- **Config and constants:** `API_TIMEOUT_MS = 15_000` (src/ci/read-rejections.ts:19); `MAX_NOTE_PAGES = 20` (src/ci/read-rejections.ts:22); `MARKER_REGEX` matches `<!-- teamai:ci-extract:(\S+) -->` (src/ci/read-rejections.ts:45); `TGIT_REJECT_EMOJI = 8` (src/ci/read-rejections.ts:132); a GitLab award named `thumbsdown` or starting with `thumbsdown_tone` rejects (src/ci/read-rejections.ts:28-30).
- **Invalid input and failures:**
  - No GitHub token: throws (src/ci/read-rejections.ts:70).
  - A GitHub reactions request that is not `ok` throws with the comment id (src/ci/read-rejections.ts:106-108).
  - TGit MR lookup failure or missing MR throws (src/ci/read-rejections.ts:148, 152).
  - No GitLab token: throws with the `GITLAB_TOKEN` hint (src/ci/read-rejections.ts:207-211).
  - Pagination past 20 pages throws rather than truncating (through `paginateGitLab`, src/ci/read-rejections.ts:86, 100, 164, 229, 244).
  - The GitLab fetch sets `redirect: 'manual'` so the `PRIVATE-TOKEN` header is never forwarded (src/ci/read-rejections.ts:223).
  - `shouldWrite` returns `!rejectedIds.has(markerId)`. Its fourth argument, the provider, is unused (src/ci/read-rejections.ts:301-302).
- **Cache and state:** no cache. `readRejections` is a pure read of the MR's remote state on each call. A marker with no reaction or award counts as approved (src/ci/read-rejections.ts:121-123, 182-184, 257-258).
- **Callers:** `src/ci/extract-mr.ts:333` and `src/ci/extract-mr.ts:351` call `readRejections`; `src/ci/extract-mr.ts:335` and `src/ci/extract-mr.ts:353` call `shouldWrite`.

### src/ci/gitlab-paginate.ts

- **Export:** `paginateGitLab` (src/ci/gitlab-paginate.ts:25).
- **Reads:** whatever `fetchPage` returns. It makes no request of its own. Each page is parsed with `z.array(item)` (src/ci/gitlab-paginate.ts:32, 49).
- **Config and constants:** none beyond the caller's `maxPages`. The comment at line 23 says GitLab returns up to 100 items per page.
- **Invalid input and failures:**
  - Any 3xx: throws, so the token is not sent to another origin (src/ci/gitlab-paginate.ts:38-43).
  - Non-ok status: throws `"<label> request failed (<status>)"` (src/ci/gitlab-paginate.ts:45-47).
  - A schema mismatch throws a zod error from `parse` (src/ci/gitlab-paginate.ts:49).
  - More pages than `maxPages`: throws instead of truncating (src/ci/gitlab-paginate.ts:61-64).
  - A page that contains a `stopWhen` match returns early, without checking further pages (src/ci/gitlab-paginate.ts:52).
- **Next-page detection:** `pagination: 'link'` looks for `rel="next"` in the `Link` header, otherwise the `x-next-page` header decides (src/ci/gitlab-paginate.ts:54-56).
- **Cache and state:** none.
- **Callers:** `src/ci/mr-comment.ts:177`, `291`, `388`; `src/ci/read-rejections.ts:86`, `100`, `164`, `229`, `244`.

## repo-list/ (2 files)

### src/repo-list/schema.ts

- **Exports:** `RepoListEntrySchema` (src/repo-list/schema.ts:5), `RepoListOrgEntrySchema` (src/repo-list/schema.ts:14), `RepoListItemSchema` (src/repo-list/schema.ts:23), `RepoListFileSchema` (src/repo-list/schema.ts:26), `isOrgEntry` (src/repo-list/schema.ts:45), and the inferred types.
- **Shape:** a single-repo entry needs `url` (a zod URL); `domain`, `iwiki_space` and `auth` (`token`, `ssh` or `public`) are optional, and `priority` (`low`, `normal` or `high`) defaults to `normal` (src/repo-list/schema.ts:5-11). An org entry needs `org` as a URL, with optional `include_pattern`, `exclude_pattern`, `default_domain` and `auth` (src/repo-list/schema.ts:14-20). The file needs `version: 1` (default 1) and `repos` (default `[]`) (src/repo-list/schema.ts:26-29).
- **Invalid input:** the union tries the org schema first, then the single-repo schema (src/repo-list/schema.ts:23). Schemas are not `.strict()`, so unknown keys are stripped by zod's default behaviour. A file whose `version` is not `1` fails the literal check (src/repo-list/schema.ts:27).
- **Cache and state:** none.
- **Callers:** `src/import-repo-list.ts:2` (import of `isOrgEntry`, `RepoListEntry`); `RepoListFileSchema` is used by `src/repo-list/store.ts:35`.

### src/repo-list/store.ts

- **Export:** `loadRepoList` (src/repo-list/store.ts:20).
- **Reads:** one YAML file at `filePath`. It checks existence (src/repo-list/store.ts:21), stats the size (src/repo-list/store.ts:27), reads it as UTF-8 through `readRegularFile` (src/repo-list/store.ts:33), parses it with `parseYaml` (src/repo-list/store.ts:34), and validates with `RepoListFileSchema.parse` (src/repo-list/store.ts:35).
- **Config and constants:** `MAX_CONFIG_FILE_BYTES = 10 * 1024 * 1024` (src/repo-list/store.ts:9).
- **Invalid input and failures:**
  - Missing file: throws `Repo list not found: <path>` (src/repo-list/store.ts:24).
  - File over 10 MB: throws `<path> exceeds max allowed size 10MB` (src/repo-list/store.ts:30).
  - Invalid YAML or a schema mismatch: the errors from `parseYaml` and `RepoListFileSchema.parse` propagate unwrapped (src/repo-list/store.ts:34-35).
- **Cache and state:** none. Every call re-reads the file.
- **Callers:** `src/import-repo-list.ts:68` (`loadRepoList(listPath)`), then `isOrgEntry` at `src/import-repo-list.ts:73`.

### src/models/agy-gateway.ts

- **Exports:** `agyKeyFilePath` (src/models/agy-gateway.ts:15), `agyKeyFunction` (src/models/agy-gateway.ts:23), `agyGatewayOf` (src/models/agy-gateway.ts:45), `agyGatewayEnv` (src/models/agy-gateway.ts:56).
- **Reads and writes:** `agyKeyFilePath()` is `~/.teamai/models/agy-env.sh` (src/models/agy-gateway.ts:16). The module only builds the file's content (`agyKeyFunction`, src/models/agy-gateway.ts:23-27). `switch.ts` writes the file (see `src/models/switch.ts` below). `agyGatewayEnv` reads it with `readRegularFileSync` (src/models/agy-gateway.ts:60).
- **Generated shape:** `unalias agy 2>/dev/null || true`, then an `agy()` shell function that sets `GEMINI_API_KEY` and `GOOGLE_GEMINI_BASE_URL` for agy only (src/models/agy-gateway.ts:26).
- **Parsing:** `KEY_FUNCTION` is a multiline regex that matches only the function line in that exact form (src/models/agy-gateway.ts:31-34). `agyGatewayOf` returns `undefined` when it does not match (src/models/agy-gateway.ts:48). A `${VAR}` key is looked up in the `env` argument, and an unset variable gives an empty key (src/models/agy-gateway.ts:50).
- **Invalid input and failures:**
  - Missing key file: `agyGatewayEnv` returns `{}` (src/models/agy-gateway.ts:62).
  - Any other read error is rethrown (src/models/agy-gateway.ts:63).
  - Content not in the expected shape: `agyGatewayOf` returns `undefined` and `agyGatewayEnv` returns `{}` (src/models/agy-gateway.ts:66).
- **Cache and state:** none in this file. The key file is owned by `switch.ts` and deleted when the agy profile is restored.
- **Callers:** `src/models/switch.ts:12` (import), `src/models/switch.ts:1331` (`agyKeyFunction`), `src/models/switch.ts:1964` (`agyGatewayOf`), `src/workflow/confined-launch.ts:161` (`agyGatewayEnv`), `src/workflow/runtimes/sources.ts:41`, `src/workflow/runtimes/tool-caller.ts:110`.

## models/ (4 files)

### src/models/aliases.ts

- **Exports:** `isNativeModelAlias` (src/models/aliases.ts:72), `TEAM_ALIASES_FILE` (src/models/aliases.ts:79, `models/aliases.yaml`), `localAliasesPath` (src/models/aliases.ts:94), `AliasWarning` (src/models/aliases.ts:155), `TeamAlias` (src/models/aliases.ts:163), `InactiveAliasFile` (src/models/aliases.ts:169), `ModelAliases` (src/models/aliases.ts:175), `ResolutionStep` (src/models/aliases.ts:211), `ModelResolution` (src/models/aliases.ts:221), `NoModel` (src/models/aliases.ts:226), `noModelReason` (src/models/aliases.ts:232), `noModelCause` (src/models/aliases.ts:237), `modelValueProblem` (src/models/aliases.ts:255), `loadModelAliases` (src/models/aliases.ts:268), `loadTeamModelAliases` (src/models/aliases.ts:294), `isModelAlias` (src/models/aliases.ts:568), `aliasWarningsFor` (src/models/aliases.ts:579), `agentModelToolOf` (src/models/aliases.ts:644), `resolveAgentModel` (src/models/aliases.ts:656), `resolveModelValue` (src/models/aliases.ts:678).
- **Reads:**
  - Team files: `models/aliases.yaml` at the root and `models/<ns>/aliases.yaml` in each namespace directory, listed with `listEntryFiles` (src/models/aliases.ts:330). Only the root and namespaces active in `resources.models` are resolved (src/models/aliases.ts:347-367). Active namespaces come from `activeEntryNamespaces` (src/models/aliases.ts:350). Namespace directories come from `listDirs(models/)` (src/models/aliases.ts:360).
  - Member override: `~/.teamai/models/aliases.yaml` via `getTeamaiHomeDir()` (src/models/aliases.ts:94-96, 273).
  - Model switch state: `liveModelSwitches` reads the manifest (src/models/aliases.ts:277; see `switch.ts`).
- **Writes:** none. Other modules render what is resolved here.
- **Config and constants:** `RESERVED_ALIASES = ['strong', 'fast']` (src/models/aliases.ts:61); `NATIVE_MODEL_ALIASES` lists `opus`, `sonnet`, `haiku`, `fable`, `inherit`, `default`, `auto` and `lite` (src/models/aliases.ts:69); `LOCAL_DEFAULT = 'default'` (src/models/aliases.ts:103); `SWITCH_ROUTED_CLAUDE_MODELS` is `opus`, `sonnet`, `haiku` (src/models/aliases.ts:106); `ALIAS_NAME_RE = /^[a-z][a-z0-9-]*$/` (src/models/aliases.ts:108); `ALIAS_BASE_TOOL` maps `claude-internal` and `tclaude` to `claude`, and `codex-internal` and `tcodex` to `codex`, and `qoder-cn` to `qoder` (src/models/aliases.ts:116-122); `OPTION_FIELDS = {model, effort}` (src/models/aliases.ts:76). The `ALIASES_LAYOUT` file is `aliases.yaml` in `models` (src/models/aliases.ts:82-88).
- **Resolution order (documented at src/models/aliases.ts:25):** the tool's extras `model`, then the member's local entry, then the team entry (first option), then no model. `resolveAgentModel` checks extras first (src/models/aliases.ts:660-666). A model that is not in `names` is a literal (src/models/aliases.ts:687). A switched tool keeps only the Claude family aliases, and no effort (src/models/aliases.ts:726-738).
- **Invalid input and failures:**
  - A structural error in any team file, active or not, fails the whole load (src/models/aliases.ts:331-333, 402-409 for the active set). The returned value is `{ ok: false, reason }`.
  - `~` in a team file: fails the load, since it is accepted only in the member's file (src/models/aliases.ts:334-342).
  - A file without a top-level `aliases:` key while it has other keys: fails with a reason (src/models/aliases.ts:439-447).
  - YAML parse errors: fail with the first line of the message (src/models/aliases.ts:426-431).
  - Two active namespaces define the same alias name: fails (src/models/aliases.ts:383-390).
  - Member file unreadable: `localFailure` is set, and every alias then resolves to `{ ok: false }` (src/models/aliases.ts:689-690, 685).
  - Unknown keys, unknown tools, `gateways`, and a native-name alias are dropped with a warning, not failed (src/models/aliases.ts:471-527). Efforts for a tool whose agent files carry no effort field are dropped with a warning (src/models/aliases.ts:540-562).
  - `resolveModelValue` on a tool with no format returns `default` for an alias and `literal` otherwise (src/models/aliases.ts:682).
- **Cache and state:** none in this module. `loadModelAliases` reads the files on every call (src/models/aliases.ts:268-291).
- **Callers:** `loadModelAliases`: `src/doctor-agent-models.ts:56`, `src/doctor-scorers.ts:65`. `loadTeamModelAliases`: `src/benchmark/start.ts:602` (via `withTeamRevision`), `src/review-branch.ts:1642`, `src/benchmark/suite-cache.ts:286`. `resolveAgentModel`: `src/resources/agents.ts:1719`, `src/resources/agents.ts:2514`. `aliasWarningsFor`: `src/resources/agents.ts:985`. `resolveModelValue`: `src/benchmark/start.ts:510`, `src/scorers/judge-model.ts:57`. `modelValueProblem`: `src/scorers/definition.ts:58`, `src/workflow/parse.ts:1557`. `isNativeModelAlias`: `src/benchmark/agent-match.ts:33`.

### src/models/profile.ts

- **Exports:** `ModelProtocolSchema` (src/models/profile.ts:22), `ModelAgentSchema` (src/models/profile.ts:33), `ALL_MODEL_AGENTS` (src/models/profile.ts:47), `API_KEY_PLACEHOLDER` (src/models/profile.ts:52), `ModelProfileSchema` (src/models/profile.ts:75), `profileRoutes` (src/models/profile.ts:96), `profileModels` (src/models/profile.ts:108), `profileAgents` (src/models/profile.ts:112), `ModelProfilesFileSchema` (src/models/profile.ts:129), `ProfileRef` (src/models/profile.ts:151), `TeamModelProfiles` (src/models/profile.ts:161), `ResolvedModelProfile` (src/models/profile.ts:185), `getLocalProfilesPath` (src/models/profile.ts:194), `getLocalValuesPath` (src/models/profile.ts:198), `isRepoReference` (src/models/profile.ts:208), `getTeamValuesPath` (src/models/profile.ts:225), `getTeamIdentity` (src/models/profile.ts:286), `unadoptedLegacyFiles` (src/models/profile.ts:433), `sameTeamIdentity` (src/models/profile.ts:495), `findTeamValuesPath` (src/models/profile.ts:538), `modelsEntryReader` (src/models/profile.ts:627), `teamProfilesFrom` (src/models/profile.ts:635), `inactiveNamespaceDefines` (src/models/profile.ts:644), `brokenTeamProfileFiles` (src/models/profile.ts:657), `loadLocalProfiles` (src/models/profile.ts:669), `saveLocalProfiles` (src/models/profile.ts:673), `loadModelInputs` (src/models/profile.ts:678), `saveModelInputs` (src/models/profile.ts:705), `withTeamValuesLock` (src/models/profile.ts:719), `mergeModelInputs` (src/models/profile.ts:740), `resolveProfileRef` (src/models/profile.ts:744), `profileRefName` (src/models/profile.ts:785), `profileOrigin` (src/models/profile.ts:790), `gatewaySuffix` (src/models/profile.ts:795), `storedApiKey` (src/models/profile.ts:810), `setStoredApiKey` (src/models/profile.ts:815), `bindLegacyTeamKeys` (src/models/profile.ts:831), `hasApiKeyForAnotherGateway` (src/models/profile.ts:858), `isApiKeyConfigured` (src/models/profile.ts:866), `resolveProfile` (src/models/profile.ts:870).
- **Schema rules:**
  - Profile `id` matches `/^[a-zA-Z0-9][a-zA-Z0-9._-]*$/` (src/models/profile.ts:49, 76).
  - `base_url` must be http or https with no credentials, query or fragment, and must not end in `/v1` (src/models/profile.ts:54-66, 79-80).
  - `api_key` must be the literal `${API_KEY}` (src/models/profile.ts:52, 81).
  - Model ids must be unique within a profile (src/models/profile.ts:83-91); profile ids must be unique within a file (src/models/profile.ts:132-144).
  - `ModelAgentSchema` lists `claude`, `codex`, `opencode`, `codebuddy`, `workbuddy`, `pi`, `omp`, `muse` and `agy` (src/models/profile.ts:33-43).
- **Routing:** `profileAgents` maps each agent to the protocols it can use (src/models/profile.ts:112-126). `agy` needs `gemini`; `claude` needs `anthropic`; `codex` and `muse` need `openai-responses`; `opencode`, `pi` and `omp` need any of three protocols.
- **Reads:**
  - The local profiles file: `~/.teamai/models/models.yaml` (src/models/profile.ts:194-196).
  - The local values file: `~/.teamai/models/values.json` (src/models/profile.ts:198-200). Only the path is defined in this file. Its writers are in `src/models-cmd.ts` (`src/models-cmd.ts:294`, `src/models-cmd.ts:377`, `src/models-cmd.ts:488`).
  - Team profiles: `models/models.yaml` and `models/<ns>/models.yaml`, through `listEntryFiles(repo, 'models')` (src/models/profile.ts:645, 660).
  - `teamai.yaml` in the team checkout, for `repo`, `provider` and `team` (src/models/profile.ts:315-322).
- **Writes:** `saveLocalProfiles` writes `models.yaml` atomically (src/models/profile.ts:675). `saveModelInputs` writes JSON atomically with mode `0o600` (src/models/profile.ts:706). The team values file lives at `~/.teamai/models/teams/<digest>.json`, where `<digest>` is the first 10 hex characters of a SHA-256 of the identity (src/models/profile.ts:280-282).
- **Team values identity (src/models/profile.ts:225-283):** a non-origin remote, else the URL, else the teamai.yaml `repo:` claim, else the local path. Repository-bound identities (URL-shaped) are hashed directly. A provider-relative identity is prefixed with the provider, and the provider defaults to `tgit` (src/models/profile.ts:255). A path-only identity adds a legacy team slug (src/models/profile.ts:277).
- **Legacy digests:** `legacyTeamValueHashes` lists the digests older versions wrote, and marks which of them need an explicit user adoption (src/models/profile.ts:357-393). `unadoptedLegacyFiles` lists such files and sorts them newest first (src/models/profile.ts:433-474). `findTeamValuesPath` reads a legacy file only when it is adopted (src/models/profile.ts:566-572).
- **Invalid input and failures:**
  - Unreadable or unparsable profile files: `readProfilesFile` returns a failure reason (src/models/profile.ts:589-611); `loadProfilesFile` throws it (src/models/profile.ts:621).
  - Unreadable or unparsable model inputs file: `loadModelInputs` throws, with a read, parse or schema message (src/models/profile.ts:685, 693, 699). A missing file gives `{}` (src/models/profile.ts:684).
  - `withTeamValuesLock` throws after 100 tries 50 ms apart if the lock stays taken (src/models/profile.ts:719-731).
  - `resolveProfileRef` throws for an unknown qualified reference (src/models/profile.ts:763), an unknown reference (src/models/profile.ts:776), or an ambiguous reference that matches both a team and a local profile (src/models/profile.ts:778-780).
  - `resolveProfile` throws when the profile has no API key (src/models/profile.ts:878-881) or when the requested model is not in the profile (src/models/profile.ts:883-885).
- **Route rules:** Anthropic and Gemini routes use the bare root URL. Other routes add `/v1` (src/models/profile.ts:897-900). The chosen model is moved to the front of its routes (src/models/profile.ts:902).
- **Key handling:** a team key is stored under `<team:id>@<origin>`, and a local key under `local:<id>` (src/models/profile.ts:805-807). The API key comes from the environment variable named in the stored input, or from the stored value (src/models/profile.ts:909-910).
- **Cache and state:** `withTeamValuesLock` uses `<filePath>.lock` (src/models/profile.ts:720). `bindLegacyTeamKeys` rebinds old keys once and deletes the old names (src/models/profile.ts:831-855). There is no other cache.
- **Callers:** `src/models-cmd.ts` is the main caller of the local and team profile helpers (its profile import block is `src/models-cmd.ts:14-49`; for example `src/models-cmd.ts:283`, `src/models-cmd.ts:684`). `brokenTeamProfileFiles`: `src/push.ts:1906`. `modelsEntryReader`: `src/doctor-delivery.ts:2338`, `src/models-cmd.ts:85`. `profileAgents`: `src/models-cmd.ts:686`.

### src/models/switch.ts

- **Exports:** `ALL_MODEL_AGENTS` re-export (src/models/switch.ts:24), `ModelSwitchResult` (src/models/switch.ts:78), `ActiveModelProfile` (src/models/switch.ts:85), `refusedLegacyValueKeys` (src/models/switch.ts:319), `refuseLegacyValue` (src/models/switch.ts:326), `SwitchOptions` (src/models/switch.ts:1500), `switchModelProfile` (src/models/switch.ts:1515), `restoreModelProfiles` (src/models/switch.ts:1725), `activeModelProfiles` (src/models/switch.ts:1824), `LiveModelSwitch` (src/models/switch.ts:1841), `liveModelSwitches` (src/models/switch.ts:1851), `switchedGatewayOrigins` (src/models/switch.ts:1887), `isModelProfileManaged` (src/models/switch.ts:1978).
- **Manifest:** `~/.teamai/models/managed.json` (src/models/switch.ts:92). It records, per agent, the profile, team, model, `previous` and `lastWritten` snapshots, the settings `filePath`, and a `pending` write-ahead entry (src/models/switch.ts:53-63). Top-level `legacyValueDeclines` holds declined legacy team-values keys (src/models/switch.ts:65-76).
- **Locking:** `withManifestLock` takes `<manifest>.lock` with up to 100 tries 50 ms apart (src/models/switch.ts:95-109). `switchModelProfile` takes the lock only when not a dry run (src/models/switch.ts:1520-1522). `restoreModelProfiles` does the same (src/models/switch.ts:1729-1731). `liveModelSwitches` reads without the lock and never writes (src/models/switch.ts:1843-1849).
- **Agent settings files (where the switch writes):**
  - Claude: `<claude root>/settings.json` (src/models/switch.ts:132-133). The root is `CLAUDE_CONFIG_DIR` if set, else the recorded tool root, else the default (src/models/switch.ts:120-130).
  - Codex: `<codex root>/config.toml` (src/models/switch.ts:136-137). The root is `CODEX_HOME` by the same rule (src/models/switch.ts:126).
  - OpenCode: `OPENCODE_CONFIG` if set, else `<opencode home>/opencode.json` (src/models/switch.ts:140-146).
  - Pi: `<pi home>/models.json`, parsed as JSONC (src/models/switch.ts:159-161, 168).
  - OMP: `<omp home>/models.yml` (src/models/switch.ts:181-183).
  - Muse: `<muse home>/settings.json` (src/models/switch.ts:186-188), and key file `~/.teamai/models/env.sh` (src/models/switch.ts:868).
  - Antigravity CLI: `<agy home>/../antigravity-cli/settings.json` (src/models/switch.ts:191-193), and key file from `agyKeyFilePath()` (src/models/switch.ts:874).
  - CodeBuddy: `<codebuddy home>/models.json` (src/models/switch.ts:215). WorkBuddy and other agents: `~/.<agent>/models.json` (src/models/switch.ts:217).
  - Local-agent model manifest, read only: `~/.teamai/local-agent/model-manifest.json` (src/models/switch.ts:1124).
- **Writes by agent:**
  - Claude writes `env` keys `ANTHROPIC_*` and `CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY`, plus `model` and `modelPicker` (src/models/switch.ts:26-38, 664-688). The desired snapshot points each family alias at a model whose name contains `opus`, `sonnet` or `haiku`, else the first model (src/models/switch.ts:1275-1289).
  - Codex writes top-level `model` and `model_provider`, and a `[model_providers.teamai]` block (src/models/switch.ts:1295-1308). The line edits are checked by re-parsing the result, and `unsafe` is thrown on mismatch (src/models/switch.ts:827-847).
  - Muse writes `model`, `endpoint_transport`, and `schema_version: 1` (src/models/switch.ts:951, 1315-1321), plus a `META_API_KEY` export file (src/models/switch.ts:1320).
  - Antigravity CLI writes `modelProvider: "gemini"` (src/models/switch.ts:1330) and the key function (src/models/switch.ts:1331).
  - OpenCode writes `model` as `<provider>/<model>` and the three `teamai-*` providers (src/models/switch.ts:994-998, 1373).
  - Pi and OMP write one provider keyed by the profile ref (src/models/switch.ts:506-508, 1377-1393).
  - CodeBuddy and WorkBuddy write entries into `models` and may write `availableModels` (src/models/switch.ts:1396-1408, 1152-1194).
- **Write-ahead and rollback:** `switchModelProfileUnlocked` writes a `pending` entry before writing the agent's file (src/models/switch.ts:1680-1689). A failed write restores the previous manifest entry and rethrows (src/models/switch.ts:1690-1699). A successful write removes `pending` (src/models/switch.ts:1701-1702). `recoverPending` settles an interrupted write on the next command, or leaves it alone when neither side matches (src/models/switch.ts:1424-1448).
- **Skip and failure outcomes (returned, not thrown, per agent):**
  - Unsupported protocol (src/models/switch.ts:1563-1566).
  - Agent not installed, meaning its settings directory is missing (src/models/switch.ts:1568-1571; `installed` at src/models/switch.ts:456-458).
  - Claude has a provider flag set in `settings.json` (src/models/switch.ts:1573-1581).
  - Settings file moved since the switch (src/models/switch.ts:1585-1588, 1761-1764).
  - Settings changed outside TeamAI (src/models/switch.ts:1612-1615, 1768-1771).
  - Name collision with a user-owned provider or model (src/models/switch.ts:1450-1482, 1484-1498).
  - Any thrown error inside an agent's loop becomes a `failed` result (src/models/switch.ts:1710-1712, 1815-1817).
  - Agent-level throws: `desiredSnapshot` throws for agy without a Gemini route (src/models/switch.ts:1327) and for OpenCode without a reachable model (src/models/switch.ts:1369-1371). Settings-file parse errors and shape errors throw (src/models/switch.ts:270, 276, 287, 295, 304, 411, 418, 445, 450, 594, 669, 1036, 1082-1099).
- **Warnings returned on success:** Claude shell overrides (src/models/switch.ts:710-721, 1594-1598); Muse and agy shells that predate the switch (src/models/switch.ts:1601-1608); Muse and agy restore (src/models/switch.ts:1804-1808).
- **Ownership and liveness:** `sameManaged` ignores Claude's top-level `model`, since `/model` writes that (src/models/switch.ts:369-384). `liveModelSwitches` returns `{ ok: false }` for every agent when the manifest cannot be read (src/models/switch.ts:1856-1860), and reports `switched` per agent otherwise (src/models/switch.ts:1865-1875).
- **Cache and state:** the manifest is the only persistent state. Locks use `<file>.lock` and `writeFileAtomic`/`writeJsonAtomic` write with mode `0o600` (src/models/switch.ts:315, 432, 917).
- **Callers:** `switchModelProfile`: `src/models-cmd.ts:687`, `src/models-cmd.ts:817` (with `onlyIfActive`, which the option comment says pull uses, src/models/switch.ts:1503-1505). `restoreModelProfiles`: `src/models-cmd.ts:694`, `src/uninstall.ts:4153`. `liveModelSwitches`: `src/models/aliases.ts:277`. `switchedGatewayOrigins`: `src/models-cmd.ts:195`. `activeModelProfiles`: `src/models-cmd.ts:350`, `src/models-cmd.ts:569`. `isModelProfileManaged`: `src/local-agent.ts:5432`. `refuseLegacyValue`: `src/models-cmd.ts:164`. `refusedLegacyValueKeys`: `src/models-cmd.ts:128`.
## benchmark/ (19 files)

### src/benchmark/terms.ts

- **Exports:** `BENCHMARK_NAME` (src/benchmark/terms.ts:9), `BenchmarkNameSchema` (src/benchmark/terms.ts:10), `ArmTeamSchema` (src/benchmark/terms.ts:16), `ArmTeam` (src/benchmark/terms.ts:23), `SkillChangesSchema` (src/benchmark/terms.ts:30), `SkillChanges` (src/benchmark/terms.ts:36), `TrialLimitsSchema` (src/benchmark/terms.ts:43), `TrialLimits` (src/benchmark/terms.ts:51).
- **Reads and writes:** none. Pure zod schemas; imports `CommitSchema` and `TeamPathSchema` from `src/workflow/clone.ts` (src/benchmark/terms.ts:3).
- **Rules:** a name matches `/^[A-Za-z0-9][A-Za-z0-9_-]*$/` and has no `.` or `[` (src/benchmark/terms.ts:6-9). `ArmTeamSchema` is a discriminated union on `kind`: `pulled`, `ref` (with `ref`), `without` (with a path tuple) and `none` (src/benchmark/terms.ts:16-21). `SkillChangesSchema` requires at least one skill with change `added`, `removed` or `changed` (src/benchmark/terms.ts:33). `TrialLimitsSchema` takes positive integers for `timeoutMs`, `tokens` and `maxTurns` (src/benchmark/terms.ts:44-48).
- **Invalid input:** a bad name fails with `must be letters, digits, "-" or "_", with no "."` (src/benchmark/terms.ts:10). Unknown keys are rejected by `.strict()` on the arm team, skill change and limits objects (src/benchmark/terms.ts:17-20, 30-34, 43-49).
- **Cache and state:** none.
- **Callers:** `src/benchmark/plan.ts:26`, `src/benchmark/result.ts:25`; `BENCHMARK_NAME` by `src/push-file.ts:22` and `src/self-improvement.ts:17`.

### src/benchmark/agent-match.ts

- **Exports:** `COMPARISONS` (src/benchmark/agent-match.ts:12), `Comparison` (src/benchmark/agent-match.ts:14), `compareAgent` (src/benchmark/agent-match.ts:22), `compareJudge` (src/benchmark/agent-match.ts:46).
- **Behaviour:** `compareAgent` checks four things against the observed trial: tool name (src/benchmark/agent-match.ts:30), team revision (src/benchmark/agent-match.ts:31), role when the arm names one (src/benchmark/agent-match.ts:32) and model when the arm names a concrete model, skipping native aliases (src/benchmark/agent-match.ts:33). A missing recorded value gives `not_verified`. Any deviation outweighs it (src/benchmark/agent-match.ts:36-38).
- **Reads and writes:** none. Takes `AgentObservation` as input.
- **Cache and state:** none.
- **Callers:** `compareAgent`: `src/benchmark/result.ts:301`, `src/benchmark/table.ts:264`. `compareJudge`: `src/benchmark/verdicts.ts:241`. `isNativeModelAlias` is imported from `src/models/aliases.ts:72` (`src/benchmark/agent-match.ts:7`).

### src/benchmark/calibration.ts

- **Exports:** `isMixedTask` (src/benchmark/calibration.ts:15), `isCalibrationCandidate` (src/benchmark/calibration.ts:20), `isCalibrationSampled` (src/benchmark/calibration.ts:28), `CalibrationSubject` (src/benchmark/calibration.ts:33), `calibrationSubjects` (src/benchmark/calibration.ts:42).
- **Rules:** a task is mixed when its judge kind is `both` (src/benchmark/calibration.ts:16). A trial is a candidate when it is mixed and its check output `result` is `failed` (src/benchmark/calibration.ts:21). Sampling uses `isKeySampled` over `{ calibration: { runId, step } }` and a rate (src/benchmark/calibration.ts:29).
- **Config and constants:** the rate comes from `plan.calibration?.rate`, and is 0 when absent (src/benchmark/calibration.ts:43). The plan's rate is a percentage from 0 to 100 (src/benchmark/plan.ts:194).
- **Output:** one subject per sampled candidate trial, with its correctness scorer name `correctnessScorerName(task.id)` (src/benchmark/calibration.ts:54).
- **Cache and state:** none.
- **Callers:** `isMixedTask`: `src/benchmark/start.ts:32`, `src/benchmark/history.ts:684`. `isCalibrationCandidate`: `src/benchmark/verdicts.ts:19`, `src/benchmark/verdicts.ts:390`. `calibrationSubjects`: `src/scorers/score-subjects.ts:6` (import) and `src/scorers/score-subjects.ts:155`.

### src/benchmark/conformance.ts

- **Export:** `benchmarkConformanceScenarios` (src/benchmark/conformance.ts:43).
- **Content:** two scenarios. Each holds a suite named `fix` with two arms, `claude` and `codex` (src/benchmark/conformance.ts:10-35), and expects an external driver to be held, not leased, on the baseline step `trials.baselines.fix` (src/benchmark/conformance.ts:41, 47-48, 53-54). The first checks the `isolation` requirement (src/benchmark/conformance.ts:48); the second checks the `prepare` requirement (src/benchmark/conformance.ts:54).
- **Reads and writes:** none; data only.
- **Cache and state:** none.
- **Callers:** test files only: `src/__tests__/workflow-conformance.test.ts:7` and `src/__tests__/e2e/workflow-conformance.test.ts:8`. No non-test caller.

### src/benchmark/estimate.ts

- **Exports:** `JudgeCalls` (src/benchmark/estimate.ts:18), `judgeCallsOf` (src/benchmark/estimate.ts:30), `estimateOf` (src/benchmark/estimate.ts:54), `formatEstimate` (src/benchmark/estimate.ts:123).
- **Data:** the basis is the newest of `earlier` with the same suite name, `schemaVersion === BENCHMARK_RECORD_SCHEMA_VERSION` and `outcome === 'succeeded'` (src/benchmark/estimate.ts:55-57). Per arm, cost comes from the basis trials with a complete `cost` in one unit (src/benchmark/estimate.ts:68). Judge cost comes from complete `scoringCost` and `calibration.scoringCost` values (src/benchmark/estimate.ts:75).
- **Calculation:** calibration calls are `round(mixed * calibrationRate / 100)` (src/benchmark/estimate.ts:49). The range is median with the 25th and 75th percentiles, by linear interpolation (src/benchmark/estimate.ts:98-113). Units must match or the range is undefined (src/benchmark/estimate.ts:101).
- **Failure states:** an arm absent from the basis gives `unknown: 'not_in_basis'` (src/benchmark/estimate.ts:67). An arm with no complete cost gives `unknown: 'no_cost_stated'` (src/benchmark/estimate.ts:70). No basis: the estimate has only counts and no `basis` (src/benchmark/estimate.ts:61). The estimate never refuses a run (module header, src/benchmark/estimate.ts:5).
- **Cache and state:** none. `start.ts` reads the earlier runs with `benchmarkRuns(config, { refresh: false })` and turns a read failure into a warning and an empty list (src/benchmark/start.ts:113-119).
- **Callers:** `estimateOf` and `judgeCallsOf`: `src/benchmark/start.ts:33`, `src/benchmark/start.ts:107`, `src/benchmark/start.ts:121`. `formatEstimate`: `src/workflow-commands.ts:53` (import) and `src/workflow-commands.ts:2110`.

### src/benchmark/pairing.ts

- **Exports:** `PairSide` (src/benchmark/pairing.ts:20), `PairExclusion` (src/benchmark/pairing.ts:26), `PairComparison` (src/benchmark/pairing.ts:30), `ExcludedPairs` (src/benchmark/pairing.ts:33), `comparePair` (src/benchmark/pairing.ts:41), `compareTrials` (src/benchmark/pairing.ts:58), `splitPairs` (src/benchmark/pairing.ts:74), `formatExcluded` (src/benchmark/pairing.ts:96).
- **Rules (header, src/benchmark/pairing.ts:2-10):** the first rule that matches decides. A task `sourceHash` difference excludes the pair as `task_changed` (src/benchmark/pairing.ts:42). When both sides are judged and any of `rubric`, `tool`, `model`, `effort` or `batched` differs, the pair is excluded as `judge_changed` (src/benchmark/pairing.ts:38, 45-47). Anything else compares (src/benchmark/pairing.ts:49).
- **Input:** the decider of a trial is the verdict for its task's correctness scorer (src/benchmark/pairing.ts:68). A trial whose task is missing from the record gives `undefined` (src/benchmark/pairing.ts:61, 67).
- **Output:** `splitPairs` groups excluded pairs by reason, in first-seen order (src/benchmark/pairing.ts:84-89).
- **Cache and state:** none.
- **Callers:** `compareTrials`, `splitPairs`, `formatExcluded`: `src/benchmark/table.ts:10`, `src/benchmark/history.ts:13`. `compareTrials` is called at `src/benchmark/history.ts:586` and `splitPairs` at `src/benchmark/table.ts:342`.

### src/benchmark/run-plan.ts

- **Exports:** `RunPlan` (src/benchmark/run-plan.ts:11), `trialsUnattended` (src/benchmark/run-plan.ts:23), `planOfRun` (src/benchmark/run-plan.ts:42), `plannedJudgesOf` (src/benchmark/run-plan.ts:86).
- **Reads:** the run state (`RunState`). It walks the run's steps, keeps those whose workflow is a `from` step, and takes `run.admitted[producer].output.plan` (src/benchmark/run-plan.ts:45-52). `fromRequirements` decides whether the trials are unattended (src/benchmark/run-plan.ts:24).
- **Outputs and failures (all returned as `failure`, none thrown):**
  - No plan in the run, or an `under` step with none: `invalid_arguments` (src/benchmark/run-plan.ts:57-59).
  - More than one plan: `invalid_arguments` (src/benchmark/run-plan.ts:61-63).
  - Plan `schemaVersion` differs from `BENCHMARK_PLAN_SCHEMA_VERSION`: `benchmark_plan_outdated` (src/benchmark/run-plan.ts:65-71).
  - Plan does not parse with `BenchmarkPlanSchema`: `run_unreadable` (src/benchmark/run-plan.ts:73-77).
- **Constants:** `VersionedSchema` only reads a numeric `schemaVersion` and a `suite.name` (src/benchmark/run-plan.ts:33). `prefix` is `<step>.` (src/benchmark/run-plan.ts:79).
- **Unattended rule:** unattended only when every runner has `isolation === 'sandbox'` and there is at least one (src/benchmark/run-plan.ts:26).
- **Cache and state:** none.
- **Callers:** `planOfRun`: `src/benchmark/report.ts:66`, `src/benchmark/trial.ts:141`, `src/scorers/score-subjects.ts:151`. `trialsUnattended`: `src/benchmark/start.ts:45`, `src/benchmark/start.ts:135`. `plannedJudgesOf`: `src/scorers/evidence-dir.ts:25` and `src/scorers/score-plan.ts:34`.

### src/benchmark/result.ts

- **Exports:** `TRIAL_RESULTS` (src/benchmark/result.ts:29), `TrialResult` (src/benchmark/result.ts:31), `Baseline` (src/benchmark/result.ts:36), `BENCHMARK_RECORD_SCHEMA_VERSION` (src/benchmark/result.ts:42), `BenchmarkRecordSchema` (src/benchmark/result.ts:53), `BenchmarkRecord` (src/benchmark/result.ts:138), `BenchmarkRunRecordSchema` (src/benchmark/result.ts:141), `BenchmarkRunRecord` (src/benchmark/result.ts:155), `benchmarkRecordFile` (src/benchmark/result.ts:158), `benchmarkRecord` (src/benchmark/result.ts:167), `uncheckedChecks` (src/benchmark/result.ts:429), `unmeasuredTrials` (src/benchmark/result.ts:472), `unlaunchedTrial` (src/benchmark/result.ts:499).
- **File path:** `<runsRoot>/<run>/benchmark.json` (src/benchmark/result.ts:158-159). `runsRoot` comes from `runsDir(config)`, passed in by the caller (`src/benchmark/report.ts:84`).
- **Constants:** `BENCHMARK_RECORD_SCHEMA_VERSION = 2` (src/benchmark/result.ts:42). Trial results are `passed`, `failed`, `error`, `unscored`, `not_run` (src/benchmark/result.ts:29). `MEASURED` counts `passed`, `failed` and `unscored` as measured (src/benchmark/result.ts:464).
- **Behaviour:** `benchmarkRecord` is pure. Verdicts are matched to a trial by step and by pass (src/benchmark/result.ts:170-174). The record includes the team and skill data from the plan (src/benchmark/result.ts:184 onward).
- **Invalid input:** `BenchmarkRunRecordSchema` extends the record with `run`, `teamaiVersion` and other run fields (src/benchmark/result.ts:141-146). A schema failure is not reported. `readRecord` (`src/dashboard/benchmarks.ts:49-62`) returns `undefined` when `safeParse` fails or the `run` is not a run id, so the record is left out of the history (`:55`).
- **Cache and state:** the record file is written by `reportBenchmark` with a `.tmp` file and rename (`src/benchmark/report.ts:84-87`). No cache.
- **Callers:** `benchmarkRecordFile`: `src/benchmark/report.ts:84`, `src/dashboard/benchmarks.ts:100`, `src/dashboard/benchmarks.ts:18` (import). `benchmarkRecord`: `src/benchmark/report.ts:81`.

### src/benchmark/plan.ts

- **Exports (main):** `PlannedArm` (src/benchmark/plan.ts:51), `PlannedCheck` (src/benchmark/plan.ts:55), `PlannedTask` (src/benchmark/plan.ts:79), `PlannedTrial` (src/benchmark/plan.ts:93), `BenchmarkEstimateSchema` (src/benchmark/plan.ts:107), `BenchmarkEstimate` (src/benchmark/plan.ts:125), `PinnedRubric` (src/benchmark/plan.ts:146), `PlannedJudgeSchema` (src/benchmark/plan.ts:155), `BENCHMARK_PLAN_SCHEMA_VERSION` (src/benchmark/plan.ts:163), `BenchmarkPlanSchema` (src/benchmark/plan.ts:171), `trialsOf` (src/benchmark/plan.ts:206), `checkStepOf` (src/benchmark/plan.ts:235), `baselineStepOf` (src/benchmark/plan.ts:240), `freezePlan` (src/benchmark/plan.ts:249), `runSourceHash` (src/benchmark/plan.ts:326), `compileBundle` (src/benchmark/plan.ts:376), `addedOf` (src/benchmark/plan.ts:510), `trialScorersOf` (src/benchmark/plan.ts:542), `correctnessScorerName` (src/benchmark/plan.ts:551), `CORRECTNESS_SCORERS` (src/benchmark/plan.ts:556), `isCorrectnessScorer` (src/benchmark/plan.ts:561).
- **Schema version:** `BENCHMARK_PLAN_SCHEMA_VERSION = 3` (src/benchmark/plan.ts:163). The comment says a plan of another version refuses the run's steps and its resume (src/benchmark/plan.ts:166-168). Version 3 is needed because check steps run the task's own command (src/benchmark/plan.ts:160-161).
- **Plan shape:** `BenchmarkPlanSchema` is strict (src/benchmark/plan.ts:198). Repetitions are 1 to 10 (src/benchmark/plan.ts:178). Calibration rate is 0 to 100 (src/benchmark/plan.ts:194). The plan carries no prompt, credential URL or local path (src/benchmark/plan.ts:168-169).
- **Naming:** a correctness scorer is `teamai:correctness:<task>` (src/benchmark/plan.ts:556-558). The constant `CORRECTNESS_SCORERS = 'teamai:correctness'` is the name of the default scorer family.
- **Step names:** baselines are `baselines` (src/benchmark/plan.ts:330) and a settled step is `settled` (src/benchmark/plan.ts:333).
- **Reads and writes:** none. It is pure. The plan is parsed by `planOfRun` (src/benchmark/run-plan.ts:42) and the run stores it, so it is the one record a run keeps of its measurement.
- **Callers:** `freezePlan`: `src/benchmark/start.ts:275`. `compileBundle`: `src/benchmark/start.ts:90`, `src/benchmark/start.ts:279`. `isCorrectnessScorer`: `src/scorers/score-plan.ts:33` and `src/scorers/score-plan.ts:244`. `BENCHMARK_PLAN_SCHEMA_VERSION`: `src/benchmark/run-plan.ts:9`.

### src/benchmark/verdicts.ts

- **Exports:** `TrialVerdictSchema` (src/benchmark/verdicts.ts:48), `TrialVerdict` (src/benchmark/verdicts.ts:59), `EntryVerdictSchema` (src/benchmark/verdicts.ts:64), `TrialScoringCostSchema` (src/benchmark/verdicts.ts:73), `EntryVerdict` (src/benchmark/verdicts.ts:77), `TrialCalibrationSchema` (src/benchmark/verdicts.ts:84), `TrialCalibration` (src/benchmark/verdicts.ts:89), `EntryCalibration` (src/benchmark/verdicts.ts:91), `isDecidedByCheck` (src/benchmark/verdicts.ts:251), `TrialVerdicts` (src/benchmark/verdicts.ts:321).
- **Reads:** `TrialVerdicts.of` reads the run's steps, the scored entries (`scoredEntries`, src/benchmark/verdicts.ts:139), the given-up judges (`givenUpJudges`, src/benchmark/verdicts.ts:200), and the local label store through `LabelStore.local(config)` (src/benchmark/verdicts.ts:330). For each trial it builds a verdict per pinned scorer, on the pass the trial ran (src/benchmark/verdicts.ts:333-337, 342).
- **Constants:** `RUN_ENDED = 'run_ended'` (src/benchmark/verdicts.ts:26) and `JUDGE_TOOL_UNAVAILABLE = 'judge_tool_unavailable'` (src/benchmark/verdicts.ts:29).
- **Decisions:** a correctness verdict comes from the check when `isDecidedByCheck` holds (src/benchmark/verdicts.ts:251, 342). The check decides a task that has only a check, or a task with both a check and success criteria whose check failed (per `isDecidedByCheck`, read at src/benchmark/verdicts.ts:251 only by name; the body was not read, for the exact rule). The rule is `task.judge.kind === 'check'`, or `both` with a check output that did not pass (`:252`).
- **Invalid input:** the schemas parse run step outputs with `safeParse`, so a malformed output gives `undefined` instead of an error (for example src/benchmark/verdicts.ts:341, `CheckOutputSchema.safeParse(...)`).
- **Cache and state:** none of its own. It reads the label store.
- **Callers:** `TrialVerdicts.of`: `src/benchmark/report.ts:69`; `TrialVerdicts.calibrations`: `src/benchmark/report.ts:70`. `isDecidedByCheck`: `src/benchmark/verdicts.ts:342` (inside the module). `EntryVerdict` type: `src/benchmark/report.ts:23`.

### src/benchmark/table.ts

- **Exports (main):** `observedTrials` (src/benchmark/table.ts:215), `usageOf` (src/benchmark/table.ts:223), `agentCostsOf` (src/benchmark/table.ts:235), `deviationsOf` (src/benchmark/table.ts:261), `benchmarkTable` (src/benchmark/table.ts:275), `dominanceOf` (src/benchmark/table.ts:368), `calibrationOf` (src/benchmark/table.ts:408), `selfJudgedOf` (src/benchmark/table.ts:441), `benchmarkCells` (src/benchmark/table.ts:462), `formatResourceEffect` (src/benchmark/table.ts:562), `formatBenchmarkTable` (src/benchmark/table.ts:615), `costTotal` (src/benchmark/table.ts:670), `formatEstimateAmount` (src/benchmark/table.ts:694), `formatCostRange` (src/benchmark/table.ts:699), `wilson` (src/benchmark/table.ts:730), `pairedDifference` (src/benchmark/table.ts:751), `ROUTING_VALUES` (src/benchmark/table.ts:770), `resourceEffects` (src/benchmark/table.ts:827).
- **Input:** a `BenchmarkRecord` (or `{ benchmark }`) only. The module reads no file (`BenchmarkTableInput`, src/benchmark/table.ts:204; `benchmarkTable` at src/benchmark/table.ts:275-277).
- **Statistics:** `Z = 1.96` (src/benchmark/table.ts:727). `wilson` is the Wilson score interval, clamped to `[0, 1]` (src/benchmark/table.ts:730-737). Paired differences use a second interval (src/benchmark/table.ts:751-765).
- **Constants:** `RESULT_COLUMNS` and `INVALID_REASONS` labels (src/benchmark/table.ts:199-200); the caption `These results hold for these tasks, this run and this machine.` (src/benchmark/table.ts:197).
- **Graded scorers:** a correctness scorer with more than two labels makes the table graded (src/benchmark/table.ts:278-279).
- **Failure states:** none thrown in the parts read. Unknown values are shown as `unknown` by the routing type (src/benchmark/table.ts:770).
- **Cache and state:** none.
- **Callers:** `benchmarkTable`: `src/benchmark/report.ts:90`, `src/benchmark/history.ts:405`, `src/benchmark/history.ts:692`, `src/benchmark/table.ts` (internal). `benchmarkCells`: `src/dashboard/workflow-runs.ts:423`. `wilson`: `src/scorers/results.ts:572`, `src/benchmark/table.ts:401` (internal). `formatBenchmarkTable`: `src/benchmark/report.ts:99`.

### src/benchmark/history.ts

- **Exports (main):** `BenchmarkRunInput` (src/benchmark/history.ts:25), `ArmPairs` (src/benchmark/history.ts:37), `Regression` (src/benchmark/history.ts:48), `BENCHMARK_WINDOWS` (src/benchmark/history.ts:54), `BenchmarkHistoryQuery` (src/benchmark/history.ts:56), `ARM_DIMENSIONS` (src/benchmark/history.ts:138), `armKey` (src/benchmark/history.ts:327), `regressionOf` (src/benchmark/history.ts:816), `formatRegression` (src/benchmark/history.ts:853), `runComparisons` (src/benchmark/history.ts:881), `BenchmarkHistory` (src/benchmark/history.ts:885).
- **Inputs:** `BenchmarkHistory.of` takes `runs` and `query` in memory; it does not read files (src/benchmark/history.ts:886). The dashboard loads the runs (`src/dashboard/benchmarks.ts:242`).
- **Windows:** `BENCHMARK_WINDOWS = [30, 90, 365]` days (src/benchmark/history.ts:54). `DAY_MS` is one day in milliseconds (src/benchmark/history.ts:307). The window is `[now - windowDays, now]` by ISO string (src/benchmark/history.ts:887-889).
- **Arm identity:** `armKey` joins `name`, `tool`, `model`, `effort`, team choice, workflow name and, only when set, `role` into JSON (src/benchmark/history.ts:327-328). `TEAM_ORDER` ranks team kinds (src/benchmark/history.ts:520).
- **Regression rule:** `regressionOf` picks the newest earlier run that started before `current`, succeeded, has the same `schemaVersion`, same suite name and same arm set (src/benchmark/history.ts:819-821). It pairs trials by arm, task and repetition (src/benchmark/history.ts:826-828), and counts pairs with `compareTrials` and `splitPairs` (src/benchmark/history.ts:833). An arm drops when the 95% paired-difference upper bound is below zero (src/benchmark/history.ts:843-846). Results: `no_comparable`, `held`, or `dropped` (src/benchmark/history.ts:823, 838, 849).
- **Failure states:** `regressionOf` returns `no_comparable` when no earlier run matches (src/benchmark/history.ts:823) or when no arm has a compared pair (src/benchmark/history.ts:838).
- **Cache and state:** none.
- **Callers:** `BenchmarkHistory.of`: `src/dashboard/benchmarks.ts:242`. `BENCHMARK_WINDOWS`: `src/dashboard/benchmarks.ts:17`, `src/dashboard/benchmarks-client.ts:9`. `regressionOf`: `src/benchmark/report.ts:114`. `runComparisons`: `src/benchmark/report.ts:104`, `src/dashboard/self-improvement.ts:15`. `armKey`: `src/dashboard/self-improvement.ts:15`, `src/benchmark/estimate.ts:9`.

### src/benchmark/report.ts

- **Exports:** `BenchmarkReport` (src/benchmark/report.ts:31), `reportBenchmark` (src/benchmark/report.ts:49).
- **Reads:** the run found by `findAttemptRun(env)` (src/benchmark/report.ts:50); `COMPARE` from `env` (src/benchmark/report.ts:54); the plan through `planOfRun` (src/benchmark/report.ts:66); the verdicts through `TrialVerdicts` (src/benchmark/report.ts:69-70).
- **Writes:** `<runsDir>/<run>/benchmark.json`, written as `benchmark.json.tmp` then renamed (src/benchmark/report.ts:84-87). Then `queueBenchmarkRecord` (src/benchmark/report.ts:88) and `publishPendingRecords` (src/benchmark/report.ts:89) try to publish it; a publish failure leaves `record: pending`.
- **Config:** `COMPARE` must be `true` or `false` (src/benchmark/report.ts:43, 54-58). With `COMPARE=true`, the record is compared with published records (src/benchmark/report.ts:93, 111-115).
- **Invalid input and failures (returned as `failure`):**
  - `COMPARE` not `true` or `false`: `invalid_arguments` (src/benchmark/report.ts:56-58).
  - Run not in a finalizing step: `invalid_arguments` (src/benchmark/report.ts:62-64).
  - The plan failures from `planOfRun` pass through (src/benchmark/report.ts:68).
- **Output:** text with the asked-permissions notice when trials are not sandboxed (src/benchmark/report.ts:91, 117), unlaunched arms (src/benchmark/report.ts:138-140), unchecked checks (src/benchmark/report.ts:120-126), unmeasured trials (src/benchmark/report.ts:129-135), `record: pending` (src/benchmark/report.ts:100), and the regression text (src/benchmark/report.ts:101).
- **Cache and state:** none beyond the record file. The record is keyed by run id, so a second report writes the same file (module header, src/benchmark/report.ts:4-6).
- **Callers:** `reportBenchmark`: `src/workflow-commands.ts:52` (import) and `src/workflow-commands.ts:2015`.

### src/benchmark/trial.ts

- **Exports:** `CommittedSuite` (src/benchmark/trial.ts:41), `commitCheckFiles` (src/benchmark/trial.ts:44), `trialBlocker` (src/benchmark/trial.ts:123), `toolUnavailableNotice` (src/benchmark/trial.ts:131), `outdatedBenchmarkPlan` (src/benchmark/trial.ts:140), `prepareCheckPlace` (src/benchmark/trial.ts:182), `decideCheckReport` (src/benchmark/trial.ts:216).
- **Commit cache:** `commitCheckFiles(cache, suite)` takes a bare git repo path (`cache`) from its caller. It runs `git init --bare` in it (src/benchmark/trial.ts:80), writes each file as a blob (src/benchmark/trial.ts:85-90), builds a tree and a commit (src/benchmark/trial.ts:93-96), and stores the commit as a ref `refs/benchmark/<sha>` so gc keeps it (src/benchmark/trial.ts:100). The author and committer are fixed as `teamai` with date `946684800 +0000` (2000-01-01 UTC) so the same files give the same commit (src/benchmark/trial.ts:73-74).
- **Temporary files:** a `teamai-check-files-*` directory under `os.tmpdir()`, holding the git index and blob files, removed in a `finally` (src/benchmark/trial.ts:68, 104).
- **Callers of the cache:** `src/benchmark/start.ts:262` passes `commitCacheOf(config, found.repo)`; `src/benchmark/start.ts:700` passes a `teamai-try-commits-*` temp dir from `tryBenchmarkTask`. The `commitCacheOf` path is defined in `src/workflow/place/place.ts` Its body is outside this note.
- **Failures:** `commitFiles` returns `{ failed }` for each git step rather than throwing (src/benchmark/trial.ts:77, 82, 89, 92, 95, 98, 102). `commitCheckFiles` returns `{ ok: false, task, failed }` (src/benchmark/trial.ts:54).
- **Blocked modes:** `BLOCKED` (src/benchmark/trial.ts:111-116) gives a reason for `no_workspace`, `user_scope`, `self` and `http`. Self mode is checked first (src/benchmark/trial.ts:124). `trialBlocker` also uses `teamRefBlocker` with the user-scope config (src/benchmark/trial.ts:125-127).
- **Outdated plan:** `outdatedBenchmarkPlan` returns the `benchmark_plan_outdated` failure only (src/benchmark/trial.ts:140-143).
- **Check step behaviour:** `prepareCheckPlace` restores protected paths and writes `check.add` files, returns the failure and logs it (src/benchmark/trial.ts:182-198). `decideCheckReport` fails `invalid_report` when no exit code is reported (src/benchmark/trial.ts:223-228); otherwise it maps the exit code to a verdict (src/benchmark/trial.ts:232) and stores a label for a trial's check unless the task has success criteria and passed (src/benchmark/trial.ts:243-249).
- **Labels:** `storeCheckLabel` fails `run_unreadable` when the plan pins no correctness scorer (src/benchmark/trial.ts:274) and `busy` when the label store is locked (src/benchmark/trial.ts:284). It writes through `LabelStore.append` (src/benchmark/trial.ts:282).
- **Env:** git gets the process env minus `SANDBOX_WITHHELD_ENV` names (src/benchmark/trial.ts:164-166).
- **Callers:** `commitCheckFiles` and `trialBlocker`: `src/benchmark/start.ts:44`, `:82`, `:262`, `:700`. `outdatedBenchmarkPlan`: `src/workflow-commands.ts:51` and `:1537`. `prepareCheckPlace`, `outdatedBenchmarkPlan` and `decideCheckReport` are wrapped in `src/scorers/engine-hooks.ts:34-46`, which loads this module lazily. `src/workflow/protocol.ts:9` imports the wrappers, `src/workflow/protocol.ts:593` describes the prepare step, and `src/workflow/protocol.ts:1071` calls `decideCheckReport`. `toolUnavailableNotice`: `src/benchmark/report.ts:22` (import) and `src/benchmark/report.ts:139`.

### src/benchmark/start.ts

- **Exports:** `Chosen` (src/benchmark/start.ts:60), `BenchmarkPlanned` (src/benchmark/start.ts:70), `planBenchmark` (src/benchmark/start.ts:80), `planStep` (src/benchmark/start.ts:130), `tryBenchmarkTask` (src/benchmark/start.ts:664).
- **Reads:** the cached suite (`loadCachedSuite`, src/benchmark/start.ts:172), the suite's files for `try` (`readSuiteFiles`, src/benchmark/start.ts:678), the team revision from `teamDelivery` (src/benchmark/start.ts:613-614), the arm aliases from `withTeamRevision` (src/benchmark/start.ts:602), the earlier runs for the estimate (src/benchmark/start.ts:115), and the task file and suite file on disk for `try` (src/benchmark/start.ts:671-678).
- **Writes:** none to the team repo. `plan` freezes the bundle and plan in memory. `try` writes temp commit caches (src/benchmark/start.ts:689) and removes them (src/benchmark/start.ts:708).
- **Refusals (returned as `{ refused }` or `failure`, not thrown):** `team_ref_blocked` when `trialBlocker` returns a reason (src/benchmark/start.ts:82-84); `team_revision_unpullable` (src/benchmark/start.ts:170); `benchmark_not_found` when no cached version exists (src/benchmark/start.ts:174-175); `invalid_arguments` when `--task` or `--arm` names a missing one (src/benchmark/start.ts:180, 183); `commit_unreachable` (src/benchmark/start.ts:193); `check_files_unwritable` (src/benchmark/start.ts:265); `scorer_not_found` (src/benchmark/start.ts:241, 249); `scoring_unavailable` (src/benchmark/start.ts:294); `arm_workflow_unrunnable` and `workflow_namespace_conflict` from `pinArmWorkflow` (src/benchmark/start.ts:229); `role_unavailable` (src/benchmark/start.ts:216).
- **Missing task or arm:** a task or arm the suite does not declare is refused with `invalid_arguments`, and the message lists the suite's tasks or arms (`src/benchmark/start.ts:180`, `:183`). A missing suite is `benchmark_not_found` (`src/benchmark/start.ts:175`). A suite has no step list of its own.
- **planStep refusal:** a run with no deadline, or one longer than the suite's timeout, is refused with `invalid_arguments` (src/benchmark/start.ts:138-143).
- **Config:** the plan's timeout is the suite's timeout (src/benchmark/start.ts:92). `try` gives the check `suite.timeoutMs` as its lease expiry (src/benchmark/start.ts:718).
- **Cache and state:** reads the suite cache (`loadCachedSuite`) only. Its own commit cache lives in the path `commitCacheOf` gives (src/benchmark/start.ts:262, 632). Fetches by SHA go into that cache (module comment, src/benchmark/start.ts:162-163, 627-629).
- **Callers:** `planBenchmark`, `planStep` and `tryBenchmarkTask` are imported by `src/workflow-commands.ts:50`. Call sites: `planStep` in `benchmarkPlan` (`src/workflow-commands.ts:1999`); `planBenchmark` as the preflight of `benchmarkRun`, where a `refused` result ends the run (`:2049-2054`); and `tryBenchmarkTask` in `benchmarkTry` (`:2139`).

### src/benchmark/suite-cache.ts

- **`suiteCacheDir(config)`** (src/benchmark/suite-cache.ts:87-96) is `<data home>/workspaces/<id>/benchmarks/cache` in self mode, and `<data home>/benchmarks/cache` otherwise. Each suite is cached as `<name>.json` in it.

- **Exports:** `SyncTeamResult` (src/benchmark/suite-cache.ts:29), `syncTeamDefinitions` (src/benchmark/suite-cache.ts:38), `readSuiteFiles` (src/benchmark/suite-cache.ts:59), `loadCachedSuite` (src/benchmark/suite-cache.ts:103), `listCachedSuites` (src/benchmark/suite-cache.ts:125), `suiteDirectories` (src/benchmark/suite-cache.ts:156).
- **Reads:** the knowledge checkout `getKnowledgeDir(config)` (src/benchmark/suite-cache.ts:139), its `benchmarks/` tree through `Resources.layer` (src/benchmark/suite-cache.ts:213, 231), the roles and projects manifests (src/benchmark/suite-cache.ts:140), and each suite's files and `tasks/` (src/benchmark/suite-cache.ts:269-270). Symlinks are not read: `realpath` must equal the joined path (src/benchmark/suite-cache.ts:69), and a non-file is skipped (src/benchmark/suite-cache.ts:72).
- **Cache directory:** normal mode `<dataHome>/benchmarks/cache` (src/benchmark/suite-cache.ts:95). Self mode `<dataHome>/workspaces/<managedMcpWorkspaceId>/benchmarks/cache` (src/benchmark/suite-cache.ts:91-93). One file per suite, `<name>.json` (src/benchmark/suite-cache.ts:98-100).
- **Cache entry shape:** `SuiteCacheSchema` holds `suite`, `tasks`, `files` (defaults to `[]`) and `validatedAt` (src/benchmark/suite-cache.ts:49-51). Files are base64 with mode `100644` or `100755` (src/benchmark/suite-cache.ts:50, 75).
- **Writes:** `syncSuites` writes each valid suite with `writeJsonAtomic` (src/benchmark/suite-cache.ts:313-315) unless `options.dryRun` (src/benchmark/suite-cache.ts:313).
- **Keep and clear rules:**
  - An invalid suite keeps its last valid cached version when the diagnostics do not drop it (`dropsKeptVersion`) and a cache file exists (src/benchmark/suite-cache.ts:320-322). Otherwise the warning says it has no runnable version (src/benchmark/suite-cache.ts:324).
  - After the loop, any cache file whose name no sync settled is removed (src/benchmark/suite-cache.ts:328-341). Skipped on `dryRun` (src/benchmark/suite-cache.ts:328) and when the cache directory cannot be read (src/benchmark/suite-cache.ts:331-335).
- **Invalid input and failures:**
  - `loadCachedSuite` returns `null` for an invalid name (src/benchmark/suite-cache.ts:104), a missing file (src/benchmark/suite-cache.ts:107), JSON that does not parse (src/benchmark/suite-cache.ts:112-113), a schema mismatch (src/benchmark/suite-cache.ts:118), a suite that does not parse or whose name differs from the file name (src/benchmark/suite-cache.ts:121).
  - `suiteNamespaces` returns `undefined` on any manifest error (src/benchmark/suite-cache.ts:147-149).
  - A suite in a namespace directory that the member does not receive is refused (src/benchmark/suite-cache.ts:225). A name defined in two active namespaces gives `benchmark_namespace_conflict` (src/benchmark/suite-cache.ts:254-263).
  - `report` (`:191-206`, called at `:214` and `:232`) throws `Unhandled diagnostic kind` for a kind not in the switch (`:202`). `ResourceDiagnostic.kind` is `'invalid' | 'note'` (`src/resources/resolver.ts:53-57`), so the `never` assignment turns a new kind into a compile error. The branch runs only for data that bypasses those types.
- **Callers:** `syncTeamDefinitions`: `src/push.ts:1219`, `src/doctor-scorers.ts:103`, `src/pull.ts:3745` (dynamic imports, `src/push.ts:1218`, `src/pull.ts:3745`). `loadCachedSuite`: `src/benchmark/start.ts:172`, `src/dashboard/layered-resources.ts:495`. `listCachedSuites`: `src/session-to-task.ts:118`, `src/session-flow/task-candidates.ts:56`, `src/scorers/failure-links.ts:7`. `suiteDirectories`: `src/dashboard/layered-resources.ts:475`, `src/workflow/place/team.ts:174`. `readSuiteFiles`: `src/benchmark/start.ts:678`.

### src/benchmark/team-without.ts

- **Exports:** `withoutRefusal` (src/benchmark/team-without.ts:54), `teamFilesAt` (src/benchmark/team-without.ts:92), `coveredSkillName` (src/benchmark/team-without.ts:112), `skillDefinitionOf` (src/benchmark/team-without.ts:119), `armSources` (src/benchmark/team-without.ts:133), `coveredDelivery` (src/benchmark/team-without.ts:168), `leavesOut` (src/benchmark/team-without.ts:319).
- **Method:** it moves each listed path out of the team checkout, runs pull's resolvers once with and once without it, and compares the delivery keys (src/benchmark/team-without.ts:297-302). It works in a temporary checkout of the team revision (`withTeamRevision`, src/benchmark/team-without.ts:77). It moves paths into `teamai-without-*` temp dirs under `os.tmpdir()` (src/benchmark/team-without.ts:263-265) and puts every path back in a `finally` (src/benchmark/team-without.ts:308-315).
- **Reasons by directory:** `REASONS` maps `skills`, `rules`, `agents`, `claudemd`, `docs` and `agentsmd` to reason functions (src/benchmark/team-without.ts:41-45).
- **Refusal codes:** `arm_team_unreadable` when git cannot list the revision (src/benchmark/team-without.ts:61-63) or delivery cannot be read (src/benchmark/team-without.ts:79-81); `arm_team_unresolved` when a path is absent (src/benchmark/team-without.ts:68-70), when it is `teamai.yaml` (src/benchmark/team-without.ts:72-74), or when the path changes nothing (src/benchmark/team-without.ts:83).
- **Throws:** `deliveryAt` throws `its teamai.yaml cannot be read` when `loadTeamConfig` returns null (src/benchmark/team-without.ts:325-327). `withTeamRevision` catches it and returns `{ failed }` (`src/workflow/cache.ts:1063-1064`).
- **Cache and state:** no persistent cache. The temp dirs are removed in `finally`; `fs.rm` on them is not called with `force` (src/benchmark/team-without.ts:313-314).
- **Callers:** `teamFilesAt`: `src/benchmark/start.ts:324` and `src/benchmark/team-without.ts:194`. `coveredDelivery`: `src/benchmark/start.ts:346`. `withoutRefusal`: `src/benchmark/start.ts:407`. `leavesOut`: `src/benchmark/start.ts:43` (import). `coveredSkillName` and `armSources` are used at `src/benchmark/start.ts:333` and `:352` (`coveredSkillName`), and `armSources` is used inside the module at `:173` with no other caller in `src/`.

### src/benchmark/arm-workflow.ts

- **Exports:** `PinnedArmWorkflow` (src/benchmark/arm-workflow.ts:21), `pinArmWorkflow` (src/benchmark/arm-workflow.ts:43).
- **Reads:** the team revision through `withTeamRevision` (src/benchmark/arm-workflow.ts:49). Inside it, `syncScorersThenWorkflows` (src/benchmark/arm-workflow.ts:50), `loadCachedWorkflow` (src/benchmark/arm-workflow.ts:59), and `loadWorkflowTree` (src/benchmark/arm-workflow.ts:62). It reads source text from the cache entry `content` (src/benchmark/arm-workflow.ts:127).
- **Refusals (`{ ok: false, code, message }`):**
  - Two namespaces define the workflow: `workflow_namespace_conflict` (src/benchmark/arm-workflow.ts:53-57, 72).
  - Missing or unrunnable at that revision (src/benchmark/arm-workflow.ts:61, 64, 70, 74).
  - No `task` string input (src/benchmark/arm-workflow.ts:77-79).
  - Other required inputs (src/benchmark/arm-workflow.ts:82-86).
  - `finally` steps (src/benchmark/arm-workflow.ts:89-91).
  - A workflow folder (src/benchmark/arm-workflow.ts:96-101).
  - An unrunnable step, from `unrunnableStep` (src/benchmark/arm-workflow.ts:103-111, 187-211). Refused step kinds: a PR delivery (src/benchmark/arm-workflow.ts:191), a person asked (src/benchmark/arm-workflow.ts:193), a workspace other than `continue` (src/benchmark/arm-workflow.ts:195), a command without `workspace: continue` (src/benchmark/arm-workflow.ts:197), a per-item workflow in `continue` (src/benchmark/arm-workflow.ts:201), and a `from` step (src/benchmark/arm-workflow.ts:204).
  - An agent prompt when the arm sets no model (src/benchmark/arm-workflow.ts:114-122, 214-226).
  - A cache that cannot be parsed (src/benchmark/arm-workflow.ts:127-129).
- **Copy rule:** each prompt runs the arm's tool, its model and effort when set, and `permissions: unattended` when unattended (src/benchmark/arm-workflow.ts:247-260). Each copy is keyed `<file>.<12 hex of sha256 of the body>` (src/benchmark/arm-workflow.ts:150-151). A copy's sub-workflows get their own keys (src/benchmark/arm-workflow.ts:149, 266, 268).
- **Cache and state:** no persistent state. The returned `files` map is put in the plan's bundle (src/benchmark/arm-workflow.ts:157).
- **Callers:** `pinArmWorkflow`: `src/benchmark/start.ts:37` (import), `src/benchmark/start.ts:224`.
### src/benchmark/suite.ts

- **Role:** parses one suite directory and its task files into typed values. The header says each file is parsed once, here, and that nothing after this module validates a suite again (src/benchmark/suite.ts:1-6).
- **Exports (main):** `ArmValues` (src/benchmark/suite.ts:131), `TaskSourceSchema` (src/benchmark/suite.ts:349), `TaskSource` (src/benchmark/suite.ts:353), `taskSourceOf` (src/benchmark/suite.ts:358), `CheckFile` (src/benchmark/suite.ts:488), `FileMode` (src/benchmark/suite.ts:495), `TaskCheck` (src/benchmark/suite.ts:501), `TaskJudge` (src/benchmark/suite.ts:517), `Task` (src/benchmark/suite.ts:524), `Arm` (src/benchmark/suite.ts:546), `Suite` (src/benchmark/suite.ts:559), `SourceFile` (src/benchmark/suite.ts:582), `SuiteFile` (src/benchmark/suite.ts:588), `SuiteParse` (src/benchmark/suite.ts:594), `parseSuite` (src/benchmark/suite.ts:606), `defaultsArmOf` (src/benchmark/suite.ts:694), `checkFilesNamed` (src/benchmark/suite.ts:702).
- **Reads and writes:** none. The input is `SourceFile` values (path and text) and `SuiteFile` values (base64 bytes), which the caller has already read. The module does no file I/O itself.
- **Constants and limits:**
  - `MAX_LANES = 32` and the `parallel` range of 1 to 32 (src/benchmark/suite.ts:40-41, 174).
  - `repetitions` must be 1 to 10 and defaults to 3 (src/benchmark/suite.ts:172).
  - `timeout` is required, parsed by `durationMs` (src/benchmark/suite.ts:43-50, 176).
  - `calibration.rate` is 0 to 100 (src/benchmark/suite.ts:196).
  - `MAX_MATRIX_ARMS = 12` (src/benchmark/suite.ts:159). An arm list has 1 to 6 entries (src/benchmark/suite.ts:170).
  - `PULLED` is the default team choice, `{ kind: 'pulled' }` (src/benchmark/suite.ts:63, 654).
  - `TEAM_REF` is the git ref pattern for a team ref (src/benchmark/suite.ts:70).
  - `RepoUrlSchema` accepts only `https:`, `ssh:` or `git:` URLs with no credentials (src/benchmark/suite.ts:25-30).
  - Message constants `TOKENS`, `PERCENT` and `WHOLE` (src/benchmark/suite.ts:35-37).
- **Schema rules:**
  - The suite schema is strict (src/benchmark/suite.ts:197).
  - `trial.timeout` must be shorter than the suite `timeout` (src/benchmark/suite.ts:198-199).
  - A task has `check`, `successCriteria`, or both, and at least one is required (src/benchmark/suite.ts:392-396). A task with only `successCriteria` gets the `criteria` judge kind (src/benchmark/suite.ts:393). Both set gives the `both` kind (src/benchmark/suite.ts:464).
  - A scorer name may not contain `:` (src/benchmark/suite.ts:162).
  - `ArmFileSchema` adds a `recall` boolean and is strict (src/benchmark/suite.ts:137-146).
  - `MatrixSchema` crosses `tool`, `model`, `team`, `workflow` and `role` values (src/benchmark/suite.ts:149-155).
- **Parsing (`parseSuite`):**
  - The suite's `name` must equal its directory name, else a diagnostic is returned (src/benchmark/suite.ts:614-616).
  - Each task file's id is its basename and must match `BENCHMARK_NAME` (src/benchmark/suite.ts:625-629).
  - A suite with no valid task returns failure with `has no valid task` (src/benchmark/suite.ts:650-651).
  - An arm list with no arm returns failure with `a suite has 1 to 6 arms` (src/benchmark/suite.ts:658).
  - An arm's team defaults to `PULLED` (src/benchmark/suite.ts:654).
  - `isAlias` is an optional callback that the sync passes in; without it no model is checked against aliases (src/benchmark/suite.ts:600-605).
  - `files` are the bytes of the suite directory that tasks' `check.add` entries name (src/benchmark/suite.ts:603-604, 618-620).
  - The result is `{ ok: true, suite, ... }` or `{ ok: false, diagnostics }` (src/benchmark/suite.ts:597).
- **YAML helpers:** `parseFile` parses with `parseDocument` and `uniqueKeys: true`. A YAML error becomes a diagnostic, and so does a schema failure, with the line taken from the YAML node path (src/benchmark/suite.ts:720-738). `diagnosticAt` maps a path to a line and column (src/benchmark/suite.ts:740-741).
- **Failure states:** all failures are returned as diagnostics. Nothing is thrown in the lines read.
- **Cache and state:** none. The cache is in `src/benchmark/suite-cache.ts`.
- **Callers:**
  - `parseSuite`: `src/benchmark/suite-cache.ts:119` (reading the cache back), `src/benchmark/suite-cache.ts:291` (sync), `src/benchmark/start.ts:679` (`try`).
  - `taskSourceOf`: `src/self-improvement.ts:200`, `src/dashboard/self-improvement.ts:137`.
  - `defaultsArmOf`: `src/benchmark/start.ts:268`.
  - `checkFilesNamed`: `src/benchmark/suite-cache.ts:82`.
## wiki-engine/ (35 files)

Only six wiki-engine files do file I/O or read the environment: `core/graph-index.schema.ts`, `knowledge-reconciler.ts`, `code-knowledge/code-collector.ts`, `code-knowledge/code-incremental.ts`, `code-knowledge/ast/import-resolver.ts`, `code-knowledge/ast/index.ts`, and `code-knowledge/ast/parser-registry.ts` (WASM loads). `grep -n` for `readFile|writeFile|mkdir|readdir|stat|process.env` across the folder found no other hits. The remaining files are pure functions over in-memory values.

### wiki-engine/core/graph-index.schema.ts

- **Exports (main):** `GRAPH_INDEX_SCHEMA_VERSION` (src/wiki-engine/core/graph-index.schema.ts:16), `RELATION_TYPES` (:18), `GRAPH_EDGE_SOURCES` (:52), `GraphNode` (:30), `GraphEdge` (:88), `GraphIndex` (:134), `toPageSlug` (:130), `parseGraphIndex` (:242), `createGraphIndex` (:251), `addNode` (:264), `addEdge` (:273), `findNeighbors` (:302), `validateGraph` (:384), `computeGraphHealth` (:470), `loadGraphIndex` (:562), `saveGraphIndex` (:579), `mergeGraphs` (:597).
- **Schema version:** the string `team-wiki.graph-index.v1` (:16). Legacy versions are accepted by a transform: `LEGACY_GRAPH_INDEX_SCHEMA_VERSION = 1` (:67), `LEGACY_WIKI_CONFIDENCES` (:73), `LEGACY_RELATIONS` (:80), `LEGACY_WIKI_CATEGORIES` (:84).
- **Reads:** `loadGraphIndex` reads `<wikiRoot>/.indices/graph-index.json` (:563) with `readRegularFile` and parses it through `parseGraphIndex` (:569).
- **Writes:** `saveGraphIndex` creates `<wikiRoot>/.indices` (:580-581) and writes `graph-index.json` as two-space JSON with `writeFile` (:582-583). It returns the path (:585).
- **Failure states:** `loadGraphIndex` returns `null` on any read, parse or schema failure (:570-572). `parseGraphIndex` returns `null` when the schema does not match (:243-245). `createGraphIndex` sets `generatedAt` to the current time (:254).
- **Merge rule:** `mergeGraphs` deduplicates edges by `from|to|relation`, and the edge with richer evidence wins (module comment, :589-596).
- **Cache and state:** the saved file is the only persistent state of this module. No in-memory cache.
- **Callers (outside wiki-engine):** `loadGraphIndex`: `src/graph-aggregate.ts:204`, `src/code-knowledge-recall.ts:617`. `saveGraphIndex`: `src/codebase-extract.ts:1134`. `mergeGraphs`: `src/codebase-extract.ts:1117`, `src/graph-aggregate.ts:66`. `createGraphIndex`: `src/graph-aggregate.ts:26` (dynamic import).

### wiki-engine/core/wiki-protocol.ts

- **Exports (main):** `WikiCategory` (:3), `WikiConfidence` (:20), `WikiEvidenceType` (:32), `WikiEvidence` (:34), `WikiPageMetadata` (:48), `WikiPageDraft` (:66), `WIKI_CATEGORIES` (:121), `CONFIDENCE_SCORE_DEFAULTS` (:26), `safeIgnore` (:155), `slugifyWiki` (:172), `wikiPagePath` (:181), `normalizeRelativePagePath` (:192), `wikiLinkTarget` (:198), `toPosix` (:202).
- **Constants:** `WIKI_CATEGORIES` has 15 categories (:121-137). `SAFE_IGNORE_SEGMENTS` names `.git`, `.teamwiki`, `teamwiki`, `node_modules`, `dist`, `build`, `.venv`, `venv`, `coverage`, `.next` and `.turbo` (:139-151). `SENSITIVE_FILE_NAMES` is `credentials.json` (:153).
- **Path rules:** `safeIgnore` returns true for any path with an ignored segment (:159-161), a basename starting with `.env` or in the sensitive list (:165-167), or a `.pem`, `.key`, `.p12` or `.pfx` extension (:169). `slugifyWiki` maps to `[a-z0-9]` plus the CJK range, and falls back to `untitled` (:172-178). `wikiPagePath` uses `relativePath` when set, else `<domain>/<category>s/<slug>.md` (:181-190). `normalizeRelativePagePath` adds `.md` when missing (:195).
- **Reads and writes:** none. Pure.
- **Callers:** `safeIgnore`: `src/codebase-freshness.ts:14` (import), `:266`, `:285`, `:314`; inside `src/wiki-engine/code-knowledge/code-collector.ts:8` (import, used by `walk` at :167 and :174). `slugifyWiki` and `wikiPagePath`: no caller outside wiki-engine.

### wiki-engine/knowledge-reconciler.ts

- **Exports:** `ReconcileOptions` (:31), `ReconcileGraphEdge` (:44), `ReconcileGap` (:53), `ReconcileConflict` (:59), `ReconcileResult` (:66), `RelationCandidate` (:85), `reconcileKnowledge` (:347).
- **Options:** `wikiRoot` (required), `dryRun` (default `false`, :349), `productDirs` (default `['product', 'docs']`, :350), `codeDirs` (default `['evidence/code']`, :351), `resourceRoot` (:41). When `resourceRoot` is unset and the wiki root's basename is `teamwiki`, its parent is used (:465-466).
- **Reads:** the product and code pages under `wikiRoot/<dir>` through `readPages`, recursively, for `.md` files (:223-244, :362-369). The rule and doc pages of `resourceRoot` (:471-472). `graph-index.json` as the base (`loadReconciliationBase`, :147-149).
- **Writes:** only when `dryRun` is false, and only when the merged graph differs from the file on disk (:583, :634). The write goes through `saveGraphIndex` (see above). `graphUnchanged` compares the JSON text with the saved `generatedAt` (:136-145) so a no-change run writes nothing.
- **Constants:** `BRIDGE_EDGE_SOURCE = 'bridge-reconcile'` (:106), `PRODUCT_PAGE_DOMAIN` and `CODE_PAGE_DOMAIN` (:110-111), `REPAIRABLE_CODE_EDGE_SOURCES` = `code-ast` and `code-heuristic` (:112), `MISSING_PATH_ERROR_CODE = 'ENOENT'` (:113). A direct term match gets weight 0.9, and a title proximity match adds 0.1 (:401-402).
- **Failure states:**
  - An unsafe directory name, one with `..` or an absolute path, throws `Unsafe directory path rejected` (:353-356).
  - A graph file that exists but does not parse, or has an unexpected self-loop or an unexpected validation issue, throws `Cannot reconcile invalid graph index at <path>` (:151-154, :163-170, :201-205). The repairable issue codes are `edge.missing_node` and `edge.self_loop` (:114-115).
  - A missing graph file is an empty base (:151-152).
  - `exists` treats only `ENOENT` as absent and rethrows anything else (:212-221).
- **Bridge edges:** every run drops the old `bridge-reconcile` edges and nodes, then adds the new ones (:584-620). Relation candidates are returned and never written (module comment, :461-464).
- **Cache and state:** the `graph-index.json` file is the only state. No in-memory cache.
- **Callers:** `src/import-codebase.ts:646-647` (dynamic import through `wiki-engine/adapters/index.js`, call with `dryRun: false`) and `src/codebase-cmd.ts:248`, `:258` (passes `dryRun: opts.dryRun`).

### wiki-engine/interface-scanner.ts

- **Exports:** `InterfaceType` (:5, `HTTP`, `MQ`, `RPC`, `NONE`), `InterfaceInventoryEntry` (:7), `InterfaceInventory` (:15), `scanInterfaces` (:69).
- **Rules:** `DETECTION_RULES` (:29-62) is a list of regexes by language, each with a type and a confidence. Each line matches at most one rule (:141).
- **Grouping:** a component is `<repo>/<top dir>` for multi-repo files, else the first directory segment, else the file's directory name (:150-172).
- **Output:** for each component and type, `count`, the highest confidence seen, and up to five matched lines, trimmed to 120 characters (:81-106, :139). Entries are sorted by component then type (:109).
- **Reads and writes:** none. Pure over `CodeCollectedFile.content`.
- **Failure states:** a component with no match is left out (:76-78). No throw.
- **Callers:** `src/codebase-extract.ts:1010`, `:1015` (`scanInterfaces`). Imported through `src/wiki-engine/adapters/index.ts:41`.

### wiki-engine/call-chain-tracer.ts

- **Exports:** `CallChainLayer` (:4), `CallChainStep` (:6), `CallChain` (:14), `traceCallChains` (:81).
- **Constants:** `MAX_DEPTH = 4` (:82). The layer patterns are `ENTRY_PATTERNS` (:22-32), `ORCHESTRATION_PATTERNS` (:34-43) and `DATA_PATTERNS` (:45-56). A symbol is checked as entry, then orchestration, then data, else `service` (:58-68).
- **Behaviour:** starts from each entry point and follows relations through `relationsByFile`, up to depth 4 (:98, :109). Each file and symbol key is visited once (:111-114). A chain is kept only when it has steps (:100-106). The output says the chains are static dependency paths, not runtime calls (:74).
- **Reads and writes:** none. Pure.
- **Callers:** `src/codebase-extract.ts:1086`, `:1089`.

### wiki-engine/code-graph-overlay.ts

- **Export:** `buildIndexHubOverlay` (:9).
- **Behaviour:** builds one `architecture` node for the project index, then a `component` node and a `CONTAINS` edge (weight 0.6, source `code-heuristic`) for each kind page slug, skipping the index slug itself (:14-47). The index slug is `toPageSlug('<codeOutputDir>/<project>/index')` (:14).
- **Reads and writes:** none. Pure.
- **Callers:** `src/codebase-extract.ts:1114`, `src/graph-aggregate.ts:312` (comment only, :312). `src/codebase-extract.ts:1114` calls `buildIndexHubOverlay`.

### wiki-engine/adapters/index.ts

- **Role:** re-exports the wiki-engine surface for `src/ci/extract-mr.ts` and `src/codebase-extract.ts`. The re-export lines are `collectCode` (:6), `extractCodeFacts` (:10), `buildCodeGraph` (:16), `detectCodeIncrementalChanges` (:27), `scanInterfaces` (:41), `traceCallChains` (:45), `buildIndexHubOverlay` (:49), `reconcileKnowledge` (:51), `buildConfidence` (:55) and the types.
- **Reads and writes:** none.
- **Callers:** `src/ci/extract-mr.ts:294` (`collectCode`), `:298` (`buildCodeGraph`), `src/import-codebase.ts:646`, `src/codebase-cmd.ts:248`.

### wiki-engine/adapters/templates.ts

- **Exports:** `DomainGroup` (:1), `ProjectEntry` (:7), `ModuleEntry` (:14), `routerTemplate` (:21), `IndexStats` (:102), `indexTemplate` (:110), `HOT_TEMPLATE` (:175), `GraphReadmeOptions` (:183), `graphReadmeTemplate` (:188).
- **Output:** Markdown strings only. `routerTemplate` starts with `# Team Wiki Router` (:35) and adds a search-anchor comment built from up to 20 keywords (:31-36). `indexTemplate` starts with `# Team Wiki Index` (:121).
- **Constants:** `baseTerms` is a fixed list of eight anchor words, including CJK terms (:31). The anchor list is cut to 20 (:32).
- **Reads and writes:** none. Pure.
- **Callers:** `routerTemplate`: `src/codebase-extract.ts:1194`, `src/code-knowledge-recall.ts:265` (comment). `indexTemplate`: `src/codebase-extract.ts:1196`. `graphReadmeTemplate`: `src/deep-enrich.ts:975`. `HOT_TEMPLATE`: `src/codebase-extract.ts:51` (import).

### wiki-engine/manifest-schema.ts

- **Exports:** `ManifestConfidence` (:25), `ManifestEdgeSource` (:28), `CodebaseOutputManifestV1` (:57), `ManifestComponentV2` (:66), `ManifestEdgeV2` (:71), `CodebaseOutputManifestV2` (:78), `CodebaseOutputManifest` (:87), `isManifestV2` (:89).
- **Schema ids:** `team-wiki.codebase-output-manifest.v1` (:58) and `.v2` (:79). `isManifestV2` compares the id string (:90).
- **Reads and writes:** none; types and one predicate. The module header names the consumer as a compiler (:4-6).
- **Callers:** `src/enrich-with-ai.ts` uses `CodebaseOutputManifestV2` (`:14`, `:25`, `:158`, `:290`, `:531`). This corrects the earlier line, which said there was no caller outside the wiki engine. The grep covered `isManifestV2` and `CodebaseOutputManifest` across `src/`. This is corrected: `CodebaseOutputManifestV2` is used by `src/enrich-with-ai.ts` (`:14`, `:25`, `:158`, `:290`, `:531`), so it has a caller outside the wiki engine.

### wiki-engine/reconciler-v2-types.ts

- **Exports:** `ConfidenceFactor` (:5), `NumericConfidence` (:11), `labelFromScore` (:18), `buildConfidence` (:27), plus `ApiInterfaceMatch` (:36), `RuleCodeMatch` (:46), `ReconcileStaleWarning` (:55), `ReconcileLogEntry` (:66), `ReconcileStats` (:82), `ReconcileV2Extensions` (:97).
- **Thresholds:** a score of at least 0.8 is `EXTRACTED`, at least 0.5 is `INFERRED`, else `AMBIGUOUS` (:19-23). `buildConfidence` sums the weights and caps the score at 1 (:28-30). An empty factor list is `AMBIGUOUS` with score 0 (:28).
- **Reads and writes:** none. Pure.
- **Callers:** `buildConfidence`: `src/wiki-engine/knowledge-reconciler.ts:405` (inside the wiki engine), and `src/wiki-engine/adapters/index.ts:55` (re-export). No caller outside wiki-engine found (grep across `src/`).

### wiki-engine/code-knowledge/code-collector.ts

- **Exports:** `CODE_COLLECTION_VERSION` (:28), `SourceManifestSchema` (:44), `SourceManifest` (:58), `CodeCollectedFile` (:60), `KEY_FILE_PATTERNS` (:70), `isKeyFile` (:80), `CodeCollectionManifest` (:88), `CollectCodeOptions` (:96), `collectCode` (:103), `isCodeFile` (:186), `gitCommit` (:209), `isWorkingTreeClean` (:224), `gitDiffNameStatus` (:242), `RepoEntry` (:287), `MultiRepoCollectOptions` (:293), `MultiRepoManifest` (:299), `collectMultiRepo` (:306).
- **Reads:** the working tree under `root` (`walk`, :166-184), each collected file with `readRegularFile` (:140), and git through `execFile` with `windowsHide` (:211, :226, :248).
- **Writes:** none.
- **Config and constants:**
  - `CODE_COLLECTION_VERSION = 2` (:28). A manifest from an older version forces the sha256 path (:25-26, and `code-incremental.ts:32`).
  - Default `maxFiles` is 200 (:136); multi-repo default is also 200 (:316).
  - Files of 256,000 bytes or more are skipped (:180).
  - Tests are skipped unless `includeTests` (:106, :174, :192-194).
  - Extensions are in `isCodeFile` (:187). Languages are mapped in `LANGUAGE_BY_EXTENSION` (:196-201).
  - Ignored paths are those `safeIgnore` flags (:167, :174).
  - Sorting puts key files first, then shallow files (:109-124).
- **Schema:** `SourceManifestSchema` treats each field as optional and falls back to `undefined` when the type is wrong (:44-56). Each file entry that is malformed reads as `null` (:31-35).
- **Failure states:**
  - `gitCommit` returns `undefined` on any git failure (:213-216).
  - `isWorkingTreeClean` returns `false` when git is unavailable, so the caller falls back to a full scan (:228-231).
  - `gitDiffNameStatus` returns `null` on failure (:280-282). Renames are split into a delete and an add (:264-267).
  - `readdir` and `stat` errors are not caught in `walk` (:171, :180).
- **Callers:** `collectCode`: `src/codebase-extract.ts:927`, `src/ci/extract-mr.ts:295`. `code-incremental.ts:4` imports `collectCode`, `gitCommit`, `gitDiffNameStatus`, `isWorkingTreeClean`, and `detectCodeIncrementalChanges` uses them at `code-incremental.ts:28`, `:39`, `:40`, `:65`. `collectMultiRepo`: no caller outside wiki-engine found (grep across `src/`).

### wiki-engine/code-knowledge/code-incremental.ts

- **Exports:** `CodeIncrementalChange` (:9), `detectCodeIncrementalChanges` (:16), `loadFactsCache` (:127), `saveFactsCache` (:142), `loadInterfacesCache` (:147), `saveInterfacesCache` (:162), `pruneFactsByFiles` (:174), `pruneInterfacesByFiles` (:178), `mergeInterfaceInventories` (:188).
- **Reads:** `source-manifest.json` at `manifestPath` when it exists (:23-25). `facts-cache.json` and `interfaces-cache.json` under `indicesDir` (:124-125, :128-131, :148-151).
- **Writes:** `saveFactsCache` and `saveInterfacesCache` create `indicesDir` and write `facts-cache.json` (:143-144) and `interfaces-cache.json` (:166-170) as JSON, the second indented.
- **Change detection:**
  - The git path runs only when both commit ids are known, the manifest is the current collector version, and the working tree is clean (:32, :39). It then uses `git diff` (:40).
  - Otherwise it re-collects and compares sha256 values by path (:65-74).
  - Deleted files are the old paths that are gone (:74).
  - `scopeIntoSubdir` keeps only changes inside `sourceSubdir` and makes them relative (:105-110).
  - `affectedPages` lists `code/<project>/index.md`, plus `config.md` for config-like paths, `error.md` for error-like paths, and `component.md` for each change (:79-95).
- **Failure states:**
  - A facts cache that is unreadable or not an array is treated as empty (:136, :137-139).
  - An interfaces cache with no `entries` is treated as empty (:156-159).
  - `exists` returns `false` on any `stat` failure (:117-119).
  - `pruneInterfacesByFiles` returns the inventory unchanged; the code comment says the granularity does not match (:178-186).
- **Cache and state:** `facts-cache.json` and `interfaces-cache.json` live in `indicesDir`, which `codebase-extract.ts` sets. The two files are rewritten after each extraction (`src/codebase-extract.ts:1230-1231`).
- **Callers:** `detectCodeIncrementalChanges`: `src/codebase-extract.ts:855`. `loadFactsCache`: `src/codebase-extract.ts:896`, `:983`; `src/enrich-with-ai.ts:363`. `loadInterfacesCache`: `src/codebase-extract.ts:984`; `src/enrich-with-ai.ts:363`. `saveFactsCache`: `src/codebase-extract.ts:1230`. `saveInterfacesCache`: `src/codebase-extract.ts:1231`. `mergeInterfaceInventories`: `src/codebase-extract.ts:1011`.

### wiki-engine/code-knowledge/code-extractors.ts

- **Exports:** `CodeFact` (:5), `isMetadataRelation` (:22), `extractCodeFacts` (:32).
- **Behaviour:** groups files by language and calls `extractForLanguage` for each (:33-39). Context defaults to `{ allFiles, priorDeclarations: new Map() }` (:35). Facts are deduplicated by `kind:name:file`, except relations (:41-52).
- **Metadata relations:** names starting with `scala-wildcard:` or `scala-decl:` are metadata, not dependencies (:22-24).
- **Reads and writes:** none. Pure.
- **Callers:** `extractCodeFacts`: `src/codebase-extract.ts:975`, `src/ci/extract-mr.ts:298`. `isMetadataRelation`: `src/wiki-engine/code-knowledge/code-graph.ts:29`.

### wiki-engine/code-knowledge/code-fact-kind.ts

- **Exports:** `CodeFactKind` (:2), `CodeEvidenceType` (:4), `mapKindToEvidenceType` (:9).
- **Behaviour:** maps a fact kind to an evidence type. The kind list is `component`, `interface`, `config`, `error`, `data`, `style`, `relation` (:2). Evidence types are `definition`, `implementation`, `usage`, `schema`, `config` (:4).
- **Reads and writes:** none. Pure.
- **Callers:** imported by `src/wiki-engine/code-knowledge/code-extractors.ts:2`, `src/wiki-engine/adapters/index.ts:14`.

### wiki-engine/code-knowledge/code-graph.ts

- **Export:** `buildCodeGraph` (:17).
- **Behaviour:** one node per non-relation fact, with the slug `<kind>/<name>` (:18-24). Relations that are AST-derived (their `detail` has `(code-ast)`) become edges directly (:33-36, :61-79). Heuristic relations become `DEPENDS_ON` edges with weight 0.8 to each known node file that contains the normalised import target (:40-48, :81-87). Targets shorter than three characters are skipped (:84).
- **Reads and writes:** none. Pure.
- **Callers:** `src/codebase-extract.ts:1065`, `src/graph-aggregate.ts:119` (comment), `src/ci/extract-mr.ts:298`.

### wiki-engine/code-knowledge/ast/index.ts

- **Exports:** `astAvailable` (:19), `ExtractStructuralGraphOptions` (:40), `extractStructuralGraph` (:45), `extractStructuralGraphAsFacts` (:235), `formatAstStatsSummary` (:244), re-exports `./types.js` (:251), `mergeCodeFacts` (:253).
- **Environment:** `TEAMAI_SKIP_AST=1` makes `astAvailable()` return false (:20-22). Otherwise it probes three packages with `require.resolve` (:28-31) and caches the result in `astAvailability` (:16, :32, :37).
- **Behaviour:** `extractStructuralGraph` (`:45-233`) awaits `ensureAstReady` (:48), builds a known-file set and an existence checker (:60-61), then walks each file (:66-72). A file whose extension has no grammar is counted as skipped (:67-69). Each parse error becomes a `PARSE_SKIP` gap (:74-77). A file with parse errors and no symbols or imports is skipped too (:79-82).
- **Edges:** a non-type-only import that resolves gives a `DEPENDS_ON` edge, weight 0.9 for EXTRACTED and 0.5 otherwise (:114-141). Unresolved imports become gaps through `unresolvedImportsToGaps` (:143). A call site resolved to another file gives a `REFERENCES` edge weighted by `callResolutionWeight` (:147-168); self-calls and unresolved calls give none. An implemented interface name resolves to a same-file interface, an imported binding or a Swift module symbol, and gives an `IMPLEMENTS` edge with weight 0.9 (:175-212). The Swift module index is built once, from module-visible symbols and member names (:109).
- **Stats:** `symbols`, `imports`, `importsResolved`, `calls`, `callsResolved`, `edges`, `filesParsed` and `filesSkipped` (:214-223). `formatAstStatsSummary` (:244-249) prints them as one line.
- **Fact form:** `extractStructuralGraphAsFacts` (:235-242) turns each edge into a `relation` fact named by the target file. `mergeCodeFacts` is re-exported at :253.
- **Reads:** source files through `walkFile` (:72) and the existence checker's `stat` (`import-resolver.ts:326`).
- **Writes:** none.
- **Failure states:** `astAvailable` returns `false` when the probe fails (:33-35). The caller `src/codebase-extract.ts:1025` checks `astAvailable()` before it calls `extractStructuralGraphAsFacts`.
- **Callers:** `astAvailable`: `src/codebase-extract.ts:1025`, `src/codebase-extract.ts:28` (import). `extractStructuralGraphAsFacts`: `src/codebase-extract.ts:1027`. `mergeCodeFacts`: `src/codebase-extract.ts:1032`.

### wiki-engine/code-knowledge/ast/parser-registry.ts

- **Exports:** `GrammarVariant` (:10), `ensureAstReady` (:41), `getParser` (:84), `grammarForExtension` (:92), `getLanguage` (:116), `getQuery` (:126), `resetParserRegistryForTests` (:136).
- **Constants:** `GRAMMAR_VARIANTS` = `typescript`, `tsx`, `python`, `go`, `swift` (:8). The WASM paths are under `tree-sitter-wasms/out/` (:14-20). `NO_WASM_FUNCTION_INDEX = 2 ** 31 - 1` (:49).
- **Behaviour:** `ensureAstReady` is idempotent. It stores one promise in `initPromise` (:42-44). `initAst` initialises the runtime, creates the parser, and loads each grammar and query (:69-81). On Node 24 or later it sets a V8 flag to keep WASM on the baseline tier (:63-67).
- **Extensions:** `grammarForExtension` maps `.ts`, `.mts`, `.cts`, `.js`, `.jsx`, `.mjs`, `.cjs` to `typescript`, `.tsx` to `tsx`, `.py` and `.pyi` to `python`, `.go` to `go`, `.swift` to `swift`. Other extensions give `undefined` (:92-113).
- **Failure states:** `getParser` throws `AST parser not initialized; call ensureAstReady() first` (:86). `getLanguage` and `getQuery` throw for an unknown variant (:120, :130). `initPromise` (:41-47) keeps the first `initAst()` promise, including a rejected one, so a failed runtime or grammar load is not retried in the same process. Only `resetParserRegistryForTests` (:136-141) clears it.
- **Cache and state:** process-wide singletons (`parserInstance`, `languages`, `queries`, :30-33). `resetParserRegistryForTests` clears them (:136-141).
- **Callers:** `ensureAstReady`: `src/wiki-engine/code-knowledge/ast/index.ts:10`, `:48`. `getParser`, `getLanguage`, `getQuery`: `src/wiki-engine/code-knowledge/ast/walk.ts:14` (import), `:69-70`. `grammarForExtension`: `walk.ts:14`, `:46`, `:68`.

### wiki-engine/code-knowledge/ast/walk.ts

- **Exports:** `FileWalkResult` (:17), `isAstParseableFile` (:45), `walkFile` (:49).
- **Constants:** `MAX_FILE_BYTES = 512 * 1024` (:43). Files over it are skipped and recorded as a parse error (:62-63).
- **Behaviour** (`walkFile`, `:49-219`, read in full): a file whose extension has no grammar returns empty results (`:58-60`). A file over `MAX_FILE_BYTES` is not parsed and gets `skipped large file: <path>` in `parseErrors` (`:62-63`). The parser is set to the file's grammar (`:68-71`). A throw from `parser.parse` is recorded as `parse failed: <path>: <message>` (`:77-79`), and a null tree as `parse returned null: <path>` (`:83-86`).
  - The query phase (`:89-216`) has no `catch`. An error from `getQuery` or the match loop propagates to the caller, and the tree is deleted in `finally` either way (`:214-216`).
  - Per match: an import with a specifier becomes an import record with its bindings and a type-only flag (`:110-125`). A class, function or interface declaration becomes a symbol with `exported` from `isExportedSymbol` (`:131-156`). A Swift declaration visible to its module is also added to `swiftModuleSymbols` (`:160-162`). A call site is INFERRED, with `localBindings` and `enclosedByType` for Swift (`:167-192`). An `impl` with a class and at least one interface name becomes an implements site (`:195-212`).
  - For Swift, member names are collected once per file before the match loop (`:98-105`). Shadowed names are built once per file (`buildSwiftShadowedNames`, `:95-96`, `:489-499`), one list per top-level declaration keyed by its start index, and read per call through `swiftShadowedNamesAt` (`:511-518`), which climbs to the top-level declaration that holds the call.
  - Swift binding rules: a name counts as bound only at a `pattern` or `type_parameter` parent, or at the `name` or `bound_identifier` field of its parent (`isSwiftBindingPosition`, `:442-457`). A `user_type` is not walked (`:403-405`), and `_` is never added (`:355-368`).
  - Swift module visibility (`isSwiftModuleVisible`, `:248-263`): only a top-level declaration without a `private` or `fileprivate` modifier is reachable from a sibling file. Member names (`collectSwiftMemberNames`, `:298-319`) come from the `name` field or `pattern` children of members in `class_body`, `enum_class_body` and `protocol_body` nodes, at any depth. A declaration inside a function body is not a member (`:293-296`). `isInsideSwiftTypeBody` (`:334-342`) tells whether a node sits lexically inside such a body.
- **Output:** symbols, Swift module symbols and member names, imports, call sites, implements sites and parse errors (:17-41). For Swift, `swiftModuleSymbols` is a subset of `symbols`, and `swiftMemberNames` is disjoint from it (:19-36). Both are empty for other languages.
- **Reads and writes:** none.
- **Callers:** `walkFile` and `isAstParseableFile`: `src/wiki-engine/code-knowledge/ast/index.ts:12`, `:67`, `:72`.

### wiki-engine/code-knowledge/ast/import-resolver.ts

- **Exports:** `TsconfigPathsConfig` (:17), `ResolvedImport` (:22), `loadTsconfigPaths` (:39), `resolveImportSpecifier` (:95), `buildFileExistenceChecker` (:317).
- **Reads:** the nearest `tsconfig.json` upward from the importing file, bounded by the repo root (:43-52). It is read with `readRegularFile`, parsed through `TsconfigSchema` (:55).
- **Cache:** `tsconfigCache` is a module-level `Map` keyed by directory (:36). It holds the resolved config, or `null` for a directory with none (:89). It is never cleared in this file, so it lives for the process.
- **Constants:** extension lists `EXTENSIONS_TS`, `INDEX_SUFFIXES_TS`, `EXTENSIONS_PY`, `INDEX_SUFFIXES_PY`, `EXTENSIONS_GO` (:8-12). `MODULE_IDENTIFIER_RE` (:15).
- **Failure states:** a `tsconfig.json` that fails to read or parse is skipped and the search goes to the parent (:78-80). `buildFileExistenceChecker` returns `false` when `stat` fails (:326-331).
- **Resolution order** (`resolveImportSpecifier`, `:95-137`): a specifier starting with `.` or `/` resolves relative to the importing file (`:101-103`, `:139-149`). For `.py` and `.go` importers, a sibling module is tried first (`:105-108`, `:152-168`), then, for Python only, a package path from the repo root (`:110-114`, `:184-201`). A `.swift` importer returns `undefined` at once, so no tsconfig path applies to Swift (`:124-126`). Anything else goes to the tsconfig `paths` map (`:128-134`, `resolvePathsMapping` `:203-240`), longest pattern first.
- **Candidates** (`expandModulePaths`, `:277-305`): the bare path, each module extension, each index file, and for Go the `<dir>/<dir>.go` file (`:261-275`). `pickCandidate` (`:307-315`) gives EXTRACTED for one candidate and AMBIGUOUS with the full list for several, and the first candidate is the target.
- **Existence** (`buildFileExistenceChecker`, `:317-333`): a path in the known-file set is true; otherwise `stat` must report a file, and any `stat` error means false.
- **tsconfig** (`loadTsconfigPaths`, `:39-92`): walks up from the importing file's directory to the repo root (`:43-47`). It caches the found config per directory (`:48-50`, `:75`) and caches `null` only for the importing file's own directory (`:89`). `baseUrl` defaults to `.` (`:58`). Each `paths` target has its trailing `*` removed and is resolved against the config directory and `baseUrl` (`:61-73`). A read or parse error is swallowed and the search moves to the parent (`:78-80`). It is called only from `resolveImportSpecifier` (`:128`).
- **Callers:** `buildFileExistenceChecker`: `src/wiki-engine/code-knowledge/ast/index.ts:61`. `resolveImportSpecifier`: `src/wiki-engine/code-knowledge/ast/index.ts:119`. `ast/index.ts:7` imports this module.

### wiki-engine/code-knowledge/ast/merge-edges.ts

- **Export:** `mergeCodeFacts` (:11). AST facts come first. A heuristic `relation` fact is dropped when an AST relation exists at the same `file:lineStart` (:12-14, :18-21), or when its `kind:name:file:lineStart` key matches an AST fact (:16, :23). The merged list is then de-duplicated on the same key, first occurrence kept (:26-36).
- **Reads and writes:** none. Pure.
- **Callers:** `src/codebase-extract.ts:1032`, re-exported by `src/wiki-engine/code-knowledge/ast/index.ts:253`.

### wiki-engine/code-knowledge/ast/adapt-code-facts.ts

- **Exports:** `structuralEdgesToCodeFacts` (:7), `unresolvedImportsToGaps` (:31).
- **Reads and writes:** none. Pure.
- **Edge to fact** (`structuralEdgesToCodeFacts`, `:7-29`): one `relation` fact per edge, named by the target file, at the first evidence line (1 when there is none). Its `detail` is `<RELATION> → <to> (<source>)`, and it keeps the edge's confidence (`:16-25`).
- **Gaps** (`unresolvedImportsToGaps`, `:31-55`): an import whose key is already resolved is skipped (`:37`). A specifier that does not start with `.`, `/` or `@` becomes `EXTERNAL_IMPORT` (`:39-44`). Everything else, including scoped `@scope/pkg` specifiers, becomes `UNRESOLVED_IMPORT` (`:45-51`). The `@` case is a quirk: a scoped package is reported as unresolved, not external.
- **Callers:** `src/wiki-engine/code-knowledge/ast/index.ts:5` (import).

### wiki-engine/code-knowledge/ast/call-resolver.ts

- **Exports:** `ImportBindingMap` (:6), `buildImportBindingsForFile` (:13), `resolveCallSites` (:55), `callResolutionWeight` (:203).
- **Bindings** (`buildImportBindingsForFile`, `:13-53`): a default binding maps to an exported function or class of the target when one exists (`:32-37`). A namespace binding maps to the target file (`:39-41`). A named binding maps to its exported symbol id and to the file (`:43-49`). Bindings are built once per importing file (`:62-70`). A named-only import also writes an entry under the empty key (`:28`), which no lookup reads.
- **Bare callee** (`resolveOneCall`, `:76-152`): a same-file function or class gives EXTRACTED (`:84-95`). An imported symbol gives EXTRACTED (`:97-107`). An imported file alone gives INFERRED (`:109-111`). Otherwise, for Swift only, a module-scope symbol gives INFERRED (`:113-149`), unless an enclosing binding of the same name shadows it, or, inside a type, a module member of that name exists (`:134-138`).
- **Dotted callee** (`recv.member`, `:154-201`): an imported receiver resolves to the named symbol as EXTRACTED, or to the file as INFERRED (`:158-174`). A receiver that is a class in the same file gives INFERRED (`:177-182`). For Swift, a receiver that names a module class gives INFERRED (`:192-198`).
- **Weights** (`callResolutionWeight`, `:203-212`): EXTRACTED 0.85, INFERRED 0.75, anything else 0.5.
- Missing lists default to `[]` (:30, :43, :85, :161, :177).
- **Reads and writes:** none. Pure.
- **Callers:** `src/wiki-engine/code-knowledge/ast/index.ts:6` (import).

### wiki-engine/code-knowledge/ast/import-bindings.ts

- **Exports:** `parseImportBindings` (:9), `normalizeImportSpecifier` (:115), `isTypeOnlyImport` (:123), `isExportedSymbol` (:131), `collectExportLineStarts` (:183).
- **Reads and writes:** none. Pure.
- **Parsing** (`parseImportBindings`, `:9-26`): Python `from m import (a, b as c)` and `from m import a, b` give named bindings, and the first plain name of an unparenthesised list is the default (`:58-86`). `from m import *` gives namespace `*` (`:74-75`). `import m.x` gives its last segment as the default, and `import m as n` gives namespace `n` (`:88-93`). Go gives no bindings (`:17-19`). Swift gives the module name as namespace (`:104-112`). TypeScript reads names from braces, skips `type`, and takes the name before `as` (`:28-41`). `* as X` gives the namespace (`:43-45`), and a default is read only when there is no brace (`:47-53`).
- **Specifiers and type-only:** `normalizeImportSpecifier` strips quotes, and backticks for Go (`:115-121`). `isTypeOnlyImport` is true only for TypeScript and TSX `import type` (`:123-129`).
- **Export test** (`isExportedSymbol`, `:131-157`): TypeScript is exported when its line is in the export set, or when `export` or `export default` precedes it (`:177-181`). Python exports module-level classes and functions (`:142-144`, `collectExportLineStarts` `:195-203`). Go exports a capitalised `func` or `type` (`:146-150`). Swift exports when the declaration head has `public`, `open` or `package` (`:152-175`).
- **Callers:** `src/wiki-engine/code-knowledge/ast/walk.ts:6` (import).

### wiki-engine/code-knowledge/ast/module-scope.ts

- **Exports:** `swiftModuleScope` (:30), `SwiftMemberName` (:68), `SwiftModuleSymbolIndex` (:73), `buildSwiftModuleSymbolIndex` (:101), `swiftModuleDeclaresMember` (:167), `findSwiftModuleSymbol` (:193).
- **Behaviour:** `swiftModuleScope` (`:30-65`) returns a scope only for a `.swift` path. The scope is the path through the target directory, from the innermost `Sources` or `Tests` segment that has a target directory and a file after it (`:54-61`). Otherwise it returns `undefined` (:34, :64). `buildSwiftModuleSymbolIndex` (`:101-143`) buckets module-visible symbols and member names by scope. `swiftModuleDeclaresMember` (`:167-179`) answers whether any type in the module declares the name. `findSwiftModuleSymbol` (`:193-210`) returns a symbol only when exactly one declaration of the name, of the kinds asked for, sits in another file of the module. Zero or several matches give `undefined` (`:205-209`).
- **Reads and writes:** none. Pure.
- **Callers:** `src/wiki-engine/code-knowledge/ast/index.ts:8`, `:9` (imports).

### wiki-engine/code-knowledge/ast/types.ts

- **Exports:** `AstSymbolKind` (:4), `AstSymbol` (:6), `AstImport` (:16), `AstCallSite` (:26), `AstImplementsSite` (:68), `StructuralRelation` (:75, `DEPENDS_ON`, `REFERENCES`, `IMPLEMENTS`), `StructuralEdge` (:77), `AstExtractionGap` (:87), `AstExtractionStats` (:93), `StructuralGraphResult` (:104).
- **Reads and writes:** none. Types only.
- **Callers:** `src/wiki-engine/code-knowledge/ast/index.ts:11` and re-exported at `:251`. `walk.ts:15` imports from `./types.js`.

### wiki-engine/code-knowledge/ast/queries.ts

- **Exports:** `TS_AST_QUERY_SOURCE` (:3), `PYTHON_AST_QUERY_SOURCE` (:43), `GO_AST_QUERY_SOURCE` (:72), `SWIFT_AST_QUERY_SOURCE` (:120). Each is a tree-sitter query string.
- **Reads and writes:** none. Compiled by `parser-registry.ts:22-27` and `:79`.
- **Callers:** `src/wiki-engine/code-knowledge/ast/parser-registry.ts:6`.

### wiki-engine/code-knowledge/extractors/index.ts

- **Exports:** `ExtractorContext` (:13), `extractForLanguage` (:48), `supportedLanguages` (:61), and re-exports `extractGo` (:65), `extractJava` (:67), `extractPython` (:69), `extractRust` (:71), `extractScala`, `SCALA_DECL_PREFIX`, `SCALA_WILDCARD_PREFIX` (:73), `extractSwift` (:75), `extractTypescript` (:77).
- **Registry:** `EXTRACTOR_REGISTRY` (:29-40) maps `typescript` and `javascript` to the TypeScript extractor, plus `go`, `python`, `java`, `rust`, `scala`, `swift`, `toml` and `sql`. `ExtractorContext.priorDeclarations` holds the previous run's symbol names for unchanged files (:16-21).
- **Failure states:** an unknown language returns `[]` (:51-53). JSON, YAML and text get no extractor.
- **Reads and writes:** none.
- **Callers:** `extractForLanguage`: `src/wiki-engine/code-knowledge/code-extractors.ts:3`, `:38`. `supportedLanguages`: no caller outside wiki-engine found (grep across `src/`).

### wiki-engine/code-knowledge/extractors/go.ts

- **Export:** `extractGo` (src/wiki-engine/code-knowledge/extractors/go.ts:9). Takes `CodeCollectedFile[]`, returns `CodeFact[]`. Reads no disk and no environment. It matches one regular expression per line of each file's `content` (split on newlines, `:13-17`), and never fails: a file with no match yields no facts.
  - `component`: `type X struct` (`:20-24`), `New<Name>` constructors (`:26-30`), `package:<name>` (`:32-36`) and exported top-level functions other than constructors (`:38-42`).
  - `interface`: `type X interface` (`:45-49`), handler methods `ServeHTTP`, `Handle` or `Handler` named `<receiver>.<method>` (`:52-56`), and router calls with a `/path` literal (`:59-63`).
  - `config`: `os.Getenv("NAME")` (`:66-70`), EXTRACTED; a yaml, toml or json struct tag as `tag:<name>` (`:73-77`), INFERRED.
  - `error`: `var ErrX = errors.New(...)` or `fmt.Errorf(...)` (`:80-84`), EXTRACTED; an `Err*` name inside a `const` or `var` block (`:86-94`) and a `fmt.Errorf` message of up to 60 characters (`:96-100`), INFERRED.
  - `relation`: an import path inside an `import (...)` block or a single-line import (`:103-113`), EXTRACTED.
  - Block membership looks back at most 50 lines and stops at a line holding only `)` (`:123-139`).
  - Each fact keeps the trimmed line as `detail` and its evidence type from `mapKindToEvidenceType` (`:141-150`).
- **Callers:** `src/wiki-engine/code-knowledge/extractors/index.ts:4` (import), dispatched from `extractForLanguage` (`extractors/index.ts:48-56`).

### wiki-engine/code-knowledge/extractors/java.ts

- **Export:** `extractJava` (src/wiki-engine/code-knowledge/extractors/java.ts:9). Same shape as `extractGo`: no disk or environment reads, and no failure path. Read in full (Read `:1-140`).
  - `component`: a `class` (`:28-35`), with a second `@Component`, `@Service`, `@Repository`, `@Configuration` or `@Bean` fact named `@<annotation>:<class>` when such an annotation precedes it (`:37-45`); an `enum` (`:49-53`).
  - `interface`: an `interface` (`:56-60`); a `@Controller` or `@RestController` class as `@Controller:<class>` (`:63-69`); and mapping annotations (`RequestMapping`, `GetMapping` and the rest) with a path literal (`:72-76`).
  - `config`: `@Value("${key}")` (`:79-83`), EXTRACTED. In an `application`, `bootstrap` or `config` `.properties` or `.yml` file, any lowercase quoted key of four or more characters (`:86-90`, `:127-129`), INFERRED.
  - `error`: an `enum` whose name ends in `Error`, `Code` or `Status` (`:92-96`); a `throw new <X>Exception(` (`:98-102`); and a class named `*Exception` (`:104-108`).
  - `relation`: an `import` of a qualified class name (`:111-115`).
  - Annotations collected above a declaration are cleared by any later non-annotation, non-blank line (`:117-120`).
- **Callers:** `src/wiki-engine/code-knowledge/extractors/index.ts:5` (import), registry at `extractors/index.ts:34`.

### wiki-engine/code-knowledge/extractors/python.ts

- **Export:** `extractPython` (src/wiki-engine/code-knowledge/extractors/python.ts:10). Same shape: no disk or environment reads, no failure path. Read in full (Read `:9-133`).
  - `component`: a `class` that is neither an ABC nor an exception class (`:21-25`, helpers `:126-132`), EXTRACTED; a `def` only when its name contains handler, service, controller, command, worker, task, process, execute, dispatch or route (`:28-37`).
  - `interface`: an ABC class (`:40-46`); a `Protocol` subclass (`:62-66`); `@app.route("/path")` (`:49-53`) and `@router.get|post|put|patch|delete` or `@app.` decorators as `<VERB> <path>` (`:55-59`).
  - `config`: `os.environ[...]` or `os.environ.get(...)` (`:69-73`), EXTRACTED; `config`, `settings` or `environ` attribute reads of an uppercase name (`:75-79`), INFERRED and skipped when `os.environ` matched; an uppercase `NAME = ...` in a settings file (`:82-86`), INFERRED.
  - `error`: an exception class (`:89-95`), EXTRACTED; `raise <Name>(` (`:97-101`), INFERRED.
  - `relation`: each name in `from <module> import a, b` as `<module>.<name>` (`:104-113`), and `import <module>` when there is no `from` (`:115-119`), EXTRACTED.
- **Callers:** `src/wiki-engine/code-knowledge/extractors/index.ts:6` (import), registry at `extractors/index.ts:33`.

### wiki-engine/code-knowledge/extractors/rust.ts

- **Export:** `extractRust` (src/wiki-engine/code-knowledge/extractors/rust.ts:9). Same shape: no disk or environment reads, no failure path. Read in full (Read `:9-146`).
  - `component`: `pub struct` (`:29-33`), `impl X` blocks that are not trait impls, as `impl:<X>` (`:35-39`), `pub mod` as `mod:<name>` (`:41-45`), a private `mod x;` as `mod:<name>` with INFERRED confidence (`:47-51`), and `pub fn` (`:53-57`).
  - `interface`: `pub trait` (`:60-64`); `impl Trait for Type` as `Type:impl:Trait` (`:67-71`); an HTTP attribute such as `#[get("/path")]` on a `pub fn` as `<VERB> <path>` (`:73-82`); and `.route("/path", ...)` (`:85-89`).
  - `config`: `std::env::var("NAME")` (`:92-96`) and `env::var("NAME")` when the first does not match (`:98-102`), EXTRACTED; a `pub struct` in a `config.rs` or `settings.rs` file as `config:<name>`, INFERRED (`:105-107`, `:148-150`).
  - `error`: a `pub enum` named `*Error` (`:111-117`), EXTRACTED when a `thiserror` or `Error` derive is pending, else INFERRED; a `pub struct` named `*Error` (`:119-123`), EXTRACTED.
  - `relation`: `use` paths (`:126-130`) and `extern crate` names (`:132-136`), EXTRACTED.
  - Attributes above a declaration are cleared by a later non-attribute, non-blank line (`:138-141`).
- **Callers:** `src/wiki-engine/code-knowledge/extractors/index.ts:7` (import), registry at `extractors/index.ts:35`.

### wiki-engine/code-knowledge/extractors/swift.ts

- **Export:** `extractSwift` (src/wiki-engine/code-knowledge/extractors/swift.ts:9). Same shape: no disk or environment reads, no failure path. Read in full (Read `:9-82`, `MODIFIER_PATTERN` `:89-95`).
  - Each line first has its leading attributes and modifiers stripped (`:22`, `:89-95`), so `open class Foo` still reads as a class. The `class` keyword is kept when it introduces a `class func`, `var`, `let` or `subscript` member.
  - `component`: `class`, `struct`, `enum` or `actor` with an uppercase name (`:25-29`); `func` at the top level (`:31-35`).
  - `interface`: `protocol` (`:38-42`); an `extension X: A, B` line as `X:impl:<protocol>` per conformance, with `where` clauses dropped (`:46-58`).
  - `config`: `ProcessInfo.processInfo.environment["NAME"]` (`:61-65`), EXTRACTED.
  - `error`: a type whose name ends in `Error` (`:68-70`), INFERRED.
  - `relation`: `import <module>` (`:73-77`), EXTRACTED.
- **Callers:** `src/wiki-engine/code-knowledge/extractors/index.ts:9` (import), registry at `extractors/index.ts:37`.

### wiki-engine/code-knowledge/extractors/config.ts

- **Exports:** `extractToml` (src/wiki-engine/code-knowledge/extractors/config.ts:13), `extractSql` (src/wiki-engine/code-knowledge/extractors/config.ts:45). Both take `CodeCollectedFile[]` and return `CodeFact[]`. Reads no disk. Read in full (Read `:1-76`); every fact is EXTRACTED, since `makeFact` sets that confidence (`:5-7`).
  - `extractToml` (`:13-39`): a `[section]` header is a `config` fact named by the section (`:22-27`); an uppercase `KEY = value` line with at least three characters in the key is a `config` fact (`:30-34`). The file is split on `\n` only, and lines are trimmed (`:17`, `:20`).
  - `extractSql` (`:45-76`): `CREATE TABLE [IF NOT EXISTS] <name>` is a `data` fact named by the table (`:53-58`); `ALTER TABLE <name>` is `data` named `alter:<name>` (`:60-65`); `CREATE [UNIQUE] INDEX <name>` is `data` named `index:<name>` (`:67-72`). Matching is per line, so a statement split across lines is missed.
- **Registry:** `toml` and `sql` map to these (`src/wiki-engine/code-knowledge/extractors/index.ts:38-39`). `.conf` and `.ini` files are language `toml` (`src/wiki-engine/code-knowledge/code-collector.ts:200`).

### wiki-engine/code-knowledge/extractors/scala.ts

- **Exports:** `SCALA_WILDCARD_PREFIX` (src/wiki-engine/code-knowledge/extractors/scala.ts:15), `SCALA_DECL_PREFIX` (src/wiki-engine/code-knowledge/extractors/scala.ts:24), `extractScala` (src/wiki-engine/code-knowledge/extractors/scala.ts:36).
- **Behaviour:** takes an `ExtractorContext`, seeds its declarations from `priorDeclarations` (src/wiki-engine/code-knowledge/extractors/scala.ts:40), and marks wildcard and declaration relations with the two prefixes. Declaration patterns are `TYPE_DECL_PATTERN`, `DEF_DECL_PATTERN` and `TRAIT_DECL_PATTERN` (src/wiki-engine/code-knowledge/extractors/scala.ts:6-8).
- **Facts:** `class`, `object` and `enum` (`TYPE_DECL_PATTERN`, `:6`, `:80-84`) and `def` (`:7`, `:86-90`) are `component` facts; `trait` is an `interface` (`:8`, `:93-97`). All are EXTRACTED. A type or trait whose name ends in `Error` or `Exception` also gets an INFERRED `error` fact (`:107-111`). `sys.env("NAME")` and `System.getenv("NAME")` with an uppercase literal give an EXTRACTED `config` fact (`:100-104`). Annotations and modifiers before the keyword are stripped first (`MODIFIER_PATTERN`, `:179-185`), so `final case class` still matches.
- **Imports:** an `import` line is split at commas (`:124-144`). A Scala 3 `as` rename counts as the imported name (`:131-135`). A brace selector that continues on later lines stays open until its `}` (`:56-73`, `:137-140`). After the scan, one relation per `file|name` pair is kept (`:149-168`). A file that declares top-level names also gets one `scala-decl:` relation listing them (`:52-54`).
- **Selectors** (`parseSelectors`, `:270-292`): `_` or `*` sets the wildcard; `X => _` or `X as _` hides `X`; `X => Y` or `X as Y` imports `X`; nested selectors are dropped. `toPath` turns `_root_.com.foo.Bar` into `com/foo/Bar` and drops a trailing wildcard (`:295-297`). `toModulePath` cuts a path after its last capitalised segment (`:304-315`).
- **Package members** (`packageMembers`, `:367-375`): only `.scala` or `.java` files directly in the package directory, not files in a subpackage. `expandWildcard` (`:322-337`) drops a file whose known declarations are all hidden, or, when it has no known declarations, a file whose base name is hidden.
- **Declared names** (`declarationNames`, `:396-453`): a name counts only at top level, where brace depth is 0 and the indent equals the package block's member indent. Members inside braces, or indented deeper, are skipped. The result is the `priorDeclarations` entry the next incremental run reads.
- **Incremental context:** `extractScala` seeds `declarations` from `context.priorDeclarations` and overwrites the entry for every file it is given (`:40-44`). The exported `SCALA_WILDCARD_PREFIX` and `SCALA_DECL_PREFIX` are metadata for the incremental layer, not dependencies (`:15`, `:24`).
- **Resolution** (`pushRelations`, `:205-252`, read in the earlier pass): `pushRelations` (`:205`) emits one relation per target. A wildcard expands to the package's member files, excluding declared names (`expandWildcard`, `:322-337`); when nothing expands, an object named by the path is resolved (`:227-230`). A named selector is resolved per symbol (`:232-237`), and a plain import falls back to the conventional path (`:245-246`). Only hidden names emit nothing (`:238-240`).
- **Failure states:** `resolveSymbolPath` (`:345-360`) returns `undefined` when no collected file other than the importer declares the symbol (`:359`). Its callers then use the conventional path (`:229-230`, `:235`, `:246`), so no import is dropped.
- **Callers:** `src/wiki-engine/code-knowledge/extractors/index.ts:8` (import), registry at `extractors/index.ts:36`, re-export at `extractors/index.ts:73`.

### wiki-engine/code-knowledge/extractors/typescript.ts

- **Export:** `extractTypescript` (src/wiki-engine/code-knowledge/extractors/typescript.ts:9). Takes `CodeCollectedFile[]` and returns `CodeFact[]`. It is also registered for `javascript` (`extractors/index.ts:30-31`). No disk or environment reads, no failure path. Read in full (Read `:9-111`).
  - `component`: an exported `class` (`:20-24`), `function` (`:26-30`) or `const` whose name has none of CONFIG, DEFAULT, OPTION, SETTING or ENV (`:32-36`), all EXTRACTED; `export default <identifier>` (`:38-42`), INFERRED.
  - `interface`: an exported `interface` (`:45-49`) or `type` alias (`:51-55`); a route call `router|app|server.<verb>("/path")`, including `all` and `use`, as `<VERB> <path>` (`:58-62`).
  - `config`: `process.env.NAME` (`:65-69`), named `process.env.<NAME>`; an exported `const` whose name contains CONFIG, DEFAULT, OPTION, SETTING or ENV (`:71-75`).
  - `error`: `throw new <X>Error` (`:78-82`), EXTRACTED; an uppercase constant containing ERROR, ERR, FAILED or FAILURE (`:84-88`), INFERRED and skipped on a line that also throws.
  - `relation`: `import ... from "<path>"` and dynamic `import("<path>")` only when the path starts with `.` or `/` (`:91-95`, `:97-101`, helper `:109-111`). A static import is EXTRACTED, a dynamic one INFERRED.
- **Config fact:** a `process.env.<NAME>` reference on a line becomes a `config` fact with the `EXTRACTED` confidence (src/wiki-engine/code-knowledge/extractors/typescript.ts:65-69).
- **Reads and writes:** none.
- **Callers:** `src/wiki-engine/code-knowledge/extractors/index.ts:3` (import), `:10`, `:77` (re-export via registry).

## Verified names (gap closure, 2026-12-04)

Facts checked against the source at `56fabd9e` while closing open gaps from the K4 runs. Each bullet is one verified name with its location.

- In src/ci/extract-mr.ts the write step (write, src/ci/extract-mr.ts:325) calls readRejections (src/ci/read-rejections.ts:274) and shouldWrite (src/ci/read-rejections.ts:301), writeKnowledgeToRepo (src/ci/extract-mr.ts:125) writes the learning, and postOrUpdateMrComment (src/ci/mr-comment.ts:436) and postIndividualComments (src/ci/mr-comment.ts:557) post the comments.
- runCheckAt (src/scorers/check-run.ts:67) runs checkIn (src/scorers/check-run.ts:45), which calls checkVerdict (defined at src/scorers/check.ts:125) at src/scorers/check-run.ts:57; runCheckAt is called from src/scorers/scoring-stages.ts:94 and src/benchmark/start.ts:720.
- In `reportBenchmark` (src/benchmark/report.ts:49) the record file is written first, as `<file>.tmp` then renamed onto the record path, before `queueBenchmarkRecord` and `publishPendingRecords` run (src/benchmark/report.ts, around lines 80-84).
- `teamRefBlocker` (src/team-ref.ts:19) returns a block and message rather than throwing; it is called from src/pull.ts:3968 and src/benchmark/trial.ts:125, while `teamRefNotice` (src/team-ref.ts:33) is used by src/status.ts:82.
- parseSuite (src/benchmark/suite.ts:606) builds its diagnostics with parseFile (suite.ts:720) and diagnosticAt (suite.ts:740) and returns SuiteParse; its callers are src/benchmark/suite-cache.ts:119 and :291 and src/benchmark/start.ts:679.
- src/benchmark/suite-cache.ts defines syncTeamDefinitions (:38), loadCachedSuite (:103), listCachedSuites (:125) and suiteDirectories (:156); src/benchmark/start.ts defines planBenchmark (:80), planStep (:130) and tryBenchmarkTask (:664).
