# CLI Behaviour Reference: Dashboard, Contribute and Recall, Import, Codebase, Review, CI
<!-- search-anchor: CLI Behaviour Reference: Dashboard, Contribute and Recall, Import, Codebase, Review, CI, src/index.ts, src/dashboard.ts, src/contribute.ts, src/import.ts, src/recall.ts, src/ci/extract-mr.ts, src/import-from-mr.ts, src/votes.ts, src/codebase-cmd.ts, src/import-from-repo.ts, patchManagedSection, ImportInputError, teamai-learnings, deep-enrich, isLocalWrite, readableReportsWorktree, session_outcome, migrateSelfModeGitignore, queryCodeKnowledge, loadOrBuildScopeIndex, writePromotion, promote-category -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md) (chapter 4.1 CLI core)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Describes what each CLI command prints, returns as exit code, refuses, and writes to disk |
| **Architecture layer** | L1 entry (CLI core) with its command groups mapped to components |
| **Upstream components** | Shell and AI tools that run `teamai`; hook callbacks through `teamai hook-dispatch` |
| **Downstream components** | Each command's implementing component, listed in the summary table |
| **Code entry** | Command registrations in `src/index.ts`, with handlers in the files cited per command |
| **Core mechanisms** | Commander registration; exit codes set by handlers or the top-level error mapping |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per command in its "Writes" entries |
| **Tech stack** | TypeScript, Node.js, Commander |
| **Scheduled tasks** | None stated |



**Scope.** What each command prints, its exit codes, its refusal rules and what it writes. It adds behaviour to `16_CLI_Command_Reference.md` sections 17 to 22, which list names, options and registrations only.

**Code read.** `/Users/blackened-blue/Desktop/codespaces/teamai-cli` at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read-only: no command was run and no file in the repository was changed.

**Citations.** `path:line`, path relative to the repository root. Every cited line was re-read at this commit. A claim not traced to code is named as such.

---

## 0. Global rules

| # | Rule | Source |
|---|---|---|
| G1 | A thrown error prints one line on stderr and exits 1. | `src/index.ts:91-97`, `:2726-2728` |
| G2 | `log.error` followed by a plain `return` sets no exit code: exit 0, so a script sees success after a logged error. Marked **exit 0 (silent)** below, the label for this case only. | e.g. `src/contribute.ts:338-341` |
| G3 | `process.exitCode = 1` is the usual explicit failure. | e.g. `src/contribute.ts:370` |
| G4 | A started workflow run exits with the run's code: 1 unless it succeeded, then its `outputs.exit_code` (default 0). | `src/workflow-commands.ts:957-961` |
| G5 | A workflow refused before it starts prints the reason and exits 1. | `src/workflow-commands.ts:826-827`, `:839-843` |
| G6 | A step verb prints one JSON answer on stdout. Errors exit 1; an `ImportInputError` exits 65 (`INPUT_REJECTED_EXIT`). | `src/index.ts:1722-1740`, `:1979-1982`; `src/workflow/protocol.ts:1099` |
| G7 | A missing init prints `teamai is not initialized. Run \`teamai init\` first.` and exits 1 (via G1, or via `reportNotInitialized` where wrapped). | `src/config.ts:895`; `src/index.ts:66-76` |

---

## 1. Summary

| Command | Purpose | Success exit | Refusal exit | Main writes |
|---|---|---|---|---|
| `dashboard` | Serve the session dashboard on 127.0.0.1 | runs until stopped; signal exits 0 | 1 (bad port, port in use) | `~/.teamai/dashboard/events.jsonl` |
| `dashboard-report` (hidden) | Hook: append one session event from STDIN | 0 | 0 (silent) | `events.jsonl` |
| `contribute` | Queue a learning file and publish it | 0 | 1 (namespace, queue busy, read-only, no init); 0 (silent) for usage, unreadable, empty | pending queue, `teamai-learnings` branch, `events.jsonl` |
| `recall` | Search learnings and codebase pages | 0 | 1 (no query, unreadable config) | `recall.jsonl`, quality cache, votes, index |
| `recall enable` / `disable` / `status` | Toggle or show recall | 0 | 1 (thrown) | local config, delivered files |
| `recall feedback` | Record one upvote or downvote | 0 | 1 | votes YAML |
| `recall maintenance` | Prune, confidence write-back, draft updates | 0 | 1 (lock refusal) | learnings files, `.draft.md`, learnings branch |
| `recall promote` | List candidates or start a promotion | 0 | 1 (not a candidate) | promotion PR, learning mark |
| `import` | Import from `--dir`, `--from-repo`, `--from-mr`, others | run's code | 1 (no init, unsupported URL, missing dir, lock held); 0 (silent) with no source | `teamwiki/`, repo cache, queue, pushes |
| `codebase` | Lint, status, reconcile, deep-enrich | 0 | 1 (any high lint issue; status or reconcile without teamwiki) | `--reconcile`, `--deep-enrich` only |
| `deep-enrich` (hidden) | Deep-enrich one project | run's code | 1 | `evidence/code/<project>/docs/` |
| `review` | List, show, apply, reject; `--branch` health check | 0 | 1 (`--branch` fail finding; bad `--max-risk`) | `.teamai/pending-review.jsonl`, target doc |
| `ci extract-mr` | Extract a learning from an MR | run's code | 1 (write mode without `--team-repo`) | MR comment, team repo |

---

## 2. dashboard

**Purpose.** Serve the dashboard page, its JSON API and an SSE stream on `127.0.0.1`.

**Options.** `-p, --port <port>`, default 3721 (`src/index.ts:1453`, `src/types.ts:2467`), parsed as an integer 0-65535 (`src/index.ts:1456`, `src/cli-int.ts:7-15`). Port 0 is accepted and printed as is.

**Success output.** `Dashboard running at http://localhost:<port>` (`src/dashboard.ts:1037`), `Watching for AI coding session events...` (`:1038`), `Press Ctrl+C to stop.` (`:1039`).

**Exit codes.**

| Condition | Exit | Message | Source |
|---|---|---|---|
| Port not an integer or outside 0-65535 | 1 | `--port must be an integer between 0 and 65535` | `src/cli-int.ts:7-13`; `src/index.ts:91-97` |
| `EADDRINUSE` | 1 | `Port <n> is already in use.` and two hints | `src/dashboard.ts:1025-1031` |
| SIGINT or SIGTERM | 0 | `Shutting down dashboard...` | `src/dashboard.ts:1043-1058` |
| Uncaught exception | **0** (observed) | `Dashboard crashed: <message>`, then the same shutdown | `src/dashboard.ts:1061-1064`, `:1054` |

**Refusal rules.**
- Any method other than GET or HEAD, including the `OPTIONS` preflight, is refused unless `isLocalWrite` passes: **HTTP 403**, `{"error":"Write requests must come from the local dashboard."}` (`src/dashboard.ts:505-510`).
- `isLocalWrite` needs `Content-Type: application/json`, `Host` of `localhost:<port>` or `127.0.0.1:<port>`, and `Origin` either absent or the same local `http:` host (`src/dashboard/http.ts:31-48`, `:34`). A non-JSON POST from localhost is also 403.
- `?workspace=<id>` unknown: **HTTP 400** `{"error":"Unknown workspace"}` (`src/dashboard.ts:520-529`).
- Write bodies: over 64 KB, not JSON, or not an object: **HTTP 400** (`src/dashboard/http.ts:19`, `:60`, `:69`, `:74`).

**Routes and response codes.** Every response carries `Access-Control-Allow-Origin: *` (`src/dashboard.ts:499`). "any" means no method check, so the GET payload is returned for any method that passed the write gate (observation O2).

| Route | Method | Responses | Source |
|---|---|---|---|
| `/`, `/index.html` | GET | 200 HTML | `src/dashboard.ts:512-518` |
| `/api/workspaces` | any | 200 | `src/dashboard.ts:531-536` |
| `/api/sessions` | any | 200; 500 | `src/dashboard.ts:538-551` (`:546-547`) |
| `/api/outcomes` | any | 200; 500 | `src/dashboard.ts:553-566` (`:561-562`) |
| `/api/trends` | any | 200; 500 | `src/dashboard.ts:568-600` (`:595-596`) |
| `/api/tokens` | any | 200; 400 unless `days` is 7, 30 or 90; else error status or 500 | `src/dashboard.ts:602-625` (`:607`, `:619-621`) |
| `/api/session-sharing` | any | 200; 500 | `src/dashboard.ts:627-646` (`:641-642`) |
| `/api/member-settings` | any | 200; 500 | `src/dashboard.ts:648-661` (`:657-658`) |
| `/api/resources/rules` | any | 200; 500 | `src/dashboard.ts:664-700` (`:696-697`) |
| `/api/resources/layered` | any | 200; 500 | `src/dashboard.ts:703-730` (`:724-725`) |
| `/api/distribution`, `/preview`, `/roles`, `/projects` | GET on root; POST on the three writes | GET 200; POST 200 after save; 400 no teamai config or body error; 404 unknown sub-route; 405 wrong method; 500 otherwise | `src/dashboard.ts:211-272`, `:731-735` (`:220-221`, `:241`, `:250`, `:264`, `:270`) |
| `/api/workflows`, `/run` | GET | 200; 404 `This run is not in the selected workspace.`; 405 other methods | `src/dashboard.ts:306-357` (`:323-327`, `:354`) |
| `/api/workflows/respond` | POST | 200; **403** `Answer HITL requests from the dashboard page.` without `Origin`; 400; 500 | `src/dashboard.ts:359-372` (`:362`, `:372`) |
| `/api/scorers` | GET | 200 (`configured:false` without config); 405; error status or 500 | `src/dashboard.ts:380-416` (`:386-389`, `:392-395`) |
| `/api/self-improvement` | GET | 405 other methods (`src/dashboard.ts:431`); 200 `{configured:false}` without a workspace config (`:436-437`); 200 `{configured:true, ...view}` (`:448`); 500 `Failed to load self-improvement.` (`:451`) | `src/dashboard.ts:424-451` |
| `/api/benchmarks` | GET | 200; 405 other methods; error status or 500 | `src/dashboard.ts:457-491` (`:463-466`, `:490-491`) |
| `/api/resources/skills`, `/detail` | any | 200 (`configured:false` without config); 500 | `src/dashboard.ts:761-834` (`:768-773`, `:788-792`, `:827-831`) |
| `/api/resources/skills/exclusions` | POST; others fall through to 404 | 200 `note:"applies on the next pull"`; 400 `invalid_json`; 400 `invalid_request`; 400 `unknown_skill`; 404 when not saved; 500 | `src/dashboard.ts:836-907` (`:852-854`, `:862-865`, `:877-881`, `:888-893`, `:898-905`) |
| `/events` | any | 200 `text/event-stream`: current sessions, then one frame per change | `src/dashboard.ts:910-935` |
| `/kb-report` | any | 200 HTML; 500 text | `src/dashboard.ts:938-951` (`:946-948`) |
| `/api/context`, `/api/kb-summary` | any | 200; 500 | `src/dashboard.ts:953-1001` (`:975-977`, `:997-998`) |
| Any other path | any; a non-local write is refused first with 403 (`src/dashboard.ts:505-507`) | 404 `text/plain`, `Not Found` | `src/dashboard.ts:1004-1006` |
| Handler throws outside its own `try` | any | 500 `{"error":"Internal error"}` | `src/dashboard.ts:1013-1021` (`:1018-1019`) |

**HTTP status for a refused write request: 403** (`src/dashboard.ts:506`).

**Writes.**

| Path or state | When | Source |
|---|---|---|
| `~/.teamai/dashboard/events.jsonl`, created empty if missing | start | `src/dashboard.ts:54-64`; `src/dashboard-collector.ts:1375-1376`; `src/types.ts:2001-2003`, `:1975-1976` |
| `process_exit` event per session that is not stopped, has a monitor PID, and whose monitor PID is dead | every check interval | `src/dashboard.ts:156-190`, `:196`, `:184` |
| Distribution roles or projects in the workspace config | POST `/api/distribution/roles` or `/projects` | `src/dashboard.ts:252-253` calls `distribution.saveRoles` / `saveProjects` (`src/dashboard/distribution.ts:231-242`), which call `saveScopeSelection` (`src/scope-selection.ts:15-27`: writes the scope's local config and clears `lastPullRev`) |
| Skill exclusion, this workspace only | POST exclusions | `src/dashboard.ts:886-892` calls `setSkillExclusion` (`src/dashboard/resources-skills.ts:240`), which saves with `saveLocalConfigForScope` for a project scope (`:299-300`) or `saveLocalConfig` otherwise (`:302`) |
| Workflow answer | POST respond | `src/dashboard.ts:363` → `answerFromDashboard` (`src/dashboard/workflow-runs.ts:608`) → `respondToHitl` (`src/workflow/run-controls.ts:217`), which saves the run file when the answer changed it (`src/workflow/run-controls.ts:49-63`) |
| Reports checkout refreshed from origin | first GET after TTL (workflows, scorers, benchmarks) | `src/dashboard.ts:276-281` (workflows), `:401` (scorers, via `src/dashboard/scorers.ts:377-380`), `:478` (benchmarks); TTL `:45` (30 s). Git: `readableReportsWorktree` (`src/utils/reports-branch.ts:105-116`) → `refreshImpl` (`src/utils/branch-worktree.ts:1477`) → `syncWorktree` (`:1366`) → `fetchTrackingRef`, a `git fetch origin` (`:178-179`) |

**Observations (verified).**
- **O1.** An uncaught exception exits 0: the handler calls `shutdown`, which calls `process.exit(0)` (`src/dashboard.ts:1061-1064`, `:1054`).
- **O2.** Routes with no method check answer any method that passed the write gate. A JSON POST from the dashboard origin to `/api/sessions` (`src/dashboard.ts:538`) returns the GET payload with 200. The method gates are at `:220`, `:323`, `:386`, `:430`, `:463`, `:836`.
- **O3.** The skill-exclusion route reads its body with no size limit (`src/dashboard.ts:841-845`), unlike `readJsonBody`, capped at 64 KB (`src/dashboard/http.ts:19`, `:60`). Its errors use its own `{ok:false,error}` shape.
- **O4.** The server listens on `127.0.0.1` only (`src/dashboard.ts:1036`).

### 2.1 dashboard-report (hidden)

Hook entry. `--stdin` reads one event; without it nothing happens (`src/index.ts:1460-1470`). `--tool` names the source, default `claude` (`src/index.ts:1464`, `src/dashboard-collector.ts:2802`). Prints nothing. Exit 0 in every traced path: empty STDIN (`src/dashboard-collector.ts:2785-2789`), no teamai config for the session cwd (`:2804-2807`), or the event is appended (`:2826`) and a compaction check runs (`:2829`). Writes `events.jsonl` (`src/dashboard-collector.ts:1671-1674`).

---

## 3. contribute and recall

### 3.1 contribute

**Purpose.** Queue a learning file durably, publish it to the learnings branch, and make it recallable at once.

**Options.**

| Option | Behaviour | Source |
|---|---|---|
| `--file <path>` | Required; a regular file. Absent: usage, exit 0 (silent). | `src/index.ts:1601`; `src/contribute.ts:338-341` |
| `--title <title>` | Slug of the file name; default `session-notes`; name is `<slug>-<date>-<6 random chars>.md`. | `src/index.ts:1602`; `src/contribute.ts:136-147` |
| `--namespace <ns>` | Must be `""` or a namespace this scope delivers, else exit 1. Unset: the only active namespace, else the shared root. | `src/index.ts:1603`; `src/contribute.ts:408-420`, `:45-57` |
| `--session-id <id>` | Records a `session_outcome`; on a known platform adds `session:` to the frontmatter. | `src/index.ts:1604`; `src/contribute.ts:445`, `:459`, `:262-273` |
| `--scope user\|workspace` | Bad value exits 1; `workspace` needs a teamai config in the cwd. | `src/index.ts:1605`; `src/contribute.ts:366-384` |
| `--dry-run` | Prints the would-be path and returns before any write. | `src/contribute.ts:429-433` |

**Success output.** `Contributed: learnings/<relPath>` then `Your session knowledge has been shared with the team.` (`src/contribute.ts:503-504`). Dry run: `[dry-run] Would push: learnings/<relPath> (<n> bytes)` (`:430`).

**Exit codes.**

| Condition | Exit | Message | Source |
|---|---|---|---|
| `--file` missing | **0**; the usage message is printed | `Usage: teamai contribute --file <path> [--title <title>] [--namespace <ns>]` | `src/contribute.ts:338-341` |
| Unreadable | **0**; the error message is printed | `Cannot read file: <path> — <cause>` | `src/contribute.ts:348-351` |
| Empty or whitespace only (`content.trim()`) | **0**; the error message is printed, no failure exit | `Contribution file is empty — nothing to push.` | `src/contribute.ts:354-358` |
| `--scope project`, no workspace config | **0 (silent)** | `No workspace teamai config in this directory` | `src/contribute.ts:377-384` |
| Invalid `--scope` | 1 | parser message | `src/contribute.ts:366-371` |
| No init | 1 (G7) | `teamai is not initialized. Run \`teamai init\` first.` | `src/config.ts:895`; no wrapper at `src/index.ts:1606-1609` |
| Read-only HTTP team repo | 1 (G1) | `This team uses a read-only HTTP source — \`teamai contribute\` is not supported. Ask a team admin to update the team repo.` | `src/read-only.ts:10-16`; `src/contribute.ts:396` |
| `--namespace` not allowed | 1 | `Cannot contribute to namespace "<ns>". Allowed learnings namespaces: <list or (none)>.` | `src/contribute.ts:408-413` |
| Queue busy, or install changed | 1 | `... (<lock> is held). Nothing was saved. Run this again when it finishes.` / `... install changed while this command ran ... Nothing was saved.` | `src/contribute.ts:452-457`; `src/utils/pending-learnings.ts:152-165` |
| Queue write throws | **0 (silent)** | `Contribution failed: <message>`, then a retry hint | `src/contribute.ts:463-468` |
| Published | 0 | see success | `src/contribute.ts:502-507` |
| Saved, not published | 0 | `Saved locally (<reason>). It stays recallable here and the next \`teamai pull\` publishes it.`; or install-changed text | `src/contribute.ts:509-518`, `:124-126` |

A publish that does not reach origin still exits 0; only a queue that cannot be saved exits 1.

**Writes.**

| Path or state | When | Source |
|---|---|---|
| `<pending>/<namespace>/<name>.md` | every non-dry run | `src/contribute.ts:448`; `src/utils/pending-learnings.ts:27-33`, `:176-195`, `:187-189` (`<pending>` is `<data home>/pending-learnings` in self mode, else beside the repo clone) |
| `.gitignore` self-heal | self mode, before queueing | `src/contribute.ts:440-443` calls `migrateSelfModeGitignore` (`src/init.ts:1424-1442`): it adds the missing entries of `migrateSelfModeGitignoreContent` (`src/init.ts:1369`), among them `env.local`, `teamai.lock`, `learnings-wt/`, `.learnings-lock` and `pending-learnings/`, drops a bare `env` line, writes the file atomically, and logs a hint to commit it (`src/init.ts:1438-1439`) |
| `session_outcome` in `events.jsonl` | session known | `src/contribute.ts:183-199`; `src/dashboard-collector.ts:1671-1674` |
| Step outcome | workflow attempt marker set | `src/contribute.ts:220-255` |
| Search index rebuilt | before and after publish | `src/contribute.ts:68-98`, `:473`, `:488`; path `src/types.ts:3894-3904`: `<data home>/workspaces/<id>/search-index.json` for a workflow step role with a project root or in self mode, else `<data home>/search-index.json` |
| Branch `teamai-learnings` (worktree `learnings-wt`), commit `[teamai] Contribute session knowledge from <user>`, push `HEAD:refs/heads/teamai-learnings` | queue publish | `src/types.ts:3793`, `:3796`; `src/utils/learnings-publish.ts:56-58`, `:605-628`; `src/utils/branch-worktree.ts:544` |
| Queue entry removed after confirmed publish | per published path | `src/utils/learnings-publish.ts:154-156` |
| `<teamai home>/sessions/<session>.json` marked contributed | session named | `src/contribute.ts:498-500`; `src/contribute-check.ts:114-116`, `:911-915`; `src/types.ts:2009-2011` |

`--dry-run` prevents all of these, including the `.gitignore` self-heal, because it returns at `src/contribute.ts:429` before `:440`.

**Reports checkout reads.** `readableReportsWorktree` (`src/utils/reports-branch.ts:105-131`) refreshes or creates the checkout from origin for a reader such as `members list`, but while a write holds the reports lock it returns the local copy as it is and neither adds nor removes the checkout (`busy` status, `:128-131`). A dry run reads the local copy only (`:109-114`).

**Publish locks.** `learningsBranch.update` (`src/utils/learnings-publish.ts:605`) returns busy when its branch lock is held (`src/utils/branch-worktree.ts:1057-1060`), fetches origin before the write (`:1069`), and fails without writing when that fetch is refused (`:1075`). The publish takes the partition sync lock first (`src/utils/learnings-publish.ts:78-79`); the remnant move at `:96` runs only under that lock and outside a preview (`queueImportRemnants`, `:219`). `related:` warnings (`src/contribute.ts:281-323`) are logged with `log.warn` (`:425-427`) and do not fail the command.

### 3.2 recall

**Purpose.** Search learnings and codebase wiki pages, print the top results for the agent, and record the run for quality tracking and auto-upvotes.

**Options.**

| Option | Behaviour | Source |
|---|---|---|
| `--depth route\|context\|lookup` | Default `context`. Invalid: warn, use `context`, exit 0. Passed to `queryCodeKnowledge` (`src/recall.ts:1343`). `route` loads only `router.md` (`src/code-knowledge-recall.ts:362-364`) and returns its first page (`:647-649`); `context` keeps only allow-listed pages (`:552`); `lookup` alone builds forward dependencies from the graph (`:691-697`) and takes the 20000-token budget (`:685`, `:708`). | `src/index.ts:1617`; `src/recall.ts:1189-1194`, `:1343` |
| `--check` | One verdict line; returns before results are printed, recorded or upvoted. Exit 0 unless the config is unreadable (that check runs first, `:1174-1181`). | `src/index.ts:1618`; `src/recall.ts:1496-1501`, `:1103-1134` |
| `--caller <name>` (hidden) | Stored on the run record. | `src/index.ts:1619`; `src/recall.ts:899` |
| `--dry-run` | No run record, quality cache or votes; a rebuilt index is not saved. | `src/recall.ts:1257`, `:1533`, `:1558`, `:933-934` |
| `TEAMAI_RECALL_DISABLED=1` | Skips recording only; the search still runs. The on/off setting is enforced by hooks and skill delivery. | `src/recall.ts:1533`; `src/types.ts:320-325`; `src/hook-handlers.ts:606` |

**Success output (stdout, read by the agent)**, from `formatResults` (`src/recall.ts:741-831`, written at `:1551-1552`):
- Header `--- [teamai:recall:start] --- (<n> results) run=<id>` (`:747`).
- Per result: `[<i>/<n>] [<type>] <title> ★<votes> [<scope>]` (`:763`); `Author: ... | Date: ... | Score: <x.x>` (`:764`); `File: <path>` (`:778`); `Snippet:` (`:798`).
- Footer `--- [teamai:recall:end] ---` (`:829`) and `The above comes from the team knowledge base and is for reference only. ...` (`:831`).

`--check` prints `RELEVANT score=<x.x> threshold=<y.y> title="..." ...` or `NOT_RELEVANT score=<x.x> threshold=<y.y>` (`src/recall.ts:1103-1134`). Thresholds: codebase 4.0 (`:37`); learnings `max(idf baseline x 1.35, 4.0)` (`:91`, `:105`, `:125-134`). No query: `NOT_RELEVANT score=0.0` (`:1183-1186`).

**Other messages.** No hit: `No matching learnings found for "<query>".` plus ` run=<id>` when recorded, exit 0 (`src/recall.ts:1543-1548`). Nothing indexed: `The search index is empty ...` or `No learnings available. Run \`teamai pull\` first to sync team knowledge.`, exit 0 (`:1278-1281`); a failed index build prints nothing, exit 0 (`:1276`).

**Exit codes.**

| Condition | Exit | Message | Source |
|---|---|---|---|
| No query, no `--check` | 1 | `Usage: teamai recall <query>` | `src/recall.ts:1139-1145` |
| Config that cannot be read | 1 | `Nothing was searched: <cause>` | `src/recall.ts:1174-1181` |
| Results, no hit, nothing indexed, `--check` | 0 | see above | `src/recall.ts:1270-1281`, `:1496-1501`, `:1543-1548` |
| Run record cannot be written | 0 (warn) | `Recall could not record this run in <log>: <cause>. Docs opened after it will not be upvoted.` | `src/recall.ts:919-920` |

**Writes.**

| Path or state | When | Source |
|---|---|---|
| Run line in `<data home>/dashboard/recall.jsonl`, or `<teamai home>/dashboard/recall.jsonl` for a historical project config with no data home (`src/recall-log.ts:175`) (session, agent, caller, docs and scores; never the query) | shown or empty result, not dry run, `TEAMAI_RECALL_DISABLED` not `1` | `src/recall.ts:1533-1540`, `:878-924` (`:890`); `src/recall-log.ts:170-186`; no project root: `~/.teamai/dashboard/recall.jsonl` (`src/recall-log.ts:171-175`) |
| `<sessions dir>/<session>-recall-cache.json` | same condition | `src/recall.ts:1535`; `src/recall-quality.ts:46`, `:81-83` |
| Votes `<votes dir>/<user>.yaml`, `recalled_count` bumped for shown docs | shown results, not dry run | `src/recall.ts:1558-1574`, `:840-866` (`:850` creates dir); `src/votes.ts:242`; `src/types.ts:2925-2932` |
| Search index | index missing or stale, not dry run | `src/recall.ts:1057`; `src/utils/search-index.ts:1047-1065`, `:1294-1295` |
| Provenance trace | recall-trace env set and attempt marker present | `src/recall-provenance.ts:33-41` |

Relation and freshness helpers: `buildRelationContexts` (`src/recall.ts:451`, called at `:1522`) and `annotateCodebaseSourceFreshness` (`:1507`, a failure marks sources `unknown`). `loadOrBuildScopeIndex` (`:936`) reads the index at `:947` and, when a build is needed and not a dry run, calls `buildIndex` on that path and reloads it (`:1054-1058`); a dry run builds in memory only. A busy votes file is logged at debug (`src/recall.ts:856-861`).

### 3.3 recall enable, disable, status

Global `--dry-run` is honoured (`src/recall-toggle.ts:149`, `:188`).

| Subcommand | Success output | Writes | Source |
|---|---|---|---|
| enable | `Recall enabled. AI tools will auto-search the knowledge base before tasks.` | `recallEnabled: true`; `lastPullRev` cleared by `awaitFullSync` (`src/recall-toggle.ts:169-176`) so the next pull is full; rules, agents, skills and instruction blocks deployed; workflow skills redeployed | `src/recall-toggle.ts:185-201`, `:194-195`, `:169-177`, `:120-144`, `:180-183` |
| disable | `Recall disabled. AI tools will no longer auto-search the knowledge base.` | `recallEnabled: false`; same reset; `teamai-recall` rule and agent removed unless tracked by the repo; legacy skill and recall blocks removed | `src/recall-toggle.ts:146-162`, `:30-96`, `:99-118` |
| status | `Recall: enabled` or `disabled`; `  Env override (TEAMAI_RECALL_DISABLED=1): disabled`; `  Team config (sharing.recall.enabled): <bool>`; `  User override ...` | none (`dryRun: true`) | `src/recall-toggle.ts:203-224`, `:211-223` |

Dry runs print `[dry-run] Would set recallEnabled=...` (`src/recall-toggle.ts:150`, `:189`) and exit 0. Team replaces the agent: `Your team replaces the teamai-recall agent: run \`teamai pull\` ...` (`:133`).

### 3.4 recall feedback

`--positive <docId>` or `--negative <docId>`, exactly one (`src/index.ts:2272-2273`; the check is in `recallFeedback`, `src/votes.ts:841-847`). Success: `Upvoted: <docId>` (`src/votes.ts:893`). Busy votes file: warn `Could not record upvote for <docId>: votes file is busy, try again` (`:890-891`), exit 0. Dry run: `[dry-run] Would submit ... feedback for: <docId>` (`:877`).

| Condition | Exit | Message | Source |
|---|---|---|---|
| Neither or both flags | 1 | `Specify exactly one of --positive <docId> or --negative <docId>.` | `src/votes.ts:843-844` |
| No resolvable config | 1 | `No feedback recorded: <reason>` | `src/votes.ts:869-870` |
| Negative, document in neither votes file | 0 | warning `Document not found in votes: <docId>`; no vote count changes (a v1 votes file is still rewritten as v2 under the lock, `src/votes.ts:213-219`) | `src/votes.ts:949-950` |
| Negative, no upvote left to remove | 0 | warning `No upvotes to decrement for: <docId>` | `src/votes.ts:951-952` |
| Negative, votes file busy | 0 | warning `Could not record negative signal for <docId>: votes file is busy, try again` | `src/votes.ts:947-948` |
| Negative, recorded | 0 | `Negative signal recorded for: <docId>` | `src/votes.ts:954` |

Writes `<votes dir>/<user>.yaml` (`src/votes.ts:882-888`). Negative feedback writes that same file (`src/votes.ts:942`); the team reports votes dir is only read, for the upvote count (`src/votes.ts:902-913`). Correction: negative feedback does not write the team reports votes dir.

### 3.5 recall maintenance

**Options.** `--prune` with `--threshold <n>` (default 0.15, finite; `src/index.ts:2283-2290`) and `--archive` (`:2291`); `--confidence-writeback` (`:2292`); `--update-quality` (`:2293`) and `--json` (`:2294`); global `--dry-run` (`:2295`).

**Success output.** No flag: `Usage: teamai recall maintenance --prune | --confidence-writeback | --update-quality`, exit 0 (`src/index.ts:2302-2305`). Prune: `No learnings below threshold. Knowledge base is healthy.` (`:2357`), or `Found <n> candidate(s) for pruning:` and `  - <file> (confidence: <x.xx>, reason: <r>)` (`:2362-2366`), then `Archived <n> learning(s)` or `Removed <n> learning(s)` (`src/maintenance/prune.ts:133-135`). Publish: `Published maintenance changes to the learnings branch` (`src/index.ts:2695`) or `Maintenance changes stay local for now: <reason>` (`:2697-2699`).

**Exit codes.** Usage 0 (`:2305`). Path or lock refusal 1 (`:2674-2679`). `--update-quality` without dry run: run's code (G4). `--update-quality` lists only with `--dry-run` (`:2384-2392`, exit 0).

**Writes.** Prune removes or, with `--archive`, moves to `_archive/`, and only inside the write root (`src/maintenance/prune.ts:107-131`). Confidence rewrites `confidence:` in frontmatter where it differs by more than 0.05 (`src/maintenance/confidence.ts:174-194`), then publishes (`src/index.ts:2341-2343`). Update-quality writes `<doc>.draft.md` beside each stale entry, never the original (`src/maintenance/quality-update.ts:404`, `:428`), through the workflow `teamai-draft-learning-updates` (`src/index.ts:2309-2317`). Publish path: `src/index.ts:2692` → `publishLearningsMaintenance` (`src/utils/learnings-publish.ts:384`) → `publishRecordedMaintenance` (`:466`) → `commitMaintenance` (`:538`, defined at `:554`) → `learningsBranch.commitAndPush` (`:583`), which commits only the files the run changed.

**Step verbs** `stale`, `draft-context`, `write-draft`, `draft-report` (`src/index.ts:2396-2441`) print one JSON line on stdout (G6) and delegate to `DraftLearningUpdates` (`stale` and `context` read the entries, `writeDraft` writes the draft); bodies in `src/maintenance/` are outside this section.

### 3.6 recall promote

**Options.** `--category skills|rules|docs` (`src/index.ts:2453`), `--dry-run` (`:2454`).

**Behaviour.** Id and not dry run: starts `teamai-promote-learning` with the id and category (`src/index.ts:2459-2462`). Id and dry run: the candidate is checked and the target printed via `writePromotion` with `dryRun: true` (`:2473-2488`). No id: lists `<n> learning(s) eligible for promotion:` with `  - <id> (confidence: ..., suggested: ...)` (`:2496-2499`), or `No learnings eligible for promotion yet.` (`:2491`), exit 0.

| Condition | Exit | Message | Source |
|---|---|---|---|
| Id not a candidate | 1 | `Learning "<id>" not found or not eligible for promotion.` | `src/index.ts:2477-2479` |
| Run did not succeed | run's code | G4 | `src/workflow-commands.ts:957-961` |

The learning mark is written at `src/maintenance/promote.ts:244`. Promotion PR: the entry is written (`src/maintenance/promote.ts:181`, `writePromotion`), committed as `[teamai] Promote <docId> to <category>` with body `Category: <category>` and the reason (`src/maintenance/promotion-publish.ts:75-76`, `:86`), pushed to a `teamai/push/<user>/<timestamp>` branch (`:83`, `:90`; `src/utils/git.ts:1700-1711`), and opened with that body (`:101`).

**Verbs.** `promote-candidate --learning <id>` prints `{"title","content","suggested"}`; a non-candidate exits **65** (`src/index.ts:2507-2528`, `:2526`). `promote-category`, `promote-publish`, `promote-mark` are registered at `:2536`, `:2549`, `:2575`. `promote-publish` calls `PromoteLearning.publish` (`src/maintenance/promotion-publish.ts:64-101`). `promote-mark` calls `PromoteLearning.mark` (`src/maintenance/promotion-publish.ts:117-127`), which finds the learning and writes its `promoted_to` through `markPromoted` (`src/maintenance/promote.ts:223-244`). `publish` calls the same function at `promotion-publish.ts:128`. `promote-category`'s category rule is `chooseCategory` (`src/maintenance/promote.ts:255-261`): the `--category` value first, then the AI's choice, then the category suggested from the learning's keywords.

---

## 4. import

### 4.1 Dispatch and common rules

`importCmd` (`src/import.ts:96-295`) takes the first of (for `--from-repo`, it asserts the target is writable with `assertTeamwikiWritable` at `:157`, then starts `ImportFromRepo.start` inside a Listr task `Import remote repository` at `:158-160`; a run that did not succeed throws `ImportRunFailed`, whose closing line is `The import of <url> did not finish; the failed step is named above.` at `:171`, and the `catch` at `:296-299` does not log that error a second time): `--from-org`, `--from-repo`, `--from-repo-list`, `--from-iwiki`, `--from-mr`, `--dir`, `--from-tools` (hidden alias `--from-claude`). `--cache-status` and `--cache-gc` go to `cacheCmd` first (`src/index.ts:1703-1718`).

- No source: `Please specify import source: --dir <path>, --from-repo <url>, ...`, exit 0 (silent) (`src/import.ts:290-294`).
- Any thrown error: printed, then `process.exit(1)`; the message is suppressed for `ImportRunFailed`, whose step has already spoken (`src/import.ts:296-300`, `:304-306`).
- `--max-files` must be a positive integer (`src/import.ts:68-77`, `:101`).

### 4.2 import --dir

**Purpose.** Extract code knowledge from a local directory into the teamwiki, without cloning.

**Options.**

| Option | Effect | Source |
|---|---|---|
| `--dir <path>` | Resolved; must exist, else `Directory not found: <path>` and exit 1. | `src/index.ts:1670`; `src/import.ts:243-249` |
| `--output <path>` (hidden) | Writes `<path>/teamwiki`; the team-repo writability check is skipped. | `src/index.ts:1678`; `src/utils/teamwiki-root.ts:30-31`, `:42-43` |
| `--incremental` | Re-extracts changed files only. | `src/index.ts:1684`; `src/import.ts:276` |
| `--skip-enrich` | No AI enrichment. | `src/index.ts:1685`; `src/import.ts:276` |
| `--max-files <n>` | Cap; default 200. | `src/index.ts:1686`; `src/codebase-extract.ts:811` |
| `--dry-run` | Prints the scan and skips extraction. | `src/import.ts:254-266` |

**Success output.** `Output written: <wikiRoot>` (`src/import-from-repo.ts:498`); `Pushed to team knowledge repo (<remote>)` (`:502`); `Local directory <slug> import complete` (`:505`); progress `teamwiki/ knowledge graph updated: <slug>` (`:327`). Dry run: `Scanning local directory: ...`, `[dry-run] skipping code extraction, no action taken`, `Local directory <slug> import complete (dry-run)` (`src/import.ts:262-264`). Nothing changed: `<slug>: no source changes since the last import, teamwiki unchanged` (`src/import-from-repo.ts:252`).

**Exit codes.** Run's code (G4): 1 when an item failed or deep enrichment is incomplete (`src/import-from-repo.ts:440`). Detached team repo: `DetachedTeamRepoError`, exit 1, text `The team repo is checked out at a fixed commit ... Run teamai pull --team-ref <branch> ...` (`src/utils/git.ts:782-786`, `:793-799`). Held lock: `ImportLockHeldError`, exit 1 (`src/utils/import-lock.ts:96-98`; `src/utils/teamwiki-root.ts:56-63`).

**Writes.**

| Path or state | Source |
|---|---|
| Lock `~/.teamai/locks/import-<hash>.lock` | `src/utils/import-lock.ts:50-53`; `src/utils/teamwiki-root.ts:56-63` |
| Staging `$TEAMAI_RUN_DIR/import-*` | `src/import-from-repo.ts:179-199` |
| `teamwiki/evidence/code/<slug>/` (extraction, `source-manifest.json`, per-repo graph) | `src/import-from-repo.ts:304-330`; `src/codebase-extract.ts:807` |
| `teamwiki/.indices/graph-index.json`, `router.md`, `index.md` | `src/import-codebase.ts:682-695`; `src/import-from-repo.ts:447-452` |
| Team repo push when updated | `src/import-from-repo.ts:500-501` calls `autoPushTeamRepo` (`src/utils/git.ts:1054`), which pushes the team repo directly and throws with git's reason on failure (`:1054-1071`) |

### 4.3 import --from-repo

**Purpose.** Clone a remote repository (cache first), extract its knowledge into the teamwiki, optionally with AI deep enrichment.

**Options.**

| Option | Effect | Source |
|---|---|---|
| `--from-repo <url>` | Unsupported URL refused before any write: `Unsupported repo URL: <url>`, exit 1. | `src/index.ts:1679`; `src/import.ts:138`; `src/import-repo.ts:234-241` (`:237`) |
| `--dry-run` | Reads the remote head with `git ls-remote`; prints `[dry-run] Would import <owner>/<repo> at <sha8> into <path>; <cache state>`. No clone, lock or AI. | `src/import.ts:141-146`; `src/import-repo.ts:266-299` |
| `--incremental` | Fetch and reset the cached clone; full clone on a miss. | `src/index.ts:1684`; `src/import.ts:139` |
| `--ssh`, `--domain` (hidden) | Force SSH; set domain. | `src/index.ts:1680-1681`; `src/import.ts:139`, `:162` |
| `--depth` | **Not an option of `import`.** The CLI never sets `opts.depth`, so the clone depth is always 1. | `src/import.ts:139`; `src/index.ts:1668-1699` |

**Success output.** `✓ Repo <owner>/<repo> import complete` (`src/import-from-repo.ts:483`); `✓ teamwiki/ knowledge graph updated: <slug>` (`:321`); `Deep enrich complete: <slug>` (`:381`). Team repo: MR branch via `publishTeamwikiViaMR` (`src/import-from-repo.ts:477-485`, `src/import-codebase.ts:699`); branch name `teamai/push/<username>/<YYYYMMDD-HHMMSS>`, or another unused name if that one exists (`src/utils/git.ts:1700`, `:1705-1711`, `:1719`; `publishTeamwikiViaMR` → `autoPushViaMR` at `src/import-codebase.ts:699`, `src/utils/git.ts:1084`, `:1093`).

**Exit codes.** As 4.2. An unfinished run prints `The import of <url> did not finish; the failed step is named above.` and exits 1 (`src/import.ts:171`).

**Writes.** Clone cache `<cache root>/<provider>/<owner>/<repo>` (`src/utils/repo-cache.ts:44-56`; root `TEAMAI_CACHE_DIR` or `~/.teamai/cache/repos`, `src/utils/cache-index.ts:96-98`); the teamwiki and lock writes of 4.2; deep-enrich docs (section 5.3).

### 4.4 import --from-mr

**Purpose.** Turn merged MRs or PRs into learnings: the AI drafts one per MR, the person accepts, edits or skips, and accepted drafts are queued and published as `contribute` does.

**Options.**

| Option | Effect | Source |
|---|---|---|
| `--from-mr <url...>` | Host picks the provider. Unknown host: `Unsupported MR URL: <url>. Only GitHub, TGit, GitLab and GitCode are supported`; a failed fetch fails the step, so exit 1. | `src/index.ts:1673`; `src/import.ts:232-242`; `src/import-mr.ts:19-56` (`:55`) |
| `--no-discussions` | Review threads left out; default on. | `src/index.ts:1674`; `src/import.ts:239` |
| `--all` | Accepts every draft. Without it and without a terminal the run is refused before any AI call with `This import asks a person to accept, edit or skip each item ... Run it in your own terminal, or pass --all to accept every item.`, exit 1. | `src/index.ts:1677`; `src/import-from-mr.ts:436`; `src/import-local.ts:296`; `src/workflow-commands.ts:839-843`; `src/workflow/drivers/local/local-driver.ts:633-634` |
| `--output <path>` (hidden) | Writes `<path>/learning.md` (or `learning-<n>.md`) instead of publishing. | `src/index.ts:1678`; `src/import-from-mr.ts:215-231`, `:427-428` |
| `--dry-run` | Extracts and shows drafts; not published, so no read-only check and no migration. | `src/import.ts:240`; `src/import-from-mr.ts:406-436` |

A read-only HTTP team repo is refused for publishing: `This team uses a read-only HTTP source — \`teamai import --from-mr\` is not supported.` (`src/import-from-mr.ts:411-414`; `src/read-only.ts:12-14`).

**Success output.** Per draft: `✅ Learning draft generated: <title>`, `   Tags: ...` (`src/import-from-mr.ts:161-163`); overlap: `Possible duplicate: ...` (`:166`). Publish: `Learning written: <path>` (`:263`), then `Learning published` or `Published <n> learnings` (`:280`), or warnings `Learning saved locally (...)` / `<n> of <m> learning(s) saved locally (...)` (`:276-279`). Several MRs: `Import from MR complete: <n> succeeded, <m> failed` and `  failed: <item>` (`:375-377`).

**Exit codes.** Run's code (G4). `finish` exits 1 when any MR failed (`src/import-from-mr.ts:382`). Target mismatch in the publish verb: `--target is <a>, but the team repo of this config is <b>. ...` (`:238`), exit 65 as a verb.

**Writes.** Draft `<run dir>/mr-*/learning.md` (`src/import-from-mr.ts:148-158`); queued learning and publish via `publishQueuedLearnings` (`src/import-from-mr.ts:249-269`; `src/utils/learnings-publish.ts:65-86`); teamwiki update and MR push (`src/import-from-mr.ts:290-347` `updateTeamwiki`, which rebuilds the index once; push via `autoPushViaMR` at `:350-357`, message `[teamai] Import from MR: <urls>`).

### 4.5 Step verbs of the import workflows

All run through `importVerb` (`src/index.ts:1721-1740`), so G6 applies. Flags are in `16_CLI_Command_Reference.md` section 19.

| Verb | Registered | Behaviour cited |
|---|---|---|
| `scan-rules`, `read-candidate`, `classify-reply`, `write-learnings`, `publish-rules` | `src/index.ts:1744`, `:1752`, `:1761`, `:1771`, `:1783` → `publishRules` (a module function, `src/import-local.ts:280`, taking `--kept` and `--written`); the others are `ImportLearnings` methods at `src/import-local.ts:171`, `:199`, `:211`, `:237`, `:280` (return shapes from the signatures: `{candidates}`, `{content}`, `Classified`, `{kept, written}`, `{}`) | method bodies are outside this section |
| `fetch-mr` | `src/index.ts:1796` | `fetchMR`, `src/import-mr.ts:19` (defined there; called by the draft step at `src/import-from-mr.ts:99`) |
| `draft-mr` | `src/index.ts:1807` | empty `--reply` refused: `--reply is empty: the AI tool wrote no learning for <url>.` (`src/import-from-mr.ts:153`), exit 65 |
| `publish-mr`, `finish-mr` | `src/index.ts:1818`, `:1830` | `src/import-from-mr.ts:215-244`, `:369-386` |
| `fetch-iwiki`, `publish-iwiki`, `write-sections` | `src/index.ts:1840`, `:1850`, `:1863`; `fetch-iwiki` calls `ImportFromIwiki.fetch` (`src/import-iwiki.ts:97`), `publish-iwiki` calls `ImportFromIwiki.publish` (`:167`) | method bodies and `write-sections` are outside this section |
| `stage`, `publish`, `finish-item`, `finish` | `src/index.ts:1878`, `:1889`, `:1905`, `:1921` | `stage` needs `$TEAMAI_RUN_DIR` (`src/import-from-repo.ts:183`); `publish` `:304-335`; `finish` `:425-520` |

### 4.6 Other import sources

| Flag | Dispatch | Notes | Source |
|---|---|---|---|
| `--from-repo-list <path>` | `importFromRepoList` | Bad `--concurrency` throws; a failed preview sets exit 1; org entries skipped with a warning | `src/import.ts:183-217` (`:206`); `src/import-repo-list.ts:61-74` |
| `--from-org <org>` | `importFromOrg` | Repo whitelist; `--max-repos` default 200 | `src/import.ts:103-130`; `src/index.ts:1687` (option), `:1688` (`--max-repos`, default `'200'`) |
| `--from-tools` (alias `--from-claude`) | `ImportLearnings.startRules` | `--resume` refused: `teamai import --resume is gone ...`, exit 1 | `src/import.ts:280-289`; `src/import-local.ts:299`, `:322-326` |
| `--from-iwiki <id-or-url>` | `ImportFromIwiki.start` | `ImportFromIwiki.start` (`src/import-iwiki.ts:209-222`) passes the sections and review directories to `ImportLearnings.start` and requires `TAI_PAT_TOKEN` | `src/import.ts:219-231`; `src/index.ts:1675` |
| `--cache-status`, `--cache-gc` | `cacheCmd` | `--json`; hidden `--max-bytes`, `--stale-days` | `src/index.ts:1695-1699`, `:1703-1715`; `src/cache-cmd.ts:72` |

---

## 5. codebase and deep-enrich

### 5.1 Routing

`codebaseCmd` (`src/codebase-cmd.ts:114-315`): `--upgrade-wiki` (hidden; detached repo exits 1, `:117-129`); `--status` (`:131-135`, printed by `printCodebaseStatus`, `src/codebase-cmd.ts:361-412`); no action flag prints usage and exits 0 (`:137-151`); otherwise the teamwiki is resolved (`:153-179`).

Teamwiki resolution: `--output <path>` means `<path>/teamwiki`, else the team repo's (`src/utils/teamwiki-root.ts:30-36`). Reads never persist a migration (`src/codebase-cmd.ts:98-99`, `:153-158`). Writes into a detached team repo are refused (`:101`, `:158-165`, exit 1).

**No teamwiki.** `--lint` alone prints the member's count line or `No teamwiki found. Run \`teamai import\` first.` and exits **0** (`src/codebase-cmd.ts:167-172`, `:322-345`). `--reconcile` or `--deep-enrich` prints the same and exits 1 (`:174-176`). `--status` prints `No teamwiki found. Run \`teamai init\` and \`teamai import\` first, or pass --output.` and exits 1 (`:364-372`).

### 5.2 codebase --lint

**Options.** `--lint` (`src/index.ts:1952`); `--json` prints the report (`:1958`, `src/codebase-cmd.ts:308-309`); `--severity high|medium|low|info`, default `info` (`src/index.ts:1957`); `--output <path>` skips the member's counts (`:1959`, `src/codebase-cmd.ts:303`); `--fix` (deprecated) prints `teamwiki lint has no autofix; showing report only.` (`src/index.ts:1955`, `src/codebase-cmd.ts:297-299`). `--severity` drops lower issues (`src/codebase-wiki-lint.ts:61-69`); it never removes `high` issues, so it cannot change the exit code.

**Checks.** Issue shape `{severity, category, location, message}` (`src/codebase-wiki-lint.ts:19-24`).

| Category | Severity | Condition | Source |
|---|---|---|---|
| `graph-missing` | **high** | `.indices/graph-index.json` absent | `src/codebase-wiki-lint.ts:75-81` |
| `graph-corrupt` | **high** | graph cannot be read or parsed | `:83-94` |
| `evidence-missing` | **high** | `evidence/code/` absent | `:99-105` |
| `no-edges` | **high** | 0 edges and more than 10 nodes | `:226-232` |
| `evidence-empty` | medium | `evidence/code/` has no project | `:109-115` |
| `low-connectivity` | medium | connectivity below 0.30 | `:217-224` |
| `stale-manifest` | medium | `lastScan` older than 60 days | `:170-181` |
| `stat-failed` | low | project directory cannot be stat'ed | `:122-125` |
| `missing-index` | low | project has no `index.md` | `:130-139` |
| `nav-missing` | low | `router.md`, `index.md` or `hot.md` absent | `:144-152` |
| `manifest-missing` | low | `source-manifest.json` absent | `:158-164` |
| `manifest-corrupt` | low | `source-manifest.json` unparseable | `:183-188` |

**What fails.** Exit **1** if and only if the report has a `high` issue (`src/codebase-cmd.ts:314`). Only the four high checks above can fail it; all others exit 0.

**Output.** `=== teamwiki/ knowledge graph health check ===` (`src/codebase-wiki-lint.ts:250`); `Graph: <n> nodes, <m> edges, connectivity <p>%` or `graph: not checked (graph-index.json missing or corrupt)` (`:254-256`); `✓ No issues` (`:266`) or per-category blocks and `Total: <h> high, <m> medium, <l> low, <i> info` (`:276-289`); `Resources: <n>, relations: <n>, without a relation: <n>, unresolved: <n>` (`:300-301`, `:292-294`).

**JSON.** `{issues, summary, graphHealth, resourceGraph?}` (`src/codebase-wiki-lint.ts:26-52`). `graphHealth` is `null` for "not checked", never 0 (`:35-46`, `:192-194`). With no teamwiki: `issues: []`, zero summary, `graphHealth: null` (`src/codebase-cmd.ts:336-341`).

**Writes.** None. The lint path resolves with `dryRun` (`src/codebase-cmd.ts:98-99`, `:153-158`), counts with `dryRun: true` (`:349-353`), and the check module only reads. Internal reads of `src/lint-resource-graph.ts` are read-only: `memberScopeGraphs` loads configs with `dryRun` defaulting to true (`:211-212`), reads each scope's index with `loadIndex` (`:260`) and builds relations in memory (`:279`); the file contains no write call.

### 5.3 codebase --deep-enrich and deep-enrich (hidden)

**`codebase --deep-enrich`** (`src/codebase-cmd.ts:183-245`):

| Condition | Output | Exit | Source |
|---|---|---|---|
| No `--project` | `Deep enrichment requires --project <slug>.` | 1 | `:186-191` |
| Project outside `evidence/code/` | path-safety message | 1 | `:193-204` |
| No evidence | `No extracted evidence found for project "<p>". Run \`teamai import\` first.` | 1 | `:206-211` |
| No components in `_manifest.json` | `No components in _manifest.json for project "<p>".` | 1 | `:213-228` |
| `--dry-run` | `Deep enrichment preview: project=<p> (no writes)` (or JSON with `dryRun: true`) | 0 | `:230-238` |
| Run started | workflow `teamai-codebase-deep-enrich`; `publish` only in a team repo | run's code | `:242`, `:49-79`, `:58-75` |

The import lock is held for the run (`src/codebase-cmd.ts:64`, `:77`). The hidden `deep-enrich` (`src/index.ts:2244-2262`) takes `--project`, `--wiki-root`, `--max-modules` (`:2247-2249`), starts the same workflow without publish (`src/codebase-cmd.ts:67`, `:82-86`), and exits 1 on a detached repo (`src/index.ts:2262-2265`).

**Guards** (`src/deep-enrich.ts`). A symlink on the path is refused: `Cannot deep-enrich through a symbolic link: <path>. Replace it with a regular file or directory before retrying.` (`:89-91`, checked at `:93-120`). A target outside `evidence/code/` is refused by `assertWithinRoot` (`:1111-1126`, call at `:1119`); with no message argument the text is `path traversal detected: "<candidate>" is outside "<root>"` (`src/utils/path-safety.ts:42-47`). `--max-modules` must be a whole number from 0, else `... is not a whole number from 0. Pass 0 to take every component.` (`:1111-1116`), exit 65 as a verb (`src/index.ts:1967-1976`).

**Verbs** (`src/index.ts:1985-2140`, G6):
- `deep-enrich-plan`: refuses symlinks, drops stale AI docs, lists missing components (`src/deep-enrich.ts:1147-1211`); with no component: warn `deep-enrich[<p>]: No components in _manifest.json, aborting` (`:1157`), returns nothing (`:1159`), and the verb exits 65 (`src/index.ts:2006` `rejectVerbInput`, `:1979-1981`; `INPUT_REJECTED_EXIT = 65`, `src/workflow/protocol.ts:1099`).
- `deep-enrich-write`: one component or architecture doc from the tool's reply (`src/deep-enrich.ts:1216-1233`).
- `deep-enrich-graph`: deterministic graph docs (`:1235-1249`).
- `deep-enrich-finish`: scenarios, indexes, quality reports; exit 1 when docs are missing (`:1260-1313`, `:1303`; text `Deep enrichment incomplete: project=<p>, ...`).
- `deep-enrich-publish`: commits evidence, `router.md`, `index.md` to the team repo; no team repo, nothing pushed (`:1315-1335`).
- `enrich-plan`, `enrich-summary`, `enrich-write`: `src/index.ts:2112`, `:2126`, `:2140`; they call `CodebaseEnrich.plan`, `summary` and `write` (`src/index.ts:2122`, `:2136`, `:2154`); bodies in `src/enrich-with-ai.ts` are outside this section.

**Success output.** `Deep enrichment complete: project=<p>` (run text, `src/deep-enrich.ts:1303` area) and `deep-enrich[<p>]: Deep knowledge generation complete` (`log.success`). Start line: `deep-enrich[<p>]: Starting deep knowledge generation, evidenceDir=<dir>` (`src/deep-enrich.ts:1152`).

**Writes.** `teamwiki/evidence/code/<project>/docs/` via `writeGeneratedFile` (`src/deep-enrich.ts:122-135`); progress file `teamwiki/evidence/code/<project>/<PROGRESS_PATH_SUBDIR>/<PROGRESS_FILENAME>` (`:180-182`, `:206-209`); team repo commit and push (`:1315-1335`; `src/codebase-cmd.ts:242`).

**Not in this pass.** AI prompts and reply parsing; G-doc builders (`src/deep-enrich.ts:213-858`); `writeQualityReports` (`:859`) were not opened.

---

## 6. review

**Purpose.** Inspect and act on `.teamai/pending-review.jsonl` in the current directory, or with `--branch`, run read-only health checks on a team repo branch.

**Options.** `[id]` (`src/index.ts:2159`); `--apply` for `codebase-section` items only (`:2161`; `src/review-cmd.ts:138-178`); `--reject` (`:2162`; `:278-290`); `--reason <msg>`, accepted and not stored (`:2163`); `--all-apply` (`:2164`; `:197-245`); `--max-risk high|medium|low`, default `medium` (`:2165`; `:198-200`); `--branch <name>`, which makes `--apply`, `--reject` and `--all-apply` ignored (`:2166`, `:2171-2176`); `--json` (`:2167`); global `--dry-run` previews (`src/review-cmd.ts:172`, `:181`, `:279`, `:287`).

**Success output.** List: `[review] <n> items (high: <h>, medium: <m>, low: <l>)` and a table (`src/review-cmd.ts:63-100`). Show: a block with the item and the first 20 lines of content (`:102-134`). `[review] applied: <id> → <file>` (`:305`); `[review] rejected: <id>` (`:287`); `[review] --all-apply done: <s> succeeded, <f> failed, <k> skipped` with `  ✗ <id>: <reason>` and `  ○ skipped <id> (kind=<k>, risk=<r>)` (`:230-242`). Branch: `[review] branch <name>: <f> fail, <w> warn, <i> info` then `  No findings.` or the findings (`src/review-branch.ts:1925-1931`).

**Exit codes.**

| Condition | Exit | Message | Source |
|---|---|---|---|
| List, show, apply (success or failure), reject, all-apply | 0 | apply failure: `[review] apply failed: <id> — <reason>` | `src/review-cmd.ts:294-311`, `:244` |
| `[id]` not found | 0 | `[review] not found: id="<id>"` (warn) | `src/review-cmd.ts:267-274` |
| `--max-risk` invalid | 1 | `--max-risk must be high, medium, or low` | `src/review-cmd.ts:198-200`; G1 |
| `--branch`, no teamai config | 1 | `TeamAI is not initialized here. Run \`teamai init\` first.` | `src/review-branch.ts:1947-1951` |
| `--branch`, ref not found | 1 | `Branch "<b>" was not found in <repo> (tried "<b>" and "origin/<b>").` | `src/review-branch.ts:1957-1961` |
| `--branch`, any `fail` finding | 1 | | `src/review-branch.ts:1982`, `:1828` |
| Pending file locked | 1 | `Another teamai command is changing <path>. Wait for it to finish, then try again.` | `src/review-store.ts:225-231` |

**Apply refusals** (item kept): `kind <k> does not support auto-apply; please handle manually` (`src/review-cmd.ts:143-145`); `target.section is missing` (`:149-151`); `target file not found: <path>` (`:155-157`); `payload.content is empty` (`:162-164`); a `patchManagedSection` error (`:175-177`).

**Writes.**

| Path or state | When | Source |
|---|---|---|
| `<cwd>/.teamai/pending-review.jsonl`, rewritten atomically | apply success, reject, all-apply | `src/review-store.ts:51`, `:68-70`, `:218-221`, `:274-291`, `:293-295` |
| Lock `<pending file>.lock` | every write | `src/review-store.ts:225-231` |
| Target file (managed section) | apply, not dry run | `src/review-cmd.ts:159-172` |
| `os.tmpdir()/teamai-review-*`, removed after | `--branch` | `src/review-branch.ts:1966-1973` |

`--branch` only reads git objects and writes no team repo (`src/review-branch.ts:1866-1888`).

**Not in this pass.** Individual `--branch` checks (`src/review-branch.ts:1785-1828`) and `patchManagedSection` (`src/section-patcher.ts`) were not opened.

---

## 7. ci

### 7.1 ci extract-mr

**Purpose.** From an MR or PR URL, extract a learning with the AI and comment it, write it to the team repo, or both. Runs the workflow `teamai-ci-extract-mr` on the local driver.

**Order of steps.** `ci extract-mr` does not run after a step of `teamai import --from-mr`. It starts its own workflow (`src/ci/extract-mr.ts:390-423`, `:23`). That workflow's first step, `extract`, runs `teamai-import-from-mr` as a sub-workflow with `publish: false`, `output: false` and `all: true` (`workflows/teamai-ci-extract-mr.yaml:23-31`). For each MR, the sub-run does:
1. `fetch`: `teamai import fetch-mr` reads the MR (`workflows/teamai-import-from-mr/WORKFLOW.yaml:36-39`; `src/index.ts:1795-1804`; `src/import-from-mr.ts:90`).
2. `ask-en` or `ask-zh`: an AI prompt, `draft.en.md` or `draft.zh.md`, chosen by `language` (`WORKFLOW.yaml:40-51`). The prompt text is that file beside the workflow (`workflows/teamai-import-from-mr/draft.en.md`, read; it opens "You are the team's knowledge base curator"), which the engine resolves through `answer_file` (`src/workflow/cache.ts:1247`).
3. `draft`, the drafting step: `teamai import draft-mr` keeps the AI's answer as `<run dir>/mr-*/learning.md`, and says its title, tags and overlaps (`WORKFLOW.yaml:52-57`; `src/index.ts:1806-1815`; `src/import-from-mr.ts:148-169`).

Then `finish` sums up the run and exits 1 when an MR failed (`WORKFLOW.yaml:85-90`; `src/import-from-mr.ts:369-385`). `review` and `publish` do not run, because `publish` is false and `all` is true (`WORKFLOW.yaml:58-61`, `:74-76`). The CI workflow's `comment`, `write` and `artifacts` steps run only when `extract` exits 0 (`workflows/teamai-ci-extract-mr.yaml:32-63`).

`teamai import --from-mr` is a separate entry: it starts the same `teamai-import-from-mr` workflow with `publish: true` (`src/index.ts:1673`; `src/import.ts:232-242`; `src/import-from-mr.ts:406-438`).

**Options.**

| Option | Effect | Source |
|---|---|---|
| `--url <url>` | Required. | `src/index.ts:2193` |
| `--mode comment\|write\|both` | Default `comment`. `write` and `both` need `--team-repo`. No `choices`: other values pass through (`src/ci/extract-mr.ts:409`), and the workflow runs `comment` unless mode is `write` (`workflows/teamai-ci-extract-mr.yaml:34`) and `write` unless mode is `comment` (`:45`), so an unknown value runs both. | `src/index.ts:2194`; `src/ci/extract-mr.ts:390-393` |
| `--team-repo <path>` | Absolute path; its `language` sets the draft language. | `src/index.ts:2195`; `src/ci/extract-mr.ts:399-402` |
| `--comment-marker <m>` | HTML anchor for in-place update; default `<!-- teamai:ci-extract -->`. | `src/index.ts:2196`; `src/ci/extract-mr.ts:411` |
| `--write-mode direct\|pending-review` | `pending-review` warns that it has no effect and writes as `direct`. | `src/index.ts:2197`; `src/ci/extract-mr.ts:395-397` |
| `--output <dir>` | Artifacts directory. | `src/index.ts:2198`; `src/ci/extract-mr.ts:413` |
| `--individual-comments` | One comment per suggestion. | `src/index.ts:2199`; `src/ci/extract-mr.ts:412` |
| `--no-discussions` | Review threads left out. | `src/index.ts:2200`; `src/ci/extract-mr.ts:414` |
| `--dry-run` | Workflow preview; `write` still logs `Learning written` (C2). | `src/ci/extract-mr.ts:416`, `:420` |

**Exit codes.** A started run: G4. `write mode requires --team-repo`, thrown, exit 1 (`src/ci/extract-mr.ts:391-393`). Verbs: G6; `--learnings holds no learning...` is an `ImportInputError`, exit 65 (`src/ci/extract-mr.ts:51`).

**Verbs.**

| Verb | Behaviour | Source |
|---|---|---|
| `ci comment --url --learnings --marker --individual --preview` | Posts or updates the MR comment; prints `MR comment posted` / `MR comment updated`, `Posted <n> individual suggestion comment(s)`, `Comment URL: <url>` | `src/index.ts:2208-2219`; `src/ci/extract-mr.ts:274-287` |
| `ci write --url --learnings --team-repo --individual --preview` | Updates the teamwiki if a source file changed, writes the learning to `learnings/`, commits and pushes; rejected learnings are skipped with `Learning rejected; skipping the write` | `src/index.ts:2221-2232`; `src/ci/extract-mr.ts:325-368` (`:336`), `:222-265` |
| `ci artifacts --learnings --dir` | Writes `<dir>/learning.md`; prints `Artifacts written to: <dir>` | `src/index.ts:2234-2242`; `src/ci/extract-mr.ts:370-375` |

**Writes (write mode).**

| Path or state | When | Source |
|---|---|---|
| `<team repo>/learnings/<YYYY-MM-DD>-<title>.md` (title sanitised, 50 characters) | a learning, not preview | `src/ci/extract-mr.ts:145-153` (gate `:150`) |
| Teamwiki update from the merged checkout | a source file changed; skipped when the team repo is inside the checkout (`Skipped the teamwiki update`) | `src/ci/extract-mr.ts:222-265` (`:228`) |
| Commit and push, `[teamai] CI extract knowledge from MR` | not preview, something changed | `src/ci/extract-mr.ts:163-170` |

**Observations (verified).**
- **C1.** A push failure is a warning (`Push failed: <cause>; the files are written locally`) and exits 0 (`src/ci/extract-mr.ts:167-169`).
- **C2.** `Learning written: learnings/<file>` is logged even in preview, because the log at `:155` sits outside the `if (!dryRun)` gate at `:150-153`.
- **C3.** The file name has no random suffix (`src/ci/extract-mr.ts:145`), so two same-title learnings on one day collide; `contribute` adds one (`src/contribute.ts:136-147`).

---

## Not verified

1. **Step verb bodies** other than those cited (registrations at `src/index.ts:1744-2242`). Exit codes beyond G6 are outside this section. Still open: the partial items in §3.5, §3.6, §4.5, §4.6 and §5.3 (import-local, iwiki, maintenance, promote, enrich bodies).
2. **Workflow step contents** (AI prompts, scorers, drafts). Exit codes follow G4 only.
3. **Recall internals:** `search()`, `queryCodeKnowledge` and its depth handling, relation and freshness helpers, `loadOrBuildScopeIndex` save path (`src/recall.ts:936-1093`).
4. **Dashboard internals:** `getDashboardHtml`; the success bodies of `/api/self-improvement`; `src/dashboard/distribution.ts`, `resources-skills.ts`, `workflow-runs.ts`, `scorers.ts`, `self-improvement.ts`; git refresh of reports checkouts; `compactEvents` and SSE details (`src/dashboard.ts:101-117`).
5. **Contribute index refresh:** before publish the search index is rebuilt for the delivered learnings namespaces (`src/contribute.ts:470-473`), and after publish only if something was published (`:486-488`). The same rebuild also covers the pending queue, learnings roots, docs, rules and delivered sources (`src/contribute.ts:80-97`).
6. **Contribute and publish internals:** `learningsBranch.update` (`src/utils/branch-worktree.ts`), `migrateSelfModeGitignore` (`src/init.ts`), the search index path, the negative-feedback path (`src/votes.ts:899-`).
7. **Import dispatch-only branches:** `--from-tools`, `--from-iwiki`, `--from-org`, `--from-repo-list`, `--cache-*` beyond the lines cited.
8. **Codebase reconcile:** `reconcileKnowledge` (`src/wiki-engine/adapters/index.ts`). `--fix` only prints.
9. **Helpers:** `assertWithinRoot` messages (`src/utils/path-safety.ts`, not read); `patchManagedSection` (`src/section-patcher.ts`); individual `--branch` checks.
10. **Hook callers of recall** that decide when recall is off (`src/hook-handlers.ts:606`), beyond the gate definition.
11. **Import --from-mr preview:** whether a workflow preview writes nothing; the `preview` flag is passed (`src/import-from-mr.ts:437`).
