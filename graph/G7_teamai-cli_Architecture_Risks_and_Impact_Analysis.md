# teamai-cli Architecture Risks and Impact Analysis
<!-- search-anchor: architecture risk, blast radius, impact surface, failure impact, critical path, bottleneck, cluster analysis, change risk, unenforced invariant, implicit state -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Answers the retrieval question "how big is the impact if X goes down or changes?" |
| Core value | Component risk levels (five are high: C1, C2, C3, C9, C12), blast radius written out for C2, C3, C9 and C12, the cluster structure of the dependency graph, a change risk matrix, and a list of invariants the code relies on but does not enforce. |
| Use cases | Planning a change, choosing reviewers, deciding where to add a test, judging whether a failure is contained. |
| Key finding | The 13 components form one strongly connected core: C1 to C10 and C12 all reach each other through non-ambiguous edges (G1). C11 is a sink and C13 sits outside the product. A change to C1, C2, C3, C9 or C12 can reach every product component. |

Risk levels: 🔴 high, 🟡 medium, 🟢 low. Levels are judgments, labelled `[I]` (INFERRED) unless a document states them. Criticality P0/P1/P2 is from the component documents (13, 07, 08, 09, 04 and others). Fan-in and reachability are from G1 and G6.

Labels: `[E]` EXTRACTED (document or code). `[I]` INFERRED. `[?]` not traced.

## Component risk level summary
| Component | Risk level | Criticality (doc) | Blast radius | Notes |
|---|---|---|---|---|
| C1 CLI core | 🔴 | P0 | Every command and every hook that reaches the full bundle. Direct callers include C2, C4, C5, C6, C7, C8, C9, C12, C13 (G1). | Owns startup order, the preAction migration, and global refusals (13 §BR-01 to BR-11) [E]. |
| C2 Resource sync | 🔴 | P0 | Every tool's delivered configuration. Called by C1 and C5 on every pull. | Writes into tool homes and the team clone (07 §Data Model) [E]. Concurrency lock and TTL logic in one place (07 §Flow C) [E]. |
| C3 Workflow engine | 🔴 | P0 | All AI work: prompt steps, scoring, import enrich, finished sessions. | Owns run state and leases (08 §Core mechanisms) [E]. Run state has documented gaps (G2 S1) [I]. |
| C4 Dashboard | 🟢 | P2 | Read views, plus three local writes. Reads run records and events. | No outgoing writes into other components except via the three POSTs (12 §BR-01) [E]. |
| C5 Hooks | 🟡 | P1 | Every hook callback in every tool, and the session-start pull. | Hook output reaches the agent. A failing foreground handler is isolated, but a fast-path bug affects every post-tool call (10 §Flow A) [E]. |
| C6 Git providers | 🟡 | P1 | PR creation, PR lookup, org creation, clone at init. Credentials pass through here. | Wrong host can send tokens to another instance (03 §Configuration) [E]. |
| C7 Codebase knowledge | 🟡 | P1 | `teamai import` and the codebase enrich workflow. Writes the team repo directly for `--dir` (import-from-repo.ts:501). | A direct push without MR review [E]. |
| C8 Sessions and scoring | 🟡 | P1 | Session capture, scrubbing before publish, scoring labels. | A scrub gap publishes a local path or secret to the team repo (09 §Common issues) [E]. Severity [I]. |
| C9 Tool adapters | 🔴 | P0 | Launch, session readers, token formats, tool home locations. Used by C1, C2, C3, C4, C5, C7, C8, C10 (G1). | Descriptor table is the single source for 25 tool ids (04 §Core mechanisms) [E]. |
| C10 Runtimes | 🟡 | P1 | External runtime processes and sandbox providers. | Containment is set per provider: seatbelt denies by default (`packages/runtime-sandbox/src/providers/seatbelt.ts:8-12`), bwrap runs each exec in new namespaces on an empty root (`packages/runtime-sandbox/src/providers/bwrap.ts:9-11`), and Vercel copies files in with `tar` (`packages/runtime-sandbox/src/providers/vercel.ts:201`). Docker, podman and sbx containment is not traced [?, 05 §Flow]. |
| C11 Default resources | 🟡 | P1 | Every default name a team may replace. A broken default throws at run time (02 §Common issues 4) [E]. | No outgoing edges, so a defect cannot spread outward, but it breaks every run that reads it [I]. |
| C12 Shared utilities | 🔴 | P1 | Every component imports it (G1 column C12). Logging, spawn, home, git helpers. | Layering inversion: 39 import lines from 24 files import root modules (01 §Known inconsistency 6) [E]. A defect here reaches every component. |
| C13 Dev and verification | 🟢 | P2 | No shipped code depends on it. Gates PR merges. | Verify world refuses on Windows (11 §BR-04) [E]. |

## Blast radius for the high-risk components
Blast radius is stated as impact on user-visible behaviour, not as a graph count. Each entry names the first symptom a member sees.

### Failure of C2 Resource sync (pull)
Chain: `teamai pull` (C1) and the session-start hook (C5) both enter C2 (07 §Flow A, 10 §Flow B).
1. Pull fails before the per-type loop (fetch error, TTL, lock timeout). The team clone stays at its old revision (07 §Flow C) [E]. Symptom: new skills and rules do not reach the tool.
2. Pull fails mid-loop. Items written before the failure are kept; items after it are not refreshed [I].
3. Session-start pull is background. The member sees no error, and the agent starts with the last delivered configuration (10 §Interface IF-01) [E].
4. Hook reconcile (`src/pull.ts:3733`, `:4813`) is part of pull. If it fails, team hook entries stay as last written [I].
5. Workflows delivered by `syncWorkflows` (08 §Upstream) are stale for C3 runs [E].
6. Uninstall reads the delivery ledger to decide what to remove (07 §Exception handling) [E]. A corrupt ledger makes uninstall incomplete [I].
Mitigation in code: ledger keeps member edits (07 §Exception handling) [E]. Lock wait bounded at 60 s (`src/pull.ts:138`) [E].

### Failure of C3 Workflow engine
Chain: `workflow start`, shortcut commands (import, score, finished-session hook), and the dashboard's answer route all enter C3 (08 §Flow A, 12 §API-16).
1. Every AI-driven feature stops: import enrich, scoring, finished sessions, promote and share. The shortcut prints a failure envelope with `--json` (08 §Flow B) [E].
2. A run stuck in a non-terminal state holds its lock. Resume refuses with `driver_running` until the holder exits (08 §Common issues) [E]. Stale-lock recovery is in code: a lock whose owner process is gone reads as stale and is reclaimed (`src/update.ts:452-466`, used for driver locks by `src/workflow/store.ts:384`); a lock with no readable owner stays until removed by hand [E].
3. A leased attempt with no report has no documented expiry (G2 S1 gap) [I]. A run can stay leased until someone cancels it.
4. Dashboard shows wrong run state because it reads run files directly (12 §Core mechanisms, `src/dashboard/workflow-runs.ts`) [E].
5. Prompt steps launch tools through C9 and C10. A C3 defect that launches the wrong tool or profile affects every step (04 §Core mechanisms) [I].

### Failure of C9 Tool adapters
Chain: C1 launch, C2 delivery (`locate`), C4 `/api/sessions` and `/api/tokens`, C5 builtin hook commands (`src/builtin-hooks.ts:10`), C7 import and C8 session copy all read the same descriptor table (04 §Interface) [E].
1. A wrong descriptor home sends every delivered resource for that tool to the wrong directory (07 §Flow A, `src/locate.ts:358`) [E]. Symptom: tool shows no skills after pull.
2. A wrong launch profile makes every prompt step for that tool fail with `tool_unsupported` or start the wrong binary [I].
3. A session readers defect breaks the dashboard session list and token totals for every tool at once (12 §API-02, API-05) [E].
4. Hook command strings are per-tool (`src/builtin-hooks.ts:296`). A wrong string breaks every hook for that tool [I].
Mitigation: descriptors are type-checked against `ToolDescriptor` (`src/tools.ts:93`) [E, 04].

### Failure of C12 Shared utilities
Chain: every component imports `@teamai/shared` helpers (01 §Interface; 232 files import `log`, 195 import `regular-file`, 48 import `exec`).
1. A `spawnCommand` or `execCommand` defect breaks every platform CLI call (C6), every runtime spawn (C10), and every git call (C2, C7). Default timeout 120 s (`packages/shared/src/exec.ts:51`) [E].
2. A `regular-file` defect breaks every read of a team config or manifest, which the resolver depends on (01 §Flow 2) [E].
3. A `log` defect hides the reason for every failure, because failures are logged to `debug.log` (13 §Monitoring) [E].
4. The shared helpers also import root modules (39 lines), so a change in those root modules can break C12 (01 §Known inconsistency 6) [E].

## Cluster analysis
Edges used: all EXTRACTED or INFERRED CALL edges from G1. AMBIGUOUS edges are excluded.

| Cluster | Members | Why they are tightly coupled | Evidence |
|---|---|---|---|
| Giant core | C1, C2, C3, C4, C5, C6, C7, C8, C9, C10, C12 | Strongly connected. C1 calls C2 and C2 calls C1 through root imports. C12 imports C1 and C1 calls C12. Each component reaches every other through some path. | G1 matrix; 01 §Known inconsistency 6; 13 §Flow B |
| Runtime core | C1, C2, C3, C5, C8, C9 | Pull, hooks, workflows, sessions and tool descriptors call each other. The session-start pull and the finished-session run both go through C5 and C2. | 10 §Flow B; 09 §Flow B; 08 §Upstream |
| Execution sandbox | C3, C9, C10 | Workflow drives a runtime, which launches tools from the descriptor table. C10 imports C9 (34 edges). | 05 §Downstream; 08 §Flow A |
| Provider sink | C6 | Called by C1, C2, C3, C4, C7. Calls back only C1 and C12. Credentials stay here. | 03 §Upstream and §Downstream |
| Import pipeline | C7 with C1, C2, C3, C6, C9, C10, C12 | Starts a workflow (C3) and pushes the team repo (C2 or C6). | 06 §Core flows |
| View layer | C4 | Reads from C1, C2, C3, C6, C8, C9, C12. Writes only through three POST routes. | 12 §Downstream |
| Foundation | C12 | Called by every product component. Imports C1. | 01 §Architecture |
| Defaults sink | C11 | Read by C1, C2, C3, C7, C13 (and C5, C8 through folder reads). No outgoing edge. | 02 §Upstream |
| Verification | C13 | Imports product code. Nothing imports C13. | 11 §Downstream |

Layer finding: the documents assign layers L1 to L4 (13 §Architecture; K1 §1). The graph contradicts the layering in both directions: L1 C1 and foundation C12 call each other; L3 C9 is called by L2 C8 and calls it back. The layers describe intent; the cycles are real. [E for each cycle edge.]

Cycle edges that a change can break:
- C1 ↔ C12 (T010 and T066 in G6).
- C1 ↔ C2 (T001 and the I-edge C2 → C1).
- C2 ↔ C5 (T013 and T034).
- C3 ↔ C8 (C8 → C3 is T051, EXTRACTED; C3 → C8 is T023, INFERRED).
- C9 ↔ C12 (T062 and T070).
- C10 ↔ C9 (T063 and T061 AMBIGUOUS).

## Critical paths and bottlenecks
| Path or resource | Why it is critical | Limit or budget | Source |
|---|---|---|---|
| Session-start hook to pull to tool home | Runs on every session start in every tool. The agent waits on the background pass only through the foreground path. | `PULL_TIMEOUT_MS` 120 s; inline lock wait 60 s; session-start cooldown 60 s | 10 §Configuration; 07 §Configuration |
| `workflow start` to local driver to prompt step to tool | Path for all AI work. | Driver lock per run; one attempt per lease; runtime `max_parallel` | 08 §Flow A; 05 §Configuration |
| `descriptorOf` lookup (C9) | Every launch, delivery, session read and token read calls it. | None; lookup is in memory | 04 §Core mechanisms |
| `execCommand` and `spawnCommand` (C12) | Every platform CLI call, every runtime spawn, every git call with a timeout. | 120 s default deadline; stall timeout 30 s for git | 01 §Configuration |
| Full hook dispatch | Session-start and stop hooks load the full CLI bundle; only post-tool-use and prompt-submit take the fast path. | Fast path only for two events | 10 §Flow B; 10 §BR-01 |
| Dashboard event scan | `readEvents` and `scopedEvents` run per request over the event log. | Workspace list 30 s TTL; KB summary 30 s; no index | 12 §Core mechanisms; 12 §CF-03 |
| Team repo fetch | Every inline pull within 24 h skips fetch; a stale clone fetches. | 24 h TTL; partition lock | 07 §Flow C |

Bottleneck I: the descriptor table has no lock or cache invalidation, and its correctness is enforced only at type-check time [I]. A bad value in `TOOLS` reaches runtime without a runtime check.

Bottleneck II: the dashboard reads the whole event log on each request in scope. Growth of `events.jsonl` makes every view slower [I]. Pruning exists: `compactEvents` rewrites `events.jsonl` once it holds 5,000 lines (`src/dashboard-collector.ts:2373`, `:2401`; `src/types.ts:2476`), keeping active-session events and 30 days of outcomes (`:2448`) [E].

## Change risk assessment matrix
| Change type | Risk | Reason | Basis |
|---|---|---|---|
| Rename or remove a teamai default (workflow, scorer, rule, hook folder) | 🔴 | Team replacements match by name. A team file of the old name stops replacing anything, and runs that name it fail. | 02 §Configuration, 02 §Common issues 1 [E] |
| Change a tool's descriptor in `TOOLS` | 🔴 | Reaches delivery, sessions, tokens, launch and builtin hooks at once. | 04 §Core mechanisms [E]; fan-in in G1 [E] |
| Change layer resolution (`resolver.ts`) | 🔴 | Every resource type and every workflow name is resolved there. | 02 §Architecture, 07 §Sub-modules [E] |
| Change session scrubbing (`src/session-flow/scrub.ts`) | 🔴 | A gap publishes a secret to the team repo. | 09 §Common issues [E]; severity [I] |
| Change the workflow run state logic (`engine.ts`) | 🔴 | Multi-entity state with documented gaps (G2 S1). | 08 §Core mechanisms [E]; gaps [I] |
| Change `execCommand` or `spawnCommand` | 🔴 | Every spawn in the product. | 01 §Flow 1 [E] |
| Change provider host detection (`registry.ts`) | 🟡 | A wrong host sends a token to another host. | 03 §Configuration [E] |
| Change hook handler table (`hook-handlers.ts`) | 🟡 | Affects every tool's hook output; foreground output reaches the agent. | 10 §Handler table [E] |
| Change the fast-path verdicts (`hook-fast-path.ts`) | 🟡 | Comment claims a wider fast path than the code uses (K2 note). | 10 §Common issues 8; K1 §Corrections [E] |
| Change the code import extractor | 🟡 | Evidence changes; incremental runs need a version bump. | 06 §Configuration [E] |
| Change a default's step text (not its name) | 🟡 | Affects runs that use the default. | 02 §Flow [E] |
| Change a dashboard route | 🟢 | Local only; reads are open, three writes need local origin. | 12 §BR-01 to BR-07 [E] |
| Change debug log format | 🟢 | Append-only, read by humans. | 01 §Data Model [E] |
| Change the verify world or lint rules | 🟢 for runtime, 🟡 for merges | Dev tooling; gates every PR. | 11 §Data Model, 11 §BR-01 [E]; merge gate impact [I] |

## Unenforced invariants and implicit state
The Code Review Rules ask for two things: states with no guaranteed exit, and invariants the code relies on but does not enforce. Each item below cites its source.

| ID | Kind | Finding | Evidence | Risk |
|---|---|---|---|---|
| R01 | Exit missing | A leased attempt expires only if its step, workflow or run has a timeout. Without one, a run can stay leased until cancelled. | G2 S1, 08 §Flow C; `src/workflow/limits.ts:164-172`; `src/workflow/types.ts:159` [E] | 🟡 |
| R02 | Exit missing | An unanswered `hitl` question has no timeout; only the run deadline ends it. | G2 S1; 12 §API-16; `src/workflow/step-state.ts:246-247`; `src/workflow/limits.ts:179-200` [E] | 🟡 |
| R03 | Stale lock | The run lock `runs/<id>.lock` has no documented stale-lock recovery. Resume refuses with `driver_running`. | 08 §Data Model, §Common issues [E] | 🟡 |
| R04 | Invariant not enforced | `respond` requires an `Origin` header to be present (`src/dashboard.ts:362`). The write guard checks that the origin is local (`src/dashboard/http.ts:31-45`). A local non-browser process can send both headers, so "answers come from the dashboard page" is not enforced. | 12 §BR-07, §BR-02 [E]; severity [I] | 🟡 |
| R05 | Invariant not enforced | GitCode auth writes `process.env.GITCODE_TOKEN` and deletes it. Any concurrent read in the process sees it. | 03 §Common issues 10; `src/providers/gitcode/index.ts:81-85` [E] | 🟡 |
| R06 | Invariant not enforced | `src/utils/` must not import root modules is not stated as a rule. 39 import lines do. | 01 §Known inconsistency 6 [E] | 🟡 |
| R07 | Ownership conflict | `src/workflow/runtimes/` is claimed by C3 (08) and C10 (05). No single owner for runtime acceptance. | G1 D5, D6 [E] | 🟡 |
| R08 | Duplicated logic | `getCacheRoot` is defined twice with the same body. A change must be made in both. | 01 §Known inconsistency 8 [E] | 🟢 |
| R09 | Stale comment | `hook-handlers.ts:1411` names `SUBAGENT_STOP_TOOLS` in `builtin-hooks.ts`, which does not exist. | 10 §Common issues 8; K1 §Corrections [E] | 🟢 |
| R10 | Language rule | Non-test production files contain CJK characters, against AGENTS.md (example: a comment at `src/utils/cache-index.ts:101`). No lint rule covers this: none in `oxlint-plugin-teamai/rules` rejects CJK characters, and the only Han-script check exempts comment lines from `no-low-value-comments` (`oxlint-plugin-teamai/rules/no-low-value-comments.js:17`, `:47`). | 01 §Known inconsistency 7; 13 §Monitoring; K1 §Corrections [E]; lint coverage checked in code [E] | 🟡 |
| R11 | Platform coverage | Windows CI runs only the `WINDOWS_TESTS` list. A path change outside that list has not run on Windows. | 11 §BR-09 [E] | 🟡 |
| R12 | Untested mode | The http team repo mode was not traced in K1. | K1 §8 [E] | 🟡 |
| R13 | Shared mutable state | Token and process-wide git terminal prompt setting are process-global. Concurrency inside one process sees them. | 03 §Mutual exclusion; 01 §Flow 4 [E] | 🟢 |
| R14 | Write ordering | Pull writes resources and reconciles hooks in one function. In code, resources are written first. | 10 §Flow C [E]; `src/pull.ts:4016-4060` (resources), `:4104` (legacy hook migration), `:4118` (hook reconcile) [E] | 🟡 |
| R15 | Team write path | `--dir` import pushes the team repo directly, without MR review, while `--from-repo` uses MR. | 06 §Common issues; `src/import-from-repo.ts:501,480` [E] | 🟡 |

## Impact surface quick reference
| If this changes | Read first | Then check |
|---|---|---|
| A team file replacing a default | 02 §Architecture (layers) | G8 configuration index, G9 rule matrix |
| Pull behaviour | G2 Chain 1, G5 scenario 1 | G3 S13 ledger, G1 forward index for C2 |
| Workflow run semantics | G2 S1 and the decision tree | G4 driver and runtime codes |
| Provider or token handling | G1 external table | G4 provider rows, G8 credentials |
| Hook behaviour | G5 scenarios 2 and 8 | G7 R09, G1 row C5 |
| Shared spawn or file helpers | G1 reverse index for C12 | G3 cache matrix |

## Summary for maintainers
- Five components are high risk (C1, C2, C3, C9, C12). Blast radius is written out for C2, C3, C9 and C12. C1 is the command entry for all of them and is covered by G1 and G5. C12 carries every spawn and file read. Changes to these need a real-CLI check in a world (11 §BR-03).
- The product graph is one core with cycles. Layer diagrams in the component documents describe intent, not the graph.
- The invariants at R04, R05, R07, and R15 are the most likely to cause a security or ownership incident, so they are the first candidates for a lint rule or a test.
