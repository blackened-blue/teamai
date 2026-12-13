# Resource Sync Internal Design
<!-- search-anchor: Resource Sync, C2, teamai pull, pull, resource handler, getHandler, layered resources, team root, namespace, teamai default, tombstone, delivered copies, delivery ledger, team-ref, sessionStart -->
> Project: teamai-cli | Repository: https://github.com/Tencent/teamai-cli | Architecture layer: L2 Orchestration (Pull and push resources)
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (branch main)
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.2 Resource sync](./teamai-cli-Technical-Architecture.md#42-resource-sync)

> Evidence tags: all `file:line` citations are relative to the repository root. A claim not traced to code in this pass is named as such.

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | Delivers the team repo's resources into each member's AI tools on every pull: the per-type loop covers five types by default (skills, rules, docs, env, agents), and most of the other types have their own steps (Project Overview 3), resolving team-root and namespace layers over teamai's shipped defaults. |
| **Architecture layer** | L2 Orchestration → resource sync (the only component that writes tool homes for resources). |
| **Upstream components** | CLI core `teamai pull` (`src/index.ts:269`); Hooks `session-start` pull handler (`src/hook-handlers.ts:121`, registered at `src/hook-handlers.ts:1360`).; C1 CLI core (reverse link from 13); C4 Dashboard (reverse link from 12); C5 Hooks (reverse link from 10); C7 Codebase knowledge (reverse link from 06); C9 Tool adapters (reverse link from 04); C13 Dev and verification (reverse link from 11) |
| **Downstream components** | Tool adapters via `locate()` / `writable()` (`src/locate.ts:358`, `src/locate.ts:415`); C11 Default resources via `packageRoot` (`src/resources/resolver.ts:6`); C12 Shared utilities (`src/resources/base.ts:8`); team repo clone on disk (`src/resources/base.ts:165-172`).; C3 Workflow engine (reverse link from 08); C5 Hooks (reverse link from 10); C6 Git providers (reverse link from 03); C9 Tool adapters (reverse link from 04) |
| **Code entry** | `src/pull.ts` → `pull()` (line 3777); per type: `src/resources/index.ts` → `getHandler()` (line 36). |
| **Core mechanisms** | Per-type loop over resource types with a handler per type (`src/pull.ts:2589`); layered resolution where team items replace shipped defaults whole (`src/resources/resolver.ts:528`); delivery ledger of what teamai last wrote per file (`src/resources/delivered-copies.ts:27`); tombstones for removed names (`src/resources/base.ts:12`). |
| **Mutual exclusion** | Partition sync lock serializes pull against other writers of the team clone (`src/pull.ts:223-225`); the lock is not reentrant (`src/pull.ts:1993`); an inline pull waits at most 60 s for it (`src/pull.ts:138`). |
| **Data flow** | Team repo clone (`localPath`) → layer resolution (`resolveDesiredSkills`, `resolveDesiredRules`, `src/resources/desired.ts`) → `handler.pullItem()` → `locate()`/`writable()` tool home file → ledger record in `lastPullByWorkspace`. |
| **Tech stack** | TypeScript (Node 20+) + zod schemas for team config + git CLI for team repo fetch (`src/team-ref.ts:109`) + HTTP report/sync for http repos (`src/pull.ts:188`). |
| **Scheduled tasks** | None in these modules: pull runs on command, on the `session-start` hook (background), and inside workflows. A cooldown and a TTL decide whether a run refetches (`src/pull.ts:141`, `src/types.ts:458`). |

## 📋 Project Overview
Resource Sync turns the team repo into the member's local AI-tool configuration. One pull walks the resource types of its policy in order (five by default) and asks each type's handler to deliver the items that resolve for this member.

1. Entry points: the `teamai pull` command with `--silent`, `--force`, `--team-ref` (`src/index.ts:269-273`), and the session-start hook, which calls `pull({ silent: true, sessionStart: true })` (`src/hook-handlers.ts:153`).
2. Resource types are a closed union of 15 names (`src/types.ts:1533-1547`), listed in `RESOURCE_TYPES` (`src/types.ts:2023-2039`).
3. The per-type loop runs `policy.resourceTypes` or, when unset, five types: skills, rules, docs, env, agents (`src/pull.ts:2047-2048`; loop at `:2589`). All three `pullForScope` call sites resolve to these five (`src/pull.ts:4016`, `:4030`, `:4060`). The other resource types have their own steps: learnings (`src/pull.ts:3070`), shared instructions (`:3074`) and workflows, with benchmark definitions and team scorers (`:3360`, `syncWorkflows` calling `syncTeamDefinitions`, `src/benchmark/suite-cache.ts`), all inside `pullForScope`; hooks (`:4113`) and MCP (`:4123`) in `pull()`. Models, prompts and wiki have handlers (`src/resources/index.ts:14-38`), but no pull step found delivers them. Consumers: models are read from the repo in place (`src/models/profile.ts:644-660`); prompts appear only in `src/status.ts:167` and the namespace and push tables, with no reader found; wiki readers were not traced].
4. Layer precedence per name: a team-root or active-namespace item replaces a teamai-shipped default of the same name, as a whole (`src/resources/resolver.ts:528-545`, `src/namespace-resolver.ts:7-8`).
5. Delivery writes only into tool homes resolved by `locate()` (`src/locate.ts:358`) and gated by `writable()` (`src/locate.ts:415`), as `src/resources/skills.ts:243-244` and `src/resources/rules.ts:1158` show.

```
  teamai pull (CLI)            session-start hook
        │                              │
        └──────────────┬───────────────┘
                       ▼
             pull()  src/pull.ts:3777
                       │  refreshTeamRepo (git / http / self)
                       ▼
        for type of resourceTypes  (src/pull.ts:2589)
                       │
          getHandler(type)  src/resources/index.ts:36
                       │
     scanTeamForPull ──┤── pullItem(item)  src/pull.ts:2865
                       ▼
     locate(tool, res, install) → writable() → tool home file
                       │
                       ▼
     delivery ledger (delivered-copies.ts) and checkout record
```

## 🏗️ Architecture Design
### Sub-modules
| Module | Role | Key symbols (file:line) |
|---|---|---|
| Pull driver | Runs the refresh, the per-type loop, cleanup, post-pull checks | `pull` (`src/pull.ts:3777`), `pullForScope` (`src/pull.ts:1866`), `refreshTeamRepo` (`src/pull.ts:174`) |
| Handler registry | One handler per resource type | `handlers` object and `getHandler` (`src/resources/index.ts:14-38`), `getAllHandlers` (`src/resources/index.ts:40`) |
| Handler contract | Abstract methods every handler implements | `ResourceHandler` (`src/resources/base.ts:36`): `scanLocalForPush` (:43), `scanTeamForPull` (:53), `pushItem` (:61), `pullItem` (:72), `removeItem` (:83) |
| Layer resolver | Team root, namespaces, shipped defaults | `Resources` object (`src/resources/resolver.ts:685`), `survey` (`src/resources/resolver.ts:528`), `pick` (`src/resources/resolver.ts:564`) |
| Namespace rule | Which namespace directories are active | `isActiveNamespace` (`src/namespace-resolver.ts:33`), `resolveNamespacedItems` (`src/namespace-resolver.ts:146`) |
| Delivery ledger | Hash of each file teamai wrote, so member edits are detected | `DeliveredHashes` (`src/resources/delivered-copies.ts:27`), `DeliveredFile` (`src/resources/delivered-copies.ts:34`) |
| Tombstones | Names removed from the team, deleted locally on a later pull | `TOMBSTONE_FILE = '.removed'` (`src/resources/base.ts:12`), `addTombstone` (`src/resources/base.ts:165`) |
| Placement | Where each tool takes each resource | `locate` (`src/locate.ts:358`), `writable` (`src/locate.ts:415`), `writesOf` (`src/locate.ts:435`) |

### Notes on the architecture map
- The map cited `src/resources/base.ts:172` as a write into tool homes. That line writes the tombstone file `<localPath>/<type>/.removed` (`src/resources/base.ts:165-172`). It is a write inside the team clone. Tool-home writes happen in each handler through `locate()` and `writable()`.

## 📊 Data Model
Resource Sync has no database. Its state is files and JSON records.

| Record | Location (code) | Content |
|---|---|---|
| Team clone | `localConfig.repo.localPath` (`src/resources/base.ts:165`) | Team repo tree, read by the resolver. |
| Tombstones | `<localPath>/<type>/.removed` (`src/resources/base.ts:12`, `:165-172`) | Sorted newline list of removed names. |
| Delivery ledger | `DeliveredHashes`, sha256 per absolute destination file (`src/resources/delivered-copies.ts:27`) | What teamai last wrote. A copy is a member edit only when it differs from its record and from what pull would write now (`src/resources/delivered-copies.ts:58`). |
| Checkout record | `lastPullByWorkspace[key].places` (`src/resources/places.ts:11`) | Per resource, the place each tool took it at the last full pull. |
| Last-fetch stamp | `last-fetch.json` next to the clone (`src/pull.ts:133-135`) | Time of the last team fetch, read by the TTL check. |
| Workflow cache | `<dataHome>/workflows/cache/<name>.json` (`src/workflow/cache.ts:101`, `:105`) | Team workflow definitions written by pull's sync (`src/workflow/cache.ts:298`). A run reads them here, not from the clone (`loadCachedWorkflow`, `src/workflow/cache.ts:173`); teamai's default runs only when this cache holds no team version of the name (`src/workflow/cache.ts:173-186`). |

Data flow: team clone → resolver survey → desired items → `pullItem` → tool-home file, with the ledger hash recorded for each file teamai wrote.

## 🔌 Interface Design
### External (CLI and hook)
| Interface | Signature or form | Source |
|---|---|---|
| `teamai pull` | Options `--silent`, `--force`, `--team-ref <ref>` | `src/index.ts:269-273` |
| Session-start pull | `pull({ silent: true, sessionStart: true })` | `src/hook-handlers.ts:153` |
| Pull function | `pull(options: GlobalOptions, result?: PullOutcome): Promise<void>` | `src/pull.ts:3777` |
| Handler lookup | `getHandler<TType extends ResourceType>(type: TType)` | `src/resources/index.ts:36` |
| Handler contract | `pullItem(item, freshConfig, localConfig, ledger)` among five abstract methods | `src/pull.ts:2865`, `src/resources/base.ts:72` |

### Error and refusal messages
| Condition | Message (abbreviated) | Source |
|---|---|---|
| `--team-ref` with `--dry-run` | "--team-ref cannot be previewed: a dry run would show the workspace's current team revision" | `src/pull.ts:3790` |
| http team repo without a key | "No API key configured. Re-run `teamai init --http <url> --token <key>` or set TEAMAI_API_TOKEN." | `src/pull.ts:183` |

## ⚙️ Core Flows
### Flow A: `teamai pull` (scope pull)
1. The `pull` command runs with `--silent`, `--force`, `--team-ref` and calls `pull()` (`src/index.ts:269-283`).
2. `pull()` rejects a dry run with `--team-ref` (`src/pull.ts:3790`) and resets the team warning state once per pull (`src/pull.ts:3777-3800`).
3. `refreshTeamRepo()` branches on `localConfig.repo.kind`: `http` returns with no clone (`src/pull.ts:188`), `self` reads HEAD and does not run `git pull` (`src/pull.ts:192-194`), and `git` runs the fetch (`src/team-ref.ts:109`, called from `src/pull.ts:253`).
4. `pullForScope()` runs the per-type loop over `resourceTypes` (`src/pull.ts:1866`, `src/pull.ts:2589`).
5. For each type, `getHandler(type)` is called (`src/pull.ts:2589-2591`).
6. `handler.scanTeamForPull()` lists the desired items (`src/pull.ts:2804`).
7. Each item is written through `handler.pullItem()` inside `locatingOnce` (`src/pull.ts:2865`).
8. After the loop, `cleanupTombstonedResources()` removes tombstoned names (`src/pull.ts:2910`).

An empty resource type prints nothing: the loop skips it when it has no items (`src/pull.ts:2807-2809`), so a pull of an empty team repo reports no per-type lines.

### Flow B: session-start hook
1. The hook calls `buildHandlerRegistry()`, which registers `pullHandler` for `session-start` in the background (`src/hook-handlers.ts:1354-1360`).
2. `pullHandler` runs `pull({ silent: true, sessionStart: true })` unless a checkout needs preparation (`src/hook-handlers.ts:152-153`).

```mermaid
sequenceDiagram
  participant Hook as session-start hook
  participant Pull as pull()
  participant Git as team clone
  participant H as handler(type)
  participant Tool as tool home
  Hook->>Pull: pull({ silent, sessionStart })
  Pull->>Git: refreshTeamRepo (TTL / cooldown check)
  loop each resource type
    Pull->>H: getHandler(type).scanTeamForPull()
    Pull->>H: pullItem(item)
    H->>Tool: locate() then writable() then write
  end
  Pull->>Pull: cleanupTombstonedResources()
```

### Flow C: refresh decision
1. A fetch within the 24 h TTL is skipped for an inline pull (`src/pull.ts:231-236`, `src/types.ts:458`).
2. A session-start pull within 60 s of a fetch reuses the clone (`src/pull.ts:242-246`).
3. A `--force` or `--team-ref` pull skips the session-start cooldown (`src/pull.ts:240-242`).
4. A git submodule failure keeps the old revision so the next pull retries (`src/pull.ts:162-165`).

### Exception handling
- The partition sync lock is waited on for at most `INLINE_LOCK_WAIT_MS` (60 s) or the fetch timeout override (`src/pull.ts:138`, `src/pull.ts:3880`).
- A copy with no ledger record is kept, not overwritten or deleted (`src/resources/delivered-copies.ts:16-23`).
- Uninstall reads the same ledger to decide which copies to remove (`src/uninstall.ts:1215`, `src/uninstall.ts:1492`, `src/uninstall.ts:1509`).

## 🔧 Configuration
| Item | Default | Description | Impact scope | Source |
|---|---|---|---|---|
| `SOURCE_PULL_TTL_MS` | 24 h | Refetch window for an inline pull | Team clone freshness, all scopes | `src/types.ts:458` |
| `SESSION_START_FETCH_COOLDOWN_MS` | 60 000 ms | Session-start pull reuses a fetch within this window | Session startup latency | `src/pull.ts:141` |
| `INLINE_LOCK_WAIT_MS` | 60 000 ms | How long an inline pull waits for the partition lock | Concurrent pulls | `src/pull.ts:138` |
| `--team-ref <ref>` | unset | Pins the workspace to a branch, tag or commit; default branch unpins | Workspace revision | `src/index.ts:273` |
| `--force` | off | Skips the unchanged-revision fast path, so the full sync runs even if the repo is unchanged, and skips the session-start cooldown. It does not skip the team fetch: the 24 h TTL skip needs the internal `inline` option, which `teamai pull` never sets | Whole scope | `src/index.ts:272`; `src/pull.ts:2324`, `:240-242`, `:230`; `inline` option at `src/types.ts:1904` |
| `TEAMAI_API_TOKEN` | unset | API key read for http team repos | http mode only | `src/pull.ts:183` |
| `sharing.docs.localDir` | `.teamai/docs/` in a workspace | Where team docs land | Docs resource | `src/index.ts:270` |

## 📈 Monitoring and Alerting
- Post-pull checks are reported by `reportPostPullChecks()` (`src/pull.ts:4686`).
- A git hook failure is surfaced once per pull by `mentionGitHookFailure()` (`src/pull.ts:3758`).
- Warnings are emitted once per pull, through `resetWarnOnce()` at the start of `pull()` (`src/pull.ts:3797-3800`).
- No metrics or alerts are emitted by these modules (grep for `metric` and `telemetry` in the pull, resources and workflow paths returns no hits).

## 🐛 Common Issues and Troubleshooting
| Symptom | Cause | Where to look |
|---|---|---|
| `--team-ref` refused on dry run | A preview would show the current revision, not the pinned one | `src/pull.ts:3790` |
| http pull fails with "No API key configured" | `TEAMAI_API_TOKEN` or stored token is missing | `src/pull.ts:183` |
| A skill or rule edit is not overwritten by pull | The copy differs from its ledger record and from what pull would write now, so teamai treats it as the member's | `src/resources/delivered-copies.ts:58` |
| A team change does not show at session start | The clone was fetched within 60 s, so the session-start pull reused it | `src/pull.ts:242-246` |
| Removed resource still present | Tombstone not written or cleanup skipped | `src/resources/base.ts:165-172`, `src/pull.ts:2910` |
| Architecture map says base.ts writes tool homes | Map citation was wrong; base.ts:172 writes the clone's tombstone file | `src/resources/base.ts:165-172` |

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version, generated from code at the baseline above.
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (main)
