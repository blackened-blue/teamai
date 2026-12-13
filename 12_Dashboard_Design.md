# Dashboard Internal Design
<!-- search-anchor: dashboard, teamai dashboard, startDashboard, handleRequest, api routes, SSE, events.jsonl, /events, /kb-report, local web UI, 127.0.0.1, port 3721, isLocalWrite -->
> Project: teamai-cli | Version: 0.22.0 (package.json) | Code size: src/dashboard.ts 1,065 lines, src/dashboard/*.ts 34 files (7,929 lines) | Repository: https://github.com/Tencent/teamai-cli | Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f
> Architecture layer: L1 Entry (C4) | Criticality: P2
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.4 Dashboard](./teamai-cli-Technical-Architecture.md#44-dashboard)

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | Local web UI and JSON API (`teamai dashboard`) on `127.0.0.1`: reads the machine's session events and each workspace's teamai config, serves 24 API routes, pushes session updates over SSE, and accepts a few local POST writes. |
| **Architecture layer** | L1 Entry → started by the CLI command `dashboard`; reads through C1 collectors, C2 resource inventory, C3 workflow run records and C8 scorer and benchmark views. |
| **Upstream components** | C1 CLI core (CALL: `src/index.ts:1451` `.command('dashboard')` imports `startDashboard` at `:1455`); C5 Hooks (events written by `dashboardReportHandler`, `src/hook-handlers.ts:542`); the browser page served at `/` (`src/dashboard.ts:512`); C8 Sessions and scoring (reverse link from 09) |
| **Downstream components** | C1 (CALL: `src/dashboard-collector.ts` `readEvents`, `src/dashboard-html.ts:7` `getDashboardHtml`); C2 Resource sync (CALL: `src/dashboard/resources.js`, `layered-resources.js`, `resources-skills.js`, `distribution.js` and `config.js`, `resources/desired.js`, `workspace-children.js`); C3 Workflow engine (CALL: `src/dashboard/workflow-runs.js`, `:278`, `:329`); C8 Sessions and scoring (CALL: `src/dashboard/scorers.js` `:399`, `src/dashboard/benchmarks.js` `:476`, `src/dashboard/session-sharing.js` `:631`); C12 Shared utilities (CALL: `@teamai/shared/log`); C6 Git providers (reverse link from 03); C9 Tool adapters (reverse link from 04) |
| **Code entry** | `src/index.ts:1451` → `startDashboard(port)` (`src/dashboard.ts:52`) → `createServer((req,res) => handleRequest(req,res))` (`:1011-1013`) → `handleRequest()` (`:495`) → route branches `:512-983` |
| **Core mechanisms** | (1) Events are watched with `fs.watch` on the events directory (`:133`) and polled with a 1 s `stat` (`:142-144`), and changes are pushed as SSE `data:` lines (`:925`); (2) every non-GET request must pass `isLocalWrite` (`src/dashboard/http.ts:31`, applied at `src/dashboard.ts:505`); (3) short TTL caches: 30 s for workspaces and the KB summary (`:45`, `:71-76`), and per-scope `contextRequests` de-duplication (`:88`) |
| **Mutual exclusion** | Concurrent `/api/context` requests for the same scope share one promise (`src/dashboard.ts:88`, `contextRequests.get(key)` around `:957-965`). The KB summary is cached per 30 s window (`:989-991`). |
| **Data flow** | `~/.teamai/dashboard/events.jsonl` (`src/dashboard-collector.ts:1375`, `src/types.ts:2001`) → `readEvents()` → `scopedEvents(workspace)` (`src/dashboard.ts:79-86`) → per-route aggregation → JSON response; SSE: change → `schedulePush` (`:124`) → `pushSessions` (`:101`) → `data: <sessions>` to each client (`:112`) |
| **Tech stack** | Node `http` (`createServer`, `node:http` loaded lazily at `src/dashboard.ts:1011`), zod (JSON bodies, e.g. `SkillExclusionRequestSchema` at `src/dashboard.ts:43`), TypeScript client code bundled into the page (`src/dashboard-html.ts:6`, "no CDN, framework, or build-time asset copying") |
| **Scheduled tasks** | 2 timers: events poll every 1000 ms (`src/dashboard.ts:142-144`) and PID liveness check every 15000 ms (`:196`, `DASHBOARD_PID_CHECK_INTERVAL_MS` at `src/types.ts:2482`) |

## 📋 Project Overview
1. Presents AI coding session activity, outcomes, trends, token costs, scorers, benchmarks and self-improvement views for the machine and for each workspace (`src/dashboard.ts:531-983`).
2. Shows the resources a workspace receives: rules, layered resources, skills and their exclusions, and the distribution settings (`src/dashboard.ts:664-871`).
3. Shows workflow runs and lets a person answer a waiting step from the page (`src/dashboard.ts:306-372`).
4. Pushes session changes to open pages over SSE (`/events`, `src/dashboard.ts:910-935`).
5. Serves a knowledge-base health report (`/kb-report`, `:938`) and the KB summary (`/api/kb-summary`, `:983`).

Position in the architecture: a read-mostly view on the machine's event log and the workspace configs. The only writes are local, same-origin POSTs that change the member's own exclusions, distribution settings or a waiting workflow step.

```
 browser (page from GET /)            teamai process: src/dashboard.ts (127.0.0.1:3721)
 ──────────────────────────           ──────────────────────────────────────────────────
 fetch GET /api/*  ─────────────────▶ handleRequest (:495)
 fetch POST (JSON, same origin) ────▶   ├─ write guard isLocalWrite (:505)
 EventSource /events ◀──── SSE ─────    ├─ route branches (:512-983)
                                        │     └─ C1 collectors / C2 / C3 / C8 modules
 hooks ──▶ events.jsonl ──fs.watch+poll─┘  schedulePush (:124) → pushSessions (:101)
```

## 🏗️ Architecture Design

### Sub-modules
| Module | Responsibility | Anchor |
|---|---|---|
| `src/dashboard.ts` | Server, routing, caches, SSE, PID monitor, shutdown | `startDashboard` `:52`, `handleRequest` `:495`, `handleDistribution` `:211`, `handleWorkflows` `:306`, `handleScorers` `:380`, `handleSelfImprovement` `:424`, `handleBenchmarks` `:457`, `createServer` `:1011`, `listen` `:1036` |
| `src/dashboard/http.ts` | Write guard and JSON body helpers | `isLocalWrite` `:31`, `readJsonBody` `:51`, `HttpError` `:12` |
| `src/dashboard/workspaces.ts` | Workspace list and per-workspace event scoping | `dashboardWorkspaces` `:63` |
| `src/dashboard/*.ts` (other modules) | One module per view: `token-costs`, `session-sharing`, `member-settings`, `resources`, `resources-skills`, `layered-resources`, `distribution`, `workflow-runs`, `scorers`, `benchmarks`, `self-improvement`, `judging-health`, `delivery`, `handoff-view`, and the view and client modules | `src/dashboard/` (listing) |
| `src/dashboard-html.ts` | Embeds the page (shell, styles, client, locales); the document title is `TeamAI Dashboard` (`:11`) | `getDashboardHtml` `:7` |
| `src/dashboard-collector.ts` | Event store: `getEventsPath` `:1375`, `readEvents`, `appendEvent`, `rebuildSessions` | `:1375` |
| `src/viz.ts` | KB summary, report and dashboard context; loaded by dynamic import from `dashboard.ts` | `generateReportHtml` (imported at `src/dashboard.ts:941`), `getDashboardContext` (`src/dashboard.ts:962`), `getVizSummary` (`src/dashboard.ts:990`) |

### Route table
Total API routes: 24 (17 exact paths, 4 under `/api/distribution`, 3 under `/api/workflows`). Verified from `src/dashboard.ts` route branches; see the interface section.

### Business rules
- **BR-01** Reads are open to any origin (`Access-Control-Allow-Origin: *`); any other method is a write and must pass `isLocalWrite` or receive 403 (`src/dashboard.ts:500-509`).
- **BR-02** `isLocalWrite` requires a JSON content type, a `Host` of `localhost:<port>` or `127.0.0.1:<port>`, and an `Origin` (when sent) that is the same local `http:` origin (`src/dashboard/http.ts:31-45`).
- **BR-03** `?workspace=<id>` must name a known workspace, else 400 `Unknown workspace` (`src/dashboard.ts:520-526`).
- **BR-04** A member's trend and session views count only the member's own sessions; sessions teamai launched are excluded (`src/dashboard.ts:570`).
- **BR-05** A skill exclusion changes only this workspace's delivery, never the team repo, and takes effect on the next pull (`src/dashboard.ts:836-900`, note at `:900`).
- **BR-06** Distribution writes accept only `/preview`, `/roles`, `/projects` with POST (`src/dashboard.ts:218-220`).
- **BR-07** A workflow answer (`POST /api/workflows/respond`) needs an `Origin` header, else 403 (`src/dashboard.ts:362`).
- **BR-08** Handler failures are logged with `log.debug` and answered with a generic message, not the stack (`src/dashboard.ts:371`, `:415`, `:490`, `:1019`).
- **BR-09** The server binds to `127.0.0.1` only (`src/dashboard.ts:1036`).
- **BR-10** Workspace membership is re-derived on a 30 s TTL, so a workspace installed after boot appears without a restart (`src/dashboard.ts:71-76`).

## 📊 Data Model
No database and no SQL DDL. The data is the event log and the views derived from it.

```
events.jsonl   (~/.teamai/dashboard/events.jsonl; src/dashboard-collector.ts:1375, src/types.ts:2001-2002)
  one JSON object per line: DashboardEvent (src/types.ts; the session, tool and event fields are read by rebuildSessions)
requests.jsonl (~/.teamai/dashboard/requests.jsonl; src/dashboard-collector.ts:1379)
  local request records read by readLocalRequestRecords (used by /api/tokens, src/dashboard.ts:615)
```

Views are built on each request from the events (`scopedEvents`, `src/dashboard.ts:79-86`) or served from TTL caches. Response shapes are the TypeScript types in `src/dashboard/*.ts`; the full field list of each was not traced here.

Data flow:
```
hook (dashboard-report) ──▶ appendEvent ──▶ events.jsonl ──▶ readEvents ──▶ scopedEvents ──▶ route JSON

Other `appendEvent` callers: the dashboard report (`src/dashboard-collector.ts:2826`), the session outcome in contribute (`src/contribute.ts:189`) and in session-outcomes (`src/session-outcomes.ts:419`), and the dashboard exit event (`src/dashboard.ts:184`).
                                                   └── fs.watch / 1 s stat ──▶ schedulePush ──▶ SSE clients
```

## 🔌 Interface Design

### API routes (HTTP, 24)
The reconciliation baseline is 24 (`_review/interface-inventory.json`, "Dashboard"). The table lists 24 rows.

Interface reconciliation (HTTP): baseline `scanned` = 24, documented `API-xx` rows = 24, `gap = scanned - documented` = 0 → ✅ coverage complete. The four `NA-xx` rows are non-API routes and are not counted. Lines are the route branch in `src/dashboard.ts`.

| ID | Method | Path | Handler / module | Response | Line |
|---|---|---|---|---|---|
| API-01 | GET | `/api/workspaces` | `dashboardWorkspaces` (`dashboard/workspaces.ts`) | workspace list without config and roots | `:531` |
| API-02 | GET | `/api/sessions` | `scopedEvents` + `rebuildSessions` (`:542`) | sessions for the selected workspace | `:538` |
| API-03 | GET | `/api/outcomes` | `SessionOutcomes.summarize` | outcome summary per workspace | `:553` |
| API-04 | GET | `/api/trends` | `aggregateDailySessions`, `summarizeTrendWindow` | daily trend snapshots for the member's own sessions | `:568` |
| API-05 | GET | `/api/tokens` | `summarizeTokenCosts` (`dashboard/token-costs.ts`) | token cost summary; `days` and `scope` query | `:602` |
| API-06 | GET | `/api/session-sharing` | `readSessionSharing` (`dashboard/session-sharing.ts`) | session sharing state | `:627` |
| API-07 | GET | `/api/member-settings` | `readMemberSettingsPanel` (`dashboard/member-settings.ts`) | member settings panel, `configured: false` when none | `:648` |
| API-08 | GET | `/api/resources/rules` | `collectRulesInventory` (`dashboard/resources.ts`) | rules inventory for the workspace | `:664` |
| API-09 | GET | `/api/resources/layered` | `collectLayeredResources` (`dashboard/layered-resources.ts`) | resource layers (default, team root, namespace) | `:703` |
| API-10 | GET | `/api/distribution` | `handleDistribution` → `readDistribution` (`dashboard/distribution.ts`) | distribution settings (dispatch base, route `''`, GET only) | `:731` (dispatch), `:229` (handler) |
| API-11 | POST | `/api/distribution/preview` | `previewDistribution` | preview of a distribution change | `:731` (dispatch), `:238` (handler) |
| API-12 | POST | `/api/distribution/roles` | `saveRoles` | saves role distribution | `:731` (dispatch), `:252` (handler) |
| API-13 | POST | `/api/distribution/projects` | `saveProjects` | saves project distribution | `:731` (dispatch), `:253` (handler) |
| API-14 | GET | `/api/workflows` | `handleWorkflows` (route `''`) → `listLocalRuns` (`dashboard/workflow-runs.ts:364`), `reportedHistory` (`dashboard.ts:294`), `judgingHealth` (`dashboard/judging-health.ts:116`); the reported path refreshes through `listReportedRuns` (`:278-280`) | workflow run list | `:737` (dispatch), `:332` (handler) |
| API-15 | GET | `/api/workflows/run` | `handleWorkflows` → run detail (`?source=reported\|local`) | one run's detail, or 404 | `:737` (dispatch), `:349` (handler) |
| API-16 | POST | `/api/workflows/respond` | `runs.answerFromDashboard` (`dashboard/workflow-runs.ts:608`) | answers a waiting step; needs `Origin` | `:737` (dispatch), `:315` (method), `:363` (handler) |
| API-17 | GET | `/api/scorers` | `handleScorers` → `scorerResults` (`dashboard/scorers.ts`) | scorer results by query | `:743` |
| API-18 | GET | `/api/self-improvement` | `handleSelfImprovement` → `selfImprovementView` (`dashboard/self-improvement.ts`) | self-improvement view | `:749` |
| API-19 | GET | `/api/benchmarks` | `handleBenchmarks` → `benchmarkHistory` (`dashboard/benchmarks.ts`) | benchmark history by query | `:755` |
| API-20 | GET | `/api/resources/skills` | `collectSkillsInventory` (`dashboard/resources-skills.ts`) | skill names and metadata (no SKILL.md bodies) | `:761` |
| API-21 | GET | `/api/resources/skills/detail` | `skillDetail` | one skill's metadata; unknown name is an error | `:797` |
| API-22 | POST | `/api/resources/skills/exclusions` | `setSkillExclusion` | writes this workspace's exclusion; `note: applies on the next pull` | `:836` |
| API-23 | GET | `/api/context` | `getDashboardContext` (`src/viz.ts`, imported at `src/dashboard.ts:962`) with a per-scope cache | context for the workspace | `:953` |
| API-24 | GET | `/api/kb-summary` | `getVizSummary` (`src/viz.ts`, imported at `src/dashboard.ts:990`) with a 30 s cache | knowledge-base summary | `:983` |

### Non-API routes (not counted in the 24)
| ID | Method | Path | Purpose | Line |
|---|---|---|---|---|
| NA-01 | GET | `/` and `/index.html` | Dashboard HTML page (`getDashboardHtml`) | `:512-516` |
| NA-02 | GET | `/events` | SSE stream (`text/event-stream`); sends the initial session list (`:925`), then a `data:` push on change | `:910-935` |
| NA-03 | GET | `/kb-report` | Knowledge-base health report HTML (`generateReportHtml`) | `:938-950` |
| NA-04 | OPTIONS and others | any | Any non-GET method without a local origin gets 403 | `:505-509` |

### Error responses
| Status | Body | When | Line |
|---|---|---|---|
| 403 | `{"error":"Write requests must come from the local dashboard."}` | non-GET request failing `isLocalWrite` | `src/dashboard.ts:507` |
| 403 | `Answer HITL requests from the dashboard page.` | `/api/workflows/respond` without `Origin` | `:362` (via `HttpError`) |
| 400 | `{"error":"Unknown workspace"}` | `?workspace=` names no workspace | `:526` |
| 400 | `{"ok":false,"error":"invalid_json"}` / `invalid_request` | exclusion body not JSON (`:853`), or not matching `SkillExclusionRequestSchema` or no workspace config (`:863`) | `src/dashboard.ts:853`, `:863` |
| 404 | `{"error":"Not supported."}` for an unknown distribution or workflow sub-route; `text/plain` `Not Found` for any other path | unknown distribution or workflow sub-route; any other path | `:221`, `:318`; `:1004-1006` |
| 405 | `{"error":"Not supported."}` | wrong method on a route | `:221`, `:324`, `:387`, `:431`, `:464` |
| 500 | `{"error":"Internal error"}` | unhandled request error | `:1019` |

## ⚙️ Core Flows

### Flow A: a write request (POST `/api/resources/skills/exclusions`)
```mermaid
sequenceDiagram
    participant Page as dashboard page
    participant Server as handleRequest
    participant Guard as isLocalWrite
    participant Mod as setSkillExclusion
    Page->>Server: POST /api/resources/skills/exclusions (JSON, Origin, Host)
    Server->>Guard: method !== GET → isLocalWrite(req, port)
    Guard-->>Server: true (same local origin)
    Server->>Server: readJsonBody → SkillExclusionRequestSchema.safeParse (400 invalid_request on failure)
    Server->>Mod: setSkillExclusion(teamConfig, config, name, excluded, ctx)
    Mod-->>Server: result (ok or unknown_skill)
    Server-->>Page: JSON + note "applies on the next pull"
```

### Flow B: a read request (GET `/api/sessions`)
1. `handleRequest` builds the URL and sets CORS `*` (`src/dashboard.ts:495-502`).
2. GET passes the write guard without a check (`:505`).
3. `?workspace` resolves through `getWorkspaces(await readEvents(eventsPath))` (`:520-522`); an unknown id returns 400 (`:524-527`).
4. The branch for `/api/sessions` reads the scoped events and the outcomes and writes the sessions as JSON (`:538-551`).
5. Errors in a route are caught, logged with `log.debug`, and answered with that route's generic 500 body (`:371`, `:415`, `:490`).

### Flow C: session change to SSE
1. `fs.watch` on the events directory fires; a filename other than `events.jsonl` is ignored (`src/dashboard.ts:133-136`).
2. `schedulePush` (`:124-131`) debounces for 200 ms, then `pushSessions` (`:101`) rebuilds the sessions (`:107`) and writes `data: <json>\n\n` to each client, scoped to the client's workspace (`:111-113`).
3. Independently, every 1 s `eventsStamp()` compares inode, size and mtime with the last push and calls `schedulePush` on a mismatch (`:142-144`), because FSEvents can lag on a busy disk, where an append once went unreported for over 20 s (comment at `:137-140`). The poll's push also waits for the 200 ms debounce of `schedulePush` (`:124-131`).
4. Every 15 s `checkPids` ends sessions whose monitor process is gone (`:196`, `:156`, `:168`).

### Flow D: start and stop
1. `teamai dashboard [-p port]` parses the port with `parseIntOption('--port', ..., 0, 65535)` (`src/index.ts:1456`).
2. `startDashboard` ensures the events directory and file exist (`src/dashboard.ts:57-65`).
3. `server.listen(port, '127.0.0.1')` (`:1036`). On `EADDRINUSE` it logs the port and exits 1 (`:1026-1031`).
4. SIGINT and SIGTERM call `shutdown` (`:1057-1058`): close the watcher, clear the intervals, end SSE clients, close the server, exit 0 (`:1043-1055`).
5. An uncaught exception is logged and triggers `shutdown` (`:1061-1064`).

## 🔧 Configuration
| ID | Item | Default | Description | Impact scope | Anchor |
|---|---|---|---|---|---|
| CF-01 | `teamai dashboard --port` | 3721 | Port to bind on 127.0.0.1 | this process | `src/index.ts:1453`, `src/types.ts:2467` |
| CF-02 | Port range | 0-65535 | Accepted by `parseIntOption` | this process | `src/index.ts:1456` |
| CF-03 | `KB_SUMMARY_TTL_MS` | 30000 ms | TTL for workspaces, KB summary, context and scorer refresh | response freshness | `src/dashboard.ts:45` |
| CF-04 | Events poll | 1000 ms | `stat` poll that pushes changes fs.watch missed | SSE latency | `src/dashboard.ts:142-144` |
| CF-05 | `DASHBOARD_PID_CHECK_INTERVAL_MS` | 15000 ms | PID liveness check | session end detection | `src/types.ts:2482`, `src/dashboard.ts:196` |
| CF-06 | Machine dashboard dir | `<teamai home>/dashboard` | Holds `events.jsonl` and `requests.jsonl` | every view | `src/types.ts:2001-2003`, `src/dashboard-collector.ts:1375` |
| CF-07 | Bind address | `127.0.0.1` | The only interface served | network exposure | `src/dashboard.ts:1036` |
| CF-08 | CORS | `Access-Control-Allow-Origin: *` | Reads from any origin | read exposure | `src/dashboard.ts:499` |
| CF-09 | Workspace config | per workspace | Source of distribution, rules, skills and exclusions | the views and writes | `src/dashboard.ts:520-524` (workspace lookup) |

The port and TTLs take effect when the process starts. Event changes take effect at the next SSE push (within 1 s).

## 📈 Monitoring and Alerting
- **Request failures** are logged to `~/.teamai/debug.log` through `log.debug` with the path (`src/dashboard.ts:371`, `:415`, `:490`).
- **Startup messages** name the URL, then "Watching for AI coding session events" (`src/dashboard.ts:1037-1039`).
- **Port conflict** prints the port and the next port to try (`src/dashboard.ts:1027-1030`).
- No metrics export and no alerting.

## 🐛 Common Issues and Troubleshooting
1. **"Port 3721 is already in use".** Another dashboard or process holds the port. Use `--port` (`src/dashboard.ts:1027-1030`).
2. **POST returns 403 "Write requests must come from the local dashboard."** The request lacks a JSON content type, a local Host, or a local Origin. Use the page itself (`src/dashboard/http.ts:31-45`, `src/dashboard.ts:505-509`).
3. **Workflow answer returns 403 "Answer HITL requests from the dashboard page."** The request has no `Origin` header (`src/dashboard.ts:362`).
4. **`Unknown workspace` for a workspace just installed.** The workspace list is cached for up to 30 s (`src/dashboard.ts:71-76`); reload after that.
5. **Trends do not show a session teamai launched.** That is intended: the member's view excludes launched sessions (`src/dashboard.ts:570`).
6. **Skill exclusion has no effect yet.** It applies on the next pull (`src/dashboard.ts:900`).
7. **The page is stale.** SSE pushes on change within 1 s; on a busy disk the stat poll covers a missed fs.watch event (`src/dashboard.ts:137-144`).

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version, component C4 (Dashboard), 24 API routes recorded.

> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (main)
