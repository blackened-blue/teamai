# teamai-cli Component Dependency Matrix
<!-- search-anchor: component dependencies, dependency matrix, communication method, call relationships, who depends on, depends on, external services -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Answers the retrieval questions "who depends on X?" and "what does X depend on?" for the 13 teamai-cli components C1 to C13. |
| Core value | 13 x 13 communication matrix, forward and reverse dependency indexes, external service dependencies, and a confidence count for every edge. |
| Use cases | Change impact assessment, dependency review, refactoring planning, checking whether a claimed edge is real before relying on it. |
| Interface types | Only `CALL` (in-process import), `FS` (file read or write), `SPAWN` (child process), `GIT`, and `HTTP` occur. No RPC, MQ or DB edge exists (K1 §3, no IDL files, no message-queue client, no database). |
| Confidence | `[E]` EXTRACTED = 1.0, `[I:x]` INFERRED with score x, `[A:x]` AMBIGUOUS with score x. |

Basis codes used in every table: `13 §Flow B` means component document `13_CLI_Core_Design.md`, section Flow B. `path:line` is a file in the repository at commit 56fabd9e. `K1 §5` is the import scan in `k1-architecture-map.md` section 5.

Labelling rule applied to every cell:
- EXTRACTED (1.0): a component document states the edge, and the cited code was re-read for at least one key edge.
- INFERRED (0.8): the K1 import scan shows the edge, but no component document states it. The import itself is structural evidence.
- AMBIGUOUS (0.2 to 0.3): the documents and the scan conflict, or a claimed edge was not found in the cited file.

## Component key
| ID | Component | Source document | Criticality |
|----|-----------|-----------------|-------------|
| C1 | CLI core | 13_CLI_Core_Design.md | P0 |
| C2 | Resource sync | 07_Resource_Sync_Design.md | P0 |
| C3 | Workflow engine | 08_Workflow_Engine_Design.md | P0 |
| C4 | Dashboard | 12_Dashboard_Design.md | P2 |
| C5 | Hooks | 10_Hooks_Design.md | P1 |
| C6 | Git providers | 03_Git_Providers_Design.md | P1 |
| C7 | Codebase knowledge | 06_Codebase_Knowledge_Design.md | P1 |
| C8 | Sessions and scoring | 09_Sessions_and_Scoring_Design.md | P1 |
| C9 | Tool adapters | 04_Tool_Adapters_Design.md | P0 |
| C10 | Runtimes | 05_Runtimes_Design.md | P1 |
| C11 | Default resources | 02_Default_Resources_Design.md | P1 |
| C12 | Shared utilities | 01_Shared_Utilities_Design.md | P1 |
| C13 | Dev and verification | 11_Dev_and_Verification_Design.md | P2 |

Note on C1: the root-level `src/*.ts` modules are counted as C1 by the K1 scan (216 root modules, 13 §Architecture Design). Any "CALL to C1" cell therefore means an import of a root-level module, not necessarily a command.

## N x N component communication matrix
Rows are callers, columns are callees. Cell format is `TYPE[label]`. A dash means no edge was found.

| Caller \ Callee | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 | C10 | C11 | C12 | C13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 CLI core | — | CALL[E] | CALL[E] | CALL[E] | CALL[E] | CALL[E] | CALL[E] | CALL[E] | CALL[E] | CALL[E] | FS[E] | CALL[E] | — |
| C2 Resource sync | CALL[I:0.8] | — | CALL[E] | — | CALL[E] | CALL[E] | — | CALL[A:0.2] | CALL[E] | — | FS[E] | CALL[E] | — |
| C3 Workflow engine | CALL[A:0.3] | CALL[I:0.8] | SPAWN[I:0.8] (self) | — | CALL[A:0.2] | CALL[E] | — | CALL[I:0.8] | CALL[E] | CALL[E] + SPAWN[E] | FS[I:0.7] | CALL[I:0.8] | — |
| C4 Dashboard | CALL[E] | CALL[E] | CALL[E] | — | — | CALL[E] | — | CALL[E] | CALL[E] | — | CALL[I:0.8] | CALL[E] | — |
| C5 Hooks | CALL[E] | CALL[E] | CALL[E] | CALL[E] | — | — | — | CALL[E] | CALL[E] | — | CALL[E] | CALL[E] | — |
| C6 Git providers | CALL[E] | — | — | — | — | — | — | — | — | — | — | CALL[E] | — |
| C7 Codebase knowledge | CALL[E] | CALL[E] | CALL[E] | — | — | CALL[E] | — | — | CALL[E] | CALL[E] | FS[I:0.7] | CALL[E] | — |
| C8 Sessions and scoring | CALL[I:0.8] | CALL[I:0.8] | CALL[E] | CALL[I:0.8] | CALL[I:0.8] | — | — | — | CALL[E] | CALL[E] | CALL[E] | CALL[I:0.8] | — |
| C9 Tool adapters | CALL[E] | CALL[E] | — | — | — | — | — | CALL[E] | — | CALL[A:0.3] | — | CALL[E] | — |
| C10 Runtimes | CALL[A:0.3] | — | — | — | — | — | — | — | CALL[E] | — | — | CALL[E] | — |
| C11 Default resources | — | — | — | — | — | — | — | — | — | — | — | — | — |
| C12 Shared utilities | CALL[E] | CALL[I:0.8] | CALL[I:0.8] | CALL[I:0.8] | — | — | — | — | CALL[I:0.8] | CALL[I:0.8] | — | — | — |
| C13 Dev and verification | CALL[E] | CALL[E] | CALL[I:0.8] | — | — | — | — | CALL[E] | CALL[E] | CALL[E] | CALL[E] | CALL[I:0.8] | — |

External (non-component) edges are listed in the external service table below, not in the matrix: C6 to git hosts and platform CLIs, C10 to sandbox provider CLIs and external runtime binaries, C2 to the team repo remote, C5 to tool settings files.

### Evidence for each non-trivial cell
| Cell | Label | Basis |
|---|---|---|
| C1 → C2 | E | 13 §Flow B (`src/index.ts:278-283` dynamic import of `pull.js`). |
| C1 → C3 | E | 13 §Flow D, `src/workflow-commands.ts:505` (verified present). |
| C1 → C4 | E | 13 §Flow F, `src/index.ts:1455`. |
| C1 → C5 | E | 13 §Interface, `src/index.ts:1554`. |
| C1 → C6 | E | 03 §Upstream: `src/init.ts:1681`, `src/bootstrap.ts:126`, `src/import-repo.ts:214`. |
| C1 → C7 | E | 13 §Flow E, `src/import-from-repo.ts:144` (`runShortcut`), `src/workflow-commands.ts:816` (verified present). |
| C1 → C9 | E | 04 §Upstream, `src/launch-registry.ts:54` (verified present). |
| C1 → C10 | E | 05 §Upstream: "CLI core C1 (2 edges)". |
| C1 → C11 | FS E | 02 §Upstream and `src/builtin-rules.ts:4,17,205` (verified: `packageRoot()` and `DefaultFolders`). |
| C2 → C3 | E | 08 §Upstream: "Resource sync (`syncWorkflows()` defined at `src/pull.ts:3741`)". |
| C2 → C5 | E | 10 §Flow C, `src/pull.ts:3733` and `src/pull.ts:4813` (both verified). |
| C2 → C6 | E | 03 §Upstream: `src/push.ts:445` (verified `getProvider`), `src/push.ts:474`. |
| C2 → C8 | A:0.2 | K1 §5 shows CALL. `src/pull.ts` has no session-flow import (grep; the only "session" match is `SessionToolHomes`). Not stated in 07. Kept as AMBIGUOUS. |
| C2 → C9 | E | 07 §Downstream: `locate()` `src/locate.ts:358` and `writable()` `src/locate.ts:415` (verified `locate`). |
| C2 → C11 | FS E | 07 §Downstream: `src/resources/resolver.ts:6` (`packageRoot`). |
| C3 → C1 | A:0.3 | K1 §5 shows CALL to root modules. Doc 08 assigns `src/workflow-commands.ts` to C3 ("command surface"), while K1 assigns root modules to C1. Ownership conflict. |
| C3 → C5 | A:0.2 | K1 §5 shows CALL. `src/workflow/engine.ts` has no import of a hook module (grep), and no document states the edge. |
| C3 → C6 | E | 03 §Upstream: `src/workflow/pr-delivery.ts:165`, `:235`, `:248` (line 248 verified: `providerForRemote`). |
| C3 → C9 | E | 08 §Downstream and 04 §Flow: `src/workflow/steps/prompt.ts:114` `launchToolFor` (verified). |
| C3 → C10 | E | `src/workflow/drivers/local/local-driver.ts:22` imports `toolsStepRuntime` (verified). |
| C3 → C10 SPAWN | E | `src/workflow/runtimes/stdio.ts:377` `spawnCommand` (verified). |
| C3 → C11 | FS I:0.7 | 08 §Downstream lists default `workflows/`, `drivers/`, `runtimes/`, `sandboxes/`, pointing at `src/folder-markers.ts:16`. The read itself is not traced (K1 §8). |
| C4 → C6 | E | 03 §Upstream: `src/dashboard/self-improvement.ts:206`. |
| C4 → C8 | E | 12 §Downstream: `src/dashboard/scorers.js:399`, `benchmarks.js:476`, `session-sharing.js:631`. |
| C4 → C9 | E | 04 §Upstream: `/api/sessions` (`src/dashboard.ts:538`), `/api/tokens` (`src/dashboard.ts:602`). |
| C5 → C1 | E | `src/hook-handlers.ts:16-25` imports root modules (`./types.js`, `./namespaced-entries.js`, `./update-policy.js`) (verified). |
| C5 → C2 | E | `src/hook-handlers.ts:148` `await import('./pull.js')` (verified). |
| C5 → C3 | E | 10 §Downstream: `src/hook-handlers.ts:442` `./workflow/attempt-marker.js`. |
| C5 → C9 | E | `src/builtin-hooks.ts:10` imports `./tool-registry.js` (verified). |
| C6 → C1 | E | 03 §Known inconsistency 8: 19 root-level import lines (`src/providers/registry.ts:8`). |
| C6 → C12 | E | 03 §Downstream: `spawnCommand` from `src/providers/github/gh-cli.ts:2`. |
| C7 → C1 | E | 06 §Downstream: 38 edges (K1 count, not re-derived; stated by 06). |
| C7 → C10 | E | 06 §Downstream: `src/import-from-repo.ts`, 3 edges. |
| C7 → C11 | FS I:0.7 | K1 §5 `FS [I]`. Not stated in 06. |
| C8 → C3 | E | 08 §Upstream: `src/score-drain.ts`, `src/workflow/cli-start.ts:11`. 09 §Downstream names `teamai-score`. |
| C8 → C10 | E | 05 §Upstream: "Sessions and scoring C8 (1 edge)". |
| C8 → C4 | I:0.8 | Grep-verified, not K1-only: `src/session-flow/captures.ts:125,189,494`, `session-work.ts:446`, `scoring.ts:77` and `session-cmd.ts:50,113` import dashboard modules (`dashboard-collector.ts`, `dashboard/workspaces.ts`); `src/benchmark/report.ts:112` and `start.ts:113` import `dashboard/benchmarks.ts`. No component document states the edge, so it stays INFERRED. |
| C8 → C2, C5, C12 | I:0.8 | K1 §5 only. Docs 09, 10 and 12 state the reverse direction (C2, C4, C5 calling C8), not these edges. |
| C9 → C1 | E | 04 §Downstream: "CLI core C1 (8 edges from `src/launch-registry.ts`)". |
| C9 → C2 | E | 04 §Downstream: "Resource sync C2 (3 edges from `src/launch-context.ts`)". |
| C9 → C8 | E | 04 §Downstream: "Sessions and scoring C8 (4 edges from `src/tool-registry.ts`, `src/tools.ts`)". |
| C9 → C10 | A:0.3 | 04 no longer lists C10 as downstream (K4 fix). 05 states C10 → C9 (34 edges), and the code has that direction. The one src import from a runtime package is a re-export in `src/launch-context.ts:100` (`WORKFLOW_DIR_ENV` from `@teamai/runtime-protocol`), whose owning component is unclear. Kept AMBIGUOUS. |
| C10 → C1 | A:0.3 | K2 correction (K1 §Corrections): "treat that cell as unconfirmed". The scan found 38 root-level import lines in `src/workflow/runtimes/*.ts` (e.g. `cancelled.ts:3` imports `../../launch-context.js`), but these files are claimed by both C3 and C10 (08 and 05). |
| C10 → C9 | E | 05 §Downstream: "Tool adapters C9 (34 edges, `packages/runtime-tools/src/confined.ts`)". |
| C12 → C1 | E | 01 §Known inconsistency 6: 39 root-level import statements from 24 files (24 files verified by grep). |
| C13 → C2 | E | 11 §Downstream: "scripts import `src/pull.js`". |
| C13 → C8 | E | `scripts/verify/doctor.ts:12` imports `src/token-usage/pricing.js` (verified). |
| C13 → C11 | E | `scripts/agent-context-budget.ts:12-13` imports `src/builtin-rules.js` and `src/default-workflows.js` (verified). **Deviation**: K1 §5 shows no C13 → C11 cell. |
| C4 → C11 | I:0.8 | Grep-verified, not stated in any document: `src/dashboard/layered-resources.ts:11` imports `DefaultFolders`, `src/dashboard/improvement.ts:8` imports `DefaultScorers`. |
| C5 → C11 | E | 02 §Downstream: hook params, `src/default-folders.ts:395`. Grep-verified: `src/hook-handlers.ts:971` and `:1102` dynamically import `default-folders.js`. |
| C8 → C11 | E | 02 §Downstream: `shipped`, `src/default-scorers.ts:57`. Grep-verified: `src/scorers/cache.ts:18` and `src/session-flow/captures.ts:13` import the defaults. |

## Deviations between the matrix, the component documents, and the code
| # | Edge | K1 matrix | Component document | Code check | Recorded as |
|---|---|---|---|---|---|
| D1 | C13 → C11 | — | 11 §Downstream: CALL | Verified: `scripts/agent-context-budget.ts:12-13` | E (K1 is wrong) |
| D2 | C2 → C8 | CALL | Not stated in 07 | No session-flow import in `src/pull.ts` | A:0.2 |
| D3 | C3 → C5 | CALL | Not stated in 08 | No hook import in `src/workflow/engine.ts` | A:0.2 |
| D4 | C9 → C10 | — | 04 §Downstream claimed 1 edge; removed in K4 | `src/launch-context.ts:100` re-exports from `@teamai/runtime-protocol`; no `packages/tool-*` file imports a runtime package | A:0.3 (edge ownership unclear) |
| D5 | C10 → C1 | CALL | 05 correction: "only edge is C1 → C10" | 38 root imports exist under `src/workflow/runtimes/` | A:0.3 (ownership of that folder is claimed twice) |
| D6 | C3 and C10 both own `src/workflow/runtimes/` | n/a | 08 lists `stdio.ts` under C3; 05 scopes `src/workflow/runtimes/` to C10 | n/a | Ownership conflict; see G7 |
| D7 | C1 root module ownership | CALL | 08 assigns `src/workflow-commands.ts` to C3 | `workflow-commands.ts` is a root module | A:0.3 (see C3 → C1 above) |
| D8 | C4, C5 and C8 → C11 | — | 02 §Downstream states the C5 and C8 uses; C4 is not stated | Grep: `src/hook-handlers.ts:971`, `src/scorers/cache.ts:18`, `src/dashboard/layered-resources.ts:11` import the defaults | C5 and C8 E, C4 I:0.8 (added to the matrix in the K3 closeout, 2026-12-10) |

## Forward dependency index (what A depends on)
| Component | Depends on | Communication method | Confidence | Typical scenario |
|---|---|---|---|---|
| C1 CLI core | C2, C3, C4, C5, C6, C7, C8, C9, C10, C12 | CALL (dynamic import of each command module) | E | Each command dispatches into its owning component (13 §Flow B to F). |
| C1 CLI core | C11 | FS (built-in deployers read packaged defaults) | E | `teamai pull` deploys `teamai-recall` rule and agent (`src/builtin-rules.ts:205`). |
| C2 Resource sync | C3 | CALL (`syncWorkflows`) | E | Pull delivers workflow definitions the engine runs (08 §Upstream). |
| C2 Resource sync | C5 | CALL (inject and reconcile hooks) | E | Pull rewrites tool hook settings (10 §Flow C). |
| C2 Resource sync | C6 | CALL (`getProvider` in push) | E | Push opens a PR (03 §Flow 1). |
| C2 Resource sync | C9 | CALL (`locate`, `writable`) | E | Each delivered resource is placed into a tool home (07 §Flow A). |
| C2 Resource sync | C11 | FS (`packageRoot`) | E | Teamai defaults are the bottom layer (07 §Downstream). |
| C2 Resource sync | C12 | CALL | E | Shared helpers (07 §Downstream, `src/resources/base.ts:8`). |
| C2 Resource sync | C1 | CALL | I:0.8 | Root-module imports (K1 §5). |
| C2 Resource sync | C8 | CALL | A:0.2 | Not reproduced (D2). |
| C3 Workflow engine | C6 | CALL (PR delivery) | E | `src/workflow/pr-delivery.ts:248` (03 §Flow 2). |
| C3 Workflow engine | C9 | CALL (`launchToolFor`) | E | Prompt steps launch a tool (`src/workflow/steps/prompt.ts:114`). |
| C3 Workflow engine | C10 | CALL + SPAWN (`toolsStepRuntime`, `stdioStepRuntime`) | E | `local-driver.ts:22`, `stdio.ts:377`. |
| C3 Workflow engine | C12 | CALL | I:0.8 | Shared helpers (K1 §5). |
| C3 Workflow engine | C8 | CALL | I:0.8 | Score runs are workflow runs (K1 §5). |
| C4 Dashboard | C1, C2, C3, C8, C12 | CALL | E | Per-route view modules (12 §Downstream). |
| C4 Dashboard | C11 | CALL | I:0.8 | Layered resources and improvement views import the default tables (grep, D8). |
| C4 Dashboard | C6 | CALL | E | Self-improvement view (03 §Upstream). |
| C4 Dashboard | C9 | CALL | E | Sessions and token views (04 §Upstream). |
| C5 Hooks | C1, C2, C3, C4, C8, C9, C12 | CALL | E | Handlers import pull, attempt marker, dashboard collector, session flow, tool registry (10 §Downstream). |
| C5 Hooks | C11 | CALL | E | Hook parameters come from the default folder table (02 §Downstream, D8). |
| C6 Git providers | C1, C12 | CALL | E | Root-level imports and spawn helper (03 §Known inconsistency 8; `gh-cli.ts:2`). |
| C6 Git providers | git host CLIs and REST | SPAWN, HTTP | E | See external table. |
| C7 Codebase knowledge | C1, C2, C3, C6, C9, C10, C12 | CALL | E | Import path (06 §Downstream). |
| C7 Codebase knowledge | C11 | FS | I:0.7 | K1 §5 (not in 06). |
| C8 Sessions and scoring | C3 | CALL | E | Judging runs a workflow (09 §Flow A). |
| C8 Sessions and scoring | C9 | CALL | E | Session readers and token formats (09 §Downstream). |
| C8 Sessions and scoring | C10 | CALL | E | One edge (05 §Upstream). |
| C8 Sessions and scoring | C11 | CALL | E | Scorers import the default scorer and folder tables (02 §Downstream, D8). |
| C8 Sessions and scoring | C1, C2, C4, C5, C12 | CALL | I:0.8 | C4: grep-verified (row above). C1, C2, C5, C12: K1 §5 only. |
| C9 Tool adapters | C1, C2, C8, C12 | CALL | E | Launch registry, delivery context, tool registry, shared helpers (04 §Downstream). |
| C9 Tool adapters | C10 | CALL | A:0.3 | Conflicting (D4). |
| C10 Runtimes | C9, C12 | CALL | E | Confined launch and shared helpers (05 §Downstream). |
| C10 Runtimes | C1 | CALL | A:0.3 | Unconfirmed (D5). |
| C10 Runtimes | provider CLIs, runtime binaries | SPAWN | E | 05 §Downstream, `stdio.ts:377`. |
| C11 Default resources | none | none | E | No outgoing edge (02 §Upstream: "None at run time"). |
| C12 Shared utilities | C1 | CALL | E | 39 root import lines (01 §Known inconsistency 6). |
| C12 Shared utilities | C2, C3, C4, C9, C10 | CALL | I:0.8 | K1 §5 only. |
| C13 Dev and verification | C1, C2, C8, C9, C10, C11 | CALL | E | Verify harness and scripts import source (11 §Downstream; D1 for C11). |
| C13 Dev and verification | C3, C12 | CALL | I:0.8 | K1 §5 only. |

## Reverse dependency index (who depends on A)
Callers are read down each matrix column. AMBIGUOUS callers are listed separately and excluded from the reachability counts in G6.

| Component | Depended on by | Communication method | Confidence | Typical scenario |
|---|---|---|---|---|
| C1 CLI core | C2 (I), C4 (E), C5 (E), C6 (E), C7 (E), C8 (I), C9 (E), C12 (E), C13 (E). AMBIGUOUS: C3 (A:0.3), C10 (A:0.3) | CALL | E or I, per caller | Root-level modules are imported by most components. Change risk is high (G7). |
| C2 Resource sync | C1 (E), C3 (I), C4 (E), C5 (E), C7 (E), C8 (I), C9 (E), C12 (I), C13 (E) | CALL | E or I, per caller | Pull is invoked from the command and the session-start hook (07 §Flow A and B). |
| C3 Workflow engine | C1 (E), C2 (E), C4 (E), C5 (E), C7 (E), C8 (E), C12 (I), C13 (I) | CALL | E or I, per caller | `workflow start` and shortcut starts (08 §Interface). |
| C4 Dashboard | C1 (E), C5 (E), C8 (I), C12 (I) | CALL | E or I, per caller | `teamai dashboard` command (12 §Code entry). Hooks write the events the dashboard reads (10 §Data Model). |
| C5 Hooks | C1 (E), C2 (E), C8 (I). AMBIGUOUS: C3 (A:0.2, G1 D3) | CALL | E or I, per caller | Hook callbacks from tools invoke pull and sessions (10 §Flow B). |
| C6 Git providers | C1 (E), C2 (E), C3 (E), C4 (E), C7 (E) | CALL | E | Init, push, PR delivery, dashboard, import (03 §Upstream). |
| C7 Codebase knowledge | C1 (E) | CALL | E | `teamai import --dir` (06 §Code entry). |
| C8 Sessions and scoring | C1 (E), C3 (I), C4 (E), C5 (E), C9 (E), C13 (E) | CALL | E or I, per caller | Score command, finished-session hook, dashboard views (09 §Upstream). |
| C9 Tool adapters | C1 (E), C2 (E), C3 (E), C4 (E), C5 (E), C7 (E), C8 (E), C10 (E), C12 (I), C13 (E) | CALL | E or I, per caller | Descriptors and session readers are used across the product (04 §Upstream). |
| C10 Runtimes | C1 (E), C3 (E), C7 (E), C8 (E), C12 (I), C13 (E). AMBIGUOUS: C9 (A:0.3, G1 D4) | CALL and SPAWN for external processes | E or I, per caller | External runtimes serve driver steps (05 §Upstream). |
| C11 Default resources | C1 (FS E), C2 (FS E), C3 (FS I:0.7), C4 (I:0.8), C5 (E), C7 (FS I:0.7), C8 (E), C13 (E) | FS, CALL | E or I, per caller | Packaged defaults are read by every layer that resolves layered names (02 §Downstream). |
| C12 Shared utilities | C1 (E), C2 (E), C3 (I), C4 (E), C5 (E), C6 (E), C7 (E), C8 (I), C9 (E), C10 (E), C13 (I) | CALL | E or I, per caller | Logging, JSON, spawn, home (01 §Interface). |
| C13 Dev and verification | none | none | E | Dev tooling only; nothing in the shipped bundle depends on it (11 §Position). |


## External service dependencies
| External service | Depended on by which components | Communication method | Confidence | Degradation strategy |
|---|---|---|---|---|
| GitHub (`github.com`, `api.github.com`) | C6 via C1 (init), C2 (push), C3 (PR delivery), C4 (self-improvement) | SPAWN `gh`, HTTPS REST | E (03 §Interface) | `gh` preferred; REST with `GITHUB_TOKEN` fallback; else throws "Cannot create PR" (03 §Flow 3). |
| GitLab (`gitlab.com` or self-hosted via `GITLAB_URL`) | C6 | HTTPS REST (`api/v4`) | E (03 §Interface) | Host probe asks the member to set `GITLAB_URL` (03 §Registry). Lookups time out at 30 s (03 §Flow 4). |
| TGit (`git.woa.com`) | C6 | SPAWN `gf` via `bash -c`, HTTPS REST `/api/v3` | E (03 §Interface) | `gf` install refused on missing or mismatched SHA-256 (`src/providers/tgit/gf-cli.ts:238,248`). |
| CNB (`cnb.cool`) | C6 | SPAWN `cnb` (installed with `npm install -g`, 120 s timeout) | E (03 §Flow 7) | PR lookup unsupported (`pullRequests` is null), so CI status is `unsupported` (03 §Flow 2). |
| GitCode (`gitcode.com`, `api.gitcode.com/api/v5`) | C6 | HTTPS REST | E (03 §Interface) | Token from `GITCODE_TOKEN` or `GC_TOKEN` (03 §Auth). |
| Any other git host | C6 (generic provider) | SPAWN `git` | E (03 §Registry) | Create and PR operations throw by design (03 §Common issues 4). |
| Platform download mirror (`mirrors.tencent.com`) | C6 | `curl` via `execSync` | E (03 §Interface) | Install fails closed on digest mismatch. |
| Team repo remote (git, http, or self mode) | C2 | SPAWN `git` (fetch), HTTPS (http mode) | E (07 §Flow A) | Fetch within 24 h TTL is skipped; a failed submodule keeps the old revision (07 §Flow C). |
| Team endpoint for local agent | C1 (`src/local-agent.ts`), C5 handlers | HTTP, 5 routes | I:0.7 | Target endpoint not verified (K1 §3, `src/local-agent.ts:253-257`). |
| Sandbox provider CLIs (docker, podman, sbx, bwrap, seatbelt); Vercel uses an SDK | C10 | SPAWN (Vercel: `@vercel/sandbox` SDK at `packages/runtime-sandbox/src/providers/vercel.ts:5`, plus `tar` at `:201`) | I:0.9 (05 §Downstream; corrected in code, was E: Vercel is not a spawned CLI) | docker, podman, sbx: `cliOf` spawn at `packages/runtime-sandbox/src/providers/cli.ts:77`, ENOENT reported as not installed at `cli.ts:90`; bwrap and seatbelt exec through `spawn('/bin/sh')` at `providers/native.ts:327`, with preflight `execFile` at `providers/bwrap.ts:105` and `providers/seatbelt.ts:203,211`; Windows refused for all providers at `src/main.ts:104-105` |
| External runtime binaries (`teamai-runtime-sandbox`, `-t3`, `-paseo`) | C3 via C10 | SPAWN with stdio JSON lines | E (05 §Interface, `stdio.ts:377`) | Child exit fails in-flight requests; stderr tail kept (05 §Flow). |
| AI coding tools (launch profiles) | C3 via C9 and C10 | SPAWN | E (04 §Flow, 08 §Flow A) | Unsupported tool gives `tool_unsupported`; unavailable gives `tool_unavailable`. |
| npm registry (CNB CLI install) | C6 | SPAWN `npm` | E (03 §Flow 7) | Failure logs a manual install hint and rethrows (03 §Flow 7). |

## Confidence statistics
Counted over the 86 non-dash matrix cells above. External edges in the table are counted separately.

| Label | Count | Notes |
|------|------|------|
| EXTRACTED | 61 | Stated in a component document and, for most, re-read in code. |
| INFERRED | 20 | K1 import scan only, scored 0.7 or 0.8. |
| AMBIGUOUS | 5 | Scores 0.2 or 0.3. Edges D2, D3, D4, D5 and C3 → C1. |

Relationships listed as AMBIGUOUS need manual confirmation before a change relies on them. The four largest are C2 → C8, C3 → C5, C9 → C10 and C10 → C1.
