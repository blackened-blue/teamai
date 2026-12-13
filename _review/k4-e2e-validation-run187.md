# K4 end-to-end validation, run 187

Method: questions in `_review/k4-questions-run187.md`, written from the repository's file names and export names before any knowledge-base text was read. Answers were then written from the knowledge base text only (the README routing, then the documents cited in each row). Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. This run touched modules the session had not read before, so it is less affected by earlier reads than run 186.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 16_CLI_Command_Reference.md (line 74) | `src/doctor.ts`. The KB does not name `runChecks` or `resolveDoctorContext`. | `src/doctor.ts` exports `resolveDoctorContext` (`:787`), `runChecks` (`:1120`) and `doctor` (`:1187`). The module is right; the two helper functions are not in the KB. | PARTIAL (module right, helpers not recorded) |
| 2 | 1 (component responsibility) | 09_Sessions_and_Scoring_Design.md (line 92) | `planBenchmark` in `src/benchmark/start.ts:80` returns a plan or a refusal. | `planBenchmark` (`src/benchmark/start.ts:80`) returns `{ planned, generated, timeoutMs }` or `{ refused }`. | CORRECT |
| 3 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 72) | `src/mcp-git-exclude.ts`, through `carriesResolvedValue`, decides which MCP entries carry a resolved secret. | `src/mcp-git-exclude.ts` exports `carriesResolvedValue` (`:37`). | CORRECT |
| 4 | 1 (component responsibility) | 07_Resource_Sync_Design.md (line 141) | Uninstall reads the delivery ledger (`src/uninstall.ts:1215`, `:1492`, `:1509`) to decide which copies to remove. The helper that removes them is not named. | `src/uninstall.ts` reads the ledger through `deliveredHashes` (`:1215` area). The KB does not name `deliveredHashes`. | PARTIAL (ledger right, helper not named) |
| 5 | 2 (call relationships) | 07_Resource_Sync_Design.md (lines 29, 60) | `src/namespace-resolver.ts`. The KB cites `src/resources/resolver.ts:528-545` for the precedence rule, but does not list the importers. | `namespace-resolver.ts` is imported by `namespaced-entries.ts`, `push-namespaces.ts`, `doctor-delivery.ts`, `benchmark/team-without.ts` and `benchmark/suite-cache.ts`. `src/resources/resolver.ts` is not among them. | PARTIAL (module right; the answer's implied link to `resolver.ts` is not an import) |
| 6 | 2 (call relationships) | 22_Module_Index_Root_B.md (line 36); 33_Module_Detail_Root_B.md (line 220) | Not in the KB. The KB names `getHermesConfigPath` and `upsertSoulRules` in `hermes-config.ts`, but not which of them the hook installer calls. | `src/hermes-hooks.ts` imports `upsertHermesHook`, `removeHermesHookByCommand`, `hasHermesHookCommands`, `addHermesAllowlist`, `removeHermesAllowlist`, `enableHermesPlugin`, `disableHermesPlugin` from `hermes-config.ts`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 07_Resource_Sync_Design.md (line 141); 15_Additional_Modules_Design.md (line 228) | No. Uninstall removes copies recorded in the delivery ledger, and skill files only when `removeOwnedFiles` proves they are owned. Other files stay. | Ledger reads through `deliveredHashes` (`src/uninstall.ts`), and `removeOwnedFiles` is called at `src/uninstall.ts:3188` with `ownedSkillFiles`. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 722); 22_Module_Index_Root_B.md (line 87) | In process memory only: a `Map` keyed by binary name in `opencodeMajorVersion`, asked once per run. No file. | `src/opencode-version.ts` keeps `majorVersions = new Map<string, Promise<number>>()` and writes no file. | CORRECT |
| 9 | 5 (error or failure) | 09_Sessions_and_Scoring_Design.md (line 92); 19_CLI_Behaviour_Workflows_and_Scoring.md (line 291) | `planBenchmark` returns a refusal envelope in general. The KB does not say which refusal a missing step gets. | `planBenchmark` returns `{ refused }` on a blocked case (`src/benchmark/start.ts:80-84`). The missing-step case was not traced. | PARTIAL (general refusal right; missing-step case not recorded) |
| 10 | 4 (where data is stored) | 22_Module_Index_Root_B.md (line 92); 33_Module_Detail_Root_B.md (line 755) | The pid monitor writes no file. It reads the process table through `ps` with a 2000 ms timeout. | `src/pid-monitor.ts` has no `writeFile`, `appendFile` or `writeFileSync` call. | CORRECT (the question's premise of a written file is wrong, and the answer rejects it) |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no memory measurement for `teamai doctor`. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | README.md (cognitive boundary: runtime behaviour not verified by running the CLI) | Declined: the repository shows what teamai writes for Hermes, not that Hermes accepts it. | Nothing to verify: Hermes's own acceptance is outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 2, 3, 7, 8, 10)
- PARTIAL: 4 (rows 1, 4, 5, 9)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 6)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **Doctor helpers (row 1).** `resolveDoctorContext`, `runChecks` and `doctor` in `src/doctor.ts` are not named in the KB.
- **Uninstall helper (row 4).** The ledger read goes through `deliveredHashes` (from `src/pull.ts`), which the KB does not name.
- **Namespace importers (row 5).** The KB does not list the modules that import `namespace-resolver.ts`.
- **Hermes installer calls (row 6).** The KB does not say which `hermes-config.ts` functions `src/hermes-hooks.ts` calls.
- **Missing benchmark step (row 9).** The refusal for a step that does not exist is not recorded.

## Stop rule

Run 187 scored 58.3%. It does not add a set at or above 80%.
