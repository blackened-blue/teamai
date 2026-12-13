# Module Detail: Root Files q-z (teamai-cli/src)
<!-- search-anchor: Module Detail: Root Files q-z (teamai-cli/src), src/team-ref.ts, src/pull.ts, src/index.ts, src/skill-command.ts, src/update.ts, src/tool-registry.ts, src/votes.ts, src/tool-instances.ts, src/recall.ts, src/team-push.ts, pullRepo, resolveTeamRef, runTeamScript, dryRun, postInit, checkClean, projectRoot, withFileLock, attributeByRepo, readFileSafe, showStats, preInit -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Internal detail for src files q to z. |
| **Architecture layer** | As in the module index for the same files |
| **Upstream components** | Callers are listed per file where the code shows them |
| **Downstream components** | See each file's I/O notes |
| **Code entry** | Exports cited per file |
| **Core mechanisms** | Not applicable as a summary; see each file section |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per file |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Detail reference for the files in [23_Module_Index_Root_C.md](./23_Module_Index_Root_C.md). It adds the internal detail that index does not carry.

**Scope:** the 73 top-level files in `src/` whose names start with q to z, excluding `*.test.ts`. Subfolders are out of scope.
**Commit:** `56fabd9e8e7493efc140133ed095131e6ef26f8f` (main). Read-only pass: no repository, `~/.teamai`, or team repo writes; no commands run.

**How to read a section.** Each section lists only what the code shows, in this order: reads, writes, config and constants, invalid input and failures, cache or state, callers. A bullet is omitted when the code shows nothing for that item. Citations are `src/<file>:<line>`. A claim that could not be traced is named as such, followed by what was searched.

**Verification.** Each citation was checked against the source line it names. About 150 citation points were checked with Read windows, which cover the behavior claims for most files. A read-only script printed the source line for every distinct citation, and each printed line was compared with its claim. Corrections from that comparison are applied in this file. A completion pass located the callers that earlier passes had left open and read each call line; one correction was made (the `todoWriteHint` caller is the `teamai` command, not the hook handler). No claim in this file is left as an unmarked guess. Coverage is per cited line, not per file: a section states only what its cited lines show. Of the 73 files (41,721 lines), the largest were not read end to end: `uninstall.ts` (4,572 lines), `types.ts` (4,364), `workflow-commands.ts` (2,210), `review-branch.ts` (1,983), `source.ts` (1,979), `update.ts` (1,583), `recall.ts` (1,575) and `team-push.ts` (1,356). Anything not cited for them is not established. The completion pass is recorded in `_review/completion-log-32-36.md`.

**Contents:** [read-gates.ts](#read-gatests) · [read-only.ts](#read-onlyts) · [rebuild-wiki-index.ts](#rebuild-wiki-indexts) · [recall-adoption.ts](#recall-adoptionts) · [recall-log.ts](#recall-logts) · [recall-provenance.ts](#recall-provenancets) · [recall-quality.ts](#recall-qualityts) · [recall-toggle.ts](#recall-togglets) · [recall.ts](#recallts) · [remove.ts](#removets) · [resource-namespaces.ts](#resource-namespacests) · [resource-relations.ts](#resource-relationsts) · [review-branch.ts](#review-branchts) · [review-cmd.ts](#review-cmdts) · [review-store.ts](#review-storets) · [role-assignments.ts](#role-assignmentsts) · [roles-cmd.ts](#roles-cmdts) · [roles.ts](#rolests) · [save-session.ts](#save-sessionts) · [scope-selection.ts](#scope-selectionts) · [score-commands.ts](#score-commandsts) · [score-drain.ts](#score-draints) · [score-verbs.ts](#score-verbsts) · [script-commands.ts](#script-commandsts) · [secret-store.ts](#secret-storets) · [section-patcher.ts](#section-patcherts) · [self-improvement.ts](#self-improvementts) · [session-analytics.ts](#session-analyticsts) · [session-collector.ts](#session-collectorts) · [session-outcomes.ts](#session-outcomests) · [session-owners.ts](#session-ownersts) · [session-share.ts](#session-sharets) · [session-to-task.ts](#session-to-taskts) · [session-trends.ts](#session-trendsts) · [shared-instruction-source.ts](#shared-instruction-sourcets) · [skill-cmd.ts](#skill-cmdts) · [skill-command.ts](#skill-commandts) · [skill-content.ts](#skill-contentts) · [skill-directory.ts](#skill-directoryts) · [skill-health.ts](#skill-healthts) · [skill-owned-files.ts](#skill-owned-filests) · [skill-recommend.ts](#skill-recommendts) · [skill-use.ts](#skill-usets) · [source.ts](#sourcets) · [stats.ts](#statsts) · [status.ts](#statusts) · [tags.ts](#tagsts) · [team-push.ts](#team-pushts) · [team-ref.ts](#team-refts) · [team-scripts.ts](#team-scriptsts) · [teamai-only-files.ts](#teamai-only-filests) · [todowrite-hint.ts](#todowrite-hintts) · [tool-home-record.ts](#tool-home-recordts) · [tool-home.ts](#tool-homets) · [tool-instances.ts](#tool-instancests) · [tool-registry.ts](#tool-registryts) · [tools.ts](#toolsts) · [types.ts](#typests) · [uninstall.ts](#uninstallts) · [update-policy.ts](#update-policyts) · [update.ts](#updatets) · [usage-tracker.ts](#usage-trackerts) · [version.ts](#versionts) · [viz-render.ts](#viz-renderts) · [viz.ts](#vizts) · [votes.ts](#votests) · [webhook-formatters.ts](#webhook-formattersts) · [webhook.ts](#webhookts) · [workflow-commands.ts](#workflow-commandsts) · [workflow-drive.ts](#workflow-drivets) · [workflow-offers.ts](#workflow-offersts) · [workflow-published-runs.ts](#workflow-published-runsts) · [workspace-children.ts](#workspace-childrents)

## read-gates.ts

- `readGateCheckName(gate, noun)` returns the doctor check's name, a sentence for each gate kind. For example `codex-project-trust` gives `Codex trusts this project, so it loads its team <noun>` (src/read-gates.ts:41).

- **Reads:** per-tool trust and approval stores, through `readStore` (`src/read-gates.ts:268-287`) and `readFileIfExists`. `readStore` returns `missing` for an absent file (`src/read-gates.ts:277`). Claude settings: the checkout's `.claude/settings.local.json`, its `.claude/settings.json`, then the user `settings.json` (`src/read-gates.ts:359`). Qoder: `gate.config`, `.qoder/settings.json`, `.qoder/settings.local.json` (`src/read-gates.ts:405`). Copilot `config.json` with `//` comment lines stripped first (`src/read-gates.ts:280`).
- **Reads (Cursor):** a directory under `gate.projects`, named from the workspace root with non-alphanumerics folded to `-` (`src/read-gates.ts:542`). It reads `mcp-disabled.json` and `mcp-approvals.json` there (`src/read-gates.ts:545-549`), `gate.cliConfig` for existence (`src/read-gates.ts:564`), and `.cursor/mcp.json` in the workspace root (`src/read-gates.ts:566`).
- **Config and constants:** `CURSOR_PLACEHOLDER` expands `${env:NAME}` and `${NAME:-fallback}` in MCP config values (`src/read-gates.ts:376`). Expansion reads `process.env` (`src/read-gates.ts:380`).
- **Returns:** `ReadGateVerdict`, one of `met`, `unanswered` (the tool has not asked yet, so doctor warns) or `blocked` (doctor fails) (`src/read-gates.ts:33-37`). `MET` is the constant `{ kind: 'met' }` (`src/read-gates.ts:38`). Codex returns `unanswered` when no trust entry decides the checkout (`src/read-gates.ts:84`).
- **Claude hooks gate:** `claudeHooksEnabled` (`src/read-gates.ts:358-373`) reads the checkout's `.claude/settings.local.json`, its `.claude/settings.json` and then the user settings, and stops at the first that sets `disableAllHooks`: `true` gives `blocked`, `false` gives `met`, and none gives `met`. An unreadable file gives an unreadable verdict. Managed policy is not read; the doc comment says it can also turn hooks off (`src/read-gates.ts:352-357`).
- **Invalid input and failures:** a read error or a parse error becomes an `unreadable` store result, not a throw (`src/read-gates.ts:272-285`). A parse result that is not a JSON object is also `unreadable` (`src/read-gates.ts:283`). The Cursor path returns `unreadable` verdicts for an unreadable or unparsable approval list (`src/read-gates.ts:551`, `src/read-gates.ts:559`).
- **Cache and state:** none. The module only reads. It never writes the tools' files.
- **Callers:** `readGateChecks` calls `readGateVerdict` for each gate (`src/doctor-delivery.ts:256-258`). The import is at `src/doctor-delivery.ts:32`.



## read-only.ts

- **Invalid input and failures:** when `localConfig.repo.kind` is `http`, `assertNotReadOnly` throws an `Error` naming the refused operation (`src/read-only.ts:10-15`). Any other kind passes silently and returns nothing.
- **Callers:** eight call sites, each with the op it passes: `src/push.ts:1297` (`'teamai push'`), `src/save-session.ts:146` (`'teamai session save --push'`), `src/contribute.ts:396` (`'teamai contribute'`), `src/push-file.ts:131` (`'teamai push'`), `src/remove.ts:46` (`'teamai remove'`), `src/maintenance/promotion-publish.ts:25` (`'teamai recall promote'`), `src/import-from-mr.ts:414` (the `options.command` value) and `src/pkg/commands.ts:239` (`'teamai packages install <target>'`). `src/hook-handlers.ts:1470` mentions it in a comment only.
- **Language:** the header comment at `src/read-only.ts:4` contains Chinese text. AGENTS.md requires English in production code.



## rebuild-wiki-index.ts

- **Callers of `rebuildWikiIndex`:** `import-from-mr.ts:345` and `import-codebase.ts:692`, besides the definition at src/rebuild-wiki-index.ts:34.

- **Reads:** `teamwikiRoot/evidence/code/<dir>/` for each subdirectory (`src/rebuild-wiki-index.ts:35-50`). Per project: `overview.md` for a description (`src/rebuild-wiki-index.ts:59-62`), `index.md` for a facts count (`src/rebuild-wiki-index.ts:76-77`), `dependency-paths.md` for a call-chain count (`src/rebuild-wiki-index.ts:129-135`), `_manifest.json` for responsibilities and keywords (`src/rebuild-wiki-index.ts:92-97`), `_domains.json` for domain, description and keywords (`src/rebuild-wiki-index.ts:107-112`). Global: `teamwikiRoot/.indices/graph-index.json` for node and edge counts (`src/rebuild-wiki-index.ts:153-160`).
- **Writes:** `teamwikiRoot/router.md` (`src/rebuild-wiki-index.ts:201`), `teamwikiRoot/index.md` (`src/rebuild-wiki-index.ts:250`), and `teamwikiRoot/hot.md` from `HOT_TEMPLATE`, only when `hot.md` does not exist (`src/rebuild-wiki-index.ts:252-253`). `router.md` and `index.md` are overwritten on every call.
- **Invalid input and failures:** returns without writing when `evidence/code` is absent (`src/rebuild-wiki-index.ts:37`). A manifest or domains file that fails to read or parse is skipped silently (`src/rebuild-wiki-index.ts:103`, `src/rebuild-wiki-index.ts:125`). The graph file is skipped the same way (`src/rebuild-wiki-index.ts:161`).
- **Language:** the generated `router.md` lines contain Chinese text (`src/rebuild-wiki-index.ts:186`, `src/rebuild-wiki-index.ts:196-199`). This conflicts with the English-only rule for production code (AGENTS.md).
- **Callers:** `src/import-from-mr.ts:344-345` imports it dynamically and calls it after an import.



## recall-adoption.ts

- **Reads:** the scope's recall log through `readRecallLog` (`src/recall-adoption.ts:347`). The log path is `recallLogPath` (see `src/recall-log.ts:170-175`).
- **Writes:** `recordToolCall` appends `link` and `claim` lines built from the hook's stdin (`src/recall-adoption.ts:141-143`). `drainRecallLog` rewrites the log through `rewriteJsonl` with `retainedLines` (`src/recall-adoption.ts:702`).
- **Config and constants:** `ADOPTION_WINDOW_MS` is 24 hours (`src/recall-adoption.ts:43`). `RUN_ID_PATTERN` matches the run id that recall prints (`src/recall-adoption.ts:49`). `RECALL_LOG_RETENTION_MS` is 30 days (`src/recall-adoption.ts:665`). `RECALL_LOG_MAX_LINES` is 5000 (`src/recall-adoption.ts:668`). `retainedLines` (`src/recall-adoption.ts:789`) judges each unit by its first line's `ts`: an evidence line with its consumed lines, or any other line alone. A unit at least `RECALL_LOG_RETENTION_MS` old is dropped (`:834`). Above `RECALL_LOG_MAX_LINES`, the oldest remaining units go first, unless they are needed to vote on pending evidence (`:839-845`).
- **Invalid input and failures:** `drainRecallLog` never throws. Failures are logged at debug (`src/recall-adoption.ts:686`, `src/recall-adoption.ts:695`). A failed pending-session credit returns early, so the next pull retries (`src/recall-adoption.ts:684-689`). A missing log file is a no-op (`src/recall-adoption.ts:699`). An `ENOENT` during the rewrite is ignored (`src/recall-adoption.ts:704`).
- **Cache and state:** the log lives under the scope's data home. The first call to drain skips creating it when no file exists: "Taking the lock creates its directory: a scope that never recalled gets none" (`src/recall-adoption.ts:698-699`).
- **Callers:** `src/hook-handlers.ts:637` (`recordToolCall`), `src/hook-handlers.ts:812` (`creditAdoptedDocs`), `src/pull.ts:4216` (`drainRecallLog`), `src/stats.ts:316` (`recallSessions`).
- **recallSessions:** reads the recall log only (`src/recall-adoption.ts:634-662`). It takes each root session's newest settled run, sorts those newest first, keeps at most `limit`, and summarises each session's runs, recalled docs, adopted docs and via-relation count. The agent is the family of its newest run that named one.
- **AdoptionResult:** `credited` lists the docs newly upvoted for the session, or `null` when the votes file was busy and nothing was credited. `recalled` counts the distinct docs the session's runs returned (`src/recall-adoption.ts:196-201`).
- **RecallSessionSummary:** one root session's row in `teamai stats` (`src/recall-adoption.ts:608`). `runs` counts settled runs, and `recalled` and `adopted` count distinct docs. A read or verdict still pending is not counted as adopted.
- **creditAdoptionVerdicts:** credits judged verdicts on a root session (`src/recall-adoption.ts:556`). Each verdict claims a pending judge credit unless a read or an earlier label holds one, and the claims that stand are written to the votes. It returns `null` when the votes file was busy; the claims stay pending for the next adoption write or `pull`. A session that no recall-log line names is credited nothing: it returns `[]` (`src/recall-adoption.ts:560-564`). It returns `null` only when the votes file was busy (`src/recall-adoption.ts:577`); otherwise it returns the verdicts it claimed (`src/recall-adoption.ts:579`).



## recall-log.ts

- `recallLogPath(config)` (src/recall-log.ts:170-175) is `dashboard/recall.jsonl` under the data home. A project-scope config with neither `dataHome` nor `projectRoot` uses the teamai home instead.

- **Line types:** `RunLine`, `ClaimLine`, `EvidenceLine`, `LinkLine`, `ConsumedLine`, `CreditLine` and `CountedLine` are the seven kinds of line the log holds (src/recall-log.ts:70-159). `RecallLogLine` is their union (:161). `RecalledDoc` (:43) is a doc a run returned, and `RelatedRef` (:34) is one `Related:` target of such a doc. `appendRecallLines` (src/recall-log.ts:184) appends a batch of lines in one write under one lock.

- **Reads:** `readJsonl` on the log, then keeps only lines whose `kind` is one of `run`, `claim`, `evidence`, `link`, `consumed`, `credit`, `counted` (`src/recall-log.ts:163`, `src/recall-log.ts:189-193`). Unknown kinds are dropped silently. A missing log gives an empty list, because `readJsonl` reads a missing file as empty (`src/utils/jsonl-store.ts:98`, and `readOrEmpty` at `:302-309`).
- **Writes:** `appendJsonlBatch` (`src/recall-log.ts:185`). Writes throw on I/O errors (`src/recall-log.ts:178`, `src/recall-log.ts:183`), and each caller decides what a lost line costs.
- **Path:** `<home>/dashboard/recall.jsonl` (`src/recall-log.ts:175`). `<home>` is `getTeamaiHomeDir()` for a project-scope config with no data home and no project root, and `getDataHome(config)` otherwise (`src/recall-log.ts:170-173`).
- **Callers:** imports at `src/recall-adoption.ts:29`, `src/votes.ts:12` and `src/recall.ts:27`. The scorer `src/scorers/adoption.ts:17` imports it too.



## recall-provenance.ts

- **Schemas:** a revision is 40 hex characters, or 64 (`src/recall-provenance.ts:8`). `IndexProvenance` is strict (`src/recall-provenance.ts:10-14`). `RecallObservation` is strict (`src/recall-provenance.ts:18-22`).
- **Config and constants:** `RECALL_TRACE_ENV` is `TEAMAI_BENCHMARK_RECALL_TRACE` (`src/recall-provenance.ts:26`). The trace file is `<RUN_DIR_ENV dir>/recall-provenance/<attempt>.jsonl` (`src/recall-provenance.ts:28-30`).
- **Writes:** `recordRecallIndexes` appends one line per query, and only when the trace flag is `1`, a run dir is set and the attempt marker parses (`src/recall-provenance.ts:33-40`). The line holds each index's provenance, never query text or paths (`src/recall-provenance.ts:32`).
- **Invalid input and failures:** a provenance value that fails `safeParse` is written as `null` (`src/recall-provenance.ts:39`). A missing flag, run dir or attempt returns without writing (`src/recall-provenance.ts:37`).
- **Reads:** `readRecallObservation` reads the trace and sets `unavailable` when a row has an empty index list or a revision is missing (`src/recall-provenance.ts:54-63`). Its only caller is the workflow prompt step (`src/workflow/steps/prompt.ts:657`), which takes `undefined` when the read fails.
- **Merging:** `mergeRecallObservations` (`src/recall-provenance.ts:43-52`) concatenates the `indexes` of the observations and keeps one entry per `teamRevision`/`learningsRevision` pair; a missing `teamRevision` counts as null and an undefined `learningsRevision` as false (`src/recall-provenance.ts:45-46`). `queried` is `true` if any observation has it `true`, `null` if none does and one has it `null`, otherwise `false`. `unavailable` is `true` if any observation is unavailable (`src/recall-provenance.ts:48-51`).
- **Callers:** `recordRecallIndexes` has one caller, `src/recall.ts:1257`. Other files import other names from this module: `src/benchmark/result.ts:14` imports `mergeRecallObservations`, and `src/utils/search-index.ts:38` imports `RECALL_TRACE_ENV`.



## recall-quality.ts

- **Reads:** the session cache through `readCache` (`src/recall-quality.ts:59-79`). Missing file returns `null` (`src/recall-quality.ts:63`). A schema failure returns `null` (`src/recall-quality.ts:68`). A stale cache older than the TTL returns `null` (`src/recall-quality.ts:73`).
- **Writes:** `writeCache` creates the directory recursively (`src/recall-quality.ts:86-88`), writes JSON with mode `0600` (`src/recall-quality.ts:94`), and chmods again (`src/recall-quality.ts:97`). The query text is stored, so the file is local-only (`src/recall-quality.ts:90-91`).
- **Path:** `<getSessionStateDir()>/<sanitized session id>-recall-cache.json` (`src/recall-quality.ts:43-47`). Session ids are sanitized to `[a-zA-Z0-9._-]` (`src/recall-quality.ts:39-41`).
- **Config and constants:** `CACHE_TTL_MS` is 24 hours (`src/recall-quality.ts:34`). `MAX_TRACKED_QUERIES` is 20 (`src/recall-quality.ts:37`).
- **Invalid input and failures:** both record and read are best-effort and never throw. `recordRecallQuality` swallows all errors (`src/recall-quality.ts:141-143`). `writeCache` swallows its errors (`src/recall-quality.ts:101-103`). `readRecallQuality` returns `null` when `readCache` does (a missing, unparsable, invalid or stale file, `src/recall-quality.ts:152-154`), and when no hits or misses were recorded (`src/recall-quality.ts:156`).
- **Cache and state:** created by the first recall in a session. It is rewritten on every recall. It expires by its `updatedAt` after 24 hours, but is not deleted (`src/recall-quality.ts:71-73`).
- **Callers:** `src/recall.ts:1535` (`recordRecallQuality`), `src/contribute-check.ts:438` (`readRecallQuality`).



## recall-toggle.ts

- **Reads and writes:** `recallEnable` and `recallDisable` save the member's local config with `recallEnabled` set (`src/recall-toggle.ts:155-156`, `src/recall-toggle.ts:194-195`).
- **Removes:** `removeRecallAgentAndRule` deletes `teamai-recall<ext>` rule files (`src/recall-toggle.ts:43-47`) and agent files (`src/recall-toggle.ts:62-66`) for each tool. A file that `keepsTrackedCopy` reports is kept.
- **Deploys:** `recallEnable` calls `deployRecallArtifacts` (`src/recall-toggle.ts:198`). It redeploys workflow skills after either toggle (`src/recall-toggle.ts:160`, `src/recall-toggle.ts:199`).
- **Cache and state:** `awaitFullSync` sets `state.lastPullRev = null`, so the next pull does a full sync (`src/recall-toggle.ts:172`). A missing or corrupt state is ignored (`src/recall-toggle.ts:174-175`).
- **Config and constants:** `TEAMAI_RECALL_DISABLED=1` is shown as an override in `recallStatus` (`src/recall-toggle.ts:213-214`). The effective flag comes from `isRecallEnabled` (`src/recall-toggle.ts:207`).
- **Failures:** `--dry-run` logs the intended change and returns without writing (`src/recall-toggle.ts:149-152`, `src/recall-toggle.ts:188-191`).
- **Callers:** `src/index.ts:1632` (`recallDisable`), `src/index.ts:1641` (`recallEnable`), `src/index.ts:1650` (`recallStatus`). Each is a dynamic import.



## recall.ts

- **Verdict:** `isRelevantScore` (`src/recall.ts:125`, exported) decides RELEVANT or NOT_RELEVANT from the score for `--check`.
- **Entry:** `recall(query, options)` (`src/recall.ts:1094-1102`). The `options.depth` value must be `route`, `context` or `lookup`. Any other value logs a warning and falls back to `context` (`src/recall.ts:1189-1194`).
- **Config and constants:** `CODEBASE_RELEVANCE_THRESHOLD` is 4.0 (`src/recall.ts:37`). `CODE_HIT_RANKING_PENALTY` is 0.8 (`src/recall.ts:63`). `LEARNINGS_RELEVANCE_RATIO` is 1.35 (`src/recall.ts:91`). `LEARNINGS_ABSOLUTE_FLOOR` is 4.0 (`src/recall.ts:105`). The `--check` output uses the larger of the baseline times the ratio, or the floor (`src/recall.ts:1109-1111`).
- **Output:** the top five results are printed (`src/recall.ts:1504`). Codebase source freshness is annotated for those five (`src/recall.ts:1507`).
- **Writes:** `recordRecallQuality` runs unless `TEAMAI_RECALL_DISABLED=1` or `--dry-run` (`src/recall.ts:1533-1535`). `recordRun` writes the run to the active scope's recall log (`src/recall.ts:1539`). Provenance is recorded unless `--dry-run` (`src/recall.ts:1257`).
- **Paths in the code's own notes:** `~/.teamai/sessions/<sid>-recall-cache.json` and `<dataHome>/dashboard/recall.jsonl` (`src/recall.ts:277`, `src/recall.ts:281`).
- **Callers:** `src/index.ts:1623` (dynamic import of `recall`), `src/viz.ts:16` (`buildRelationContext`), `src/lint-resource-graph.ts:16`.
- **Other exports:** `normalizeLearningsScoreForRanking` (`src/recall.ts:190`) maps a learnings score onto the codebase scale: `4 + 2 * log2(score / threshold)`, clamped to 0–10 (`src/recall.ts:190-196`). `RankableResult` (`src/recall.ts:222`) is the part of a merged result that sets its position. `RelationContext` (`src/recall.ts:349`) is a scope's relation lookup: `byTreePath`, `incoming`, `teamwikiRoot`, and `withheld`, where `null` resolves no teamwiki target. `collectCodePages(teamwikiRoot, withheld)` (`src/recall.ts:402`) lists the code pages under `evidence/code/`, with each page's `source:` files; a withheld codebase contributes nothing, and `withheld === null` returns none. `resolveRelationTarget(ctx, target)` (`src/recall.ts:541`) returns the printed path of a relation's other end, or null when the scope cannot see it. `relationLines(ctx, entry, derived?)` (`src/recall.ts:630`) returns one entry's printed `Related:` lines, capped at `RELATION_LINES_CAP`. `relatedRefsOf(results, relationContexts)` (`src/recall.ts:673`) returns the refs a run line records for them. `DerivedEdges` (`src/recall.ts:688`) maps rule paths to code pages and back. `computeDerivedRelations(contexts)` (`src/recall.ts:701`) derives those edges per scope from `paths:` globs; a glob matching code pages of two codebases gives no edge.



## remove.ts

- **Entry and validation:** `remove(type, names, options)` (`src/remove.ts:16-20`). An unsupported type logs an error, sets `process.exitCode = 1` and returns (`src/remove.ts:21-28`).
- **Writes:** the removal is made in the team repo's local checkout (`localConfig.repo.localPath`). Candidate directories are `${type}/`, `rules/` and `.codebuddy-plugin/`, filtered to those that exist at top level (`src/remove.ts:338-343`). A unique branch name comes from `unusedBranchName` (`src/remove.ts:330`). The commit message is `[teamai] Remove N <type>: <names> by <user>` (`src/remove.ts:336`). `pushRepoBranch` writes the branch (`src/remove.ts:345-350`).
- **Outcome:** with no changes, the command reports "No changes to push" (`src/remove.ts:352-353`). Otherwise `createPrWithFallback` opens a pull request (`src/remove.ts:358`). If no PR URL comes back and the provider opens PRs, `process.exitCode = 1`, because "a branch no one reviews does not deliver the removal" (`src/remove.ts:366-369`). The local checkout returns to the default branch through `checkoutMaster` (`src/remove.ts:372`).
- **Published names:** a bare name is resolved through `handler.publishedNameFor` before the lookup (`src/remove.ts:172`).
- **Invalid input and failures:** an unhandled MCP removal target throws `Unhandled MCP removal target` (`src/remove.ts:202`).
- **Callers:** `src/index.ts:424-425` (dynamic import and call).



## resource-namespaces.ts

- **Reads:** `teamai.yaml` in the team repo, raw, for `sharing.namespaceMerge` (`src/resource-namespaces.ts:170-172`). A missing or unreadable file, or any value other than `intersect`, keeps `union` (`src/resource-namespaces.ts:174-180`). The raw read avoids recursion through `loadTeamConfig` (`src/resource-namespaces.ts:163-166`).
- **Reads (roles):** `roles.yaml` is read for every member before any early return (`src/resource-namespaces.ts:201`). `RolesManifestNotFoundError` is the only error ignored (`src/resource-namespaces.ts:217`); any other error is rethrown.
- **Filters:** `usesMemberFilters` is true only when the config has no `stepRole` (`src/resource-namespaces.ts:46-48`).
- **Success:** `withStepRoleKnowledge` returns the member's namespaces with each knowledge-purpose type replaced by the step role's namespaces (`src/resource-namespaces.ts:64-70`); the other types stay the member's.
- **Invalid input and failures:** `withStepRoleKnowledge` throws when the team repo has no `manifest/roles.yaml` (`src/resource-namespaces.ts:55-57`), and when the manifest does not declare the step's role (`src/resource-namespaces.ts:59-61`). The comment states the reason: a copy recorded for a role "never falls back to the member's knowledge or to everything" (`src/resource-namespaces.ts:51-52`).
- **Return value:** `workflowNamespacesOf` returns `'legacy'` when nothing filters, the active workflow namespaces otherwise, and `[]` on any error (`src/resource-namespaces.ts:111-118`).
- **Types:** `NamespaceDeclarations` has `declares(axis, namespace)`, true when a role or project declares the namespace on that axis, and `manifestFree`, true when there is neither a roles nor a projects manifest (`src/resource-namespaces.ts:379-384`).
- **Namespace test:** `isNamespaceDir(type, dir, declarations)`, exported (`src/resource-namespaces.ts:391`), says whether `<type>/<dir>/` is a namespace. Scorers are one when there is no manifest at all or a role or project declares them; the nested types (docs, wiki, prompts) only when declared; every other type always (`src/resource-namespaces.ts:386-397`).
- **`STEP_ROLE_PURPOSE`** (`src/resource-namespaces.ts:34-38`, not exported): the purpose of each namespaced type for a step role. `knowledge` (knowledge, skills, agents, docs, wiki, learnings) is the group `withStepRoleKnowledge` replaces; `channel` (env, hooks, mcp, models) and `discovery` (workflows, prompts, scorers, benchmarks) are not replaced by it.
- **Workspaces:** `resolveResourceNamespaces` resolves each delivered member as its own scope, then combines them. A member that receives everything unfiltered makes the workspace receive everything (`src/resource-namespaces.ts:127-137`).
- **Callers:** `src/config.ts:301` (`workflowNamespacesOf`), `src/push.ts:2230` (`resolveResourceNamespaces`). Imports are at `src/config.ts:44` and `src/push.ts:29`.



## resource-relations.ts

- **Constants:** `RESOURCE_RELATIONS` is `MAPS_TO`, `REFERENCES`, `SUPERSEDES`, `CONFLICTS_WITH` (`src/resource-relations.ts:25`). `CODE_ONLY_RELATIONS` is `DEPENDS_ON`, `CONTAINS`, `IMPLEMENTS` (`src/resource-relations.ts:30`).
- **Parsing:** `RelationTargetsSchema` accepts a string or an array, and turns anything else into `null` through `.catch(null)` (`src/resource-relations.ts:41`).
- **Entry:** `parseRelatedBlock` reads a frontmatter `related` value for a rule, doc or learning (`src/resource-relations.ts:155-163`). A value that is not an object, or is an array, is reported as a structural problem (`src/resource-relations.ts:166`).
- **Callers:** `src/contribute.ts:7` imports `parseRelatedBlock`. `src/viz.ts:15` imports the `RelationResourceKind` type. `src/recall-log.ts:28` and `src/recall.ts:24` import types.
- **Exported types:** `RelationVia` (`src/resource-relations.ts:47`) is `'declared'` for a relation written in a `related:` block, and `'link'` for one that a Markdown link implies. `RelationSeverity` (`:56`) is `'fail'` or `'warn'`, the level a relation problem is reported at.
- **Paths:** `classifyTreePath` (`:95`) returns the resource kind of a team-tree path from its first matching prefix, or null. `normalizeTargetPath` (`:112`) turns backslashes into slashes and returns null for an absolute, drive-letter or `..`-escaping path, and for a path with no resource kind. For a rule, doc or teamwiki path that lacks `.md` it adds the suffix (`:121-123`); for a skill path it strips `/SKILL.md` (`:125-127`, so `skills/hai/deploy/SKILL.md` becomes `skills/hai/deploy`); for a learning path it strips `.md` (`:129`). `teamwikiCodebaseSlug` (`:133`) returns the codebase slug of a `teamwiki/evidence/code/<slug>/...` path, and null for any other path.
- **Links:** `relationsFromLinks` (`:259`) returns the `REFERENCES` relations (`via: 'link'`) that a document's local links imply. It keeps only targets under the team roots (`TEAM_ROOT_PREFIXES`, `:248`) and returns each target once (`:278-280`).
- **Declarations:** `DECLARABLE` (`src/resource-relations.ts:64`, not exported) holds, for each source kind (`rule`, `doc`, `learning`) and relation, the resource kinds it may point at. A declared target of another kind is reported and ignored (`:222-229`); the comment above it (`:58-63`) explains why a learning never `SUPERSEDES` a rule.



## review-branch.ts

- `materializeRef` (src/review-branch.ts:1868) skips an entry whose content cannot be read at the ref (src/review-branch.ts:1875-1877). What happens when the ref itself does not resolve was not traced.

- **Entry:** `reviewBranchCmd` (`src/review-branch.ts:1945`). It needs an initialized member config, or it sets `process.exitCode = 1` (`src/review-branch.ts:1947-1954`).
- **Branch resolution:** the branch is looked up locally, then as `origin/<branch>`. Not found sets `process.exitCode = 1` (`src/review-branch.ts:1957-1964`).
- **Reads:** the branch tree is materialized into a `mkdtemp` directory with prefix `teamai-review-` under `os.tmpdir()` (`src/review-branch.ts:1966`, `src/review-branch.ts:1868`). The directory is removed in `finally` (`src/review-branch.ts:1973`).
- **Checks:** `reviewBranchDir` loads the roles and projects manifests (`src/review-branch.ts:1785-1789`). The check names are the `FindingCheck` union (`src/review-branch.ts:85`): structure, naming, duplicates, format, relations, leaks, safety, workflows, scorers, sessions and models.
- **Place findings:** `placeFindings` (`src/review-branch.ts:441`, not exported) reads team hooks and MCP servers (`src/review-branch.ts:1800-1801`) at the root and in each namespace directory. A place that pull's reader cannot read is a `fail` in `format`, at that file or folder, worded as the reader's reason followed by a sentence that pull leaves the team's hooks (or MCP servers) as they are until it is fixed (`HOOK_PLACE_MESSAGES`, `MCP_PLACE_MESSAGES`, `src/review-branch.ts:472-480`). A folder pull skips is a `warn` in `naming`. One name defined by two sources in the same place is a `fail` in `duplicates` (`src/review-branch.ts:465`).
- **Output:** `--json` prints the review object. Otherwise `renderReview` prints it (`src/review-branch.ts:1976-1980`). `review.ok` false sets `process.exitCode = 1` (`src/review-branch.ts:1982`).
- **Callers:** `src/index.ts:2172-2173`.
- **Scan filter:** `isScannable` (`src/review-branch.ts:926-928`, not exported) refuses `null` content, content whose `.length` is over `MAX_SCANNED_FILE_BYTES` (512 * 1024, `src/review-branch.ts:851`), and content with a NUL character. Text that passes returns `true`, a type guard that narrows the content to `string`.



## review-cmd.ts

- **Entry:** `reviewCmd(opts)` (`src/review-cmd.ts:192`). It runs in `process.cwd()` (`src/review-cmd.ts:193`).
- **All-apply:** `--all-apply` applies each `codebase-section` item at or below `--max-risk` and lists the others as skipped (`src/review-cmd.ts:196-245`).
- **Invalid input:** `--max-risk` outside `high`, `medium` or `low` throws `--max-risk must be high, medium, or low` (`src/review-cmd.ts:197-199`).
- **Apply path:** the target file resolves against cwd unless absolute (`src/review-cmd.ts:153`). A missing `target.section` is refused first (`src/review-cmd.ts:149-150`), and a missing target file returns `target file not found` (`src/review-cmd.ts:155-156`). An empty `payload.content` is refused (`src/review-cmd.ts:162-163`). The file is rewritten with `patchManagedSection` (`src/review-cmd.ts:167`) and written unless `dryRun` (`src/review-cmd.ts:172`).
- **Reads:** the queue through `loadPendingReview` (`src/review-cmd.ts:202`).
- **Callers:** `src/index.ts:2178-2179` imports `reviewCmd` dynamically and calls it with the global options, the command options and the id argument (`src/review-cmd.ts:192`).
- **Language:** a Chinese comment at `src/review-cmd.ts:196` (AGENTS.md requires English in production code).



## review-store.ts

- **Path:** `.teamai/pending-review.jsonl` under cwd (`src/review-store.ts:51`), resolved by `getPendingReviewPath` (`src/review-store.ts:68-69`).
- **Id:** `computeReviewId(file, section, ts)` returns the first 12 hex characters of the SHA-1 of `file|section|ts`, with an empty string in place of an absent section (`src/review-store.ts:75-85`). `appendPendingReview` uses it unless the caller passes `id` (`src/review-store.ts:255`).
- **Reads:** `loadPendingReview` returns `[]` when the file is absent (`src/review-store.ts:176-178`). A file over `MAX_CONFIG_FILE_BYTES` (10 MB, `src/review-store.ts:61`) throws (`src/review-store.ts:182-183`). A line that is not valid JSON is logged at debug level and skipped, so the command does not stop and the user is not shown it (`src/review-store.ts:194-201`). Blank lines are skipped (`src/review-store.ts:189-192`). A line that parses as JSON but does not normalize into a pending item (`normalizeItem`, `src/review-store.ts:123`) is also logged at debug level and skipped (`src/review-store.ts:203-209`).
- **Writes:** `writePendingReview` rewrites the whole file atomically with `writeFileAtomic` (`src/review-store.ts:218-221`). `appendPendingReview` appends one line with `fs.appendFile` (`src/review-store.ts:269`).
- **Lock:** every write runs under `${filePath}.lock` with 100 attempts and 50 ms between them (`src/review-store.ts:226-227`). A lock that is never taken throws "Another teamai command is changing ..." (`src/review-store.ts:229`). `withReviewLock` (`src/review-store.ts:225-232`) takes this lock through `withFileLock` (`:227`).
- **Missing id:** `decidePendingReview(cwd, id, decide)` (`src/review-store.ts:274-291`) returns `undefined` and writes nothing when no stored item has that id. It returns before `decide` runs, inside the review lock. `applyReview` turns that `undefined` into `{ ok: false, reason: 'not found: id=...' }` (`src/review-cmd.ts:183-184`), and `removePendingReview` turns it into `false` (`src/review-store.ts:293-295`).
- **Callers:** `src/review-cmd.ts:24` (import), `src/iwiki-dual.ts:14` (import).
- **High-risk sections:** `HIGH_RISK_SECTIONS` (`src/review-store.ts:54-58`, not exported) holds the section names that `inferRisk` (`src/review-store.ts:93`) treats as high risk, in English and Chinese: architecture decisions and trade-offs, architecture, directory structure and module responsibilities, module dependencies, modules, dependencies, and external knowledge sources.
- **Language:** a Chinese doc comment at `src/review-store.ts:216`.



## role-assignments.ts

- **File:** `manifest/members.yaml`, exported as `ROLE_ASSIGNMENTS_FILE` (`src/role-assignments.ts:13`).
- **Source of truth:** for a git team repo, `membersAtFetchedTip` reads the file at the fetched default branch (`src/role-assignments.ts:168`, `src/role-assignments.ts:172-176`). The working tree is used only when there is no fetched default branch (`src/role-assignments.ts:177-179`). An HTTP source skips the git probe (`src/role-assignments.ts:166-168`).
- **Defaults and absence:** a team with no members file assigns no roles. Only absence may leave the local selection in charge (`src/role-assignments.ts:49-53`). Absence throws `RoleAssignmentsNotFoundError` when content is `null` (`src/role-assignments.ts:182`).
- **Failures:** an empty file throws `emptyManifestError` (`src/role-assignments.ts:176`). Invalid YAML throws `Invalid members manifest YAML` (`src/role-assignments.ts:190`). A non-object root throws `Invalid members manifest: expected an object` (`src/role-assignments.ts:64`).
- **Callers:** `src/init.ts:244` and `src/config.ts:40` (imports), `src/roles-cmd.ts:7` (import). Call sites are `src/init.ts:503` and `src/config.ts:169` for `resolveAssignedRoles`.



## roles-cmd.ts

- **Exports not described above:** `EffectiveRoles` (`src/roles-cmd.ts:163`), the `roles`, `primaryRole`, `additionalRoles` and `source` that `effectiveRoles` (`:180`) returns; `assignedRolesNotice` (`:197`), the notice that roles are assigned in the team repo and how to change them, used wherever a local role change is refused and in `roles list`; `rolesRemove` (`:419`), the `roles remove` command, which loads the roles manifest, refuses a role the member does not hold and refuses to remove the last role, then edits the manifest through `runManifestEdit`. A refusal logs an error, sets the exit code to 1 and writes no manifest (`src/roles-cmd.ts:447-452`).

- **Interactive creation.** `rolesInit` calls `initializeRoles` (`src/roles-cmd.ts:38`, defined at `:41`), which carries out the interactive creation. `rolesUpdate` (`src/roles-cmd.ts:482`) applies `--add-namespaces` and `--remove-namespaces`.
- **Entry:** `rolesInit` (`src/roles-cmd.ts:26`). A dry run on a non-self repo previews the manifest edit (`src/roles-cmd.ts:29-34`). A real run on a non-self repo pulls the latest first (`src/roles-cmd.ts:37`).
- **Writes:** the manifest is written through `saveRolesManifest` (`src/roles-cmd.ts:148`, and at `src/roles-cmd.ts:403`, `src/roles-cmd.ts:465`, `src/roles-cmd.ts:578`). Its path is `manifest/roles.yaml` under the edit repo (`src/roles-cmd.ts:45`).
- **Callers:** `effectiveRoles` is called only inside `roles-cmd.ts` (src/roles-cmd.ts:212, :278); no other module calls it.
- **Source of effective roles:** `effectiveRoles` takes the member's `LocalConfig`, with no scope argument. Its `source` is `roleAssignment.source` when set, otherwise `local` when a primary role exists, otherwise `none` (`src/roles-cmd.ts:180-186`). Its `roles` is the primary role and the additional roles without duplicates; `roles` and `additionalRoles` are empty when no primary role is set (`src/roles-cmd.ts:181-194`).
- **Scope selection:** `rolesSet` saves its selection through `saveScopeSelection` (`src/roles-cmd.ts:333`).
- **Callers:** `src/index.ts:450-451` (`rolesList`), `src/index.ts:459-460` (`rolesInit`), `src/index.ts:468-469` (`rolesList` with options).



## roles.ts
- `isRoleId(value)` tests the value against `ROLE_ID` (src/roles.ts:57-59).

- **Constants:** `ROLE_ID` is `^[A-Za-z0-9][A-Za-z0-9._-]*$` (`src/roles.ts:52`). `RoleIdSchema` rejects other ids (`src/roles.ts:54`).
- **Read:** `loadRolesManifest` reads `<repo>/manifest/roles.yaml` (`src/roles.ts:146`). Absence throws `RolesManifestNotFoundError` (`src/roles.ts:152-153`). Invalid YAML throws `Invalid roles manifest YAML` (`src/roles.ts:162`).
- **Validation:** `checkRolesManifest` throws on a non-object (`src/roles.ts:80`), an empty roles array (`src/roles.ts:86`), a role without `resources` (`src/roles.ts:98`), and a duplicate role id (`src/roles.ts:111`).
- **`activeRoleIds(localConfig)`** (`src/roles.ts:299-312`): `[]` when `roleUnresolved` is set; with no `primaryRole`, `[]` when `roleAssignment` is set and `null` (no role filter) when it is not; otherwise the unique list of `primaryRole` and `additionalRoles`.
- **Writes:** `saveRolesManifest` re-validates, then `ensureDir` and `writeFile` write `manifest/roles.yaml` (`src/roles.ts:218-225`).
- **Callers:** `src/push.ts:39`, `src/init.ts:243`, `src/projects.ts:10`, `src/roles-cmd.ts:5` (imports). `saveRolesManifest` is called at `src/roles-cmd.ts:148`.



## save-session.ts
- With `--push` on a read-only `http` source, the push is refused: the error is logged, then "The local log was still saved." is printed, and the exit code is 1 (src/save-session.ts:146-152).

- **Local log path:** `<teamai home>/session-logs/<month>.md` (`getSessionLogsDir`, src/types.ts:2102). The local log is always written (src/save-session.ts:83-90).

- **Reads:** dashboard events through `readEvents()` (`src/save-session.ts:56`). No events logs "nothing to save" and returns (`src/save-session.ts:58-61`).
- **Session id:** from `options.sessionId`, then the environment, then `mostRecentSessionId` (`src/save-session.ts:64-65`). No id sets `process.exitCode = 1` (`src/save-session.ts:67-69`). No summary for the id does the same (`src/save-session.ts:74-80`).
- **Writes (local):** `appendMonthlyLog` writes `<getSessionLogsDir()>/<month>.md`, with the redacted prompt line kept because the log stays on the machine (`src/save-session.ts:88`, `src/save-session.ts:92`). `pruneMonthlyLogs` runs afterwards and its errors are ignored (`src/save-session.ts:100`).
- **Writes (team, opt-in):** only with `--push`. A session that is not valuable is skipped unless `--force` (`src/save-session.ts:103-107`). A read-only HTTP source is refused through `assertNotReadOnly` (`src/save-session.ts:146`), after which the local log is still kept (`src/save-session.ts:149`). The commit is `[teamai] Session summary from <user> (<month>)` (`src/save-session.ts:156`). The file pushed is `sessions/<user>/<month>.md` (`src/save-session.ts:171`).
- **Callers:** `src/index.ts:1405-1406` (dynamic import and call).



## scope-selection.ts

- **Writes:** a project-scope selection with a `projectRoot` goes to `saveLocalConfigForScope` (`src/scope-selection.ts:16-17`). Any other scope goes to `saveLocalConfig` (`src/scope-selection.ts:19`).
- **Cache and state:** `lastPullRev` is set to `null` in the scope's state, so the next pull runs a full sync (`src/scope-selection.ts:23-25`). A failure there is ignored (`src/scope-selection.ts:26-27`).
- **Callers:** `src/projects-cmd.ts:156`, `src/roles-cmd.ts:333`. Imports at `src/projects-cmd.ts:4`, `src/roles-cmd.ts:4`, `src/dashboard/distribution.ts:14`.



## score-commands.ts

- **Entry:** `scoreCommand(options)` (`src/score-commands.ts:252`). With `--drain` and no other option set, it calls `drainHere` (`src/score-commands.ts:253-258`). Otherwise it calls `score(options)`, then starts a score (`startScore`), a try run (`startTry`), or writes the envelope (`src/score-commands.ts:261-266`).
- **Drain:** `drainHere` drains every scope the working directory reaches, in the mode `resolveRunMode(process.env)` gives (`src/score-commands.ts:243-246`). A failed drain sets `process.exitCode = 1` (`src/score-commands.ts:248`).
- **Callers:** `src/index.ts:1066-1067` (dynamic import and call).



## score-drain.ts
- `drainsUnattendedRun(config)` returns true when the unattended session policy is not `off`, or when scoring is available and its unattended policy is not `off`; it returns false otherwise, and logs a warning when scoring cannot judge the finished sessions (src/score-drain.ts:424-431).

- **Failed judgment:** a scorer that fails is recorded as a `FailedJudgment` with its scorers, subject and error code (src/score-drain.ts:39-40, :161-167). The drain does not retry it, and the message says a new judgment must be asked for by command (src/score-drain.ts:451). `hasFailed` then makes the drain's command exit 1 (src/score-drain.ts:473-474).

- **Entry:** `run(configs, { mode, clock })` drains each scope in order (`src/score-drain.ts:376-377`). It is exported as `Drain` with `print`, `hasFailed` and `drainsUnattendedRun` (`src/score-drain.ts:551`).
- **Unattended runs:** `finishUnattended` runs before the steps are read when the mode is `unattended` (`src/score-drain.ts:382`).
- **Publishing:** `publishRunRecords` (`src/score-drain.ts:326`) counts the queued run records of the scope, then calls `publishPendingRecords` (`src/workflow/records.ts:560`), which publishes the queued run records and benchmark records to teamai-reports. The queue is the scope's pending directory, read by `pendingRecords` (`src/workflow/records.ts:494`). It returns the runs published, or the runs left with a reason. `publishLabels` (`src/score-drain.ts:346`) does the same for pending labels. Drain keeps no score file of its own.
- **States:** a step is open while its status is `pending`, `waiting`, `leased` or `running` (`src/score-drain.ts:114`). A plan group's item is `open` or `ended` (`src/score-drain.ts:111-112`).
- **Callers:** `src/score-commands.ts:245` (`Drain.run`), `src/workflow-commands.ts:109` (`Drain.run` with `mode: 'unattended'`).



## score-verbs.ts

- **Export:** `ScoreVerbs` holds `plan`, `evidence`, `stage`, `label`, `write`, `publish`, `settle`, `subjects` and `report` (`src/score-verbs.ts:271`).
- **Entry:** `scoreVerbCommand(verb)` (`src/score-verbs.ts:292`) runs one verb with `env: process.env`, the current time and `cwd` (`src/score-verbs.ts:294-295`). Success writes `answer.output` as one JSON line to stdout (`src/score-verbs.ts:297-300`). Failure writes `{ error: { code, message } }` (`src/score-verbs.ts:303`).
- **Failures:** when the config cannot load, the verb is not run and the answer is `not_initialized` (`src/score-verbs.ts:287`, `src/score-verbs.ts:294`).
- **Callers:** `src/index.ts:1080-1081` (`plan`) and `src/index.ts:1090-1091` (`evidence`).



## script-commands.ts

- **Entry:** `scriptRun(eventName)` (`src/script-commands.ts:14`). An event that is not a team script event logs the valid list and sets `process.exitCode = 1` (`src/script-commands.ts:15-19`).
- **Config:** the local config comes from `detectProjectConfig(cwd)`, or `loadLocalConfig()` (`src/script-commands.ts:23`). No config sets exit code 1 (`src/script-commands.ts:25-29`).
- **Declared script:** `team.scripts[eventName].path` is read from the team config (`src/script-commands.ts:32-33`). No declaration sets exit code 1 (`src/script-commands.ts:35-37`).
- **Run:** a prompting script (`teamScriptPrompts`) in a session that is not interactive exits 1 (`src/script-commands.ts:42-44`). Otherwise `runTeamScript` runs the script, interactive only for a prompting script (`src/script-commands.ts:49-53`). A result that is not `ran` exits 1 and says why: `absent`, or otherwise a path that leaves the team repo (`src/script-commands.ts:55-61`). After `postInit`, `syncMcpAfterPostInit` runs (`src/script-commands.ts:66`).
- **Callers:** `src/index.ts:794-795`.



## secret-store.ts
- `storedEntryKind(entry)` returns the entry's `kind`, defaulting to `'secret'` (src/secret-store.ts:39-41).
- `getTeamSecretsPath(localConfig)` derives the path from the repo identity alone and does not read the team config (src/secret-store.ts:63-68).

- **Machine secrets file:** `getMachineSecretsPath()` is `<teamai home>/secrets/machine.json` (src/secret-store.ts:145-147), the values for every team on the machine.
- **Callers of `updateSecretStore`:** `env-commands.ts:173` and `:221`, besides the definition at `secret-store.ts:211`.

- **Paths:** a team's values are at `<teamai home>/secrets/teams/<sha256 of repo identity>.json` (`src/secret-store.ts:63-71`). The identity is the remote URL when the remote is a URL, otherwise the configured URL, otherwise the local path (`src/secret-store.ts:64-67`). The machine-wide values are at `<teamai home>/secrets/machine.json` (`src/secret-store.ts:145-146`).
- **Reads:** `readSecretStore` returns empty values when the file is absent (`src/secret-store.ts:163`). Other read errors return `ok: false` with a reason that names the path and not the content (`src/secret-store.ts:164-170`). Invalid JSON returns `ok: false` with a reason that names the path, not the content: `<path> is not valid JSON.`, then a line to fix the file or delete it and set the values again (`src/secret-store.ts:177-179`). A schema failure names the entry number (`src/secret-store.ts:185-191`).
- **Writes:** `writeSecretStore` writes atomically with mode `0600` (`src/secret-store.ts:196-197`).
- **Update lock:** `updateSecretStore(filePath, change)` (`src/secret-store.ts:211`) takes `${filePath}.lock`, retrying up to 100 times 50 ms apart. If the lock is never taken it returns `failed` with a message to run the command again, and writes nothing. Otherwise it reads the store, applies `change` (a `null` result means unchanged), writes with `writeSecretStore`, and releases the lock in a `finally`.
- **Env references:** `storedSecretValue` reads a `--from-env` reference from `process.env` on each call (`src/secret-store.ts:247`).
- **Callers:** `src/env-commands.ts:155` (`readSecretStore`), `src/env-commands.ts:307` (`getTeamSecretsPath`), `src/env-resolution.ts:19` (import).



## section-patcher.ts
- `joinSections` has no caller outside `section-patcher.ts`.

- **Hash:** `hashBody` (`src/section-patcher.ts:64`) gives each managed section its body hash.
- **Parse:** `splitToSections` (`src/section-patcher.ts:86`). `parseSections` throws `unclosed anchor: <slug>` when an open anchor has no close (`src/section-patcher.ts:223`).
- **Patch:** `patchManagedSection` matches an open anchor `managed-by: import --from-repo|--from-iwiki, section: <slug>` and its close anchor (`src/section-patcher.ts:305-311`). A missing open or close anchor throws `section not found: <slug>` (`src/section-patcher.ts:315-317`, `src/section-patcher.ts:325-327`). The anchor's trailing text is limited to 256 characters to prevent regex backtracking (`src/section-patcher.ts:304`).
- **Language:** a Chinese comment at `src/section-patcher.ts:303`.
- **Callers:** `src/review-cmd.ts:167` calls `patchManagedSection`. The import is at `src/review-cmd.ts:14`.
- **Types:** `SectionedMarkdown` (`src/section-patcher.ts:22`) is what `splitToSections` (`:86`) and `parseSections` (`:190`) return: the text before the first section (`prelude`) and the `sections`. `AnchorMerge` (`:28`) is what `mergeWithAnchors` returns: the merged file (`mergedMd`) and the slugs that changed, were kept, were added and were removed.
- **Merge:** `mergeWithAnchors` (`src/section-patcher.ts:374`) merges a fresh file into the one on disk by slug. With no old file, or no old anchors, every fresh section is added with the new `source` and `syncedAt`. Otherwise a section whose body hash matches keeps its old `source` and `syncedAt` (`:434-437`), a changed one takes the new values (`:438-442`), a new slug is added (`:443-447`), and an old slug missing from the fresh file is removed (`:450-455`). When nothing changed, added or removed, the old prelude stays, so `lastUpdated` does not move (`:457-462`). No production code calls it; `src/__tests__/section-merge.test.ts` does.



## self-improvement.ts

- **Constants:** `WORKFLOW` is `teamai-self-improvement` (`src/self-improvement.ts:30`). `SUITE` is `benchmarks/regressions` (`src/self-improvement.ts:33`). `BRANCH_PREFIX` is `teamai/self-improvement/` (`src/self-improvement.ts:36`). `TASK_FILE` matches `benchmarks/<...>/tasks/<name>.yaml` (`src/self-improvement.ts:139`).
- **Lock:** `coveringTasks` takes `SYNC_LOCK_FILENAME` under the scope's data home (`src/self-improvement.ts:168`). It returns `busy` when the lock is held (`src/self-improvement.ts:170`) and releases the lock in `finally` (`src/self-improvement.ts:174-175`).
- **Invalid input:** a suite outside `benchmarks/` returns `code: 'invalid_arguments'` (`src/self-improvement.ts:220`). The suite pattern is `SUITE_DIR` (`src/self-improvement.ts:158`).
- **Callers:** `src/digest-failures.ts:61` (`SelfImprovement.plan`), `src/dashboard/self-improvement.ts:168` and `src/dashboard/self-improvement.ts:211` (`TASK_FILE`, `branchOf`).



## session-analytics.ts
- `renderHourSparkline(byHour)` has one caller outside the file: `src/stats.ts:444`.
- `timeAnalytics(events)` with no events returns all-zero `byHour`, `peakHour: -1`, `nightOwlRatio: 0`, `activeMinutes: 0` and `totalEvents: 0` (src/session-analytics.ts:136-144).

- **Constant:** `ACTIVE_GAP_MS` is five minutes. Gaps shorter than this count as continuous active time (`src/session-analytics.ts:86`).
- **Functions:** `attributeByRepo` (`src/session-analytics.ts:32`), `timeAnalytics` (`src/session-analytics.ts:92`), which uses the machine's local timezone for hours, and `renderHourSparkline` (`src/session-analytics.ts:152`).
- **Repo attribution:** `attributeByRepo` assigns each session a repo key through `repoKeys`, so every worktree of a repo counts as that repo. Totals group by `repoLabel`, so directories that are not a repo share `no_repo` (`src/session-analytics.ts:26-31`, `:46-48`). The result is sorted by total tokens, then session count (`:67-69`).
- **Types:** `RepoStat` (`src/session-analytics.ts:17`) is one row of `attributeByRepo`'s result (`:32`), and `TimeAnalytics` (`:72`) is the result of `timeAnalytics`.
- **Callers:** `src/stats.ts:410` (`attributeByRepo`), `src/stats.ts:438` (`timeAnalytics`).



## session-collector.ts

- **Input:** dashboard events for one session. The file they come from is `~/.teamai/dashboard/events.jsonl` (doc comment, `src/session-collector.ts:6`).
- **Constants:** `FIRST_PROMPT_MAX_CHARS` is 160 (`src/session-collector.ts:64`). `SUBSTANTIAL_TOOL_COUNT` is 3 (`src/session-collector.ts:67`).
- **Valuable:** `isValuable` is true when the session has one or more interventions, or at least three distinct tools (`src/session-collector.ts:75-77`).
- **Result:** `collectSession` returns `null` when the id has no events (`src/session-collector.ts:86`). Otherwise it returns a `SessionSummary` object, not Markdown: tool-use counts per name, intervention counts from `aggregateSessionMetrics`, the first prompt redacted and cut to `FIRST_PROMPT_MAX_CHARS`, and `valuable` from `isValuable` (`src/session-collector.ts:109-152`). `renderSessionMarkdown` renders the Markdown (`src/session-collector.ts:175`).
- **Writes:** `appendMonthlyLog` writes `<dir>/<month>.md` atomically (`src/session-collector.ts:225-255`). It takes `<file>.lock` and retries for 5 seconds (`src/session-collector.ts:231-241`). A lock that is still busy throws `Cannot lock session log ...` (`src/session-collector.ts:237`). A block whose marker `<!-- teamai:session <id> -->` already exists is skipped and returns `null` (`src/session-collector.ts:229`, `src/session-collector.ts:252`).
- **Prune:** `pruneMonthlyLogs` removes monthly files older than `retentionDays`, default 90 (`src/session-collector.ts:268-271`). A directory that cannot be read returns an empty list (`src/session-collector.ts:276-278`), and an expired file whose unlink fails is skipped (`src/session-collector.ts:295-297`). Unlink calls are at `src/session-collector.ts:293`. On success it returns the basenames it removed (`src/session-collector.ts:301`).
- **Types:** `SessionSummary` (`src/session-collector.ts:34`) is one folded session, with fields such as `sessionId`, `project`, `startedAt`, `endedAt` and `toolCounts`, the invocation count per tool from tool_use events. `RenderOptions` (`src/session-collector.ts:165-172`) has one option, `includePrompt`: the redacted first-prompt line, off by default so a team-pushed summary holds counts and tools only. Local logs pass it on.
- **Month key:** `monthKey(summary)` (`src/session-collector.ts:208-210`) is the first seven characters of `endedAt`, the `YYYY-MM` that names the monthly log.
- **Callers:** `src/save-session.ts:74` (`collectSession`), `src/save-session.ts:92` (`appendMonthlyLog`), `src/session-collector.ts:152` (`isValuable`).



## session-outcomes.ts

- **Constant:** `GIT_TIMEOUT_MS` is 10 seconds (`src/session-outcomes.ts:31`). `SUMMARY_RECENT_LIMIT` is 20 (`src/session-outcomes.ts:365`).
- **Snapshot:** the baseline is `snapshotPathIn(dataHome, 'outcomes')` (`src/session-outcomes.ts:97-98`). That file is `reported-outcomes.json` under the scope's data home (`src/session-owners.ts:46-47`).
- **Baseline read:** `readBaseline` (`src/session-outcomes.ts:102-106`) parses the baseline file as a record of entries with `EntrySchema`. A content mismatch, or a file that cannot be read (`readJson` gives `null`, `src/utils/fs.ts:303`), returns `undefined`, and `fold` then starts from an empty baseline (`src/session-outcomes.ts:276-278`).
- **Types:** `OutcomeFold` (`src/session-outcomes.ts:70`) is what `fold` returns, with the counts to add and the finished sessions they count (`:348`). `FoldInput` (`:76`) is its input. `CountedSession` (`:368`) is a finished session with its `countedAt` time.
- **Export:** `SessionOutcomes` is `{ fold, markReported, summarize }` (`src/session-outcomes.ts:426`).
- **Callers:** `src/dashboard.ts:559` (`summarize`), `src/team-push.ts:1165` (`fold`), `src/team-push.ts:1336` (`markReported`).



## session-owners.ts

- **Machine file:** `<machine dashboard dir>/session-owners.jsonl`, one `{"sessionId", "dataHomeKey"}` object per line (`src/session-owners.ts:56`, `src/session-owners.ts:76-77`).
- **Snapshot names:** `interventions`, `prompt-tokens` and `daily-sessions` (`src/session-owners.ts:36`). Before #786 each was shared at `<machine dashboard dir>/reported-<name>.json` (`src/session-owners.ts:40-42`). Each scope now holds its own under its data home (`src/session-owners.ts:45-47`).
- **Reads:** the owners file is read with `readFileSafe` (`src/session-owners.ts:332`). `readSessionOwners` (`src/session-owners.ts:372`) returns a session-to-owner map. When the owners file is missing, a dry run returns the map built from the snapshots and writes nothing; a real read seeds the file from them with an exclusive create, and a failed seed is only logged (`src/session-owners.ts:388-398`).
- **Callers:** `src/session-outcomes.ts:20` (import), `src/team-push.ts:27` and `src/dashboard-scope.ts:13` (imports).



- `ReportedInterventions` (src/session-owners.ts:22) is the already-reported intervention counts (`interrupt`, `toolReject`, `correction`) per key: the basis for idempotency.
- `ReportedSegments` (src/session-owners.ts:25) holds a rollout's reported totals, keyed by a hash of its transcript path, so no path is stored.
- `ReportedPromptTokens` (src/session-owners.ts:33) is the already-reported prompt counts and token usage, the basis for idempotency.
- `REPORTED_SNAPSHOTS` (src/session-owners.ts:36) lists the snapshot names: `interventions`, `prompt-tokens` and `daily-sessions`.
- `ReportedSnapshotName` (src/session-owners.ts:38) is the union of those names.
- `reportedSize` (src/session-owners.ts:107) parses a snapshot entry's reported prompts and tokens, with zero for what the entry does not hold.
- `ScopeSnapshots` (src/session-owners.ts:116) is a scope's three snapshots, as its file holds them; with no data home, the shared ones.
- `readSnapshotsIn(dataHome)` (src/session-owners.ts:122) reads a scope's three snapshots from its data home.
- `interventionsEntry` (src/session-owners.ts:139) parses an intervention entry read from a file, with zero for what it does not hold.
- `promptTokensEntry` (src/session-owners.ts:156) parses a prompt-token entry read from a file, with zero for what it does not hold.
- `showsReported(own, shared, id)` (src/session-owners.ts:175) says whether a scope's snapshots show a session as reported. Shared snapshots copied into a scope show nothing.
- `OwnerCredit` (src/session-owners.ts:188) is what several scopes reported for one session, credited to its owner, as numbers only.
- `SessionOwnerState` (src/session-owners.ts:377) is one read of owners and credits, including the in-memory seed used for a preview.
- `reportedBeyondShared(...)` (src/session-owners.ts:424) returns the IDs of a scope's snapshots that show it reported them (see `showsReported`).
- `creditedPrompts(credit, transcripts)` (src/session-owners.ts:461) returns the credit's prompt count, or undefined when the credit mixes no such parts or no transcript places them. Its one caller is `src/team-push.ts:752`, which falls back to `credit.promptTokens.prompts` when it is undefined.

## session-share.ts

- **Contract:** the inputs teamai proposes are `session`, `source`, `publish`, `scorers` and `demand` (`src/session-share.ts:156-162`). The `demand` value `named` makes every named scorer judge the session (`src/session-share.ts:38`).
- **Export:** `SessionShare` is `{ offer, reminderOffer, proposals }` (`src/session-share.ts:189`).
- **No agent session:** with no `session` or no `tool` in the caller, `proposals` (`src/session-share.ts:171-187`) gives a `why` only for the matched `session` and `source` inputs, the text `No agent session found: give the session and its tool.` (`:164`, `:180-182`). Any other matched input gets nothing, and when no input matches it returns `{}` (`:178`).
- **Callers:** `src/workflow-offers.ts:26` (`SessionShare.proposals`), `src/hook-handlers.ts:720` (`reminderOffer`), `src/contribute-check.ts:888` (`reminderOffer`).



## session-to-task.ts

- **Contract:** the inputs are `session`, `source`, `suite`, `start`, `solution`, `team_session` and `author` (`src/session-to-task.ts:24`).
- **Export:** `SessionToTask` is `{ proposals }` (`src/session-to-task.ts:169`).
- **Solution proposal:** `solutionProposal` (`src/session-to-task.ts:56`) proposes HEAD as the solution commit. With `head` null (no commit checked out) it gives no value and asks for the commit (`src/session-to-task.ts:59`). It also gives no value when there is no starting commit, when tracked files are modified, or when HEAD is still the starting commit (`src/session-to-task.ts:56-68`).
- **Callers:** `src/workflow-offers.ts:35`.



## session-trends.ts

- **Exports not described above:** `addRequestDaily` (`src/session-trends.ts:140`), which sums two maps of request costs per day, taking `a`'s price version where both hold a day; `DailySessionSplit` (`:236`), the `taken` and `left` parts of one snapshot, from `takeDailySession` (`:248`); `DailyStatsDelta` (`:300`), the `delta` and `nextReported` that `computeDailyStatsDelta` (`:306`) returns; `mergeDailyStats` (`:357`), which merges a delta into the existing per-day stats; `TrendPeriod` (`:382`), one seven-day period's session count, averages and rates; `TrendWindow` (`:393`), the `current` and `previous` periods from `summarizeTrendWindow` (`:422`); `SessionCostPeriod` (`:443`), a period's average session cost and count of priced sessions; `SessionCostWindow` (`:449`), the `current` and `previous` cost periods from `summarizeSessionCosts` (`:458`).

- `aggregateDailySessions` folds events, not snapshots. It writes a snapshot only for a session that has a Stop event and metrics (src/session-trends.ts:77-82). Its `date` is the first Stop day, its duration sums the gaps between events up to the idle timeout (:84-90), and `succeeded` is 1 only with no error, interruption or correction (:92, :99, :104). It does not validate event fields. A malformed snapshot is rejected where it is parsed, by the schemas (`SnapshotCountSchema`, `parseRequestDaily`).

- **Types:** `DailySessionSnapshot` (`src/session-trends.ts:11`) and `ReportedDailySessions` (`src/session-trends.ts:30`).
- **Fold:** `aggregateDailySessions` folds events into one cumulative snapshot per session (`src/session-trends.ts:62-63`).
- **Tolerant reads:** `SnapshotCountSchema` is `z.number().catch(0)`, so a count that is not a number reads as 0 (`src/session-trends.ts:119-120`).
- **Strict parse:** `parseRequestDaily` is `RequestDailySchema.parse` and throws on invalid input (`src/session-trends.ts:137`).
- **Callers:** `src/stats.ts:190` and `src/dashboard.ts:572` (`aggregateDailySessions`), `src/team-push.ts:1121`.
- **Latest request costs:** `latestRequestDaily` (`src/session-trends.ts:46-60`) takes the newest event that carries request metrics. A Codex session instead sums its rollout segments (`:95-97`).
- **Old snapshots:** `parseDailySnapshot` (`src/session-trends.ts:197`) returns `undefined` for an entry that fails its schema. A snapshot from before per-day costs has its session fields read as the costs of its date (`:173-180`).
- **Delta:** `computeDailyStatsDelta` (`src/session-trends.ts:306`) counts a session not yet reported once, on its first Stop day. `succeeded` is a signed difference, so a later failure can take back an earlier success. Prompts, duration and corrections add only positive differences (`:326-329`). Cache tokens go to the session's day and request costs to each request's own day (`:337-348`).
- **Split:** `takeDailySession(run, left)` (`src/session-trends.ts:248`) gives one run its share of a snapshot. Each counter is the smaller of the run's own value and what is left, and never below 0. The success and correction flags are copied, not split (`:244-246`, `:288`).
- **Windows:** `summarizeTrendWindow` (`src/session-trends.ts:422`) takes the seven UTC days ending today as current and the seven before as previous. Other days are ignored (`:426-437`). `summarizeSessionCosts` (`:458`) uses the same two windows, counts each session by its first Stop day, and skips sessions with no priced requests (`:459-472`).



## shared-instruction-source.ts

- **Directories:** `claudemd` and `agentsmd` (`src/shared-instruction-source.ts:17`). `agentsmd` is preferred and wins a name conflict (`src/shared-instruction-source.ts:21-26`).
- **Reads:** `existingSharedInstructionDirs` reads each directory with `readdir` (`src/shared-instruction-source.ts:38-42`). Only ENOENT means the directory is absent. Any other error is thrown, so pull reports the broken repo (`src/shared-instruction-source.ts:32-36`).
- **Return and order:** the names of the directories that exist (`SharedInstructionSourceDir[]`), the preferred directory first (`src/shared-instruction-source.ts:55`, `:63`).
- **Callers:** `src/doctor-delivery.ts:2945`, `src/resources/desired.ts:836`. The internal call is at `src/shared-instruction-source.ts:80`.
- `shadowedSharedInstructionFiles(repoPath)` lists a file that exists in more than one shared directory: `deliveredFrom` is the preferred directory and `shadowedIn` the others (src/shared-instruction-source.ts:77-89). It returns `[]` when fewer than two directories exist. `doctor-delivery.ts:2935` is its only caller.



## skill-cmd.ts

- **Not found:** with no team, a name the installed CLI does not serve logs `Skill "<name>" not found among the skills the installed CLI serves.` and exits 1 (src/skill-cmd.ts:70-76). With a team, a name found in neither the team repo nor an installed agent logs `Skill "<name>" not found in team repo or any installed agent.` and exits 1 (src/skill-cmd.ts:108-112).

- **Source of the listing:** the built-in catalog comes from `skillCatalog` (src/skill-content.ts:634). The team and installed skills come from `list('skills')` in `status.js`, called with `source: 'all'` (src/skill-cmd.ts:183-184), and only when the team config loads.

- **Entry:** `skillShow(name, options)` loads the team state in dry-run mode, so the read never persists a migration (`src/skill-cmd.ts:52-57`). It resolves the skill with `resolveServableSkill` (`src/skill-cmd.ts:57`). A non-team scope takes a different branch (`src/skill-cmd.ts:59`).
- **Entry:** `skillList(options)` with `options.json` prints JSON (`src/skill-cmd.ts:165`, `src/skill-cmd.ts:172`).
- **Constant:** `DESCRIPTION_MAX` is 160 characters (`src/skill-cmd.ts:28`).
- **Callers:** `src/index.ts:316-317` and `src/index.ts:326-327` (`skillList`), `src/index.ts:357-358` (`skillShow`).



## skill-command.ts

- `SkillCommandType` is the union of the command types in the skill contract: `install_skill`, `uninstall_skill` and `update_skill` (`src/skill-command.ts:23`).
- **Dispatch (`executeSkillCommand`, `src/skill-command.ts:248`):** it asserts the slug, then switches on the command type. `install_skill` and `update_skill` share one case: they need a `download_url` (otherwise they throw), download the zip (`downloadZip`, `src/skill-command.ts:70`) and install it (`installSkillZip`). `uninstall_skill` is described under Uninstall below.
- **Input:** an install or update carries a skill package as a zip from the sync endpoint, with a `download_url`. An uninstall carries only `skill_slug`.
- **Host allowlist:** `assertAllowedDownloadHost` (`src/skill-command.ts:49-64`) checks each `download_url` against `TEAMAI_SKILL_DOWNLOAD_HOSTS`, a comma-separated list read from `process.env` (`src/skill-command.ts:41-47`). Empty or unset means every host is allowed, and no URL is parsed or checked (`src/skill-command.ts:40`, `src/skill-command.ts:44`, `src/skill-command.ts:52`). With a list set, an unparsable URL throws `Invalid download_url` (`src/skill-command.ts:57-58`), and a host outside the list throws `download_url host "<host>" is not in TEAMAI_SKILL_DOWNLOAD_HOSTS allowlist` (`src/skill-command.ts:61-62`). An allowed URL returns nothing (`void`, `src/skill-command.ts:49`).
- **Limits and failures:** `MAX_ZIP_BYTES` is 52,428,800 bytes, which is 50 MiB (`src/skill-command.ts:38`); `downloadZip` checks it (`src/skill-command.ts:93-94`). A download with a non-OK HTTP status throws `download failed: HTTP <status>` (`src/skill-command.ts:88`). A larger body throws `skill package too large` (`src/skill-command.ts:93-94`). An unzip failure throws `failed to unzip skill package` (`src/skill-command.ts:182-184`). A zip with no `SKILL.md` under the root or a top-level directory throws `skill package missing <slug>/SKILL.md` (`src/skill-command.ts:187-190`). That check runs before anything in the target skills directory changes: the zip is read in memory, and `remove(destRoot)` (`src/skill-command.ts:195`) and `ensureDir` (`src/skill-command.ts:202`) run after it.
- **Writes:** each file is written with `writeFile` (`src/skill-command.ts:215`). The slug map is `_slug-map.json` in the target skills directory (`src/skill-command.ts:136-137`).
- **Install (`installSkillZip`, `src/skill-command.ts:172`):** the entries under the prefix that `resolveSkillPrefix` finds (`src/skill-command.ts:187`) are written to `<slug>/`, after the prior install of `<slug>` and of any directory the slug map gives it is removed (`src/skill-command.ts:193-200`). A path that escapes the install root throws (`src/skill-command.ts:213`). The directory is renamed to the SKILL.md `name:` when that name passes the safety check, and stays `<slug>` when it does not (`src/skill-command.ts:218-231`). The slug map then records the directory (`src/skill-command.ts:235`), and the call returns its name (`src/skill-command.ts:237`).
- **Uninstall:** `uninstall_skill` removes `<slug>/` from the target skills directory. When that directory is missing, it removes the directory the slug map gives for the slug, if the map names one that differs from the slug and that directory exists (`src/skill-command.ts:266-283`). Then it removes the slug's map entry, which writes nothing when the map has none (`src/skill-command.ts:284`, `src/skill-command.ts:153`). A missing directory with no map entry is success: nothing is removed, nothing throws, and the call only logs at debug level (`src/skill-command.ts:285-287`; `src/skill-command.ts:244`).
- **Callers:** none in production code. A repository-wide search for `executeSkillCommand` finds only its definition (`src/skill-command.ts:248`) and the test that imports it (`src/__tests__/skill-command.test.ts:6`). `local-agent.ts` has its own `skill_slug` field (`src/local-agent.ts:305`) and does not import this module. The module is reached from no CLI path that the repository shows.



## skill-content.ts

- **Constants:** `SKILL_DIR_PLACEHOLDER` is `{SKILL_DIR}` (`src/skill-content.ts:30`). `SUPPLEMENTARY_DIRS` is `references` and `templates` (`src/skill-content.ts:33`). `SKILL_MD` is `SKILL.md` (`src/skill-content.ts:35`). `RECALL_DEPENDENT_SKILLS` is the set `share`, which the recall setting gates (`src/skill-content.ts:65`).
- **Packaged roots:** `packagedSkillRoots()` returns `<package root>/skills` as `deployRoot` and `<package root>/skill-data` as `dataRoot` (`src/skill-content.ts:248-254`). A missing directory is read as an empty list (`src/skill-content.ts:260-264`).
- **Functions:** `detectTeam` (`src/skill-content.ts:101`), `shareGate` (`src/skill-content.ts:153`), `listServableSkills` (`src/skill-content.ts:281`), `resolveServableSkill` (`src/skill-content.ts:332`).
- **Callers:** imports at `src/skill-owned-files.ts:11`, `src/builtin-skills.ts:14`, `src/skill-cmd.ts:25`, `src/workflow/drivers/skill/turn.ts:3` and `src/workflow/discovery/workflow-skills.ts:15`.



## skill-directory.ts

- `describeSkillDirectoryBlock(block)` (src/skill-directory.ts:79-93) gives the reason for each block kind: `not-directory`, `outside-base`, `members-link` (the member's own link), `broken-link`, `link-outside-base`, and `link-to-other-repository`.
- `describeSkippedSkillDirectory(skillName, tool, block)` (src/skill-directory.ts:67-77) composes the warning a skipped skill shows, `Skipped <skill> (<tool>): <reason>. <next>`. The next step follows the block kind: `members-link` says to remove the link, `not-directory` says to move the file aside and run `teamai pull` again, and every other kind says to point the skill directory inside the same repository.

- **Decision:** `findSkillDirectoryBlock(baseDir, target, { keepSkillLink })` returns `null` when delivery may write `target`, or a block reason (`src/skill-directory.ts:21-25`, doc at `src/skill-directory.ts:19`).
- **Reasons:** `outside-base` when the target leaves the base (`src/skill-directory.ts:28`). It walks each segment with `lstat`; `ENOENT` ends the walk, other errors are rethrown (`src/skill-directory.ts:33`). `not-directory` for a file on the path (`src/skill-directory.ts:39`). `members-link` for a leaf link, unless `keepSkillLink` (`src/skill-directory.ts:44`). `broken-link` when the link does not resolve (`src/skill-directory.ts:47`). `link-outside-base` when the resolved path leaves the base (`src/skill-directory.ts:51`). `link-to-other-repository` when the link points into another git repository (`src/skill-directory.ts:55`).
- **Platform:** the file has no platform check (no `win32` and no `process.platform`); it uses `path.sep`, which differs by OS. A Windows junction counts as a link only if `lstat` reports it as a symbolic link, which this code does not settle. Such a link is then blocked as `link-outside-base` only when its resolved path leaves the base.
- **Wrapper:** `allowsSkillDirectory` is `findSkillDirectoryBlock(...) === null` (`src/skill-directory.ts:62-63`).
- **Callers:** `describeSkillDirectoryBlock` is called by uninstall (src/uninstall.ts:824). `src/uninstall.ts:89`, `src/skill-owned-files.ts:15`, `src/doctor-delivery.ts:39` (imports).



## skill-health.ts

- **Callers of `scoreToStars`:** `calculateTeamHealth` only, in the same module (src/skill-health.ts:87).
- **Team aggregation:** `calculateTeamHealth` (src/skill-health.ts:50) totals each skill across all users' stats. Each result gives the skill, its score, stars, total count and number of contributors.

- **Skill score:** `calculateSkillHealth(totalCount, lastUsedDate, maxCount)` returns 0 to 100 (`src/skill-health.ts:21-36`). Usage is up to 60 points, linear to the max count (`src/skill-health.ts:28-29`). Freshness is up to 40 points and reaches 0 at 30 days (`src/skill-health.ts:31-33`). A zero `totalCount` or `maxCount` returns 0 before either part is added (`src/skill-health.ts:26`).
- **Stars:** `scoreToStars` converts a score to five stars (`src/skill-health.ts:41-42`).
- **Team score:** `calculateTeamHealth` (`src/skill-health.ts:50`), whose only production caller is `generateDigest` (`src/digest.ts:523`).
- **Callers:** `src/digest.ts:7` (import).



## skill-owned-files.ts

- **Ownership source:** `PACKAGED_SKILL_DIGESTS` maps each skill's file path to the sha256 digests of every version the CLI shipped (`src/skill-owned-files.ts:23-25`, `src/skill-owned-files.ts:35-40`). For a built-in skill, the packaged `SKILL.md` stub is also owned (`src/skill-owned-files.ts:42-43`).
- **Digest:** `packagedSkillDigest(content)` (`src/skill-owned-files.ts:23-25`) is the sha256 hex of the file's bytes, frontmatter included (`:18-22`).
- **Check:** `isOwnedFile` matches a file by path and digest (`src/skill-owned-files.ts:56`).
- **Removal:** `removeOwnedFiles(dir, owned, baseDir)` removes only files whose digest is owned (`src/skill-owned-files.ts:183`). The removal call is `remove(file)` (`src/skill-owned-files.ts:268`).
- **Callers:** `src/uninstall.ts:82`, `src/builtin-skills.ts:17`, `src/doctor-delivery.ts:38`, `src/resources/skills.ts:16` (imports).



## skill-recommend.ts

- **Inputs:** the header lists `usage.jsonl` and `known-skills.json` as the user's history (`src/skill-recommend.ts:12-14`). The module itself opens no file: `getRecommendations` reads the member's known skills through `readKnownSkills()` (`src/skill-recommend.ts:56`, `src/usage-tracker.ts:369`), which merges `usage.jsonl` and `known-skills.json`. `getRecommendations` takes `teamStats` and the delivered skill names as arguments (`src/skill-recommend.ts:50-53`), and returns `[]` when `teamStats` is empty (`src/skill-recommend.ts:55`).
- **Logic:** `getTeamSkillPopularity` counts distinct users per skill and sorts by count (`src/skill-recommend.ts:20-44`).
- **Selection:** a skill is kept only when pull delivers it to this scope, the user has not used it (known skills), and at least 30% of the team uses it. The list is capped at five, most used first (`src/skill-recommend.ts:61-68`, `:77`).
- **Display:** `displayRecommendations` (`src/skill-recommend.ts:83`) prints nothing for an empty list. Otherwise it prints a blank line, the header `💡 Recommended skills (popular with your team):`, and one line per recommendation with the skill and its reason (`src/skill-recommend.ts:83-94`).
- **Callers:** `src/pull.ts:3311` imports the module in Step 6, and `src/pull.ts:3332` calls `getRecommendations(teamStats, desiredSkillNames)` when the team has stats (`src/pull.ts:3331-3333`).



## skill-use.ts

- **Exports:** `SkillCandidate` (`src/skill-use.ts:56`) is one skill a hook event may show, with an optional file; `DeliveredSkillInfo` (`:348`) is the type of `DeliveredSkillInfoSchema` (`:342`).

- **State path:** each candidate claims its session and turn slot in `~/.teamai/sessions/<sid>-skills.json`. Only the first claim is recorded (`src/skill-use.ts:14-16`).
- **Claims:** `claimSessionId(stdin)` returns the derived session id, or undefined when that id starts with `pid-`, a fallback that changes between hook runs (`src/skill-use.ts:515-519`). `claimTurnSlots` returns the skills without a claim when the id is undefined, so no claims file is read or written (`src/skill-use.ts:545-547`).
- **Entry:** `skillCandidates(event, tool)` (`src/skill-use.ts:331-334`). It reads the prompt with `TextFieldSchema.parse(event.prompt)`, and uses the prompt path when there is one, the tool call path otherwise (`src/skill-use.ts:332-334`).
- **Schema:** `DeliveredSkillInfoSchema` (`src/skill-use.ts:342`) holds what a session records of a delivered team skill.
- **Constants:** `RETIRED_SKILL_HOOK_KEY` is `Hook dispatch post-tool-use Skill` (`src/skill-use.ts:59`). `LEGACY_PLUGIN_SKILL_CALL` maps `opencode` to `Skill` (`src/skill-use.ts:65`).
- **Callers:** `src/session-flow/captures.ts:16`, `src/session-flow/session-work.ts:26`, `src/scorers/skill-evidence.ts:6`, `src/workflow/steps/prompt.ts:19` (imports).
- **`creditToolCall(stdin, tool, config)`** (`src/skill-use.ts:608`) returns the names of the skills it credits for one tool call, and nothing when tool-call tracking is disabled. Its callers are `src/hook-handlers.ts:595-597` (the hook handler, which credits each returned name) and `src/usage-tracker.ts:430` and `:470` (dynamic imports).
- **Claims lock:** the claims file is written under `withFileLock` on `<file>.lock`, with `CLAIMS_LOCK_WAIT` of 20 attempts 50 ms apart (src/skill-use.ts:540-551), so the wait is about 1 s of sleeps. If the lock stays held, the skills are recorded without the once-per-turn check (src/skill-use.ts:583-586), and the tool-call usage is still recorded (`record` runs in `creditToolCall`, src/skill-use.ts:613). A live holder's start is read through `ps` outside Linux, which is capped at 5 s (`packages/shared/src/process-group.ts:19`, `:63`).



## source.ts

- **Bound projects on removal:** `sourceRemoveLocked` does not check whether any project is bound to the source. The comment at src/source.ts:680 notes that other projects may still use the source's shared clone and manifests.
- **Callers of `listInstallationRecords`:** `uninstall.ts:1094`, in `sourceRecordsFor`.

- **Source cache:** each source is cloned under `~/.teamai/sources/<name>` (`src/source.ts:100`). The per-source cache directory is `getSourceRepoCacheDir` (`src/source.ts:119`).
- **Lock:** `withSourceLock` takes `~/.teamai/.source-lifecycle-lock` (`src/source.ts:59`, `src/source.ts:62-66`). When it cannot be acquired it throws `Could not acquire the shared source lock`.
- **Install records:** `getSourceManifestPath` is `installations/<sha256 id>.json` under the source directory (`src/source.ts:149-155`). `listInstallationRecords` reads those (`src/source.ts:132-136`). The manifest is written with `writeJson`, including `installedHomes` (`src/source.ts:352-354`).
- **Pull TTL:** `last-pull.json` in the cache directory stores `lastPull` (`src/source.ts:362`, `src/source.ts:371-373`). A missing or non-finite time counts as due (`src/source.ts:364-367`).
- **Failures:** a source ownership record that cannot be read or parsed throws (`src/source.ts:282`, `src/source.ts:290`, `src/source.ts:295`). A missing one (ENOENT) reads as `null` (`readSourceManifest`, `src/source.ts:281`). A detached team clone refuses `source add` and `remove` (`src/source.ts:76`).
- **Other exports:** `pullSources` (`src/source.ts:905`), `sourceBrowse` (`:822`), `sourceSyncWarnings` (`:1387`), `deriveSourceName` (`:1412`), `getSourcePathOwners` (`:1623`), `getSourceSkillOrigins` (`:1908`) and `getSourcePushQuarantineNames` (`:1926`).
- **Callers:** `src/index.ts:686-687` runs `sourceAdd`, and `src/index.ts:695-696` runs `sourceRemove`, each through a dynamic import of `source.js`. `sourceAdd` is at `src/source.ts:454-458`.



## stats.ts

- **Reads:** the member's stats file `<statsRoot>/stats/<username>.yaml` through `readFileSafe` (`src/stats.ts:73-74`). `statsRoot` is the team repo checkout, or the reports worktree (`src/stats.ts:63-68`).
- **Constant:** `RECALL_SESSIONS_SHOWN` is 10 (`src/stats.ts:238`).
- **Entry:** `showStats` (`src/stats.ts:253`). `aggregateUsage` folds usage events into skill stats (`src/stats.ts:24`).
- **Options:** `ShowStatsOptions` (`src/stats.ts:240`) is the options object of `showStats`; it includes `byRepo`, `byTime` and `dryRun` (`:242-246`).
- **Callers:** `src/team-push.ts:7` imports `aggregateUsage`, and `src/team-push.ts:1212` calls it when a push has usage events. `showStats` calls it at `src/stats.ts:260`, and `src/index.ts:1380-1387` is the `stats` command that runs `showStats`.



## status.ts

- **Entry:** `status(options)` (`src/status.ts:56`). `--all` runs `statusAll` (`src/status.ts:57-59`). Otherwise it auto-detects the scope with `dryRun` forced on, so the read never migrates a config (`src/status.ts:63-67`).
- **Reads:** `config.yaml` under a partition directory through `readFileSafe` (`src/status.ts:271`). The `projectRoot` in it is a display fallback only (`src/status.ts:232`).
- **Constants:** `SUITE_FILES` holds the benchmark suite marker files (`src/status.ts:42`).
- **Callers:** `src/index.ts:294` (`status`), `src/index.ts:307` (`list`).



## tags.ts

- **Reads:** `tags.yaml` in the team repo (`src/tags.ts:63`, `src/tags.ts:231`, `src/tags.ts:283`). A file that exists but does not parse is reported, and the command exits 1 (`src/tags.ts:63-66`). A missing file says "Tags are not configured yet" (`src/tags.ts:70`).
- **Unreadable file:** `loadTagsConfig` returns null for any read error, because `readFileSafe` folds every read error into null (`src/utils/tags.ts:46-51`, `src/utils/fs.ts:196-204`). So a `tags.yaml` that exists but cannot be read takes the same branch as one that does not parse: `tagsList` reports `could not be read` and exits 1 (`src/tags.ts:60-68`). Only a missing file gives `Tags are not configured yet`, with exit 0.
- **Remove:** `tagsRemove` (`src/tags.ts:264`) refuses an empty tag list (`:270-275`), removes the named tags from the entry under `skills` or `rules` (`:293-303`), and deletes the entry when no tags remain (`:311-312`). It logs and returns without saving when the entry has no tags (`:296-300`) or none of the named tags is on it (`:305-308`). Under `--dry-run` it only logs (`:317-321`); otherwise it saves the file (`:323`).
- **Failures:** `tagsAdd` leaves the file unchanged when it cannot be read (`src/tags.ts:231-232`). `tagsRemove` removes nothing in that case (`src/tags.ts:283-287`).
- **Callers:** `src/index.ts:594-595`, `src/index.ts:602-603` (`tagsList`), `src/index.ts:611-612` (`tagsSubscribe`). Imports from `src/skill-cmd.ts:6` and `src/resources/desired.ts:22`.



## team-push.ts

- **Callers of `interventionCounts`:** `src/stats.ts:193`. Inside `team-push.ts` it is also called at :265, :793, :931 and :1120.

- **Reads and writes:** the scope's reported snapshots, one per name (`interventions`, `prompt-tokens`, `daily-sessions`) (`src/team-push.ts:200-202`). A missing scope snapshot is seeded from the shared machine snapshot (`src/team-push.ts:207-223`). The seed is written with `writeJson` unless `persist` is false (`src/team-push.ts:241-244`).
- **Idempotency:** the reported snapshot makes reporting idempotent: a re-run of pull does not count events twice (`src/team-push.ts:181`).
- **Intervention delta:** `interventionCounts` (`src/team-push.ts:281`) maps each session to its interrupt, tool-reject and correction counts. `computeInterventionDelta` (`src/team-push.ts:359`) compares them with the reported snapshot: a session missing from the snapshot counts as a new session, and each counter adds only its increase above the reported value. It returns the delta and the snapshot to store next (`nextReported`).
- **Entries:** `mergeStats` (`src/team-push.ts:98`) merges counts cumulatively and takes the later `lastUsed` (`src/team-push.ts:96`). `readReportedInterventions` (`src/team-push.ts:263`) and `readReportedPromptTokens` (`src/team-push.ts:407`) read the snapshots.
- **Skill catalog:** `teamSharedSkillNames(repoRoot)` (`src/team-push.ts:147`) lists the skills of the team repo's default-branch checkout. The reports branch is an orphan that never carries `skills/`, so the catalog is never read from the worktree (#1055).
- **Skill filter for stats:** `mergeStatsWithinTeamSkills(existing, username, newEvents, teamSkills)` (`src/team-push.ts:165-172`) keeps only the new events whose skill name is in `teamSkills`, then merges them with `mergeStats`. A name published before the filter existed stays (`src/team-push.ts:158-163`), and an empty catalog blocks only new additions.
- **Merging deltas:** `mergeInterventionStats` (`src/team-push.ts:380`) and `mergePromptTokenStats` (`:676`) add a delta onto the user's existing totals.
- **Dropped Codex rollouts:** `DroppedRollout` (`src/team-push.ts:469`) is one reported rollout that compaction has since dropped: its key and the totals it was reported with. `droppedRollouts` (`:489`) keeps the dropped rollouts of each transcript-scoped session as one prior rollout, so a later rollout is compared against them; without `writtenAt` every rollout in the log counts as covered.
- **Deltas:** `computePromptTokenDelta` (`:584`) returns the positive change since each session was last reported, idempotent and never negative. `withDroppedRollouts` (`:633`) adds each session's dropped rollouts to the intervention counts and daily snapshots a report compares.
- **Time reads:** `metricsAsOf(events, at)` (`:872`) returns the metrics of the events up to `at`, or undefined without it. `snapshotWrittenAt(config)` (`:881`) returns when the scope's prompt-token snapshot was written: its own file's time, else the shared file's; with its own file, the earlier of that and the team stats file.
- **Reported baselines:** `reportedBaselines` (`:902`) gives a scope's reported snapshots as its report and `teamai stats` compare them. It adopts the bare `pid-` entries and credits a session an earlier release split across scopes with every part; with `persist`, changes are written at once.
- **Bare entries:** `TakeReported<T>` (`:955`) is the function that takes a run's share of what is left of a bare entry. `adoptBareKeys` (`:976`) lets the runs of a bare ID consume that entry in order, and returns `reported` itself when nothing is retired.
- **Usage report:** `UsageReportOutcome` (`:1075`) is `reported` (counts pushed), `nothing` (none to push) or `unreported` (skipped or failed).
- **Entry point:** `reportUsage(repoPath, username, options)` (`src/team-push.ts:1087-1092`). It sets no time limit of its own and resolves once the push and its bookkeeping settle (`src/team-push.ts:1084-1085`). The push goes through `updateReports` (`src/utils/reports-branch.ts:254`) into `updateImpl` and `commitAndPushAt` (`src/utils/branch-worktree.ts:1091`, `:876`), which pushes on `createGitWithBlockTimeout` (`:923`). That helper ends a git command that produces no output for `TEAMAI_INIT_PUSH_TIMEOUT_MS`, 30 s by default (`src/utils/git.ts:188-199`, `:300-308`).
- **Callers:** `src/pull.ts:4228` and `src/score-drain.ts:411` call `reportUsage`. `src/score-drain.ts:21` imports this module.



## team-ref.ts

- **Pull use:** `src/pull.ts:22` imports `teamRefBlocker` and `transitionTeamRepo`; the blocker's message is printed by `pull` and sets exit 1 (`src/pull.ts:3972-3975`).
- **Blocker:** `teamRefBlocker` returns a reason when `--team-ref` cannot apply (`src/team-ref.ts:19`). The cases are no workspace (`src/team-ref.ts:20`), user scope or `inheritUserScope` (`src/team-ref.ts:22-23`), self mode (`src/team-ref.ts:26`) and HTTP (`src/team-ref.ts:28`).
- **Notice:** `teamRefNotice` names the pinned ref and commit, and the command to follow the default branch again (`src/team-ref.ts:33-34`).
- **Resolve:** `resolveTeamRef(localPath, ref, signal)` runs git through `createGit` (`src/team-ref.ts:37-38`).
- **Types:** `ResolvedTeamRef` (`src/team-ref.ts:7`) is `{ ref, kind: 'branch' | 'tag' | 'commit', commit }`, what `resolveTeamRef` returns. `RemovedTeamResources` (`src/team-ref.ts:193`) is a set of names for each of `skills`, `rules` and `agents`. `removedTeamResources(localPath, previous, current)` (`src/team-ref.ts:195-247`) returns the names that exist at `previous` and are gone at `current`, read from each commit's tree (`src/team-ref.ts:239-246`).
- **Callers:** `src/status.ts:6`, `src/pull.ts:22`, `src/benchmark/start.ts:17`, `src/benchmark/trial.ts:14` (imports).
- **Blocker order:** the first case that matches wins, in the order no workspace, user scope, self, HTTP; no match returns `null` (`src/team-ref.ts:20-30`). A block is `{ block, message }`, where `block` is `TeamRefBlock` (`src/team-ref.ts:17`).
- **Failure wrapping:** with no ref, an error from `pullRepo` other than `DetachedTeamRepoError` is rethrown as is (`src/team-ref.ts:104`). Any later error, including a fetch timeout, is rethrown as `DetachedRecoveryError` with the original error as `cause` (`src/team-ref.ts:187-189`). With a ref, the original error is rethrown unchanged (`src/team-ref.ts:188`).
- **State after a failed recovery (no ref):** every error after the first `pullRepo` attempt is wrapped as `DetachedRecoveryError`, including the dirty-tree refusal from `checkClean` (`src/team-ref.ts:174`). What is left depends on where it stopped. Before `git.checkout(defaultBranch)` nothing local moved, though the fetch may have updated remote-tracking refs. If `pullRepo` fails after that checkout, the previous commit is restored with a detached checkout only when the repo was detached before (`branch === 'HEAD'` and a previous commit, `src/team-ref.ts:184`). Otherwise the repo stays on the default branch.
- **Unpin label:** when the ref is the default branch, the label comes from `pullRepo`, which was not read; the transition is `unpinned` (`src/team-ref.ts:172-182`).



## team-scripts.ts
- `POST_DEPLOY_BUDGET_SEC` is 15 seconds (src/team-scripts.ts:36).
- `teamScriptPrompts(event)` is called from `src/script-commands.ts` as well as this file.
- `isTeamScriptEvent(value)` is true when the value is one of `TEAM_SCRIPT_EVENTS`, which includes `postDeploy` (src/team-scripts.ts:38-46). Its only caller outside the file is `src/script-commands.ts`.

- **Environment:** every team script sees `TEAMAI_REPO`, `TEAMAI_SCOPE`, and `TEAMAI_CHECKOUT` (`src/team-scripts.ts:90-95`). `TEAMAI_PROJECT` and `TEAMAI_MAIN_CHECKOUT` are set from the resolved anchors (`src/team-scripts.ts:98-100`). `TEAMAI_GIT_HOOK` and `TEAMAI_PREPARE_CHECKOUT` are removed (`src/team-scripts.ts:88-89`). The timeout is passed as `TEAMAI_SCRIPT_TIMEOUT_SEC` (`src/team-scripts.ts:151`), and `postPull` also gets `TEAMAI_POSTPULL_TIMEOUT_SEC` (`src/team-scripts.ts:153`).
- **Output tail:** `TAIL_CHARS` is 400 (`src/team-scripts.ts:28`).
- **Path safety:** `runTeamScript` returns `skipped` and warns when the declared path leaves the team repo (`src/team-scripts.ts:117-124`). A declared script that does not exist makes `resolveScript` (`src/team-scripts.ts:209`) return `absent`, not an error (`src/team-scripts.ts:219-223`); `runTeamScript` then returns status `absent` (`src/team-scripts.ts:119`). A prompted event (`preInit`, `postInit`) returns `skipped` when the run is not interactive (`src/team-scripts.ts:127-136`), with an info line when `announce` is set, and an error anywhere in `runTeamScript` returns `skipped` with a debug line (`src/team-scripts.ts:166`).
- **Callers:** `src/pull.ts` calls it for `prePull` (`src/pull.ts:4029`, `:4055`) and `postDeploy` (`src/pull.ts:4440`), and imports it at `:98`. `runInitScript` (`src/init.ts:1242`) calls it for `preInit` and `postInit` (`src/init.ts:1251`, import at `:1250`). `scriptRun` (`src/script-commands.ts:14`) calls it for `teamai script run <event>` (`src/script-commands.ts:49`, import at `:10`).



- `TeamScriptEvent` (src/team-scripts.ts:40) is the union of `TEAM_SCRIPT_EVENTS`: `preInit`, `postInit`, `prePull`, `postPull` and `postDeploy`.
- `TeamScriptResult` (src/team-scripts.ts:53) is what `runTeamScript` returns: `status` (`absent`, `skipped` or `ran`) and `code`, the exit code once the process closed, or null for an `absent` script, a skip, a timeout or a spawn error.
- `TeamScriptOptions` (src/team-scripts.ts:60) holds the options for `runTeamScript`: `interactive` (inherit the terminal for `preInit` and `postInit`, with no timeout), `announce`, `budgetSec` (a test injection) and `inherit` (show the script on the terminal while the budget still applies).
- `teamScriptEnv(localConfig)` (src/team-scripts.ts:85) builds the environment every team script sees. It removes the git-hook markers, so a script does not look like a git hook.

## teamai-only-files.ts

- **`TeamaiOnlyState`** (`src/teamai-only-files.ts:35`): the four states a shared file can have: `teamai-only`, `mixed`, `tracked` and `unknown`.
- **`SharedFileJudgement`** (`src/teamai-only-files.ts:37`): one shared file's judgement: its `file` and `state`, with an `error` for `unknown`.
- **`describeUnknownTracking(judgement, projectRoot, kept)`** (`src/teamai-only-files.ts:114`): the failure line for a shared file that git could not say it tracks. With `kept`, the line from the last pull stays; otherwise there is none.
- **`retireOpencodeV1Instructions(teamConfig, localConfig, dryRun)`** (`src/teamai-only-files.ts:166`): removes the OpenCode v1 entries teamai wrote from `.opencode/opencode.json` when git does not track that file. The member's own entries and keys stay, and the file is deleted when it held nothing else. A file git tracks is left alone (`opencodeV1Leftovers`). It runs after the pull reconciled the plugin. Returns what it did, or with `dryRun` what it would do, or `null` for nothing.

- **`opencodeV1Leftovers`** returns nothing unless `opencodeDeliversThroughPlugin` holds (src/teamai-only-files.ts:200). Otherwise it lists the OpenCode v1 server entries with their file, and the teamai-owned instruction entries in the instruction list file (src/teamai-only-files.ts:201-210). Its only caller is `doctor-delivery.ts`, which adds the check `No OpenCode V1 entries are left in shared config files` when the list is not empty (src/doctor-delivery.ts:3103-3108).

- **Scope:** `judgeTeamaiOnlyFiles` returns nothing unless the scope is `project` (`src/teamai-only-files.ts:52-53`). It is read-only (`src/teamai-only-files.ts:50`). It merges four judges: MCP configs, internal Claude instructions, Codex hooks and OpenCode instructions (`src/teamai-only-files.ts:55-60`). A file counts as teamai-only only when every judge that names it says so (`src/teamai-only-files.ts:62-65`). Each file is then labelled `tracked`, `teamai-only` or `mixed`, or `unknown` when git cannot say and the file is inside a repo (`src/teamai-only-files.ts:68-73`).
- **Instruction files:** for each file that exists, `judgeTeamaiOnlyFiles` calls `holdsOnlyInstructionBlocks` (`src/instruction-targets.ts:679`) with its path and records the answer as `teamaiOnly` (`src/teamai-only-files.ts:85-88`). This file is its only caller.
- **`keptOutByMcpExclude(files)`** (src/teamai-only-files.ts:98) returns the real paths that teamai's MCP exclude block still protects in the checkouts of the given files (src/teamai-only-files.ts:99-102). Its only caller is `pull.ts`, which passes the files it judged `mixed` (src/pull.ts:4570).
- **Callers:** `src/pull.ts:85` (import).



## todowrite-hint.ts

- **Cache:** `getTodoWriteHintCachePath(sessionId)` builds `<getSessionStateDir()>/<sessionId>-todowrite-hint.json` (`src/todowrite-hint.ts:44-46`). The read returns `null` when absent (`src/todowrite-hint.ts:52`). The write creates the directory and writes JSON (`src/todowrite-hint.ts:73-74`).
- **Once per session:** `shouldSkipTodoWriteHint` returns `true` when the cache says `hinted`. Otherwise it writes `hinted: true` and returns `false` (`src/todowrite-hint.ts:84-92`).
- **Entry:** `todoWriteHint(tool)` returns at once when `TEAMAI_RECALL_DISABLED=1` (`src/todowrite-hint.ts:138-139`). It reads stdin with `readStdin` and returns when there is none (`src/todowrite-hint.ts:141-147`). `readStdin` (`src/todowrite-hint.ts:98-109`) has no timeout: it reads until the host closes STDIN, so the command waits as long as the host keeps the pipe open.
- **Output:** a `hookSpecificOutput` JSON object on stdout (`src/todowrite-hint.ts:136`, `src/todowrite-hint.ts:167`).
- **Callers:** `todoWriteHint` is run by the `src/index.ts:1662-1663` command, which reads stdin for the hook. The hook path does not call it: the `todowrite-hint` handler in `src/hook-handlers.ts:961-976` imports only `shouldSkipTodoWriteHint` and `buildHintMessage` (`src/hook-handlers.ts:968`). `buildHintMessage` from `src/mr-hint.ts` is also called from `src/todowrite-hint.ts`.



## tool-home-record.ts

- **Record file:** `~/.teamai/tool-homes.json` (`src/tool-home.ts:468-470`), written under the lock `${file}.lock` (`src/tool-home-record.ts:129`).
- **Lock:** 20 attempts, 100 ms apart (`src/tool-home-record.ts:86`).
- **Behavior:** `recordToolHomes(by, host)` returns `[]` when `nextToolHomes` finds no change (`src/tool-home-record.ts:124`). A write failure is logged as a warning with the fix to run, and the call returns `[]` (`src/tool-home-record.ts:130-136`). Only an error `isWriteFailure` accepts (an errno error, or one whose cause is) is logged; any other error is rethrown (`src/tool-home-record.ts:131`). A held lock is also a warning (`src/tool-home-record.ts:139-142`).
- **Decision:** `nextToolHomes` (`src/tool-home-record.ts:46-84`) computes the record from the host env. For `init`, a tool's variable set to blank clears its recorded home when it has one and no move names a home other than the Windows default: the record is removed and the change has `dir: null` (`src/tool-home-record.ts:55-62`). Otherwise it records the moved home, unless the record already holds it, the rule for the move forbids replacing an existing record, the home does not exist, or an instance's dir is the user's home (`src/tool-home-record.ts:66-75`). The rule is `PULL_RECORDS` for `pull`, which never replaces a record and needs the home to exist. For `init` it is `INIT_RECORDS` by kind: `own` replaces a record and needs no existing home, `xdg` replaces one and needs the home, and `platform-default` (the Windows default, which is not a move) never replaces one (`src/tool-home-record.ts:20-26`).
- **Rules:** `INIT_RECORDS` (`src/tool-home-record.ts:20-24`) gives each kind of move its rule. `own` replaces a record and needs no existing home. `xdg` replaces a record and needs an existing home. `platform-default` only fills a missing record and needs an existing home. `PULL_RECORDS` (`src/tool-home-record.ts:26`) never replaces a record and needs an existing home.
- **Callers:** `recordToolHomes` is called from `src/init.ts:1120`, `:1841`, `:2940` and `src/pull.ts:1987`. `nextToolHomes` has no caller outside `tool-home-record.ts`.
- `describeToolHomeChange(change)` returns the log sentence for one change: a cleared home or a recorded one (src/tool-home-record.ts:146-150).



## tool-home.ts

- **Resolution:** `toolHome(tool, host)` returns the moved home, else the default home (`src/tool-home.ts:282-283`).
- **`toolHomeOf(name, host)`:** returns undefined for a custom tool id, the case where `toolOf(name)` is undefined (`src/tool-home.ts:330-333`). An instance that sets its own `home` gives that home's root and `instanceHomeDir` (`src/tool-home.ts:336`). Any other tool gives its base tool's root and `toolHome` (`src/tool-home.ts:338`).
- **Shared XDG variables:** `XDG_CONFIG_HOME` and `XDG_DATA_HOME` never move one instance's home (`src/tool-home.ts:287`, `src/tool-home.ts:291-292`).
- **Record files:** `tool-homes.json` at `~/.teamai/tool-homes.json` (`src/tool-home.ts:468-470`). `tool-homes-history.json` at `~/.teamai/tool-homes-history.json` (`src/tool-home.ts:473-475`). The history is written with `writeJsonAtomic` (`src/tool-home.ts:515`). The record is replaced by `saveToolHomes` (`src/tool-home.ts:587-589`).
- **Env homes:** `homeEnvOf(tool)` returns the variable that moves the tool's home: the recorded one, else the first env move in its descriptor; undefined when there is none (`src/tool-home.ts:97-104`). `envToolHome(tool, host)` returns where the host env moves the home, as an `EnvToolHome` with `dir`, `variable` and a `kind` of `own`, `xdg` or `platform-default`, or null. Blank values count as unset, and `XDG_CONFIG_HOME` and `LOCALAPPDATA` count only when absolute (`:112-130`).
- **Profiles:** `OmpProfile` (`:205`) holds the profile selector and its name. `ompProfile(env)` (`:211`) uses `OMP_PROFILE` whenever it is defined, even blank, else `PI_PROFILE`; both fields are null when neither is set.
- **Instance homes:** `envInstanceHome(home, host)` (`:294`) returns the directory of an instance's own variable, or null when the variable is unset, blank or shared. `instanceHomeAfterInit({ name, home }, host)` (`:316`) gives the home once `teamai init` has read the env: a blank own variable gives the default home under `$HOME`; otherwise the variable's directory, unless it is the home directory itself, else `instanceHomeDir`.
- **Profile sweep:** `toolHomesAcrossProfiles(tool, host)` (`:364`) returns the existing homes of a `hermes`, `omp` or `opencode` tool: the one in use, the recorded and env-moved homes, the retained history, and each profile under them, de-duplicated by real path.
- **Recorded homes:** `recordedHomes(host)` (`:425`) returns the homes in the record, or `{}` when it is missing or invalid. `homeRoot(tool)` (`:435`) is the `$HOME`-relative directory that a move replaces (`moves.root`, else `home.dir`).
- **Path helpers:** `isSameDirOn(host, one, other)` (`:442`) tells whether two paths name one directory, folding case on darwin and win32. `expandHomeOn(value, host)` (`:457`) expands `~` and `~/x` (and `~\` on win32) against the host's home.
- **Record paths:** `toolHomesPath()` (`:468`) is `~/.teamai/tool-homes.json`; `toolHomesHistoryPath()` (`:473`) is `~/.teamai/tool-homes-history.json`. `ToolHomesHistory` (`:477`) maps each tool to its retained old homes.
- **Reading the history:** `reloadToolHomesHistory()` (`:485`) returns `{}` when the history file is missing, and also when reading, parsing or the schema check (absolute paths only) fails. `rememberToolHome(tool, home)` (`:506`) appends a replaced home once, writes the file atomically, and expects the caller to hold the tool-homes lock.
- **Reading the record:** `ToolHomesRead` (`:524`) is `missing`, `invalid` (with the error) or `ok` (with the homes). `reloadToolHomes()` (`:542`) reads the record now through `parseToolHomes` and caches it by the file's stamp. `parseToolHomes(file)` (`:552`) returns `missing` on ENOENT and `invalid` on a read, JSON or schema error.
- **Callers:** `src/doctor.ts:44`, `src/source.ts:39`, `src/dashboard-collector.ts:4`, `src/init.ts:256`, `src/uninstall.ts:84` (imports).



## tool-instances.ts

- **`acceptToolCommand(instance, { ask })`** (`src/tool-instances.ts:802-810`): returns `{ ok: true }` for a non-team instance or one with no command. Otherwise it returns the result of `acceptTeamCommand`, except that a refusal comes back as `{ ok: false, code: 'tool_not_accepted', message }`: the `reason` is dropped and the `message` kept (`:809`). With no `ask` and no accepted entry, that message is the unattended one (`src/tool-instances.ts:743-748`).
- **`teamByRepo`** (`src/tool-instances.ts:357`): a module-level Map keyed by a team repo's real path (taken at `:606`). Each value holds the repo's `scope`, its `instances`, and whether the read was for a member (`isForMember`). `withToolInstances` (`:601`, its only caller is `src/config.ts:321`) writes it (`:610`), and `resetToolInstancesForTests` clears it (`:378`).
- **`InstanceSource`** (`src/tool-instances.ts:31`): `'team' | 'personal'`, where an instance was read: the team repo, which a teammate pushes to, or the member's own directory.
- **`ResolvedToolInstance`** (`src/tool-instances.ts:52`): a tool of its own, over a shipped one, under its own name, with its own command, home or paths.
- **`ResolvedToolAdjustment`** (`src/tool-instances.ts:57`): a file named like the shipped tool it extends. It replaces that tool's paths and runs or lives nowhere else.
- **`RefusedInstance`** (`src/tool-instances.ts:88`): an instance file teamai does not use, and why.
- **`TeamToolTree`** (`src/tool-instances.ts:299`): the team's layers a scope reads its instances from, and which scope that is. A workspace's instance replaces the user scope's.
- **`PERSONAL_TOOLS_DIR`** (`src/tool-instances.ts:340`): the name of the member's own instance directory in `~/.teamai/`: `tools`.
- **`ignorePersonalToolInstances()`** (`src/tool-instances.ts:371`): leaves the member's own instances out of every later lookup in the process. Used for a run handed over from another member (`resume --next`), whose tools are the team's.
- **`resetToolInstancesForTests()`** (`src/tool-instances.ts:377`): clears every team repo and the member's directory the process loaded, for a test that loads another.
- **`judgeInstanceHomesAsInit()`** (`src/tool-instances.ts:390`): from the next load on, judges each instance's home as `teamai init` is about to record it. Init then names a refusal only for a value it would record, not for a record it replaces.
- **`leftInstanceHookFiles(...)`** (`src/tool-instances.ts:517`): lists the hook files an instance may have left in homes it no longer delivers to. It leaves out the current home, the member's home directory, a home another tool now resolves to, and any home of an instance with no home or whose `paths` put the hooks file outside its home. Callers: `releasePreviousInstanceHomes` in `src/init.ts:434`, which removes teamai's hooks from each listed file that has them and keeps their records (`src/init.ts:435-436`); and the uninstall plan at `src/uninstall.ts:1831-1833`, which adds each listed file to the plan's hook files.
- **`effectivePathsOf(instance, toolPaths)`** (`src/tool-instances.ts:570`): the tool paths teamai delivers an instance to: its own `paths`, else the team's paths for the tool it extends, moved to its home.
- **`defaultPathsOf(instance, toolPaths)`** (`src/tool-instances.ts:578`): the paths an instance replaces with its own: the defaults of the tool it adjusts, or those `toolPaths` give the tool it extends, moved to its home.
- **`instanceReadPath(instance, { from, relative })`** (`src/tool-instances.ts:590`): where an instance reads a file that the tool it extends reads at `relative`, under the home or the project. An instance with its own home reads under that home, whatever `paths` it sets. A path outside that tool's roots stays as it is.
- **`UnacceptedTeamCommand`** (`src/tool-instances.ts:674`): why a team file's command did not run: the person said no, left the question unanswered, or was not there to ask.
- **`UnacceptedCommand`** (`src/tool-instances.ts:781`): why a team instance's command did not run. It is the refusal `acceptToolCommand` returns.
- **`askingOnce(ask)`** (`src/tool-instances.ts:788`): wraps `ask` so the first answer is reused. A pull that passes several scopes asks the person once.

- **Team instances:** `teamToolInstances(team)` reads the team repo's `tools/` folder (`src/tool-instances.ts:311-312`). `tools/<namespace>/<name>.yaml` for each namespace active for the member replaces the root `tools/<name>.yaml`; a name defined in two active namespaces is a conflict that teamai uses in neither (`src/tool-instances.ts:305-310`, `:323-327`). A `tools` path that is a link yields no instances, with an error logged once (`src/tool-instances.ts:312-315`).
- **Personal instances:** `personalToolsDir()` is `~/.teamai/tools/` (`src/tool-instances.ts:340`, `src/tool-instances.ts:343-344`). Teamai reads it and never writes it (doc at `src/tool-instances.ts:342`).
- **Name rules:** an instance name matches `^[a-z0-9][a-z0-9._-]*$` (`src/tool-instances.ts:66`). An env name matches `^[A-Za-z_][A-Za-z0-9_]*$` (`src/tool-instances.ts:67`).
- **Trust:** `trustFile()` is written with `writeJsonAtomic` under `withFileLock` with `TRUST_LOCK_WAIT`, 50 attempts, 100 ms apart (`src/tool-instances.ts:663`, `:729`, `:732`). `withFileLock` (`src/update.ts:845-873`) sleeps 100 ms after each failed try, so a busy lock is given up after about 5 s. If a yes answer finds the lock busy, the command still runs, the entry is not recorded, and `acceptTeamCommand` logs one warning (`src/tool-instances.ts:735`, `:737`), so the next run asks again.
- **Callers:** `src/claude-hook-host.ts:17`, `src/init.ts:258`, `src/uninstall.ts:86`, `src/locate.ts:18` (imports).



## tool-registry.ts

- `runsSteps(name)` (src/tool-registry.ts:101-105) is the checker for `STEP_LAUNCH_ADAPTERS`. It is true when the tool's `launch` names one of those adapters.

- **Single reader:** `REGISTRY` is built from `TOOLS` and the instance table (`src/tool-registry.ts:16`). The header says every lookup of a tool id goes through it.
- **Instance table:** `useToolInstances(instances, declared)` (`src/tool-registry.ts:39`) makes `instances` the table every lookup sees; `declared` also holds the instances refused for their home, which no lookup sees. Its only caller is `src/tool-instances.ts:507`, which passes `withoutSharedHomes(new Map(declared))` and `declared`.
- **Lookup:** `toolOf(name)` returns the instance, the shipped tool it extends, or the shipped tool, or `undefined` (`src/tool-registry.ts:68-69`).
- **Instance purpose:** `toolInstancesFor(purpose)` takes `use` or `guard` (`src/tool-registry.ts:51`, `src/tool-registry.ts:54`).
- **Purpose meaning:** `InstancePurpose` (`src/tool-registry.ts:51`) is `use` or `guard`. `use` lists the instances no refusal holds back, for delivery and sessions. `guard` lists every declared instance, refused ones included, for stripping variables, judging homes and `init` (`src/tool-registry.ts:44-50`).
- **Home variables:** `homeVariables(tool)` (`src/tool-registry.ts:129`) returns the env variables that move the tool's home, from its `Home.moves.by` entries (`src/tool-registry.ts:132-154`). An `env` move gives its own name, `qoder-home` gives `QODER_CONFIG_DIR` and `QODER_CLI_HOME`, `xdg` gives `XDG_CONFIG_HOME`, and the other kinds give their own sets. With no moves the list is empty. `LOCALAPPDATA` is not one (`src/tool-registry.ts:128`).
- **Leftovers:** `hasDefaultHomeLeftovers(tool)` (`src/tool-registry.ts:122-126`) is true when `Home.moves.defaultHomeLeftovers` is set: releases before #1221 wrote hooks and MCP servers under the default home.
- **Roots key:** `toolRootsKeyOf(name)` (`src/tool-registry.ts:84-88`) gives the name a member's `toolRoots` records the root under. An instance with no home of its own uses the tool it extends; any other name is its own key.
- **Sessions:** `skillsFollowSession(tool)` (`src/tool-registry.ts:158-160`) reads the descriptor's `skillsFollowSession` flag. `toolsWithoutSessions(tools)` (`src/tool-registry.ts:181-183`) keeps, in order, the tools with no session platform: their sessions are never captured, published or judged. `platformFactsOf(platform)` (`src/tool-registry.ts:186-190`) gives a platform's facts, or for an instance's own platform, the facts of the platform whose format it keeps. `toolForPlatform(platform)` (`src/tool-registry.ts:193-195`) is the reverse of `platformForTool`: the tool whose sessions the platform holds, or the name itself when none is known.
- **Install gate:** `installGateOf(tool)` (`src/tool-registry.ts:163-167`) returns the descriptor's `installedBy` gate, or undefined.
- **Self settings:** `selfLocalSettingsOf(tool)` (`src/tool-registry.ts:228-234`) returns the project's `settings.local.json` path that the tool's hooks merge into in self mode, or null when the hooks have no such file.
- **Formats:** `AGENT_TOOLS` (`src/tool-registry.ts:252`) lists every tool teamai renders agents for. `ruleFormatIdOf(tool)` (`src/tool-registry.ts:255-263`) gives the rule format of the first directory channel, or `verbatim`. `runTimeRulesOf(tool)` (`src/tool-registry.ts:266-284`) gives how project rules reach the tool at run time (`session-hook`, `extension` or `plugin`), or null for a directory channel. `hookSettingsFormatOf(tool)` (`src/tool-registry.ts:297-303`) gives the hook settings format, or null. `hookSyntaxOf(tool)` (`src/tool-registry.ts:306-312`) gives its parse syntax, strict JSON by default. `mcpSyntaxOf(tool, scope)` (`src/tool-registry.ts:315-319`) gives the MCP file's syntax for a scope, strict JSON by default.
- **Delivered models:** `DeliveredModelTool` (`src/tool-registry.ts:336`) is the tools whose descriptor sets `receivesDeliveredModels`. `DELIVERED_MODEL_TOOLS` (`src/tool-registry.ts:342`) lists them.
- **Instance bases:** `InstanceBase` (`src/tool-registry.ts:345`) is a tool an instance may extend: one whose descriptor sets `instances`. `isInstanceBase(tool)` (`src/tool-registry.ts:347-349`) tests it, and `INSTANCE_BASES` (`src/tool-registry.ts:351`) lists them.
- **MCP scope:** `mcpScopeFor(tool, scope)` (`src/tool-registry.ts:360`) sends a project install's MCP server to the user config when the tool has no project MCP file but has a user one. Otherwise it keeps the scope.
- **Callers:** `src/recall-toggle.ts:8`, `src/instruction-targets.ts:9`, `src/claude-hook-host.ts:22`, `src/doctor.ts:45`, `src/source.ts:38`, `src/git-exclude-delivered.ts:21` (imports). Seventy-three files import it in total.



## tools.ts

- **Built-in list:** `TOOL_IDS` (`src/tools.ts:17`). Adding a tool starts here and in its family package (header, `src/tools.ts:14-15`).
- **Descriptors:** `TOOLS` (`src/tools.ts:67`), with `STEP_LAUNCH_ADAPTERS` for `claude`, `codex`, `opencode`, `codebuddy` and `agy` (`src/tools.ts:52`).
- **Callers:** `src/git-exclude-delivered.ts:20`, `src/dashboard-collector.ts:29`, `src/builtin-agents.ts:13`, `src/tool-registry.ts:9`, `src/launch-registry.ts:5`, `src/bundled-runtime.ts:14` (imports).



## types.ts

- **Team config:** `TeamaiConfig` is the inferred type of the team schema (`src/types.ts:868`).
- **Recall setting:** `isRecallEnabled` checks the kill switch first: `TEAMAI_RECALL_DISABLED=1` returns `false` (`src/types.ts:325`). Then the member's `recallEnabled` override (`src/types.ts:327`). Then the team's `sharing.recall.enabled` (`src/types.ts:329`).
- **Tool paths:** `ToolPathsSchema` lists the per-tool path fields, each optional (`src/types.ts:25-28`).
- **Shipped paths:** `DEFAULT_TOOL_PATHS` (`src/types.ts:478`) is the built-in path table, keyed by tool id: each tool's relative paths for skills, rules, settings, agents, MCP config and CLAUDE.md (`claude` uses `.claude/skills` and `.claude/rules`). Codex has no rules path, because it reads no rules directory, and its user-scope `claudemd` is `.codex/AGENTS.md`.
- **Scope:** `ScopeEnum` is `user` or `project` (`src/types.ts:84`). `parseInstallScope` (`src/types.ts:99`) parses the string with `InstallScopeSchema`, so `workspace` returns `project`. Any value other than `user`, `workspace` or `project` throws `Invalid scope "<value>". Use "workspace" or "user".` (`src/types.ts:102`).
- **Sources:** `SourceConfigSchema` (`src/types.ts:428`).
- **Callers:** 407 files import this module (scan). Examples: `src/recall-toggle.ts:20`, `src/git-hook.ts:27`, `src/push.ts:32`.



## uninstall.ts

- **Entry:** `uninstall(opts)` (`src/uninstall.ts:3766`). It auto-detects the config, and a corrupt config is rethrown (`src/uninstall.ts:3770-3777`). `--keep-shared-hooks` requires a workspace install, else it throws (`src/uninstall.ts:3779-3780`). An unknown `--agent` sets `process.exitCode = 2` and returns (`src/uninstall.ts:3787-3795`).
- **Home-only path:** with no valid config, `uninstallHomeOnly` removes `~/.teamai/` only (`src/uninstall.ts:4446-4447`). `--agent` there sets exit code 2 (`src/uninstall.ts:4448-4451`).
- **Removal:** each delivered file is removed with `remove` (for example `src/uninstall.ts:476`, `src/uninstall.ts:3103`, `src/uninstall.ts:3543`). Changed manifests are rewritten with `writeJson` (`src/uninstall.ts:3008`).
- **Locks:** the run removal locks are kept until the rest is gone, because a lock removed early lets a driver take it while its run still exists (`src/uninstall.ts:3732-3740`).
- **Helper:** `removeAllBut(root, keep)` removes everything under a directory except listed paths (`src/uninstall.ts:3743-3752`).
- **Delivered-copy ledger:** `deliveredHashes(localConfig)` (`src/pull.ts:1433`, imported at `src/uninstall.ts:78`) gives the hashes of what pull last wrote. Uninstall reads it before removing rule copies (`src/uninstall.ts:1215`, `:1492`, `:1509`).
- **Callers:** `src/index.ts:782-783` (dynamic import and call).



## update-policy.ts

- **Timeouts:** `VERSION_CHECK_TIMEOUT` 5 s (`src/update-policy.ts:5`), `INSTALL_TIMEOUT` 60 s (`src/update-policy.ts:6`), `HOOK_REFRESH_TIMEOUT` 15 s (`src/update-policy.ts:7`). `UPDATE_BUDGET_MS` is their sum plus 10 s (`src/update-policy.ts:10`).
- **Policy:** `resolveEffectiveUpdatePolicy` uses the local `updatePolicy` first, then the team `autoUpdate` (`src/update-policy.ts:15`, `src/update-policy.ts:21-29`). `false` gives `skip`. Otherwise the default is `auto`.
- **Callers:** `src/update.ts:1256` and `:1296` call `resolveEffectiveUpdatePolicy`, and `src/member-settings-report.ts:436` calls it through a dynamic import at `:434`. `src/update.ts:12` imports the module, and `src/hook-handlers.ts:25` imports only `UPDATE_BUDGET_MS`.
- **Other exports:** `withAutoUpdate(config, value)` (`src/update-policy.ts:51-58`) returns a copy with `autoUpdate` set, or with the field removed when `value` is undefined.



## update.ts

- `restoreInterruptedBins(pkgDir, prefix)` (src/update.ts:237) puts back the shims that an interrupted update left out, and returns their names.
- **Callers:** `updateRegisteredCopy` (src/update.ts:1166, :1189): after a failed install (:1166), and after a zero-exit install whose version is still not the target (:1189). `doUpdate` (src/update.ts:1413, :1505): after a zero-exit install that may have left the old copy moved aside (:1413), and after a failure that left no trace (:1505).

- **Registry:** `resolveRegistryForPackage` sends `@tencent/` scoped names to tnpm, and other names to public npm. `TEAMAI_NPM_REGISTRY` overrides it (`src/update.ts:61-65`).
- **Cache:** the version check cache is valid for 12 hours (`src/update.ts:54`, `src/update.ts:353-361`). An unparsable or missing timestamp is not valid (`src/update.ts:354-359`).
- **Lock:** a lock held by a process on another host is kept for one hour after it was written (`src/update.ts:509`). `writeFile` with `flag: 'wx'` creates the lock payload (`src/update.ts:594`).
- **Failure:** `checkForUpdate` falls back to a cached result within the TTL when a forced check cannot reach the registry (`src/update.ts:1056-1057`). With no valid cache it returns `{ available: false, current, latest: current, source: 'unknown' }` (`src/update.ts:1057`). The cache source can be `registry`, `cache`, `last-check` or `unknown` (`src/update.ts:1027`).
- **Version state:** `fetchLatestVersion` (`src/update.ts:319`) asks the registry for the latest version. It returns `null` on any failure: an error or timeout from `npm view` (logged as `Version check failed`), or an empty answer (`src/update.ts:340-346`). `checkForUpdate` saves the answer in `state.json` as `lastUpdateCheck` and `availableUpdate` (`src/update.ts:1068-1073`; path `src/types.ts:1993-1995`), and a saved result younger than 12 hours that names an available version is used without asking the registry again (`src/update.ts:1046-1049`).
- **Interrupted install:** `restoreInterruptedInstall(pkgDir)` (`src/update.ts:172`) returns `null` when the CLI entry exists in `pkgDir`. Otherwise it moves a directory that is there but incomplete aside as `<dir>.incomplete-<time>`, then renames the newest staging directory of that package (`.<name>-…`, by modification time; a rename that fails moves on to the next) into `pkgDir` and returns its path. It returns `null` when `pkgDir` cannot be moved aside (`src/update.ts:185`), when the parent directory cannot be read (`src/update.ts:206`), or when no staging copy can be renamed (`src/update.ts:219`). `restoreInterruptedBins` (`src/update.ts:237`) is not described here. The function makes no `fsync` call, and the code says nothing about power loss. The comment above it (`src/update.ts:160-167`) says the restored staging directory is the previous copy.
- **Timeouts:** the install and hook refresh use `INSTALL_TIMEOUT` and `HOOK_REFRESH_TIMEOUT` (`src/update.ts:1162`, `src/update.ts:1465`).
- **Entry:** `update(options)` (`src/update.ts:1558`). `--check` or `--dry-run` runs a forced check (`src/update.ts:1559-1560`).
- **Callers:** `src/push.ts:37`, `src/migrate.ts:11`, `src/source.ts:42`, `src/dashboard-collector.ts:16`, `src/push-file.ts:29`, `src/mcp-reconcile.ts:107` (imports).



## usage-tracker.ts

- `extractSkillName(toolInput)` reads the `skill`, `name`, `id`, `skill_name` or `command` field of a skill tool call, and returns the parent folder for a `SKILL.md` path, the last segment for another absolute or `~` path, or the trimmed value otherwise; it returns `null` when nothing usable is there (src/usage-tracker.ts:76-100).
- `isValidSkillName(name)` tests the name against `SKILL_NAME_REGEX`, which allows letters, digits, `_`, `-`, `:` and `.` up to 200 characters, so a slash is refused (src/usage-tracker.ts:121-123; src/types.ts:2087-2090). `skill-use.ts` calls it to keep only valid candidates (src/skill-use.ts:299).
- **Usage file:** `<dataHome>/usage.jsonl` for a scope (`src/usage-tracker.ts:38`). The user scope writes `~/.teamai/user-usage.jsonl` (`src/usage-tracker.ts:40`).
- **Known skills:** `~/.teamai/known-skills.json` (`src/usage-tracker.ts:43-45`). Updated by `updateKnownSkills` (`src/usage-tracker.ts:340`), which `record` in `skill-use.ts` calls (`src/skill-use.ts:592`), and read by `readKnownSkills` (`src/usage-tracker.ts:369`).
- **Cap:** `USAGE_EVENT_CAP` is 5000, defined at `src/usage-tracker.ts:263`. `capUsageEvents` (exported) keeps only the newest events, and leaves a file at or below the cap unchanged (`src/usage-tracker.ts:273-283`). It ignores an `ENOENT` silently and logs other errors instead of throwing (`src/usage-tracker.ts:285-288`).
- **Writers:** `appendUsageEvent` (`src/usage-tracker.ts:214`) appends one event. `record` in `skill-use.ts` (`src/skill-use.ts:589-593`) calls it once for each skill, with the skill, a timestamp and the tool (`src/skill-use.ts:591`).
- **Hidden commands:** `trackFromStdin` (`src/usage-tracker.ts:461`) backs `teamai track --stdin` and hands the hook payload to `creditToolCall` in `skill-use.ts`. `trackSlashCommand` (`src/usage-tracker.ts:475`) backs `teamai track-slash --stdin` and hands it to `creditPromptMentions` (`src/skill-use.ts:623`), which `src/hook-handlers.ts:649-650` also calls. `src/index.ts:1358-1359` and `:1374-1375` call them.
- **Skill roots input:** `SkillRootsInput` (`src/usage-tracker.ts:126`) is what decides where skills are installed for one hook event: the config, the member's relocated tool roots, the directory the hook ran in, and an optional tool.
- **After report:** `truncateUsageAfterReport` removes reported events. A failure is logged (`src/usage-tracker.ts:252-258`).
- **Existence check:** `skillExistsOnDisk` checks `<root>/<skill>/SKILL.md` in each root (`src/usage-tracker.ts:175-177`). `isInstalledSkillFile` resolves symbolic links (`src/usage-tracker.ts:184-190`).
- **Callers:** `src/stats.ts:3`, `src/skill-use.ts:40`, `src/skill-recommend.ts:1`, `src/team-push.ts:6` (imports).



## version.ts

- **Function:** `compareVersions(a, b)` returns -1, 0 or 1 (`src/version.ts:7`); it returns 0 when the two versions are equal. Numeric cores compare part by part, missing parts count as 0 (`src/version.ts:11-22`). A prerelease sorts below the release (`src/version.ts:25-27`).
- **Callers:** `src/installations.ts:9` (import), `src/update.ts:27` (import). `src/installations.ts:187` calls it. `src/update.ts:42` re-exports it (`export { compareVersions } from './version.js'`), and `src/update.ts` calls it at :1042, :1066 and :1140.



## viz-render.ts

- **Output:** `renderReport(data)` returns a complete standalone HTML document string (`src/viz-render.ts:5`, `src/viz-render.ts:824`). It has no I/O.
- **Escaping:** every user-supplied string goes through `escapeHtml` before it is inserted (`src/viz-render.ts:6`, `src/viz-render.ts:19`). The generated timestamp is escaped the same way (`src/viz-render.ts:825`).
- **Callers:** `src/viz.ts:32` (import of `renderReport`). `renderDashboardReport` is loaded dynamically at `src/viz.ts:681`.
- **Size:** `renderReport` caps no list itself (no `slice` call in `src/viz-render.ts`). The caps are upstream in `buildVizData`: the author list keeps 15 (`src/viz.ts:490`, in `buildAuthors`), and `topRecalled` keeps 20 (`src/viz.ts:577`).



## viz.ts

- **Root resolution:** `resolveVizRoot(opts)` (`src/viz.ts:183`). An explicit `--repo` path is used as given, with no shared index (`src/viz.ts:184-187`). Otherwise the function paths sit under the team's `votes`, `learnings`, `stats` and `knowledge` folders (`src/viz.ts:192-200`, `src/viz.ts:276-283`, `src/viz.ts:300`).
- **Failure:** an unreadable project config throws `<first line>. <advice>` (`src/viz.ts:211-215`).
- **Temporary index:** `buildVizData` builds the index into a fresh `mkdtemp` directory under `os.tmpdir()` with prefix `teamai-viz-` (`src/viz.ts:378-382`). The directory is removed with `fs.rm` after the build (`src/viz.ts:410`). The code comment says a fixed shared file would let a stale corpus be read (`src/viz.ts:378-380`).
- **Entry points:** `buildVizData(paths)` (`src/viz.ts:548`), `generateReportHtml(opts)` builds the data and calls `renderReport` (`src/viz.ts:644-648`), `getVizSummary` (`src/viz.ts:665`), `getDashboardContext` (`src/viz.ts:678`).
- **Votes:** `aggregateTeamVotes(votesDir)` reads each `.yaml` vote file under `votesDir` (`src/viz.ts:315`, `src/viz.ts:340`). Per document it sums `recalled_count` and `upvoted_count` over all files and keeps the latest `last_recalled_at` (`src/viz.ts:340-360`). A file counts as an active contributor when any of its documents has a recall count above zero, and `activeContributors` is the number of such files. A missing or unreadable votes directory gives empty results; only a read error other than a missing directory is warned about (`src/viz.ts:321-331`).
- **Callers:** `src/dashboard.ts:941-942` (`generateReportHtml`), `src/dashboard.ts:962` (`getDashboardContext`), `src/dashboard.ts:990-991` (`getVizSummary`). The import is at `src/dashboard.ts:20`. The import of `buildRelationContext` from `recall.ts` is at `src/viz.ts:16`.



## votes.ts
- `migrateV1ToV2` has no caller outside `votes.ts`.
- `readUserVotesFromContent(content)` returns empty votes when the content parses as neither v2 nor v1, so invalid YAML yields no votes (src/votes.ts:192-194).

- `withVotesLock` has no caller outside `votes.ts`.
- **Unrecognised format:** `parseUserVotesContent` returns null when the content is neither a v2 file that parses nor a v1 file that parses (src/votes.ts:162-186). A file that declares `version: 2` is never read as v1, so its counters are not reset.

- **Lock:** every mutation takes `${votePath}.lock` (`src/votes.ts:50`). It retries 25 times, 100 ms apart, so a busy lock is given up after about 2.5 s (`src/votes.ts:51-58`). A mutation that cannot take the lock is not applied and logs a debug line (`src/votes.ts:61`). The lock is held only while the mutation callback runs (`src/votes.ts:66-72`), so the holder's process run time does not matter; a contended call gives up after about 2.5 s and returns null. For `creditAdoptedDocs`, a busy lock makes `creditRoot` return `credited: null` without consuming its evidence, so a later call retries (`src/recall-adoption.ts:462`, `:489-491`).
- **Ledger:** `LEDGER_TTL_MS` is one day (`src/votes.ts:75`). `pruneLedger` drops entries older than that, or with a non-finite time (`src/votes.ts:91-97`). `pruneUpvoteLedger` applies it under the lock (`src/votes.ts:109-116`).
- **Schema:** a file that declares `version: 2` is v2 (`src/votes.ts:78`). `migrateV1ToV2` converts v1 (`src/votes.ts:125`).
- **Staging:** `stageVotesMerge` (src/votes.ts:756-815) merges the member's undelivered deltas into the votes file in the reports worktree, under the local votes lock. It stamps the merge with a delivery id and returns the deltas it staged, or null when none are pending or the lock is busy. Callers: the `votes-push` hook handler (src/hook-handlers.ts:914) and src/team-push.ts:1244.
- **Confirm:** each caller passes its staged deltas to `confirmVotesSynced` (src/votes.ts:825) through `onDelivered`, once the push is confirmed (src/hook-handlers.ts:933, src/team-push.ts:1289).
- **Feedback command:** `recallFeedback` (src/votes.ts:841) backs `teamai recall feedback`. Its negative-feedback outcomes are in `20_CLI_Behaviour_Knowledge_and_Dashboard.md`, section 3.4.
- **Callers:** `src/viz.ts:13`, `src/recall-adoption.ts:33`, `src/maintenance/quality-update.ts:12` (imports).
- **Lock result:** `withVotesLock` returns a `LockedResult<T>` with `acquired`, and `value` when the callback ran (src/votes.ts:40-43).
- **Load and save:** `loadUserVotes` (src/votes.ts:213) also writes back a v1 to v2 migration, so only a caller that is about to write uses it. `saveUserVotes` (src/votes.ts:232) writes through a temp file and a rename, so a reader sees the old or the new file.
- **Upvote result:** `incrementUpvoted` (src/votes.ts:286) returns the doc ids this call credited, or null when the lock is not taken. Without a session id, every doc is credited.
- **Recalled sessions:** `countRecalledSessions` (src/votes.ts:373) counts each root session and doc once and returns false when the file is busy. `forgetSessionIdentities` (src/votes.ts:405) keeps only the session identities the caller names and returns false when the file is busy.
- **Adoption credit:** `AdoptionVerdict` is a judge's `{ doc, adopted }` (src/votes.ts:423). `RecallAdoptionCredit` is the recall-journal line whose effect the file deduplicates (src/votes.ts:429). `creditRecallAdoptions` (src/votes.ts:436) credits each session and doc once and returns the newly credited inputs, or null when the file is busy.
- **Merge:** `mergeDeltas(local, remote)` (src/votes.ts:487) applies the local deltas to the remote counters and returns a file with no deltas. A remote doc with no local delta is copied as it is.
- **Team sync:** `hasPendingVoteDeltas(localVotesDir, username)` (src/votes.ts:549) is true while the local file has deltas. `syncVotesToTeam(repoPath, username, localVotesDir)` (src/votes.ts:590) merges them into the team file and clears only the deltas it synced, under one lock on the local file; it returns false when the lock is busy or no deltas are pending. `StagedVotes.syncedDeltas` (src/votes.ts:632) is the delta set that `stageVotesMerge` wrote.
- **Delivery ids:** `MAX_DELIVERED_SYNC_IDS` is 10 (src/votes.ts:637). `stageVotesMerge` keeps only the last 10 delivery ids in the remote file (`slice(-MAX_DELIVERED_SYNC_IDS)`, src/votes.ts:798).



## webhook-formatters.ts

- **Formats:** `formatFeishuMessage` (`src/webhook-formatters.ts:25`), `formatWecomMessage` (`src/webhook-formatters.ts:75`), `formatGenericJson` (`src/webhook-formatters.ts:122`).
- **Exports not described above:** `FeishuMessage` (`src/webhook-formatters.ts:5`), the Feishu (Lark) text body `{ msg_type: 'text', content: { text } }`; `WecomMessage` (`src/webhook-formatters.ts:11`), the WeCom (WeChat Work) text body `{ msgtype: 'text', text: { content } }`.
- **Event labels:** `EVENT_LABELS` (`src/webhook-formatters.ts:138`) maps `push`, `pull`, `skill-use`, `session-start`, `session-stop` and `webhook-test` to the labels `Push Complete`, `Pull Complete`, `Skill Used`, `Session Started`, `Session Ended` and `Webhook Test`. An event it does not name is shown as its own name (`src/webhook-formatters.ts:147-148`).
- **Selection:** `src/webhook.ts:135` (Feishu) and `src/webhook.ts:137` (WeCom) pick a formatter by endpoint type.
- **Callers:** `src/webhook.ts:6` (import).



## webhook.ts

- **Config:** with no config, `sendWebhook` reads the team's sharing settings through `autoDetectInit` (`src/webhook.ts:16-19`). A disabled config or one with no endpoints returns (`src/webhook.ts:22`).
- **Routing:** an endpoint is sent the event only when its `events` list holds that event or `*` (`src/webhook.ts:35-37`). The matched endpoints are then sent together with `Promise.allSettled` (`src/webhook.ts:41-43`).
- **Body:** the message is redacted with `redactWithEnv` before sending (`src/webhook.ts:59-62`).
- **Signature:** when an endpoint has a secret, `X-TeamAI-Signature: sha256=<hmac>` is sent. The HMAC covers the exact bytes sent (`src/webhook.ts:68-75`).
- **Retry and timeout:** each endpoint has `timeout` and `retries`. Each attempt uses an `AbortController` with `setTimeout` (`src/webhook.ts:55`, `src/webhook.ts:80-83`). A 4xx response other than 429 is logged and not retried (`src/webhook.ts:99-103`). Any other failure (a 429 or 5xx, a timeout, a network error) is retried after 1 s, then 2 s, and so on, for up to `retries` more attempts (`src/webhook.ts:114-117`).
- **No config:** with no webhook setting, `loadWebhookConfig` returns `enabled: false` and no endpoints (src/types.ts:4332-4356 via `getWebhookSharing`).
- **Config load:** `loadWebhookConfig` throws `No usable team config` when the team config cannot load (`src/webhook.ts:154`). A missing or invalid teamai.yaml makes `loadTeamConfig` return `null` (`src/config.ts:312-325`), which is that case.
- **Test path.** `testWebhook` (`src/webhook.ts:170`) keeps only the endpoints whose URL equals `--url` when it is given. With no endpoint left it logs `No webhook endpoints configured.` as a warning and returns with no exit code (`src/webhook.ts:183-186`), so the exit stays 0. The HTTP send and retries are in `sendToEndpoint` (`src/webhook.ts:51`).
- **Callers:** `src/webhook.ts:6` imports the formatters. `sendWebhook` is called from `sendWebhookEvent` (`src/hook-handlers.ts:1302-1324`), which the `skill-use` path (`src/hook-handlers.ts:597-598`) and the mapped hook events (`src/hook-handlers.ts:1342`) call.



## workflow-commands.ts

- **`runShortcut`** (src/workflow-commands.ts:816) has seven callers: `import-from-repo.ts:144`, `import-local.ts:338`, `import-from-mr.ts:422`, `codebase-cmd.ts:70`, `index.ts:2314` and `:2461`, and `ci/extract-mr.ts:405`.
- **`runOwner(runId, { allowRemote })`** (src/workflow-commands.ts:391) finds the config that owns a run. When no local config has the run and `allowRemote` is set, the current config is used, so a call can claim a run that teamai-reports holds (src/workflow-commands.ts:391-402).
- **`parseTools(value)`** (private, `src/workflow-commands.ts:427-442`) reads `--tools` as comma-separated `name=tool` pairs. Unset gives `{ ok: true, tools: {} }`. An empty string, or a pair with no `=`, an empty name or an empty tool once trimmed, gives `{ ok: false, message: 'Pass --tools as comma-separated name=tool pairs' }`. `a=b,c=d` gives `{ ok: true, tools: { a: 'b', c: 'd' } }`, and a repeated name keeps its last tool. Callers: `src/workflow-commands.ts:617`, `:1527`, `:1630`.

- **Entry:** `workflowStart(name, options)` calls `startWorkflow` (`src/workflow-commands.ts:505-506`).
- **Shortcut:** `runShortcut` runs a feature command's workflow and sets stderr-only output (`src/workflow-commands.ts:816-817`). It refuses with a `WorkflowFailure` through `refused`.
- **Run record:** `startWorkflow` writes the new run through the engine (src/workflow/engine.ts:1598-1630), which calls `updateRun` (src/workflow/store.ts:558-581). The file is `<dataHome>/workflows/runs/<run>.json` (src/workflow/store.ts:49-60). A shortcut run and a `workflow start` run are recorded the same way.
- **Refusal:** when admission refuses a start, `startWorkflow` writes the refusal as a JSON envelope on stdout and sets exit code 1 (src/workflow-commands.ts:659-665; `writeEnvelope` at :58-62). A shortcut with a `present` callback prints the refusal through it instead.
- **Callers of `workflowNext`:** the `workflow next` command (src/index.ts:915). Its only caller outside `workflow-commands.ts`.
- **Drain:** an unattended run drains through `Drain.run` with `mode: 'unattended'` (`src/workflow-commands.ts:109`).
- **Callers:** `startWorkflow` is called from `src/score-commands.ts:319` and `src/score-commands.ts:351`, `src/workflow-commands.ts:936`. `runShortcut` is called from `src/import-from-repo.ts:144`, `src/import-local.ts:338`, `src/import-from-mr.ts:422`, `src/ci/extract-mr.ts:405`. Imports come from `src/import-from-repo.ts:13`, `src/import-from-mr.ts:17`, `src/import-local.ts:15`, `src/import-iwiki.ts:19`, `src/import-repo-list.ts:5`, `src/score-commands.ts:16`.



## workflow-drive.ts

- **Entry:** `driveRun(config, run, on, { cwd, options })` (`src/workflow-drive.ts:19`). A named driver is opened for the drive and disposed after it (`src/workflow-drive.ts:22-29`). A driver the caller already opened is used as is (`src/workflow-drive.ts:20`). A named driver that cannot be opened returns `{ error }` with the failure and runs nothing (`src/workflow-drive.ts:24`).
- **definedDrive(opened, tools)** (`src/workflow-drive.ts:34-41`) builds the local loop's options. `tools` is `--tools` alone when there is no opened definition or it names no default tool; otherwise the default tool comes first, then the `--tools` overrides. `runtimes` is set only when a definition is opened (`src/workflow-drive.ts:38`).
- **Mode:** the run mode comes from `resolveRunMode(process.env)` (`src/workflow-drive.ts:22`). Interactive asking needs a TTY on stdin and stderr (`src/workflow-drive.ts:22`).
- **Failure:** an open failure returns `{ error: opened.failure }` (`src/workflow-drive.ts:24`).
- **Callers:** `src/score-drain.ts:26` (import), `src/workflow-commands.ts:28` (import).



## workflow-offers.ts

- **Proposals:** `WorkflowOffers` is `{ proposals, contractInputs, offerable }` (`src/workflow-offers.ts:88`).
- **Suppression:** `offerable` declines when the run was launched by another run, is unattended, or is a nested start (`src/workflow-offers.ts:70`). It also declines when `workflow` resolves to no definition, or its `invoke` is `deny` or unset (`:73`), when its tree fails to load (`:76`), or when the session drives an undone skill-driven run in one of this machine's data homes (`:83`).
- **Proposer map:** `PROPOSERS` (`src/workflow-offers.ts:32-37`) gives each default its proposer module, which loads only when describe asks. `teamai-share-learnings` and `teamai-share-session` use `SessionShare.proposals` (`shareProposer`, `src/workflow-offers.ts:26`); `teamai-session-to-task` uses `SessionToTask.proposals` from `session-to-task.js`; `teamai-import-from-mr` uses `MrHintOffer.proposals` from `mr-hint.js`. A workflow with no entry gets no proposals (`src/workflow-offers.ts:40-44`).
- **Callers:** `src/mr-hint.ts:16`, `src/session-share.ts:16`, `src/workflow/drivers/skill/skill-driver.ts:15` (imports).



## workflow-published-runs.ts

- **Source:** the snapshots under `<reports dir>/<SNAPSHOTS_DIR>` (`src/workflow-published-runs.ts:115`). Without a branch worktree the list is empty (`src/workflow-published-runs.ts:114`). A missing directory is an empty list (`src/workflow-published-runs.ts:116`).
- **States:** a snapshot is `here` (this install holds it), `claimed` (another owner), `ended` (not running) or `offered` (`src/workflow-published-runs.ts:82-85`, `src/workflow-published-runs.ts:101-105`).
- **Types:** `Taker` (`src/workflow-published-runs.ts:35`) is a run's taker: its caller, whether a person is present, and its driver, `local` with tools and a sandbox flag, or `skill`. `ResumableRun` (`src/workflow-published-runs.ts:81-85`) is `offered`, `here`, `claimed` or `ended`, as the list of resumable runs shows each one. `LocalStanding` (`src/workflow-published-runs.ts:91-94`) is how teamai-reports holds a running run of this machine: `here`, `claimed` or `ended`.
- **Snapshot read:** `readSnapshot(config, run)` (`src/workflow-published-runs.ts:148-158`, not exported) returns undefined for an absent snapshot file (`src/workflow-published-runs.ts:149-151`). When `parseSnapshot` fails, it logs at debug and returns undefined (`src/workflow-published-runs.ts:154-157`). Both cases return undefined, so the run is left out.
- **PATH lookups:** `pathLookups` (`src/workflow-published-runs.ts:220`, not exported) is a module-level Map keyed by the launch target's name, holding `{ isFound, at }` for each lookup. `isOnPath(target)` (`src/workflow-published-runs.ts:226-234`) reuses an entry for `PATH_LOOKUP_MS` (`60_000`, `src/workflow-published-runs.ts:219`) before it looks up again.
- **Callers:** `src/workflow-commands.ts:17` (import), `src/dashboard/workflow-runs.ts:35` (import).



## workspace-children.ts

- `formatProjectsManifestWarning(caller, cause, config, options)` (src/workspace-children.ts:214) builds the warning for a child whose `manifest/projects.yaml` cannot be read. It says that namespaced learnings are held back.

- **Depth:** a child may be up to three levels below the workspace (`src/workspace-children.ts:37-38`).
- **Callers of `deliveredMembers`** (`src/workspace-children.ts:140`): `src/namespaced-entries.ts:370`, `src/resource-namespaces.ts:128`, `src/resources/desired.ts:397`, `:479`, `:652`, `:774`, `:808`, `src/resources/skills.ts:556`, `src/resources/layered-entries.ts:165`, `src/dashboard/resources.ts:80`. In this file, `deliveredLearningsNamespaces` (`:188`) calls it at `:191`.
- **Callers:** `readWorkspaceChildren` is called by `config.ts`, `contribute.ts`, `dashboard.ts`, `dashboard/distribution.ts`, `digest.ts`, `doctor.ts`, `env-commands.ts`, `env-exec.ts`, `init.ts`, `lint-resource-graph.ts`, `pull.ts`, `recall.ts`, `session-flow/finished-sessions.ts`, `session-flow/scoring.ts`, `session-flow/session-work.ts`, `tags.ts` and `viz.ts`.
- **Entry:** `readWorkspaceChildren(workspace)` returns the workspace unchanged unless it is a project scope with a `projectRoot` (`src/workspace-children.ts:83-86`). It walks the tree from the root (`src/workspace-children.ts:87-91`) and sorts the children by path (`src/workspace-children.ts:92`).
- **Callers:** `src/status.ts:5`, `src/doctor.ts:10`, `src/env-commands.ts:24`, `src/init.ts:6`, `src/contribute.ts:28`, `src/namespaced-entries.ts:38` (imports).
- **`ChildSelection`** (`src/workspace-children.ts:41`): the fields a child's selection holds: its primary and additional roles, projects, subscribed tags and excluded skills. Each `WorkspaceChild.selection` has this type (`:43-51`).
- **`selectedProjects(config)`** (`src/workspace-children.ts:203`): the projects this scope selects, with the projects its children select, without repeats (`:203-208`).
- **`safeDeliveredLearningsNamespaces(config, caller)`** (`src/workspace-children.ts:251`): `deliveredLearningsNamespaces`, except that when it throws (an unreadable `manifest/projects.yaml`), it logs the `formatProjectsManifestWarning` text and returns `[]`, the shared root (`:251-261`).
- **`HeldBackItem<TItem>`** (`src/workspace-children.ts:265`): one name whose copies differ between two members, with its `first` and `second` copies.
- **`unionMemberItems({ perMember, nameOf, sameContent })`** (`src/workspace-children.ts:278`): unions the members' items by name. The first copy is kept while every later copy has the same content. A name whose copies differ is removed from `items`, reported in `held` with its first and second copies, and its later copies are ignored (`:283-302`).
- **`findAncestorWorkspaces(childRoot)`** (`src/workspace-children.ts:349`): the workspaces above a child folder, without repeats. For a linked worktree it adds the workspaces above the main checkout, since Claude Code loads a parent folder's instructions by path (`:349-357`, reason in the comment at `:344-347`).
- **`OwnedInstructionExcludes`** (`src/workspace-children.ts:360`): the `claudeMdExcludes` entries teamai owns in a checkout, keyed by the folder of the settings file that holds them.
- **`ownedInstructionExcludesOf(recorded, claudeSettings)`** (`src/workspace-children.ts:366`): reads a checkout record's owned entries. Nothing recorded gives `{}`. A plain list, which an older release wrote, belongs to the folder of the configured Claude settings file, or `.claude` when none is set (`:366-370`).
- **`syncWorkspaceInstructionExcludes(input)`** (`src/workspace-children.ts:388`): for each folder in `folders`, it adds to `<folder>/settings.local.json` in the project root the `claudeMdExcludes` entries for each ancestor workspace's `CLAUDE.md`, `<folder>/CLAUDE.md`, `AGENTS.md` and `<folder>/rules/**`. It takes back the `previous` entries that no longer apply, leaves other entries alone, and returns the entries it owns now, keeping `previous` for folders it did not edit (`:395-417`). `withdraw` takes back every previous entry in `folders`; the comment says this is for uninstall (`:383-384`, `:398`). A settings file that is not a JSON object, or is invalid JSON, is left unedited and its `previous` entries stay owned; unless it is withdrawing, a warning is logged. The private helper `syncExcludesIn` does this (`src/workspace-children.ts:421-432`). The entries keep Claude Code from loading the workspace's instructions (`src/pull.ts:1448-1449`); the KB does not record when Claude Code reads them.



## Verified names (gap closure, 2026-12-04)

Facts checked against the source at `56fabd9e` while closing open gaps from the K4 runs. Each bullet is one verified name with its location.

- The path refusals come from destinationOf (src/push-file.ts:63), and pushFile (src/push-file.ts:100) prints them through refuse(..., 2) at src/push-file.ts:116, so they exit with code 2 (refuse, src/push-file.ts:87, defaults to 1).
- The team secrets file is getTeamSecretsPath (src/secret-store.ts:63), keyed by repoIdentity (src/secret-store.ts:99) of the team repo URL alone, so renaming `team:` in teamai.yaml keeps the stored values (header comment, src/secret-store.ts:4-6).
- In contribute (src/contribute.ts:334) the attempt marker is read with attemptMarker(process.env) at src/contribute.ts:460, only after savePendingLearning saved the learning (a failed save returns at src/contribute.ts:452-456), and recordStepOutcome (src/contribute.ts:220) records it on that attempt.
- The claim is the file `<sanitized session>.<first 16 chars of the manifest hash>.claimed` under ~/.teamai/package-hints, named by claimPath (src/pkg/pkg-hint.ts:133) and created exclusively (flag wx) by claimPackageHint (src/pkg/pkg-hint.ts, about line 144).
- resolveNamespaceForNew (src/push.ts:294) returns kind `unresolvable` with the 'no terminal to ask on' message when isInteractive() is false (src/push.ts:340-347); its caller (src/push.ts:907-912) logs it with log.error and sets process.exitCode = 2.
- hookAdapterDir (src/locate.ts:1498) takes the root from toolHome(tool, host), and hookAdapterDirIn (src/locate.ts:1503) takes an explicit home; the latter is used at src/hermes-hooks.ts:319 and 343.
- readWorkspaceChildren (src/workspace-children.ts:83) attaches the children found under a workspace to its config; summarizeWorkspaceChildren (src/workspace-children.ts:325) and describeWorkspaceChildren (src/workspace-children.ts:306) describe them. Which path the gap means was not stated, so this is the function that finds them.
- getMachineSecretsPath (src/secret-store.ts:145) returns the machine secrets file under ~/.teamai/secrets, and it is called from src/env-resolution.ts:133, src/env-commands.ts:309, and src/uninstall.ts:1071 and 1080.
- applyReview (src/review-cmd.ts:180) applies one review item through applyOne (src/review-cmd.ts:138); reviewCmd (src/review-cmd.ts:192) is the entry point (its call to applyReview was not read).
- generateFilename (src/contribute.ts:136) slugifies the title: lowercase, runs of characters other than a-z, 0-9 and CJK become hyphens, leading and trailing hyphens are trimmed, the slug is capped at 50 characters, and the default is `session-notes`; a date and a random suffix follow.
- The platform is resolved in `contributedSession` (src/contribute.ts:154) at lines 160-162 via `AgentSession.platformForTool` and `SessionCaptures.platformsOf`; its callers were not verified.
- `projectsList` (src/projects-cmd.ts:45) builds its output inline with `console.log`: the contribution-target line `Contributes to: ...`, the project lines with skills, knowledge and learnings, and the active projects line, with `printWorkspaceChildren` (src/projects-cmd.ts:99) as a separate helper.
- `rolesList` (src/roles-cmd.ts:203) prints the effective roles JSON with `console.log(JSON.stringify(...))` at src/roles-cmd.ts:217 and then returns at src/roles-cmd.ts:219 without setting `process.exitCode`, so this path exits 0.
- entryFileIn(repoPath, layout, namespace) at src/env-commands.ts:836 returns the EntryFileTarget for a namespace's env file.
- initializeRoles(options, localConfig, teamConfig) at src/roles-cmd.ts:41 runs the interactive roles setup (its comment at :157 mentions the interactive questions), and rolesInit at :26 is its exported entry.
- secretInput(key, options) at src/env-commands.ts:383 reads the value from --from-env, stdin or the prompt; the unchanged-value statement is hasNoValue at src/env-commands.ts:206, which prints '<key> has no <value>. Nothing was changed.' and is called at :214 and for case 'unchanged' at :227.
- src/remove.ts defines remove (:16), refuseUnrefreshedRemoval (:84), removeCore (:93) and mcpRemovalTarget (:413), with unreadableMcpFiles at :476.
- Same helper set as 92/Q1 in src/remove.ts (remove :16, removeCore :93, mcpRemovalTarget :413, unreadableMcpFiles :476); the gap does not separate the two entries, so both map here.
- loadReportedStats (src/stats.ts:54) reads the reported stats from the teamai-reports worktree (stats.ts:67-68), and unreportedDashboardStats is defined at src/stats.ts:176.
- getUsagePath(config) at src/usage-tracker.ts:34 returns <data home>/usage.jsonl for a data home other than the shared one, else <teamai home>/user-usage.jsonl; it feeds usageStoreOptions and the store functions such as appendUsageEvent (:214).
- src/remove.ts:455 prints 'Fix it in the team repo, or pass --role <ns> or --project <id> to name the file.'; src/remove.ts:464 prints '... Pass --role <ns> or --project <id> to remove it from one of them.'; src/remove.ts:38 logs '--role and --project apply to `teamai remove mcp` only.'
- printCodebaseStatus(opts) at src/codebase-cmd.ts:361 prints the 'Knowledge-base baseline' block (headSha, repoUrl, branch, lastScan, file count) from source-manifest.json, and codebaseCmd calls it at src/codebase-cmd.ts:131-132 when opts.status is set. With no `source-manifest.json`, or one that does not parse, `--json` prints `{"error":"no-manifest","manifestPath":...}` and otherwise a yellow line names the path; either way `process.exitCode` is 1 (`src/codebase-cmd.ts:387-396`). A read error, such as a permissions failure, enters the same `catch` and gives the same output and exit code (`:387-399`).

## Verified names (gap closure, run 95)

- `pick` (`src/self-improvement.ts:80`) keeps the newest usable failure per scorer; a failure whose start is marked refused, or whose start commit is not in the checkout (`hasCommit`, `:87`), is recorded in `refused` with reason `Unusable` (`:108-112`).
- `coveringTasks` (`src/self-improvement.ts:167-170`) returns `'busy'` when the sync lock is held; `plan` then returns the envelope `{ code: 'busy', message: 'Another teamai pull/push is in progress for this project ...' }` (`src/self-improvement.ts:233-234`).

## Verified names (gap closure, round 2)

- valuesPathFor (src/models-cmd.ts:293-299) returns getLocalValuesPath() for a local profile (:294) and getTeamValuesPath(context.localConfig) for a team profile (:298), and loadTeamValues reads getTeamValuesPath at src/models-cmd.ts:144.
- The only pull-side comment naming a legacy `.teamai/` is at src/pull.ts:3933, and an unreadable project config makes pull refuse with 'Nothing was synced: ...' at src/pull.ts:3939 with exitCode 1, so pull has no legacy `.teamai/` sync path.
- No learnings push handler exists; queued learnings are published by publishQueuedLearnings, called from src/contribute.ts:478, src/import-from-mr.ts:269 and src/pull.ts:1997.
- src/webhook.ts defines no endpoint builder: its functions are sendWebhook (:11), sendToEndpoint (:51), formatMessage (:129), loadWebhookConfig (:147), listWebhooks (:162) and testWebhook (:170), and endpoint filtering is inline at :35-37 and :173-175.
- getDataHome returns localConfig.dataHome when set and otherwise getTeamaiHome for project scope, which is <projectRoot>/.teamai (src/types.ts:3881-3883 and :3962-3973); init attaches the partition as dataHome for self-mode projects (src/init.ts:1791) and sets teamaiHome for project scope at src/init.ts:1070, :2295, :2359 and :2875.
- The reports read root is chosen in src/pull.ts around lines 2051-2070 (resolveReportsReadRoot): it returns the local checkout when usesBranchWorktree (src/types.ts:3782) is false, and calls readableReportsWorktree only when it is true.
- tagsRemove (src/tags.ts:264) has no type check; the refusal 'Type must be "skills" or "rules"' is in the remove action at src/index.ts:661-664, before tagsRemove is called at src/index.ts:666-667.
- tagsAdd (src/tags.ts:210) has no type check; the same refusal 'Type must be "skills" or "rules"' is in the add action at src/index.ts:638-641, before tagsAdd is called at src/index.ts:643-644.
- Two refusals name unrecorded destinations: removal at src/source.ts:575-576 ("Cannot remove an installation with unrecorded destinations") and modification at src/source.ts:1009-1010 ("Cannot modify an installation with unrecorded destinations"), with skill-level throws at src/source.ts:1596 and :1685.

# Team ref pin coverage notes

Source: /Users/blackened-blue/Desktop/codespaces/teamai-cli at commit 56fabd9e. Paths below are relative to that root. Read-only source review; nothing was run and no repository file was edited.

## Team ref pin: acceptance, transition and checkout (run 103 gap closure, 2026-12-04)

### 1. Transition (`transitionTeamRepo`, src/team-ref.ts:94-191)

- `ref` is `options.teamRef ?? config.repo.ref` (src/team-ref.ts:100). With no ref, `pullRepo` runs first (src/team-ref.ts:102-104); only `DetachedTeamRepoError` falls through.
- The fetch runs before the dry-run check, but only when a ref is set or `pullRepo` fell through: `+refs/heads/*:refs/remotes/origin/*` and `+refs/tags/*:refs/tags/*` (src/team-ref.ts:109), then `if (options.dryRun) return { ... transition: 'none' }` (src/team-ref.ts:111). A dry run with a ref still moves remote-tracking refs and tags. A dry run with no ref does not reach the fetch: `pullRepo` at src/team-ref.ts:103 runs whether or not `dryRun` is set.
- When `ref` equals the default branch name, `resolveTeamRef` is NOT called. The pin branch is guarded by `if (ref !== undefined && ref !== defaultBranch)` (src/team-ref.ts:159); `resolveTeamRef` is called only inside it (src/team-ref.ts:160).
- For a ref equal to the default branch, the function checks out the default branch when HEAD is on another branch or detached (src/team-ref.ts:172-177: `checkClean(defaultBranch)`, then `git.checkout(defaultBranch)`), then runs `pullRepo` (src/team-ref.ts:180).
- Its return is `{ label, transition: ref === undefined ? 'recovered' : 'unpinned' }` (src/team-ref.ts:182). With `ref` = default branch, the kind is `'unpinned'`.
- Any other ref that resolves returns `{ label: 'team ref "<ref>"', transition: 'pinned', ref }` (src/team-ref.ts:169). The pin is checked out detached at `resolved.commit` (src/team-ref.ts:166).
- The type is `TeamRepoTransition` (src/team-ref.ts:89-92): `'pinned'` carries `ref`; `'none' | 'unpinned' | 'recovered'` carry nothing extra.
- Failure after the default-branch checkout: `pullRepo` errors trigger a re-detach to `previous` when HEAD was detached (src/team-ref.ts:183-185). Any error is rethrown when `ref` is defined (src/team-ref.ts:187-188).

### 2. Ref acceptance (`resolveTeamRef`, src/team-ref.ts:37-73)

- Accepted names: `refs/remotes/origin/*` branches, minus `HEAD`, `teamai-reports` and `teamai-learnings` (src/team-ref.ts:39-42).
- Exact branch first: `refs/remotes/origin/<ref>` is used only when `branches.includes(ref)` (src/team-ref.ts:55-56). Then exact tag `refs/tags/<ref>`, checked against `for-each-ref refs/tags/` output (src/team-ref.ts:55, 58). A name that is both a branch and a tag resolves as a branch, because branches are tried first.
- Revision operators are rejected for branch and tag names by the exact-match guards above (comment at src/team-ref.ts:54).
- Commit: only a string matching `/^[0-9a-f]{7,64}$/i` is tried as a commit (src/team-ref.ts:63). A 6-character hex prefix does not match and falls through to `throw invalid()` (src/team-ref.ts:72). The minimum accepted length is 7.
- A hex commit must (a) resolve through `rev-parse -q --verify <hex>^{commit}` and have a root `teamai.yaml` (src/team-ref.ts:46-52, 64), and (b) be listed as contained by a remote-tracking branch: `git branch -r --contains <commit> --format=%(refname)` (src/team-ref.ts:65), with at least one entry equal to `refs/remotes/origin/<b>` for a branch `b` in the accepted list (src/team-ref.ts:67). Otherwise `throw invalid()` (src/team-ref.ts:67-68).
- So a full 40-character SHA reachable only through a tag is REJECTED with TeamRefError: tags are not in the `--contains` check, and the only tag test is for exact tag names (src/team-ref.ts:58, 65-67). A commit reachable from any accepted origin branch is accepted with kind `'commit'` (src/team-ref.ts:69).
- Git commands used by `resolveTeamRef`: `for-each-ref` (src/team-ref.ts:39, 58), `rev-parse -q --verify` (src/team-ref.ts:47), `ls-tree <commit> -- teamai.yaml` (src/team-ref.ts:49), `branch -r --contains` (src/team-ref.ts:65). It runs no fetch, no `merge-base --is-ancestor`, and no `cat-file`. The fetch that makes these refs available is src/team-ref.ts:109.
- Error text (src/team-ref.ts:11): `Team ref "<ref>" is not a branch, tag or commit of the team repo that holds teamai.yaml. Branches: <list>. Push it, or check the name.` `<list>` is the accepted branch names joined with ", " (src/team-ref.ts:41-42).

### 3. Local config field

- The pin is the config field `repo.ref`, declared in `LocalConfigSchema` (src/types.ts:1026-1033): `ref: z.string().optional()` (src/types.ts:1033), documented at src/types.ts:1032 as "Ref this workspace follows, exactly as passed to pull --team-ref." Type: `string | undefined`. `LocalConfig` is `z.infer<typeof LocalConfigSchema>` plus extras (src/types.ts:1140).
- Written after a successful transition: `localConfig.repo.ref = transition.ref` then `saveLocalConfigForScope` (src/pull.ts:264-266; save function at src/config.ts:996). A failed transition throws before this, so the old value stays.
- Unpin path: when the transition is `'unpinned'` and `repo.ref` is set, `delete localConfig.repo.ref` and save (src/pull.ts:267-270). The key is absent afterwards, not an empty string.
- Premise correction: the `teamRef` named in src/pull.ts:1821-1837 is NOT the config field. Line 1822 (`if (record.teamRef !== undefined) reset.teamRef = record.teamRef;`) sits in `awaitingFullSync` (src/pull.ts:1815-1840). That `teamRef` is a field of the state record `lastPullByWorkspace` (src/types.ts:1360, inside `StateSchema` at src/types.ts:1308), typed `z.string().optional()`.
- The state `teamRef` is set when the record is written while pinned (src/pull.ts:3239, src/pull.ts:3275). Line 3240 deletes it when the config is unpinned. The record built at src/pull.ts:3275 is a new object, so an unpinned pull writes it without `teamRef`.
- Between unpin and the next completed pull, the state `teamRef` still says what the checkout held. It is read as `unpinnedRef` (src/pull.ts:2526), used for the warning `Kept <dest>: it holds "<ref>"'s content, which teamai push would send to the default branch.` (src/pull.ts:2530; also src/pull.ts:746), and used to keep revision removals pending (src/pull.ts:2538). The comment at src/types.ts:1324-1327 says the same.
- Status output while pinned: `teamRefNotice` (src/team-ref.ts:33-35) prints `Pinned to team ref "<ref>" at <commit>. Run teamai pull --team-ref <default> to follow the default branch again.` It is printed by pull (src/pull.ts:4386-4387) and status (src/status.ts:81-82).

### 4. Checkout behaviour with a dirty tree (tag pin to a different commit)

- Order in the pin branch: `resolveTeamRef` (src/team-ref.ts:160), then the skip test `branch !== 'HEAD' || previous !== resolved.commit` (src/team-ref.ts:162), then `checkClean(ref)` (src/team-ref.ts:164), then `clearSubmodules` (src/team-ref.ts:165), then `git.checkout(['--detach', resolved.commit])` (src/team-ref.ts:166). The skip applies only when already detached at the same commit.
- `checkClean` runs `git status --ignore-submodules=all` and keeps entries where neither `index` nor `working_dir` is `'?'` (src/team-ref.ts:131-135). Tracked modified and staged files count. Untracked files (`??`) and submodule modifications do not count.
- If any path is left, it throws `DirtyTeamRepoError(ref, paths)` (src/team-ref.ts:135). The printed message (src/team-ref.ts:77) is: `The team repo has uncommitted changes, so it was not switched to "<ref>": <paths>. Share them with teamai push, or discard them, then pull again.` `<paths>` is joined with ", ".
- The checkout does NOT switch. The throw happens before `git.checkout` (src/team-ref.ts:166), so HEAD and the worktree stay as they were, and the pin in config is not saved (src/pull.ts:264-266 is not reached).
- The same class is also thrown by `clearSubmodules` for submodule worktrees git will not clear, with those paths listed (src/team-ref.ts:146-157).
- Where it is printed: the error is rethrown (src/team-ref.ts:188), reaches `refreshTeamRepo` (called in the try at src/pull.ts:1915-1916), and is logged as `[<scopeLabel>] Pull failed: <message>` (src/pull.ts:1926-1927, via `pullSpin.fail` and `log.persist`). `process.exitCode = 1` is set because `options.teamRef` is defined (src/pull.ts:1936).
- `src/utils/git.ts` has no message for this path. The "uncommitted change(s)" warning at src/utils/git.ts:862-866 is in `pullRepo`'s hard-reset fallback (src/utils/git.ts:819 onward). The pin branch never calls `pullRepo`. The unpin branch does (src/team-ref.ts:180), after its own `checkClean` (src/team-ref.ts:174).
- Untracked files are not checked by `checkClean`. If the target commit would overwrite one, the failure is git's own `checkout` error, not a teamai message. The text is not in source.

### 5. Missing teamai.yaml (branch pin)

- A branch name in `branches` goes to `commitWithManifest` (src/team-ref.ts:55-56, 46-52). `git ls-tree <commit> -- teamai.yaml` returns nothing, so `throw invalid()` (src/team-ref.ts:49). This is the TeamRefError at src/team-ref.ts:11.
- It is the same error as an unknown name. The message is `Team ref "<ref>" is not a branch, tag or commit of the team repo that holds teamai.yaml. Branches: <list>. Push it, or check the name.` The `<list>` includes the same branch, since `branches` is built from all origin refs (src/team-ref.ts:39-42), so the message names the branch the member asked for.
- The checkout does NOT change. The throw is in `resolveTeamRef` at src/team-ref.ts:160, before `checkClean` (src/team-ref.ts:164) and `git.checkout` (src/team-ref.ts:166). The fetch at src/team-ref.ts:109 has already moved the remote-tracking refs and tags, but HEAD and the worktree are untouched.
- The pin in config is not saved (src/pull.ts:264-266 is not reached), so a previous pin, if any, stays in place.
- Where it is printed: rethrown at src/team-ref.ts:188 (ref is defined), then `[<scopeLabel>] Pull failed: <message>` at src/pull.ts:1926-1927, with exit code 1 at src/pull.ts:1936.
- The check only looks for a `teamai.yaml` at the root of the commit's tree, because `ls-tree` with a path matches that path exactly (git semantics, not run). A manifest in a subfolder fails the same way.
