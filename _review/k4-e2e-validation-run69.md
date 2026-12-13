# K4 end-to-end validation, run 69

Answers come from the knowledge base only. Routing started at `README.md`. Documents read: `07_Resource_Sync_Design.md`, `04_Tool_Adapters_Design.md`, `09_Sessions_and_Scoring_Design.md`, `14_Uncovered_Modules_Design.md`, `15_Additional_Modules_Design.md`, `18_CLI_Behaviour_Machine_and_Hooks.md` (lines 1-487 of 713). No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `07_Resource_Sync_Design.md`: AI Quick Reference; Sub-modules; Placement row | Declined in part. The KB says rules are written through `locate()` and `writable()` (`src/resources/rules.ts:1158`) inside each handler's `pullItem`. It does not name the byte-writing function in `rules.ts` or the caller that builds each copy. | not checked | pending |
| 2 | 1 (component responsibility) | `07_Resource_Sync_Design.md`: Flow A step 7; `04_Tool_Adapters_Design.md`: Architecture Design, Data Model (`ToolDescriptor.agents`) | Declined. The KB says agents are one of five pull types, delivered through `pullItem`, and that each tool descriptor has an `agents` channel (`packages/tool-core/src/definition.ts:441`). It does not name the module or function that picks the file extension, nor Codex's extension. | not checked | pending |
| 3 | 1 (component responsibility) | `04_Tool_Adapters_Design.md`: AI Quick Reference; `07_Resource_Sync_Design.md`: Flow A; `18_CLI_Behaviour_Machine_and_Hooks.md`: section 6, `teamai remove` Writes | Partial. The KB says only that `teamai remove` refreshes the marketplace file after a skill removal (`src/remove.ts:307-311`) and stages `.codebuddy-plugin/`. The keeping function, its module and the second calling command are not in the KB. | not checked | pending |
| 4 | 2 (call relationships) | `14_Uncovered_Modules_Design.md`: section 5, Grant path and Not verified | Partial. `trustCodexHooks` (`codex-trust.ts:586`) calls `ensureProjectTrusted`. The hook trust it grants is written to `hooks.state` (`codex-trust.ts:611`); project trust is written under `projects` with `trust_level = "trusted"`. The KB does not say how it learns which hooks Codex loaded. The app-server exchange is marked Not verified. | not checked | pending |
| 5 | 2 (call relationships) | `09_Sessions_and_Scoring_Design.md`: Archive, Data Model (`sessions/`); `18_CLI_Behaviour_Machine_and_Hooks.md`: section 6 (`reports-branch.ts` cited); `15_Additional_Modules_Design.md`: section 6 (`branch-worktree.ts:66-70`) | Declined. No routed document names `src/session-flow/archive.ts`, and none gives the call chain from it through `reports-branch.ts` to the branch-worktree module. Doc 09 names only `src/session-flow/sync.ts:791` for publishing to the team repo `sessions/` directory. | not checked | pending |
| 6 | 3 (allowed or refused) | `18_CLI_Behaviour_Machine_and_Hooks.md`: section 7, `teamai update`, "Running copy is current" | The update returns outcome `skipped`, prints `Already up to date (v<cur>)`, and exits 0. The KB says an older registered copy is updated only when the policy is `auto` and `updateOtherInstallations` is `true` (`src/update.ts:1256-1262`). | not checked | pending |
| 7 | 3 (allowed or refused) | `15_Additional_Modules_Design.md`: section 6, Refusals | Partial. The KB says `promote-publish` refuses a pinned team ref (`src/maintenance/promotion-publish.ts:27-29`) and that a busy sync lock throws at `:45-47`. The function that refuses, the exact message, and whether the refusal runs before the lock are not in the KB. | not checked | pending |
| 8 | 4 (where data is stored) | `07_Resource_Sync_Design.md`: Configuration table (`sharing.docs.localDir`) | Declined in part. The KB gives the default `.teamai/docs/` in a workspace and cites `src/index.ts:270` as the setting's source. It does not say how a home-directory path such as `~/team-docs` resolves in project scope, and it names no computing function. | not checked | pending |
| 9 | 4 (where data is stored) | `09_Sessions_and_Scoring_Design.md`: sub-modules (Benchmarks row) and Interface table | Declined. The KB covers benchmark planning (`src/benchmark/start.ts:80`) but not the cache path for a suite named `<name>`, the self-mode path segment, or the functions that compute them. | not checked | pending |
| 10 | 5 (error or failure case) | `09_Sessions_and_Scoring_Design.md`: Monitoring and Alerting; Flow C; Configuration | Yes, `teamai score --drain` exits 1 when a usage report was not sent (`src/score-drain.ts:471-474`). Usage goes to `stats/<member>.yaml` (`src/score-drain.ts:89`). The KB does not name the function that decides the exit code or the one that prints the failure. | not checked | pending |
| 11 | 5 (error or failure case) | `07_Resource_Sync_Design.md`: Sub-modules, Flow A, Configuration | Declined. Doc 07 has no managed-block handling. It mentions only the shared-instructions pull step (`src/pull.ts:3074`). The KB does not say what pull does to a file with a start marker and no end marker, or what message it prints. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`: Cognitive boundary, "Explicitly not covered" (performance, load and latency figures) | Declined. The README says performance and latency figures are not covered and that benchmarks are described, not measured. No figure exists in the KB for `annotateCodebaseSourceFreshness` on any checkout size. | not checked | pending |

## KB gaps

- **Routing.** The README routing table names no document for CLI behaviour, Codex project trust, or promotion. `14`, `15` and `18` were reached only through the README document index, so their routing is a gap.
- **Q1, Q2.** The `src/resources/rules.ts` byte-writing function, its caller that builds each copy, and the agent extension logic per tool are not in the routed component document. The module-detail documents (`32`–`43`) may hold them, but the routing does not point there.
- **Q3.** The CodeBuddy marketplace sync function, its module, and the second calling command are not in the KB.
- **Q4.** How `trustCodexHooks` discovers loaded hooks is not in the KB. Doc 14 marks the app-server exchange Not verified.
- **Q5.** No document covers `src/session-flow/archive.ts` or the call chain to `reports-branch.ts` and the branch-worktree module.
- **Q7.** The refusal function, its message, and its ordering against the sync lock for `promote-publish` are missing.
- **Q8.** Path resolution for `sharing.docs.localDir` in project scope, and the function that computes it, are missing.
- **Q9.** Benchmark suite cache location and the self-mode segment are missing from doc 09. Doc 19 (CLI behaviour: benchmark) and the deep-branches document on the benchmark cache may hold them, but they were not routed, so I did not read them.
- **Q10.** The names of the function that decides the `score --drain` exit code and the one that prints the failure are missing.
- **Q11.** Managed-block handling for a start marker without an end marker is missing.
- **Q12.** Correctly declined. The README boundary covers it.
- **Doc 18 read.** Only lines 1-487 of 713 were read, which contain the `teamai update` section used for Q6. The rest was not needed for these answers.

## Code verification (run 69, by the session that graded it, 2026-12-02)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined in part; the byte-writing function in `src/resources/rules.ts` is not in the routed document. |
| 2 | NOT_IN_KB | Declined; the agent extension logic is not in the routed document. |
| 3 | PARTIAL | `remove.ts` refresh is right; the keeping function (`refreshMarketplace`, `src/resources/marketplace.ts:80`) and the second caller (`push.ts`) were not named. |
| 4 | PARTIAL | `ensureProjectTrusted` (`src/codex-trust.ts:484`, called from `:591`) and the `hooks.state` write (`:611`) are right. How the hooks are discovered was not answered. |
| 5 | NOT_IN_KB | Declined; the archive call chain is not routed. |
| 6 | CORRECT | `src/update.ts:1256-1262`: policy and `updateOtherInstallations` check, `log.info('Already up to date')`, returns `skipped`. The exit code 0 was not separately checked. |
| 7 | PARTIAL | Pinned-ref refusal at `src/maintenance/promotion-publish.ts:27-29` and the busy-lock error at `:45-47` are right; the refusing function and the ordering were not named. |
| 8 | NOT_IN_KB | Declined. |
| 9 | NOT_IN_KB | Declined; the suite cache is not in the routed document. |
| 10 | PARTIAL | Exit 1 when a usage report was not sent is right (`src/score-drain.ts:473-474` `hasFailed`, `src/score-commands.ts:248`). The functions were not named. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q6), PARTIAL 4/12 (Q3, Q4, Q7, Q10), NOT_IN_KB 6/12 (Q1, Q2, Q5, Q8, Q9, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (1 + 1) / 12 = 16.7% (target at least 80%: NOT met).

The main cause is routing: the README had no row for CLI behaviour, Codex trust, promotion or benchmarks, so the agent could not reach docs 17 to 20 or 14 and 15 for those topics.
KB fix made after this run: README routing rows added for CLI behaviour (17-20), additional modules (14, 15), module detail (32-43) and benchmarks (19, 37).
