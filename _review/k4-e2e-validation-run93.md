# K4 E2E validation, run 93

Answers from the knowledge base only. Routing started at `README.md`. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `04_Tool_Adapters_Design.md` (AI Quick Reference; Interface Design, Tool ids); `15_Additional_Modules_Design.md` (MCP paths note); `42_Module_Detail_Tool_Packages.md` (`facts.ts` entry) | `TOOL_IDS` is defined in `src/tools.ts:17`; `BUILT_IN_FACTS` is defined in `packages/tool-definitions/src/facts.ts:24`, and `src/tools.ts` re-exports it (`src/tools.ts:67-93`). Per-entry reads are recorded only for codex (`src/tools.ts:70`, `:73`). | not checked | pending |
| 2 | 1 (component responsibility) | `40_Module_Detail_Scorers_Resources_Utils.md` (`src/utils/cache-index.ts` section); `32_Module_Detail_Root_A.md` (`cache-cmd.ts` section) | Declined for the selecting function: the KB records the GC call `gcCache(gcOpts)` from `runGc` (`src/cache-cmd.ts:152-159`) and the defaults (5 GB cap, target ratio 0.8, 30-day stale threshold; `src/utils/cache-index.ts:14-16`), but not which function picks the entries to remove or the module that defines `gcCache`. | not checked | pending |
| 3 | 1 (component responsibility) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (§5.1 Routing); `32_Module_Detail_Root_A.md` (`codebase-cmd.ts` section) | Declined: the KB records only that `--status` is routed at `src/codebase-cmd.ts:131-135` and `:361-412` and what it prints when no teamwiki exists; it names neither the printing function nor a baseline file. | not checked | pending |
| 4 | 2 (call relationships) | `32_Module_Detail_Root_A.md` (`codebase-cmd.ts`, Lock bullet); `40_Module_Detail_Scorers_Resources_Utils.md` (`src/utils/teamwiki-root.ts` and `src/utils/import-lock.ts` sections); `53_Deep_Branches_Round9.md` (§Rule) | Partly answered: the `codebase --deep-enrich` run takes `lockTeamwiki(target)` from `src/utils/teamwiki-root.ts` (`:56-62`), which calls `acquireImportLock` from `src/utils/import-lock.ts` (`:177`). The KB records no lock for the `deep-enrich-plan` verb, so "both take the same lock" is not confirmed. | not checked | pending |
| 5 | 2 (call relationships) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (§4.1 Dispatch; §4.6 Other import sources); `32_Module_Detail_Root_A.md` (`cache-cmd.ts` section) | Partly answered: `import --cache-gc` is sent to `cacheCmd` (`src/index.ts:1703-1718`), `cacheCmd` dispatches to `runGc` (`src/cache-cmd.ts:72-80`), and `runGc` calls `gcCache(gcOpts)` (`src/cache-cmd.ts:152-159`). The module that defines `gcCache` and its removal logic are not recorded. | not checked | pending |
| 6 | 3 (allowed or refused) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (§5.1 Routing; §5.3 table; §4.2 exit codes); `40_Module_Detail_Scorers_Resources_Utils.md` (`src/utils/git.ts` section) | Refused (partly verified): a write into a detached team repo exits 1 at `src/codebase-cmd.ts:158-165`, and the error class is `DetachedTeamRepoError`, defined in `src/utils/git.ts:782-791`. The exact printed text at `codebase-cmd.ts:158-165` is not recorded. | not checked | pending |
| 7 | 3 (allowed or refused) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (§5.3 `codebase --deep-enrich` table) | Refused, exit 1, with the text `Deep enrichment requires --project <slug>.`, printed by `src/codebase-cmd.ts:186-191`. | not checked | pending |
| 8 | 4 (where data is stored) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (§4.3 Writes); `01_Shared_Utilities_Design.md` (Configuration table; Known inconsistency 8); `40_Module_Detail_Scorers_Resources_Utils.md` (`src/utils/cache-index.ts` section) | Default root is `<home>/.teamai/cache/repos` (`getCacheRoot()`, `src/utils/cache-index.ts:96-98`), each clone sits at `<root>/<provider>/<owner>/<repo>` (`src/utils/repo-cache.ts:44-56`), the index is `.cache-index.json` in that root (`cache-index.ts:13`), and `TEAMAI_CACHE_DIR` moves the root. | not checked | pending |
| 9 | 4 (where data is stored) | `06_Codebase_Knowledge_Design.md` (§Core Flows, step 2); `40_Module_Detail_Scorers_Resources_Utils.md` (`src/utils/teamwiki-root.ts` section); `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (§5.1) | With `--output <path>` it is `<path>/teamwiki`; without it, it is `teamwiki/` inside the team repo clone. The choice is made by `resolveTeamwiki` in `src/utils/teamwiki-root.ts:30-36`. | not checked | pending |
| 10 | 5 (error or failure) | `32_Module_Detail_Root_A.md` (`cache-cmd.ts`, Status bullet); `40_Module_Detail_Scorers_Resources_Utils.md` (`src/utils/cache-index.ts`, `loadCacheIndex` `:125`) | Declined for the corrupt-JSON case: the KB says `getCacheStatus` drops entries whose directory is gone and saves the index only when it dropped some (`src/utils/cache-index.ts:436-463`), but it does not record the entry count shown, whether an unparseable index is rewritten or deleted, or the parse handler and its log level. | not checked | pending |
| 11 | 5 (error or failure) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (§5.3 Verbs, `deep-enrich-plan`); `16_CLI_Command_Reference.md` (`teamai codebase deep-enrich-plan` row) | The verb exits 65 through `rejectVerbInput` (`src/index.ts:2006`, `:1979-1981`); the reason `deep-enrich[<p>]: No components in _manifest.json, aborting` is logged as a warning by `DeepEnrich.plan` in `src/deep-enrich.ts:1157`. The KB does not record the stdout output. Option name: `--codebase` per 16, `--project` per §5.3 (conflict not resolved). | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` (Cognitive boundary, "Explicitly not covered": performance, load and latency figures) | Declined: the KB holds no timing or performance data, so the median wall-clock time of `teamai import --cache-gc` cannot be answered from it. | not checked | pending |

## KB gaps

- **Cache GC selection (Q2, Q5):** the function that picks which repo directories to remove, and the module that defines `gcCache`, are not recorded. Only the call site and the defaults are.
- **Cache index corruption (Q10):** the parse-failure handler, its log level, the entry count reported on corrupt JSON, and whether the file is rewritten or deleted are not recorded.
- **`codebase --status` (Q3):** the printing function and the knowledge-base git baseline file are not recorded.
- **`deep-enrich-plan` lock (Q4):** the KB does not say whether the verb takes the import lock.
- **Detached-repo refusal text (Q6):** the exact text and error class at `src/codebase-cmd.ts:158-165` are not recorded.
- **`deep-enrich-plan` stdout and option name (Q11):** the stdout on rejection is not recorded. The option is `--codebase` in 16 but `--project` in §5.3, and the KB does not resolve which is correct.
- **Per-entry `BUILT_IN_FACTS` reads (Q1):** only the codex entries are recorded as reading `BUILT_IN_FACTS` (`src/tools.ts:70`, `:73`). The other 24 entries are not traced.
- **Performance timings (Q12):** excluded by design, so no figure exists in the KB.
- **Freshness:** every answer is at baseline `56fabd9e`. Code verification is not checked in this run (Rule 7).

## Code verification (run 93, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `TOOL_IDS` is at `src/tools.ts:17`; `BUILT_IN_FACTS` is defined at `packages/tool-definitions/src/facts.ts:24`. |
| 2 | PARTIAL | `gcCache` is reached from `runGc` (`src/cache-cmd.ts:152-159`), the defaults are right; the selection function was not named. |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | `lockTeamwiki` (`src/utils/teamwiki-root.ts:56-62`) is right; whether `deep-enrich-plan` takes the same lock was not confirmed. |
| 5 | PARTIAL | `cacheCmd` and `runGc` are right; the module that removes entries was not named. |
| 6 | CORRECT | `DetachedTeamRepoError` is defined at `src/utils/git.ts:782`; the refusal at `src/codebase-cmd.ts:158-165` sets exit 1. |
| 7 | CORRECT | `Deep enrichment requires --project <slug>.` at `src/codebase-cmd.ts:187`, with exit 1 (`:188`). |
| 8 | CORRECT | `getCacheRoot` (`src/utils/cache-index.ts:96-98`) gives `TEAMAI_CACHE_DIR` or `~/.teamai/cache/repos`; the index is `.cache-index.json` (`:13`). |
| 9 | CORRECT | `resolveTeamwiki` (`src/utils/teamwiki-root.ts:30`) chooses `<output>/teamwiki` or the clone's `teamwiki`. |
| 10 | NOT_IN_KB | Declined; the corrupt-index behaviour is not in the KB. |
| 11 | PARTIAL | `rejectVerbInput` and `DeepEnrich.plan` are named; the stdout text and the option name conflict (`--codebase` vs `--project`) were not resolved. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 5/12 (Q1, Q6, Q7, Q8, Q9), PARTIAL 4/12 (Q2, Q4, Q5, Q11), INCORRECT 0/12, NOT_IN_KB 2/12 (Q3, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (5 + 1) / 12 = 50.0% (target at least 80%: NOT met).
KB fix made after this run: none needed; the gaps are function names and the option conflict.
