# Additional Modules Design
<!-- search-anchor: Additional Modules Design, src/recall.ts, src/mcp-reconcile.ts, src/skill-owned-files.ts, src/scorers/cache.ts, src/utils/search-index.ts, src/maintenance/promotion-publish.ts, src/secret-store.ts, src/pull.ts, src/exclude.ts, src/env-resolution.ts, stepRole, removeOwnedFiles, syncScorerDefinitions, reconcileMcpForConfig, reconcileMcpAllScopes, recalled_count, formatResults, writeJsonAtomic, applyJson, promoted_to, dropUnsettled, excludeAdd -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Describes seven modules missing from the component documents: recall ranking and upvote, env secret store and reserved names, MCP config writer, skill exclusion, owned-file removal, promotion status, and scorer delivery on refusal |
| **Architecture layer** | Mixed: L1 entry (recall, env, skill exclusion) and L2 or L3 (MCP writer, scorers, promotion), per the architecture overview |
| **Upstream components** | See each section's entry points; called from the CLI core, pull, and maintenance paths |
| **Downstream components** | See each section's "Files read or written" list |
| **Code entry** | Entry functions are listed in the summary table at the top of this document |
| **Core mechanisms** | Each module section states its steps and refusal cases with file:line |
| **Mutual exclusion** | Not applicable as a summary; see each section |
| **Data flow** | Stated per module in the "Files read or written" lists |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |


Scope: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f, read-only. Every path is relative to the repository root. Each factual claim cites `path:line`. A claim that could not be traced is named as such. Statements about behaviour come from reading the code; nothing was executed.

## Summary

| # | Module | File | Primary entry function |
|---|--------|------|------------------------|
| 1 | Recall (`teamai recall`) | src/recall.ts | `recall()` src/recall.ts:1094; learnings scoring in `search()` src/utils/search-index.ts:1395 |
| 2 | Env secret store and reserved names | src/secret-store.ts, src/env-reserved.ts | `updateSecretStore()` src/secret-store.ts:211; `isReservedTeamEnvKey()` src/env-reserved.ts:25 |
| 3 | MCP config writer | src/mcp-reconcile.ts | `reconcileMcpForConfig()` src/mcp-reconcile.ts:2955, reached from `reconcileMcpAllScopes()` src/pull.ts:4957 via src/pull.ts:4125 |
| 4 | Skill exclusion | src/exclude.ts; `LocalConfig.excludedSkills` src/types.ts:1085 | `excludeAdd()` src/exclude.ts:52 |
| 5 | Owned-file removal | src/skill-owned-files.ts | `removeOwnedFiles()` src/skill-owned-files.ts:183 |
| 6 | Promotion publish status | src/maintenance/promotion-publish.ts | `mark()` src/maintenance/promotion-publish.ts:117; writes via `markPromoted()` src/maintenance/promote.ts:223 |
| 7 | Scorer delivery refusal | src/scorers/cache.ts | `syncScorerDefinitions()` src/scorers/cache.ts:291 |

---

## 1. Recall (`teamai recall`)

**Purpose.** `teamai recall [query...]` searches the learnings, docs and codebase-graph hits of the active scopes, prints at most five merged results for an AI to read, records the run in the recall log, and bumps `recalled_count` on the docs it printed. `--check` prints one RELEVANT or NOT_RELEVANT verdict for the top hit and nothing else (src/recall.ts:1497-1500). The command is registered at src/index.ts:1615-1622 with `--depth`, `--check` and a hidden `--caller`.

**Entry points.**
- `recall()` src/recall.ts:1094.
- `search()`, learnings and docs scoring, src/utils/search-index.ts:1395.
- `rankingScoreOf()` src/recall.ts:239 (ordering score); `isRelevantScore()` src/recall.ts:125.
- `formatResults()` src/recall.ts:741.
- `autoUpvote()` src/recall.ts:840.

**Steps, in the order the code runs them.**
1. Each scope index is searched with `search(query, index, index.entries.length)` (src/recall.ts:1298). A user-scope entry is dropped when a project entry has the same key (src/recall.ts:1299-1313).
2. Codebase-graph hits come from `queryCodeKnowledge(query, { limit: 3 })` (src/recall.ts:1343-1372). If that retrieval throws, recall logs `recall: code graph retrieval unavailable, run teamai codebase --lint to diagnose` and continues without graph hits (src/recall.ts:1378-1379). The hits are mapped to the 0-10 scale as `min(10, log2(score + 1) * 2)` (src/recall.ts:1369).
3. All candidates are sorted (src/recall.ts:1404-1416): relevant hits first, then the ordering score, then date. The ordering score is `rankingScoreOf()` plus a 0.5 bonus for a codebase page that names the queried module (src/recall.ts:1398-1402).
4. At most two codebase entries keep their place (src/recall.ts:1434). Extra ones move down to just after the last relevant learnings hit below them (src/recall.ts:1436-1470).
5. The list is cut to five (src/recall.ts:1504).
6. `--check` returns here with the verdict (src/recall.ts:1497-1500). Nothing below runs.
7. Recording is skipped when `TEAMAI_RECALL_DISABLED=1` or `--dry-run` (src/recall.ts:1533). Otherwise `recordRun()` (src/recall.ts:878-924, called at src/recall.ts:1539) appends a `run` line through `appendRecallLine()` (src/recall-log.ts:179) and returns the run id.
8. `formatResults()` output is written to stdout (src/recall.ts:1551-1552).
9. Auto-upvote runs per scope, unless dry-run or the project is unreadable (src/recall.ts:1558). In project mode only project-scope results are bumped (src/recall.ts:1559-1564).

**Learnings and docs score (src/utils/search-index.ts).**
- Query tokens drop `QUERY_STOP_TOKENS` (src/utils/search-index.ts:1371, 1400-1404).
- Per query token: a title match adds 3 x IDF, a tag match 2 x IDF, a body match 1 x IDF (src/utils/search-index.ts:1474, 1479, 1484). IDF is `ln((n + 1) / (df + 1)) + 1`, computed inside the entry's own domain (src/utils/search-index.ts:1426-1436).
- An entry with no title or tag hit survives only if it is a `docs` entry (src/utils/search-index.ts:1490-1495).
- The token sum is divided by `sqrt(query token count)` (src/utils/search-index.ts:1448, 1499).
- A vote bonus of `min(votes * 0.5, 5)` is added (src/utils/search-index.ts:1501).
- The result is multiplied by the domain weight for (query domain, entry domain), from `DOMAIN_WEIGHT` (src/utils/search-index.ts:206-212; applied at 1505-1507), and by the type bonus, `skills` and `rules` 1.1, `learnings` and `docs` 1.0 (src/utils/search-index.ts:249-254).
- `codebase-index.md` is multiplied by `CODEBASE_INDEX_WEIGHT_BOOST` = 1.5 (src/utils/search-index.ts:270; applied at 1508-1512).
- A `hotness` below 1.0 multiplies the score down (src/utils/search-index.ts:1514-1516).
- The ordering score (`rankScore`) divides the title term by `sqrt(titleTokens / 4.5)` so a long hub title does not outrank a focused one (`TITLE_LENGTH_SCALE` src/utils/search-index.ts:1357; applied at 1535-1537). The stored `score` keeps the undivided value.
- An entry's `votes` is the aggregate `recalled_count * 0.3 + upvoted_count * 1.0` read from the vote files (src/utils/search-index.ts:439), assigned at src/utils/search-index.ts:693.

**Relevance cut-off (src/recall.ts).**
- Codebase hit: score at least 4.0 (`CODEBASE_RELEVANCE_THRESHOLD` src/recall.ts:37; check at src/recall.ts:130).
- Learnings or docs hit: score at least `max(idfBaseline * 1.35, 4.0)` (`LEARNINGS_RELEVANCE_RATIO` src/recall.ts:91; `LEARNINGS_ABSOLUTE_FLOOR` src/recall.ts:105; check at src/recall.ts:131-133). The baseline is `computeIdfBaseline()` (src/recall.ts:154): `log((N + 1) / 2) + 1`, or 1 when N is 0. N is the largest count over the indexes that carry a `df` map (src/recall.ts:158). For a `dfByDomain` index it is the entries of the given domain, or of its largest domain when none is given (:160-172); an older index counts all its entries (:173-175).
- Ordering only: codebase scores are multiplied by `CODE_HIT_RANKING_PENALTY` = 0.8 (src/recall.ts:63, 239-241). Learnings scores are mapped to `min(10, max(0, 4 + 2 * log2(score / threshold)))` (src/recall.ts:190-195).

**Output format (`formatResults`, src/recall.ts:741-833).**
- Header: `--- [teamai:recall:start] --- (N results) run=<uuid>` (src/recall.ts:747).
- Per result: `[i/N] [type] title votes-marker [scope]` (src/recall.ts:755-763), `Author: ... | Date: ... | Score: X.X` (src/recall.ts:764), `Tags:` (src/recall.ts:767), `Matched: ... | Missing: ...` only when a query word is uncovered (src/recall.ts:769-775), `File:`, relation lines, `Sources:` (src/recall.ts:785), `Source freshness:` (src/recall.ts:789), `Snippet:` (src/recall.ts:798).
- Trailer `--- Candidate change files ---` (src/recall.ts:816); lines joined with `\n` (src/recall.ts:833).

**Auto-upvote (src/recall.ts:840-867; src/votes.ts:242-270).**
- `autoUpvote()` calls `incrementRecalled()` on `<votesDir>/<username>.yaml` (src/recall.ts:848-849). That increments `recalled_count` and `recalled_delta` per doc under the votes lock (src/votes.ts:242-270). Recall never changes `upvoted_count`.
- A busy lock returns false, so the bump is skipped and logged at debug level (src/recall.ts:850-862). An exception is logged as an error and not rethrown (src/recall.ts:864-866).
- Each run's docs are recorded in the recall log with `eligible: !(projectActive && scope === 'user')` (src/recall.ts:909), so an inherited user doc is not eligible while a project is active. The votes side applies the same rule by scope (src/recall.ts:1559-1564).

**Failure and refusal cases.**
- An empty query, or one made only of stop tokens, returns no results (src/utils/search-index.ts:1400, 1404).
- No hit prints "No matching learnings found" and returns (src/recall.ts:1543-1546).
- The run record cannot be written: a warning is logged, no run id is returned, and the message says docs opened later will not be upvoted (src/recall.ts:918-926).
- Project unreadable: no run record and no upvote (src/recall.ts:1533-1537, 1558).
- Dry run: no run record and no upvote (src/recall.ts:1533, 1558).
- `--check` reports NOT_RELEVANT when the top score is below its cut-off (src/recall.ts:1103-1106).

**Observation for a maintainer.** Recording is gated on `TEAMAI_RECALL_DISABLED` (src/recall.ts:1533), but the upvote is not (src/recall.ts:1558). With that variable set, a recall still bumps `recalled_count`. Whether that is intended is for a maintainer to decide.

**Not verified.**
- `queryCodeKnowledge` (`src/code-knowledge-recall.ts`:637-672): at `route` depth it returns the first page with score 10. Otherwise it scores each page with BM25 (`k1` 1.5 and `b` 0.75, `src/code-knowledge-recall.ts`:52-53, 107-116), adds a graph boost, sorts, and stops at `limit` or at the per-depth token budget (`src/code-knowledge-recall.ts`:685, 717; characters divided by 3.5). The BM25 score has no fixed upper bound; `recall` maps it to 0-10 with `min(10, log2(score + 1) * 2)` (`src/recall.ts`:1369).
- `recordRecallQuality` (`src/recall-quality.ts`:114-144) is called at `src/recall.ts`:1535 with the top results and the query. It updates a per-session cache of run count, top score, hit and miss counts and recent queries, which `contribute-check` reads (`src/contribute-check.ts`:9). The adoption join does not run on the hook's own call: `recordToolCall` (`src/recall-adoption.ts`:141) only classifies the call and appends lines, and `creditAdoptedDocs` (`src/recall-adoption.ts`:346) joins the log at Stop and SubagentStop (`src/hook-handlers.ts`:796). `drainRecallLog` (`src/recall-adoption.ts`:679) is the recovery pass that `pull` runs.
- `tokenize` (`src/utils/tokenizer.ts`:28-85) segments with `Intl.Segmenter` (zh-CN), lowercases words, splits camelCase compounds into parts of two or more characters, turns runs of single CJK characters into bigrams, and returns the deduplicated set. Input past `MAX_TOKENIZE_CHARS` (50,000 characters, `src/utils/tokenizer.ts`:24) is cut. `QUERY_STOP_TOKENS` (`src/utils/search-index.ts`:1371-1378) holds 40 Chinese question and filler words, such as the words for 'what', 'how' and 'can'. `search` drops them after tokenizing (`src/utils/search-index.ts`:1402).
- `readIndexVoteFiles` (`src/votes.ts`:648-720) reads each `votes/*.yaml` file from the reports ref on origin and adds the member's own undelivered deltas (`src/votes.ts`:673-720). When the member's own file is v1, the v1 entries are written back in v1 form, so they are not migrated to the v2 weight. `aggregateVotes` scores each v1 entry as 1 (`src/utils/search-index.ts`:443-448).

---

## 2. Env secret store and reserved names

**Purpose.** Values a member keeps for their team's declared secrets, and member overrides of env variables, live on the member's own machine and never in the team repo (the file's own comment, src/secret-store.ts:1-17). Names that would break shell routing or teamai's folder paths are reserved: a team value for one is ignored, not refused.

**Where values are stored.**
- Team file: `<teamai home>/secrets/teams/<sha256 of repo identity>.json`. The identity is the configured repo URL rather than `teamai.yaml`'s `repo:` (src/secret-store.ts:63-73). `repoIdentity()` normalises the URL (src/secret-store.ts:99).
- Machine file: `<teamai home>/secrets/machine.json` (src/secret-store.ts:145-147).
- Entry shape: exactly one of `{"value": "..."}` or `{"env": "VAR"}`, with an optional `kind` of `secret` or `variable` (src/secret-store.ts:27-50). Invalid files are reported by path and entry number, not by content (src/secret-store.ts:178-193).
- Protection: `writeSecretStore()` passes mode `0o600` (src/secret-store.ts:196-198). `writeJsonAtomic()` creates the temp file with that mode and flag `wx`, chmods it, and renames it into place (src/utils/fs.ts:414-416). Nothing is encrypted. The only keychain or credential-manager strings in `src/` are about git credentials (src/index.ts:114, src/utils/git-env.ts:10).
- Writes go under `<file>.lock`. Acquisition makes up to 100 attempts 50 ms apart; failure reports "Another teamai command is changing ..." (src/secret-store.ts:211-231). The file is read inside the lock before `change()` runs (src/secret-store.ts:232-241).

**How a secret is read at run time.**
- Pull and env commands read both stores: team and machine (src/env-resolution.ts:132-133; `readSecretStore()` src/secret-store.ts:155-194).
- For each secret key the team entry is tried first, then the machine entry, then the process environment (src/env-resolution.ts:333-339).
- `storedSecretValue()` returns the literal `value`, or for an `env` entry reads the named variable from the environment at the moment of use. An empty value counts as none (src/secret-store.ts:247-251).
- An `env` entry whose variable is unset is kept as an unset reference rather than a value (src/env-resolution.ts:340-345).
- Variables (`kind: variable`) use the same store and the same rule (src/env-resolution.ts:355-363).
- MCP configs receive secret values through the variable table (src/mcp-reconcile.ts:232, 243, 269). A resolved value is written verbatim into the tool's config file (comment at src/mcp-reconcile.ts:1462-1477), and that file is written at mode `0o600` (src/mcp-reconcile.ts:4110).

**Reserved names.**
- `TEAM_ENV_RESERVED_NAMES` (src/env-reserved.ts:17-23) lists `BASH_ENV`, `ENV`, `ZDOTDIR`, `HOME`, `PWD`, `PROMPT_COMMAND`, `BASH_VERSION`, `BASH_VERSINFO`, `ZSH_VERSION`, `PIPESTATUS`, `IFS`, `SHELLOPTS`, `BASHOPTS`, `UID`, `EUID`, `PPID`, the zsh hook arrays `chpwd_functions`, `precmd_functions`, `preexec_functions`, `periodic_functions`, `zshaddhistory_functions`, `zshexit_functions` and `zsh_directory_name_functions`, plus the folder path names in `FOLDER_DIR_NAMES` (src/env-reserved.ts:9, 22).
- The check is case-insensitive (src/env-reserved.ts:26-28). Any name starting with `__TEAMAI_` is reserved (src/env-reserved.ts:29), and so are the `TEAMAI_ENV_SH_<hash>` markers (src/env-reserved.ts:30). A name on neither list nor form, such as `API_URL`, returns `false`.
- Behaviour: reserved keys are not refused by `env set`. It logs a warning and continues (src/env-commands.ts:89-91). Pull also warns (src/pull.ts:949; src/resources/env.ts:528-529). The key is then filtered out at resolution (src/env-resolution.ts:215-216, 432, 452) and out of the MCP variable table (src/mcp-reconcile.ts:232, 243, 269).
- Refused outright: a key that fails `ENV_KEY_RE`, which `env set` reports as invalid (src/env-commands.ts:86-88).
- Warning text is built in `reservedTeamEnvWarning()` (src/env-reserved.ts:38-52).

**Files read or written.** Read: the team and machine store files, and `env.yaml` through the resolver. Written: the store files through `writeSecretStore()`, with `.lock` files beside them. Uninstall keeps these paths in its list of files to leave (src/uninstall.ts:1066-1080).

**Failure cases.**
- A store file that is not a regular file or not readable returns an "unreadable" result with a `chmod`/`ls` hint (src/secret-store.ts:155-172).
- Invalid JSON or a bad entry returns a reason and the value is not used (src/secret-store.ts:178-193). Resolution reports `store-unreadable` (src/env-resolution.ts:328-329).
- The store lock cannot be taken within 100 attempts: `env set` fails and says to run the command again (src/secret-store.ts:211-231).

**Not verified.**
- `env set` on a reserved key warns and continues (`src/env-commands.ts`:89-91). The key must still be one the team declares: as a secret for `--global`, or as a secret or a variable otherwise (`src/env-commands.ts`:117, 139). The member's store then gets it with that kind (`src/env-commands.ts`:171-173). Resolution removes reserved names from the variables and secrets it returns (`src/env-resolution.ts`:215-216) and from `env.sh` (`src/env-resolution.ts`:432), so the value is not exported.
- `PATH_VARIABLES` (`src/resources/delivered-folders.ts`:44-49) names `TEAMAI_HOOK_DIR`, `TEAMAI_RULE_DIR`, `TEAMAI_AGENT_DIR` and `TEAMAI_MCP_DIR`. `WORKFLOW_DIR_ENV` is `TEAMAI_WORKFLOW_DIR` (`packages/runtime-protocol/src/protocol.ts`:120), re-exported by `src/launch-context.ts`:100.
- `env.sh` is written from plain variables only. `resolveTeamEnv` computes variable values over the non-secret names (`src/env-resolution.ts`:129, 135), and `envShVariables` (`src/env-resolution.ts`:425-434) keeps only entries that have such a value, so a key declared as a secret is left out. Pull passes that output to `writeResolvedEnv` (`src/pull.ts`:994, 1002; 2643, 2669). `generateEnvFile` (`src/resources/env.ts`:788-797) writes each entry as `export KEY='value'`, with the value single-quoted.
- Whether `0o600` holds on Windows is open. Searched: the store file is written with that mode by `writeJsonAtomic` (`src/secret-store.ts`:196-198), and the temp file is `chmod`ed to it after creation (`src/utils/fs.ts`:413-415), with no platform branch. What Windows enforces for `chmod` is Node behaviour outside the repository, and no Windows run was made, so this stays open.

---

## 3. MCP config writer

**Purpose.** Writes each team MCP server into each detected tool's own MCP configuration file, in that tool's shape, and removes entries teamai no longer owns. It runs as pull's stage 3.6 and as the `teamai mcp` commands.

**Entry points and call chain.**
- Pull calls `reconcileMcpAllScopes()` at src/pull.ts:4125 (comment at src/pull.ts:4123, "3.6. Reconcile team MCP servers"). The function is at src/pull.ts:4957.
- `reconcileMcpAllScopes()` loads the team config and calls `reconcileMcpForConfig()` (src/pull.ts:4982).
- `reconcileMcpForConfig()` (src/mcp-reconcile.ts:2955-2964) takes `withMcpLock()` unless dry-run (src/mcp-reconcile.ts:2966-2973). The lock file is `~/.teamai/.mcp-lock`, with 50 attempts 100 ms apart; a timeout throws "Timed out waiting to sync MCP configs".
- `reconcileMcpForConfigLocked()` (src/mcp-reconcile.ts:2975) snapshots each config before any tool writes it. A failed sync restores the snapshots (src/mcp-reconcile.ts:2997-3010) and throws a message naming the configs if a restore also fails (src/mcp-reconcile.ts:3011-3020).
- `reconcileTargets()` (src/mcp-reconcile.ts:3392) does the per-target work. `applyMcpFile()` is called at src/mcp-reconcile.ts:3671, and dispatches to `applyCodex()` or `applyJson()` (src/mcp-reconcile.ts:3957-3962).
- `applyJson()` writes through `writeJsonDoc()` at src/mcp-reconcile.ts:4110. The definition is at src/mcp-reconcile.ts:1010.

**Per-tool shape.**
- `MCP_SERVER_KEY` maps each format to the key that holds its servers (src/resources/mcp-format.ts:52-63): `mcpServers` for pi, muse, agy, claude, cursor, buddy and copilot; `mcp` for opencode and openclaw; `mcp_servers` for hermes; `insert` for dsh.
- `JSON_SERVER_MAP_FORMAT` marks the formats whose servers sit in one JSON object. Codex, openclaw, hermes and dsh are not (src/resources/mcp-format.ts:67-79).
- `renderJsonEntry()` produces each format's entry (src/resources/mcp-format.ts:474-508). Codex is a TOML block from `renderCodexBlock()` (src/resources/mcp-format.ts:511).
- Hermes and dsh are YAML: `writeYamlServers()` and `writeDshServers()` (src/mcp-reconcile.ts:1059-1100). Codex is spliced as text by `spliceCodexBlock()` (src/mcp-reconcile.ts:1241).

**Desired set per target.** `desiredMcpForTarget()` (src/mcp-reconcile.ts:1392-1462) skips a server, recording a reason, in this order:
1. a name the member excluded (src/mcp-reconcile.ts:1407-1409, "excluded by user");
2. a name the format rejects (`serverNameProblem`, src/mcp-reconcile.ts:1424-1427);
3. a security-policy violation: a stdio command outside `sharing.mcp.allowedCommands`, or an HTTP host outside `allowedHosts` (`policyViolation` src/mcp-reconcile.ts:294-306; check at src/mcp-reconcile.ts:1430-1433);
4. a `requires` binary that is not on PATH or is not a bare executable name (`requirementsMet` src/mcp-reconcile.ts:314-; check at src/mcp-reconcile.ts:1437-1440);
5. an unresolved variable (src/mcp-reconcile.ts:1444-1459).

`renderMcpEntry()` passes `${VAR}` through where the tool expands it, and resolves the value otherwise (src/mcp-reconcile.ts:1478-1508).

**Write path.**
- HTTP-mode teams return early unless removing everything (src/mcp-reconcile.ts:3414-3416), because their servers arrive through the local-agent channel.
- When `sharing.autoApply` is off and servers exist, the stage logs "Run `teamai mcp inject` to apply" and writes nothing (src/mcp-reconcile.ts:3435-3438).
- A team file that fails to resolve keeps every installed server (src/mcp-reconcile.ts:3428-3429).
- `applyJson()` returns before any write on dry run (src/mcp-reconcile.ts:4088). It tightens the mode of a file that holds a resolved value (src/mcp-reconcile.ts:4091), and writes with mode `0o600` when it does (src/mcp-reconcile.ts:4110).
- `writeJsonDoc()` keeps the container shape: a `projects` entry, a YAML document or a bare map (src/mcp-reconcile.ts:1010-1040). It writes through `writeMcpJson()` (src/mcp-reconcile.ts:1202-1204), which calls `writeJsonAtomic()`.
- A project MCP file that holds a resolved value is kept out of git through `.git/info/exclude`, via `protectResolvedMcpConfigs()` called from src/mcp-reconcile.ts:3024 (body at src/mcp-reconcile.ts:3037).

**Files read or written.** Read: each tool's config file, the managed-MCP manifest, and team `mcp.yaml`. Written: each tool's MCP config, the manifest, the folders of team MCP servers, and `.git/info/exclude` for project files that hold a resolved value.

**Failure and refusal cases.** Listed in the desired-set and write-path sections above, with their file:line citations. In addition, a write failure restores every snapshot taken before the sync (src/mcp-reconcile.ts:2997-3010).

**Not verified.**
- `resolveMcpTargets` (`src/mcp-reconcile.ts`:646-739) takes tools from the team's `toolPaths`, plus the built-in defaults when project fallbacks are included. It skips channels `none` and `unknown`, and locates each tool's MCP file through `locate`, which gives the own file, a mapped file, an alternate and retired places. `mcpTargetAt` (`src/mcp-reconcile.ts`:490-502) builds each target's file, format, key and syntax.
- The MCP paths are not in `src/tools.ts`, which re-exports `BUILT_IN_FACTS` (`src/tools.ts`:67-93). They are in each tool package's `definitions.ts`, for example `packages/tool-claude/src/definitions.ts`:31-39 (`~/.claude.json` for the user scope, `.mcp.json` for a project) and `packages/tool-codex/src/definitions.ts`:27-30 (`~/.codex/config.toml` for the user scope, and the project's `.codex/config.toml`).
- `writeJsonKeepingComments` (`src/utils/fs.ts`:353-368): an absent, blank or plain-JSON file is written by `writePlain`. Any other file is edited key by key (`editJsonText`) and written atomically through `writeFileAtomic`, so its comments stay.
- `spliceCodexBlock` (`src/mcp-reconcile.ts`:1241-1262) replaces or deletes one `[mcp_servers.<name>]` block by text, leaving the rest of the file byte for byte. It keeps a BOM, matches spaced or quoted headers and sub-tables (`codexBlockRe`, same file), and masks header-like lines inside multiline values (`maskValueHeaders`). A block ends at its last non-blank, non-comment line (`ownedCodexBlock`, `src/mcp-reconcile.ts`:1220-1233), so a comment the member wrote after it stays. A new block is appended after a separating blank line.
- `protectProjectMcpConfigs` (`src/mcp-reconcile.ts`:3143 onward) calls `excludeFromGit` (`src/mcp-git-exclude.ts`:164-174) for each file that holds a resolved value, and `tightenMode` then sets it to 0600 (`src/mcp-reconcile.ts`:3230-3231). `excludeFromGit` places a teamai line in the repository's exclude file through `ensure` (`src/git-exclude.ts`:1089-1109; `ensureOne`, same file), and a file git tracks gets no line (`src/mcp-reconcile.ts`:3207).

---

## 4. Skill exclusion

**Purpose.** A per-machine list of names that a member's sync skips and removes locally. The team repo is not changed. The command is `teamai skill exclude list|add|remove` (src/index.ts:361-395, description at src/index.ts:363). The same list also covers MCP servers by name.

**Owner of the list.** `LocalConfig.excludedSkills` (src/types.ts:1085, inside `LocalConfigSchema` which starts at src/types.ts:1026). The comment there says it is per-user and does not affect the team repo (src/types.ts:1084). It is saved in the user config through `saveLocalConfig()` or in the project config through `saveLocalConfigForScope()` (src/exclude.ts:18-23). A workspace child's selection carries it too (`DeliverySelectionSchema` src/types.ts:1292-1302; src/workspace-children.ts:41, 176, 642, 657).

**Commands (src/exclude.ts).**
- `excludeList()` src/exclude.ts:36-50 reads the list.
- `excludeAdd()` src/exclude.ts:52-78 skips names already present. "Already excluded." is logged only when no name is new (src/exclude.ts:63-66). Under dry run it reports the names it would add (src/exclude.ts:69-73). Otherwise it writes a sorted list (src/exclude.ts:75).
- `excludeRemove()` src/exclude.ts:80-103 writes `undefined` when the list is empty (src/exclude.ts:99).
- `saveExcludeScopeConfig()` src/exclude.ts:18-34 resets `state.lastPullRev` so the next pull does a full sync and applies the change (src/exclude.ts:25-33).

**What an exclusion skips for skills.** The skill path applies only when `usesMemberFilters(localConfig)` is true, which means `stepRole` is unset (src/resource-namespaces.ts:46-48). When it applies:
- Desired skills drop the name in `resolveDesiredSkills()` (src/resources/desired.ts:402, filtered at 450-451, and the shadowed list at 469).
- The delivered-source set and the held list ignore it (src/resources/desired.ts:482-490, 522-549).
- Pull's sweep does not report an excluded copy as undelivered (src/pull.ts:2519, 2968). A removed excluded copy is logged (src/pull.ts:3010-3011). Nested namespace copies are removed only when `judgeRemoval()` says they are teamai's own copy (src/pull.ts:3022-3047, judgement at src/pull.ts:3038).

**MCP servers.** `buildDesiredMcpContext()` places the whole list in `excluded` (src/mcp-reconcile.ts:1363). `desiredMcpForTarget()` skips those servers with the reason "excluded by user" (src/mcp-reconcile.ts:1407-1409). The namespaced-entry resolver applies member and workspace lists to MCP readers only (src/namespaced-entries.ts:490, 524).

**Different mechanism, not this list.** Tool-level disabling (`isAgentExcluded()` src/types.ts:3296-3302) is applied to MCP targets by `mcpTargetExcluded()` (src/mcp-reconcile.ts:2713-2723) and the live-target filter at src/mcp-reconcile.ts:3456.

**Observation for a maintainer.** The skill path is gated on `usesMemberFilters()` (src/pull.ts:2519; src/resources/desired.ts:402). The MCP path is not (src/mcp-reconcile.ts:1363). A checkout with `stepRole` set therefore still skips MCP servers by name but not skills. Whether that is intended is for a maintainer to decide.

**Other readers.** src/env-advisories.ts:57; src/doctor-delivery.ts:1741, 1829.

**Not verified.**
- `judgeRemoval` (`src/resources/delivered-copies.ts`:716-749) returns `edited` for a symlink the member made, a recorded copy whose content the member changed (`classifyCopy`), or a directory holding a file the member added. It returns `notTeamais` for an unrecorded copy that is not proven teamai's. The ledger type is `DeliveryLedger` (`src/resources/delivered-copies.ts`:66-107), and `openLedger` builds it (`src/resources/delivered-copies.ts`:109-125).
- Open: workspace child resolution beyond the lines cited. Searched: `src/workspace-children.ts` defines `readWorkspaceChildren` (line 83), `climb` (451), `walk` (485), `readChildConfig` (514), `anchorOfGitFile` (570) and `mainCheckoutOf` (597). None of these bodies was read in this pass; the claim stays open.
- A copy's `stepRole` is set by `withCheckoutRole` (`src/checkout-roles.ts`:105-121), which copies the role recorded for the copy's real path. `applyRoleAssignment` runs it on every config load (`src/config.ts`:141-146), and a config refresh drops it first (`src/config.ts`:272). A benchmark reader sets `stepRole` on its own config (`src/benchmark/team-without.ts`:157).

---

## 5. Owned-file removal

**Purpose.** `removeOwnedFiles()` deletes the files of a CLI-owned skill directory that teamai provably wrote, and nothing else. It is used when a built-in skill is replaced or retired, when a skill is removed, and when uninstalling.

**Entry point.** `removeOwnedFiles()` src/skill-owned-files.ts:183-277. Callers: src/builtin-skills.ts:146, 192, 362; src/uninstall.ts:3188 (the only caller passing `generatedStub`); src/resources/skills.ts:1654.

**Ownership: what it consults.** It reads no ledger file. Ownership is decided by content, from the `owned` map passed in.
- `ownedSkillFiles(skillName, paths?)` src/skill-owned-files.ts:35-53 builds that map, narrowed to `paths` when given, from `PACKAGED_SKILL_DIGESTS` (src/packaged-skill-digests.ts:12), which holds the sha256 of every file each release shipped, by skill and relative path.
- For a built-in skill's `SKILL.md`, the digest of the stub this package ships is also accepted (src/skill-owned-files.ts:42-50).
- `isOwnedFile()` src/skill-owned-files.ts:56-78 accepts a file whose digest is listed, or a generated `SKILL.md` that still matches its unedited generated stub (via `readGenerated()`, src/workflow/discovery/generated-marker.ts).
- `isDerivedArtifact()` src/skill-owned-files.ts:80-87: returns `true` only for a `__pycache__/<stem>.pyc` file whose `<stem>.py`, in the folder that holds `__pycache__`, is already proven owned. Every other path returns `false`.

**Steps.**
1. Refuse a symlinked base or skill directory (src/skill-owned-files.ts:194-197).
2. Walk the tree with `walkFiles()` (src/skill-owned-files.ts:94-108), which deliberately includes `__pycache__` (its comment says the shared walker skips it).
3. Prove ownership of every file before deleting any (src/skill-owned-files.ts:217-229). A symlink is never proven.
4. For each file: a file not owned is counted as `foreign` and kept (src/skill-owned-files.ts:236-241). An owned file that `keepsTrackedCopy()` says the repo tracks is kept and counted as `tracked` (src/skill-owned-files.ts:245-248; src/resources/delivered-copies.ts:761-771).
5. With a backup directory, copy the file there first with `existing: 'fail'` (src/skill-owned-files.ts:256-257). A failed backup keeps the file and records `unbackedUp` (src/skill-owned-files.ts:258-265).
6. Delete the file. A failure is recorded in `notRemoved` (src/skill-owned-files.ts:267-273).
7. Remove directories left empty, through `removeEmptyDirs()` (src/skill-owned-files.ts:116-140, call at src/skill-owned-files.ts:276). A directory still holding a member's file stays.

**What it refuses to delete.**
- Any file whose content is not in the owned map, or whose path is not owned (src/skill-owned-files.ts:236-241).
- Any symlink (src/skill-owned-files.ts:194-197, 219-226).
- Any file that git tracks in the repository (src/skill-owned-files.ts:245-248).
- Any owned file whose backup failed (src/skill-owned-files.ts:258-265).
- Any file it could not read to prove ownership (src/skill-owned-files.ts:221-229, recorded in `notRemoved`).

The result (`PruneResult`) reports each of these, and `prunedWhole()` says whether the directory is gone with nothing of the member's left (src/skill-owned-files.ts:166-172).

**Files read or written.** Read: the skill tree and the packaged digest table. Written: the backup directory, when one is given, and the removed files.

**Not verified.**
- `allowsSkillDirectory` (`src/skill-directory.ts`:62-64) is true only when `findSkillDirectoryBlock` (`src/skill-directory.ts`:21-59) finds no block. A block is a target outside the base, a non-directory on the way, the skill's own link (unless `keepSkillLink`), a broken link, a link that resolves outside the base, or a link into another repository (checked with `resolveAnchors`).
- `gitTracks` (`src/git-exclude.ts`:363-377) runs `git ls-files --error-unmatch` on the path: exit 0 is `tracked`, exit 1 is `untracked`, and any other result is `unknown`. `keepsTrackedCopy` (`src/resources/delivered-copies.ts`:761-772) keeps the copy unless `gitUntracked` says no commit can take it.
- Built-in skill callers pass a `backupDir` from `skillBackupDir` (`src/builtin-skills.ts`:72-83; calls at `src/builtin-skills.ts`:145-146, 191-192, 361-362). `src/uninstall.ts`:3188 and `src/resources/skills.ts`:1654 pass no `backupDir`, so `removeOwnedFiles` takes no backup for them (`src/skill-owned-files.ts`:252 backs up only when a directory is given).

---

## 6. Promotion publish status

**Purpose.** `teamai-promote-learning` promotes a learning to a skill, rule or doc through two verbs in `PromoteLearning`: `publish` opens a review branch and pull request (the PR is opened by `createPrWithFallback`, `src/push.ts:436`, called from `src/maintenance/promotion-publish.ts:101`), and `mark` writes the promoted status back onto the learning and publishes that to the learnings branch.

**Entry points.** `PromoteLearning` export src/maintenance/promotion-publish.ts:144 (`publish`, `parsePublished`, `mark`). The status write is `mark()` src/maintenance/promotion-publish.ts:117-141.

**How the promoted status is written.**
1. `mark()` takes the sync lock (src/maintenance/promotion-publish.ts:123; lock helper at 42-54).
2. It finds the learning by its file stem among the learning files (src/maintenance/promotion-publish.ts:124-125). A missing learning throws (src/maintenance/promotion-publish.ts:127).
3. `markPromoted()` src/maintenance/promote.ts:223-249 reads the learning file, parses its frontmatter, and sets `promoted_to` to the published path (src/maintenance/promote.ts:234-235).
4. The file is written at its own path, or at the learnings write directory when the source is outside the write root (src/maintenance/promote.ts:238-244).
5. The marker is published to the learnings branch through `publishLearningsMaintenance()` (src/maintenance/promotion-publish.ts:129).
6. `exit_code` is 0 when the result is `published` or `already-present` (src/maintenance/promotion-publish.ts:131-134). Otherwise it is 1, and a warning says the marker will be retried on the next pull (src/maintenance/promotion-publish.ts:137-139).

**What `publish` writes before that.** It runs in a disposable worktree (src/maintenance/promotion-publish.ts:79-102). It writes the promotion file (src/maintenance/promotion-publish.ts:82), commits it, and pushes a fresh branch from the detached worktree (src/maintenance/promotion-publish.ts:83-90). Git providers stop there with exit 0 (src/maintenance/promotion-publish.ts:93-97). Other providers open a pull request, and a failure to open one sets exit 1 (src/maintenance/promotion-publish.ts:101).

**Where the status is read.** `promoted_to` is parsed at src/maintenance/promote.ts:84. A promoted learning stays out of candidates only while its target is still in place (src/maintenance/promote.ts:36-37, comment).

**Refusals.**
- A read-only checkout is refused (src/maintenance/promotion-publish.ts:25).
- A pinned team ref is refused (src/maintenance/promotion-publish.ts:27-29).
- A busy sync lock throws "Another teamai pull/push/migration is in progress" (src/maintenance/promotion-publish.ts:45-47).
- An id that is not a candidate throws (src/maintenance/promotion-publish.ts:33-39).
- A source file that cannot be read throws (src/maintenance/promote.ts:228-232).
- When the AI cannot rewrite the learning, the original is published and a warning says so (src/maintenance/promotion-publish.ts:77).

**Files read or written.** Written: the learning's own `.md` file (frontmatter `promoted_to`), and the review branch through a worktree. Read: the learning files and the votes directory through `findPromotionCandidates()`.

**Not verified.**
- `publishLearningsMaintenance` (`src/utils/learnings-publish.ts`:384-420) records the changed files for a retry when it can, then publishes the recorded maintenance. Its result is a `PublishResult` (`src/utils/branch-worktree.ts`:66-70): `published`, `already-present`, `busy`, or `failed` with a reason and an optional `refused` flag.
- `writePromotion` (`src/maintenance/promote.ts`:181-216) computes the target path and refuses an existing target. A dry run returns there. For `skills` it adds frontmatter through `withSkillFrontmatter`, and it creates the file exclusively (`flag: 'wx'`), so nothing is overwritten.
- Promotion thresholds (`min_upvoted`, `min_age_days`) are traced in 02_Default_Resources_Design.md.
- `workflows/teamai-promote-learning/WORKFLOW.yaml`:10-101. Steps: `learning` (`teamai recall maintenance promote-candidate`), `ask-category` (an AI answer that picks one category, skipped when the input names one), `category` (`promote-category`), `content` (an AI answer that rewrites the learning), `unconfigured-tool` (ends the run when a tool the member named cannot run), `publish` (`promote-publish`), and `mark` (`promote-mark`).

---

## 7. Scorer delivery refusal

**Purpose.** `syncScorerDefinitions()` checks each `scorers/` file a member receives and caches the ones that pass. A file that fails is reported and left out; it does not stop the sync.

**Entry point.** `syncScorerDefinitions()` src/scorers/cache.ts:291. The loop over candidate files starts at src/scorers/cache.ts:327.

**What happens for one refused scorer.**
- A read error, an unparseable file, or a folder that mentions a file-only prompt each record a diagnostic and `continue` (src/scorers/cache.ts:331-332, 356-358, 362-363). The loop goes on with the next file.
- A file named after a default scorer (`DefaultScorers.isName`, src/scorers/cache.ts:338) is checked by `DefaultScorers.problems()` (src/scorers/cache.ts:344). Any problem is pushed to `result.invalid` and the loop `continue`s (src/scorers/cache.ts:344-347). `problems()` is defined at src/default-scorers.ts:113, and refuses a template that does not parse (src/default-scorers.ts:118-120) and reads of variables the default does not offer (src/default-scorers.ts:124-127).
- A default scorer that passes is written to its override file (src/scorers/cache.ts:350-351).
- A non-default scorer is cached only after the refusal checks. `result.cached` gets its name at src/scorers/cache.ts:380, after the parse, folder and tool checks.

**Do the other scorers still deliver?** Yes, by the code. The refusal is a per-file `continue`, the loop at src/scorers/cache.ts:327 goes on, and later files are still read, validated and written. Nothing returns early.

**What the refusal does to the refused scorer's previous version.** This is the part the comment does not say.
- At the end of a sync that is not a dry run, `dropUnsettled()` deletes every cache file whose name is not in `result.cached` (src/scorers/cache.ts:395-396; body at src/scorers/cache.ts:268-283). A refused non-default scorer is not in `result.cached`, so its previously cached copy is deleted.
- For a refused default scorer, its override file is deleted because no override was set for it (src/scorers/cache.ts:398). `defaultScorerRubric()` then falls back to the shipped `scorers/<name>.md` (src/scorers/cache.ts:90-104, fallback at line 104).
- This is read from the code. It was not exercised. Not run. Searched: the path is `dropUnsettled` (`src/scorers/cache.ts`:268-282), called at the end of a non-dry-run sync (`src/scorers/cache.ts`:396). The code was read, not run; a runtime check needs a verify-world run, which this pass did not make.

**Diagnostics.** All invalid entries are sorted and logged as warnings (src/scorers/cache.ts:403-404). Nothing throws.

**Callers.**
- `syncScorersThenWorkflows()` (src/scorers/team-sync.ts:120-133) says in its comment that nothing there fails the caller (src/scorers/team-sync.ts:116-119). Its callers are src/workflow-commands.ts:878, src/benchmark/suite-cache.ts:39 and src/benchmark/arm-workflow.ts:50.
- `syncScorerDefinitions()` is also called directly by src/scorers/run-scorers.ts:63 and src/review-branch.ts:1588.
- `pull.ts` does not call either function (a search of src/pull.ts for the scorer sync names finds nothing).

**Files read or written.** Read: `scorers/<name>.md` and `scorers/<dir>/<name>.md` in the team tree. Written: cache files under the cache directory (`cachePath()`, src/scorers/cache.ts:77-79), and override files under `defaults/` (`overridePath()`, src/scorers/cache.ts:82-84).

**Not verified.**
- `readScorer` (`src/scorers/cache.ts`:248-258) returns the text of a file scorer, or of a folder scorer through `ScorerFolder.read` with its support files, or a diagnostic. `parseScorer` (`src/scorers/definition.ts`:124-145) requires a token name without a `.md` ending, YAML frontmatter that matches the schema, and a non-empty prompt after it. Each problem is a diagnostic, not a throw.
- `loadCachedScorer` (`src/scorers/cache.ts`:122-131) has no freshness or revision check. It returns null when the name is not a token, the entry is missing or does not parse, or the parsed name differs from the file name. Entries the sync did not settle are removed by `dropUnsettled` (`src/scorers/cache.ts`:268-282).
- `syncScorersThenWorkflows` (`src/scorers/team-sync.ts`:125-132) collects, for each settled workflow, the scorer names its steps list that the sync did not cache, and logs them as warnings. Its results feed `doctor` (`src/doctor-scorers.ts`:111, 'Unknown scorer'), the review of a branch, which makes a `fail`-level finding (`src/review-branch.ts`:1372-1382), and the benchmark suite cache (`src/benchmark/suite-cache.ts`:306). `src/review-branch.ts`:1379 says pull runs such a step without the scorer.

---

## Observations collected across modules

1. Recall: the upvote is not gated on `TEAMAI_RECALL_DISABLED`, but recording is (src/recall.ts:1533, 1558).
2. Exclusion: the skill path honours `stepRole` (src/resource-namespaces.ts:46-48), the MCP path does not (src/mcp-reconcile.ts:1363).
3. Scorers: a refused scorer loses its cached copy at the end of the sync (src/scorers/cache.ts:268-283, 395-396). The comment does not say so.
4. Env: reserved keys are warned about, not refused (src/env-commands.ts:89-91).
5. Source language: `grep -cP` finds CJK characters in `src/recall.ts` (3 lines), `src/pull.ts` (1 line) and `src/utils/search-index.ts` (28 lines). AGENTS.md says production code has no Chinese.
