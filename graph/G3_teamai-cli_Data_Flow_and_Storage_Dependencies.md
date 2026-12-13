# teamai-cli Data Flow and Storage Dependencies
<!-- search-anchor: data flow, storage dependencies, MQ topology, cache, cache strategy, file store, writers and readers, events.jsonl, workflow run store, team repo writes -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Answers the retrieval question "where is the data stored, who writes it, who reads it?" |
| Core value | Storage matrix (no MySQL, Redis, MQ or object storage), a catalog of every file store with writers and readers, the message topology that exists (one file-based event log plus one SSE channel), and the cache strategy with TTLs. |
| Use cases | Finding which component writes a file a member reports as stale, checking whether two writers share a store, planning a change to a store's format. |
| Key fact | teamai has no database, no cache server, and no message queue. All state is files under `~/.teamai/`, under a per-project data home, and in the team repo checkout (01 §Data Model, 02 §Data Model, 13 §Data Model, K1 §3). |

Labels: `[E]` EXTRACTED (stated in a component document or read in code, 1.0). `[I:x]` INFERRED with score x. `[?]` not traced.

Basis codes: `01 §Data Model` means `01_Shared_Utilities_Design.md` section Data Model. `path:line` is repository code at commit 56fabd9e.

## Storage system dependency matrix
| Component | MySQL | Redis | MQ | Object storage | Other (file stores, see catalog) |
|---|---|---|---|---|---|
| C1 CLI core | none | none | none | none | `~/.teamai/debug.log`; `~/.teamai/config.yaml` (read); team config (read) [E, 13 §Data Model, 08 §Configuration] |
| C2 Resource sync | none | none | none | none | team clone and its `.removed` tombstones; delivery ledger; checkout record; `last-fetch.json`; tool homes [E, 07 §Data Model] |
| C3 Workflow engine | none | none | none | none | run JSON files, run and cleanup locks, attempt directories [E, 08 §Data Model] |
| C4 Dashboard | none | none | none | none | `~/.teamai/dashboard/events.jsonl` (read), `requests.jsonl` (read); workspace configs (read) [E, 12 §Data Model] |
| C5 Hooks | none | none | none | none | hook payload temp files; tool settings files (written); per-session state under the data home [E, 10 §Data Model] |
| C6 Git providers | none | none | none | none | git config credential helper in member repos (written) [E, 03 §Data Model] |
| C7 Codebase knowledge | none | none | none | none | teamwiki `evidence/code/<slug>`, `source-manifest.json`, `.indices/`, repo cache, run staging root [E, 06 §Data Model] |
| C8 Sessions and scoring | none | none | none | none | `sessions/captures/`, label store with lock, team `sessions/` and `scores/`, `stats/<member>.yaml` [E, 09 §Data Model] |
| C9 Tool adapters | none | none | none | none | tool-owned session stores (read and written), session copy lock file [E, 04 §Mutual exclusion] |
| C10 Runtimes | none | none | none | none | runtime stderr tail (in memory), sandbox state through provider CLIs [E, 05 §Data Flow] |
| C11 Default resources | none | none | none | none | shipped package files (read only) [E, 02 §Data Model] |
| C12 Shared utilities | none | none | none | none | `~/.teamai/debug.log` and `.1`; repo cache root; `~/.teamai/projects/<slug>` path helpers [E, 01 §Data Model] |
| C13 Dev and verification | none | none | none | none | `$TMPDIR/teamai-verify/<runId>` worlds, `world.json`, ledgers [E, 11 §Data Model] |

Evidence for "none" in the first four columns: the component documents say "No database" or "No SQL tables" (01, 02, 03, 04, 07, 08, 09, 10, 12, 13) and K1 §3 found no MQ client in any `package.json`. No Redis, object storage, or RPC client is listed in any document.

## File store catalog
| # | Store | Path (code) | Writer(s) | Reader(s) | Retention | Source |
|---|---|---|---|---|---|---|
| S01 | Debug log | `~/.teamai/debug.log`, rotated to `.1` at 5 MB | C12 `writeToFile`, C1 (`src/index.ts:88`), C4 (`src/dashboard.ts:371`), C5 (`src/hook-dispatch-cli.ts:710`) | Humans; no programmatic reader documented | One backup; `.1` is overwritten [E, 01 §Common issues 5] | `packages/shared/src/debug-log.ts:18,72-82,89` |
| S02 | Per-project data home | `~/.teamai/projects/<slug>` (slug = path prefix plus 16-hex sha256 of anchor) | C12 `projectDataHome`; contents written by C3, C8 | C3, C8 | Persistent [E, 01 §Data Model] | `src/utils/partition.ts:221-241,274` |
| S03 | Run record | `<dataHome>/workflows/runs/<runId>.json` | C3 (`reconcileRun`, `createRun`) | C3; C4 through `listLocalRuns` (`src/dashboard/workflow-runs.ts:364`) | `workflows.retention` (unset by default) [E, 08 §Configuration] | `src/workflow/store.ts:55,58` |
| S04 | Driver lock | `runs/<runId>.lock` | C3 `withDriverLock` (local driver) | C3 | Held while a local driver drives the run [E, 08 §Data Model] | `src/workflow/store.ts:62-63`, `local-driver.ts:504` |
| S05 | Cleanup lock | `runs/<runId>.cleanup.lock` | C3 `withCleanupLock` | C3 | Held during cleanup [E] | `src/workflow/store.ts:74-75` |
| S06 | Delivery lock | store delivery lock | C3 | C3 | [E, 08 §Mutual exclusion] | `src/workflow/store.ts:87` |
| S07 | Attempt directories | `attemptsDir(config, run)` | C3 | C3 | Per run, one per attempt [E] | `src/workflow/store.ts:112` |
| S08 | Dashboard events | `~/.teamai/dashboard/events.jsonl` | C5 dashboard-report handler (`src/hook-handlers.ts:542`) through `appendEvent` | C4 `readEvents`, `scopedEvents`; `fs.watch` plus 1 s stat poll | Compacted at 5,000 lines (`src/dashboard-collector.ts:2401`, `src/types.ts:2476`); keeps active sessions' events, launched sessions' first events and 30 days of outcomes (`:2448`, `:1756`) [E] | `src/dashboard-collector.ts:1375`, `src/types.ts:2001` [E, 12 §Data Model] |
| S09 | Local requests log | `~/.teamai/dashboard/requests.jsonl` | C4 `reconcileRequestLog` (`src/dashboard-collector.ts:1441`, called at `:281`) | C4 `readLocalRequestRecords` for `/api/tokens` | 90 days, pruned on each write (`src/dashboard-collector.ts:150`, `:1447`) [E] | `src/dashboard-collector.ts:1379`, `src/dashboard.ts:615` [E, 12] |
| S10 | Team clone | `repo.localPath` (checked out team repo) | C2 `refreshTeamRepo` (fetch), C6 `cloneRepo` at init (`src/init.ts:2466`) | C2 resolver, all handlers | Until replaced [E, 07] | `src/resources/base.ts:165` |
| S11 | Tombstones | `<localPath>/<type>/.removed` | C2 `addTombstone` | C2 `cleanupTombstonedResources` | Until cleaned [E] | `src/resources/base.ts:12,165-172`, `src/pull.ts:2910` |
| S12 | Last-fetch stamp | `last-fetch.json` beside the clone | C2 | C2 TTL check (`src/pull.ts:231-236`) | Rewritten per fetch [E] | `src/pull.ts:133-135` |
| S13 | Delivery ledger | `DeliveredHashes`, sha256 per absolute destination | C2 handlers | C2, and uninstall (`src/uninstall.ts:1215,1492,1509`) | Until uninstall [E] | `src/resources/delivered-copies.ts:27,34` |
| S14 | Checkout record | `lastPullByWorkspace[key].places` | C2 | C2 | Per workspace [E] | `src/resources/places.ts:11` |
| S15 | Tool homes | each tool's config directory (for example settings, skills, rules) | C2 (`locate`, `writable`), C5 (hook entries via `reconcileHooks`) | the AI tool itself (external) | Overwritten on pull [E, 07 §Flow A, 10 §Flow C] | `src/locate.ts:358,415`, `src/hooks.ts:3501` |
| S16 | Tool session stores | tool-owned (JSONL, SQLite, XDG data, IDE history) | C9 `writeSession` (copy target), tool itself | C9 `readSession`, C8, C4 (`/api/sessions`) | Owned by the tool [E, 04 §Data Model] | `packages/tool-core/src/sessions/base.ts:101,121`, `fs.ts:238` |
| S17 | Session copy lock | `lockPath` for a copy | C9 `writeCopyOnce` | C9 | Removed by the copy [E, 04 §Interface] | `src/session-flow/agent-session.ts:304,332` |
| S18 | Session captures | `<dataHome>/sessions/captures/<platform>/<sessionId>` | C8 `SessionCaptures.atStart/atStop` (called from C5 hooks) | C8 `list`, `sweep` | Swept by `sweep` [E, 09 §Data Model] | `src/session-flow/captures.ts:98,378,411` |
| S19 | Label store | per data home, `scores/labels.lock` on writes | C8 | C8 | Per subject and scorer [E] | `src/scorers/label-store.ts:117-121,181` |
| S20 | Team sessions | `<repoRoot>/sessions/` | C8 publish (scrubbed) | the team | Until removed [E, 09] | `src/session-flow/sync.ts:791` |
| S21 | Team scores | `scores/<member>/<YYYY-MM>.jsonl` on teamai-reports | C8 `score --push` | the team | Monthly [E, 09 §Data Model] | `src/index.ts:1063` |
| S22 | Usage stats | `stats/<member>.yaml` | C8 drain | `src/digest.ts:48-56` (`loadTeamStats`), `src/pull.ts:3314-3320` (skill recommendations), `src/stats.ts:56-61` (status and list), `src/team-push.ts:7` (`aggregateUsage`) [E] | [E for writer] | `src/score-drain.ts:89` |
| S23 | Teamwiki evidence | `teamwiki/evidence/code/<slug>/` | C7 `publishStaging` | C7, and KB summary through `viz.ts` (C4) | Until re-import [E, 06 §Data Model] | `src/import-codebase.ts:310,460-464` |
| S24 | Incremental caches | `.indices/facts-cache.json`, `.indices/interfaces-cache.json` | C7 | C7 incremental run | Invalid when `CODE_COLLECTION_VERSION` changes [E] | `src/import-codebase.ts:18`, `src/wiki-engine/code-knowledge/code-collector.ts:28` |
| S25 | Source manifests | `teamwiki/source-manifest.json`, `evidence/code/<slug>/source-manifest.json` | C7 | C7 | Rewritten per scan; symlink refused [E] | `src/codebase-extract.ts:816-817,829` |
| S26 | Repo cache | `~/.teamai/cache/repos` (or `TEAMAI_CACHE_DIR`) | C12 `getCacheRoot` (defined twice), C7 clone cache | C7 | Size cap `TEAMAI_CACHE_MAX_BYTES` [E, 01 §Configuration] | `src/utils/cache-index.ts:96-97,311`, `src/utils/repo-cache.ts:18-19` |
| S27 | Run staging root | `$TEAMAI_RUN_DIR` staging teamwiki | C7 `stage` | C7 `publish` | Deleted unless evidence staged [E, 06] | `src/import-from-repo.ts:183-200` |
| S28 | Hook payload temp files | temp directory, inline up to 16 KiB | C5 fast path child spawn | C5 `--bg-only` child; `sweepStalePayloads` | Stale ones swept [E, 10 §BR-09] | `src/hook-fast-path.ts:59,123`, `src/hook-dispatch-cli.ts:342` |
| S29 | Member git credential helper | `git config --local credential.helper` in a member's cloned repo | C6 (CNB, `cnb-cli.ts:308-309`; GitHub, `gh-cli.ts:409,478-482`) | git | Not unset by teamai [E, 03 §Data Model, `src/providers/github/gh-cli.ts`] | `src/providers/cnb/cnb-cli.ts:308-309` |
| S30 | Process env token | `process.env.GITCODE_TOKEN` | C6 GitCode auth (set, then deleted) | same process | In memory during auth [E, 03 §Mutual exclusion] | `src/providers/gitcode/index.ts:81-85` |
| S31 | Runtime stderr tail | in memory, 4000 characters | C10 `stdioStepRuntime` | C10 on failure | Process lifetime [E, 05] | `src/workflow/runtimes/stdio.ts:393` |
| S32 | Verify world | `$TMPDIR/teamai-verify/<runId>/` with `world.json`, `observed.jsonl`, `logs/` | C13 | C13 `doctor`, `ledger`, `cleanup` | Kept by cleanup except working files [E, 11 §Data Model] | `scripts/verify/world.ts:18,502` |

Naming note: the K1 map and some documents call the team-side path `teamwiki/evidence/code/<slug>`. The repo path is `wikiRoot/evidence/code/<slug>` in code (`src/import-codebase.ts:310`).

## Writers and readers of shared stores
Stores written by more than one component are the ones a change can break from two directions.

| Store | Writers | Readers | Conflict risk |
|---|---|---|---|
| S01 debug log | C1, C4, C5, C12 | humans | Low. Append-only, errors swallowed (01 §Exception handling). |
| S02 data home | C3, C8 (and C12 path helpers) | C3, C8 | Medium. Both use the same root with different subfolders. |
| S10 team clone | C2 (fetch and tombstones), C6 (clone at init) | C2 | Medium. Pull takes the partition lock; init is outside it [E, 07 §Mutual exclusion] [I:0.7 for init]. |
| S15 tool homes | C2 (resources), C5 (hook entries) | external tools | High. Both rewrite tool settings; the ledger (S13) is the only guard against overwriting member edits (07 §Exception handling). |
| S16 tool session stores | C9 (copy), external tools | C9, C8, C4 | Medium. Copy lock protects only teamai's own copies. |
| S13 ledger | C2 handlers | C2, uninstall | Medium. Uninstall depends on the ledger being complete (07 §Exception handling). |
| S08 events.jsonl | C5 (writer), C4 (reader) | C4 | Low. Single writer path; reader polls. |

## MQ topology
teamai has no message broker. The table lists the only publish-subscribe paths, which use files or server-sent events.

| Channel | Type | Producer | Consumer | Message meaning | Source |
|---|---|---|---|---|---|
| `~/.teamai/dashboard/events.jsonl` | Append-only file, watched | C5 dashboard-report handler | C4 `fs.watch` on the events directory, plus 1 s stat poll | One session event per line | `src/dashboard.ts:133-144`, 12 §Flow C [E] |
| `/events` SSE stream | Server push to browser | C4 `pushSessions` | Browser page (`EventSource`) | Full session list after a change, debounced 200 ms | `src/dashboard.ts:101-132,910-935` [E] |
| Hook callbacks | Process invocation, not a queue | Tool host and git | C5 `hook-dispatch` | Event and JSON payload on stdin | 10 §External interface [E] |
| Runtime protocol | JSON lines over stdio | C3 (driver) | External runtime child | Requests `init`, `open`, `exec`, `prompt`, `wake`, `cancel`, `collect`, `reattach`, `close` | 05 §Interface [E] |

No routing key, dead-letter queue, or consumer group exists. The verify harness and unit tests do not run a broker.

## Cache strategy matrix
| Component | Cache or memo | Key pattern | TTL or window | Invalidation | Source |
|---|---|---|---|---|---|
| C2 | Team clone freshness | clone path, stamp in `last-fetch.json` | 24 h inline (`SOURCE_PULL_TTL_MS`) | fetch after TTL; `--force` and `--team-ref` bypass cooldown | `src/types.ts:458`, `src/pull.ts:231-246` [E] |
| C2 | Session-start cooldown | clone path | 60 s (`SESSION_START_FETCH_COOLDOWN_MS`) | `--force` or `--team-ref` | `src/pull.ts:141,242-246` [E] |
| C2 | Partition sync lock wait | partition | 60 s (`INLINE_LOCK_WAIT_MS`) | lock release | `src/pull.ts:138` [E] |
| C4 | Workspace list | single key | 30 s | TTL expiry; new workspace appears after expiry | `src/dashboard.ts:71-76` [E] |
| C4 | KB summary | single key | 30 s (`KB_SUMMARY_TTL_MS`) | TTL expiry | `src/dashboard.ts:45,989-991` [E] |
| C4 | Context request de-duplication | scope | in-flight only | promise resolves | `src/dashboard.ts:88,957-965` [E] |
| C4 | Events change detection | inode, size, mtime | 1 s poll | change detected | `src/dashboard.ts:137-144` [E] |
| C4 | Push debounce | session list | 200 ms | timer | `src/dashboard.ts:124-132` [E] |
| C3 | Settled-attempt dedup list | run | capped at 32, count kept separately | bounded | `src/workflow/engine.ts:95,3218-3224` [E] |
| C5 | Inline payload size | payload | 16 KiB, else temp file | size check | `src/hook-fast-path.ts:59` [E] |
| C5 | Stale payload sweep | temp directory | on next background pass | sweep | `src/hook-dispatch-cli.ts:342` [E] |
| C7 | Incremental facts and interface caches | source manifest | per scan | `CODE_COLLECTION_VERSION` mismatch or manifest change | `src/import-codebase.ts:18`, `src/codebase-extract.ts:838-847` [E] |
| C7 | Repo clone cache | not stated | size cap `TEAMAI_CACHE_MAX_BYTES` | size-based garbage collection | `src/utils/cache-index.ts:311` [E for cap; key `<provider>/<owner>/<repo>`, `src/utils/cache-index.ts:107-109`, written by `src/import-repo.ts:375` [E]] |
| C8 | Token scan limit | file | 50 MB (`INTERVENTION_SCAN_MAX_BYTES`) | per read | `packages/tool-core/src/tokens.ts:101` [E] |
| C9 | Family facts | family | loaded per command (`facts.ts`), adapters on first use | process exit | 04 §Core mechanisms [E] |
| C11 | Parsed default workflows and scorers | file path | per process | process exit; hash pinned per run | `src/default-workflows.ts:35,74`, `src/default-scorers.ts:54` [E] |
| C12 | Debug log rotation | log file | 5 MB | rotation | `packages/shared/src/debug-log.ts:18` [E] |
| C12 | Git stall timeout | git command | 30 s (`TEAMAI_INIT_PUSH_TIMEOUT_MS`) | kills the process tree | `src/utils/git.ts:188-199` [E] |
| C10 | Container keep-alive timer | process | 2 s `setInterval` (unref) | not a cache | `packages/runtime-sandbox/src/providers/container.ts:139` [E] |
| C6 | Platform lookups | call | per-call `timeoutMs` (30 s GitLab) | none, no cache | 03 §Flow 4 [E] |

Key pattern for the repo clone cache (S26): `<provider>/<owner>/<repo>` under the cache root, written by `src/import-repo.ts:375` through `touchCacheEntry` (`src/utils/cache-index.ts:107-109`) [E].

## Data flow overview
```mermaid
flowchart LR
    subgraph Team
        TR[(Team repo remote)]
    end
    subgraph Member
        CL[Team clone S10]
        TOOLS[Tool homes S15]
        EV[events.jsonl S08]
        RUNS[Run records S03]
        CAP[Session captures S18]
        WIKI[Teamwiki evidence S23]
        CACHE[Repo cache S26]
    end
    TR -- git fetch / http sync --> CL
    CL -- C2 resolve and deliver --> TOOLS
    TOOLS -- C5 hook entries --> TOOLS
    HOOK[Tool hooks C5] -- dashboard-report --> EV
    EV -- C4 readEvents --> DASH[Dashboard C4]
    DASH -- SSE --> PAGE[Browser page]
    WF[Workflow C3] -- writes --> RUNS
    HOOK -- session capture --> CAP
    CAP -- C8 scrub and publish --> TRS[Team sessions S20]
    IMP[Import C7] -- publishStaging --> WIKI
    IMP -- stage clone --> CACHE
    WIKI -- autoPushTeamRepo or MR --> TR
    TRS --> TR
```

## Multi-writer and ownership observations
- **Tool homes (S15)** are written by two components, C2 for resources and C5 for hook entries. Both paths run inside pull (`src/pull.ts:3733`, `:4813`), so the order is pull-internal and not documented as a lock [order read in code: resource writes run in `pullForScope` (`src/pull.ts:4016-4060`) before the legacy hook migration (`src/pull.ts:4104`, which calls `injectHooksToAllTools` at `:3733`) and the hook reconcile (`:4118`) [E]].
- **Team repo** is written by C2 (fetch and tombstones inside the clone), C6 (init clone), C7 (direct push for `--dir`, MR for `--from-repo`, `src/import-from-repo.ts:501,480`), and C8 (publish of sessions and scores, mechanism not traced in 09). The team repo has no single writer.
- **Data home** (S02) is shared by C3 and C8. C3 writes `workflows/runs/` (`src/workflow/store.ts:55`); C8 writes `sessions/captures/<platform>/<sessionId>` (`src/session-flow/captures.ts:98`), `sessions/published/` (`src/session-flow/session-publish.ts:38`) and `scores/` (`src/scorers/home.ts:7`) [E].
- **`src/workflow/runtimes/`** is claimed by C3 and C10 (see G1 D6). Writes to the run store from runtime code are therefore attributed ambiguously.

## Retrieval routing hints for data questions
| Question | First store to read | Component |
|---|---|---|
| Why did a run not advance? | S03 run record, S04 driver lock | C3 |
| Why is a session not in the dashboard? | S08 events.jsonl, S18 captures | C4, C5, C8 |
| Why was a member's file not overwritten? | S13 ledger | C2 |
| Where did a tool's team hook land? | S15 tool settings file | C5 |
| Why did a clone not refresh? | S12 last-fetch stamp | C2 |
| Why is evidence for a repo stale? | S24 caches, S25 manifest | C7 |
