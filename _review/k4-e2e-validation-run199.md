# K4 end-to-end validation, run 199

Method: questions in `_review/k4-questions-run199.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (Codex build version and project trust, Hermes config and allowlist, push placement, benchmark suite cache, doctor agent models, skill show, OpenClaw plugin path) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | Searched for `oldestCodexBuildVersion`; 14_Uncovered_Modules_Design.md covers `codex-trust.ts` but not the build version. | Not in the KB. | `oldestCodexBuildVersion` (`src/codex-trust.ts:184`) returns the lowest version among the Codex builds when every build reports one, and `null` otherwise. | NOT_IN_KB |
| 2 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 36); 33_Module_Detail_Root_B.md (`hermes-config.ts`) | `upsertSoulRules` and `removeSoulRules` manage the managed rules block in `SOUL.md`. | `upsertSoulRules(soulPath, rulesText)` (`src/hermes-config.ts:137`) and `removeSoulRules` (`:181`) take the file path from the caller. The KB names `SOUL.md`, not the caller's path argument. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`push-namespaces.ts`, lines 829–834) | Not in the KB. The KB describes `NAMESPACE_AXIS`, `NESTED_PLACEABLE_TYPES` and `declaredNamespaceFor`, but not `isAtSharedRoot`. | `isAtSharedRoot` (`src/push-namespaces.ts:114`) is true for an item with no namespace that is either a nested-type item or sits at the second path level. | NOT_IN_KB |
| 4 | 1 (component responsibility) | 36_Module_Detail_Workflow_Runtime.md (line 680) | `loadCachedSuite` and `listCachedSuites` read the benchmark suites pull synced into the member's cache. The KB does not give the cache location. | `loadCachedSuite` (`src/benchmark/suite-cache.ts:103`) reads `suiteCachePath` under `suiteCacheDir` (`:98-100`). The directory was not traced further. | PARTIAL (module and purpose right; the cache location not recorded) |
| 5 | 2 (call relationships) | Searched for `heldAgentNames`; no passage in the KB. | Not in the KB. | `heldAgentNames` (`src/doctor-agent-models.ts:95`) is called from `src/doctor-delivery.ts:1487`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 23_Module_Index_Root_C.md (line 63); 34_Module_Detail_Root_C.md (line 393); 16_CLI_Command_Reference.md (line 130) | `skillShow` is called by `teamai skill show`, implemented in `src/skill-cmd.ts`. | `skillShow` (`src/skill-cmd.ts:52`) is called from `src/index.ts:357-358`, the `skill show` command. | CORRECT |
| 7 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md (lines 237–238) | Yes, if the entry holds exactly `trust_level = "trusted"`. The rule is by shape; teamai does not record who wrote the entry. | `removeOwnedCodexProjectTrust` (`src/codex-trust.ts:516-524`) removes the entry when it matches `OwnedProjectTrustSchema`, a strict object with only `trust_level: 'trusted'`. A hand-written entry of that shape matches. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (`hermes-config.ts`, line 223) | `<home>/shell-hooks-allowlist.json`, where `home` defaults to the Hermes tool home. | `getHermesAllowlistPath` (`src/hermes-config.ts:186-187`) returns `path.join(home, 'shell-hooks-allowlist.json')`, with `home` defaulting to `toolHome('hermes')`. | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (`openclaw-home.ts`, line 706) | `<stateDir>/teamai/teamai-team-hooks.mjs`. | `openclawTeamHookPluginIn` (`src/openclaw-home.ts:44-46`) joins `stateDir`, `teamai` and `teamai-team-hooks.mjs`. | CORRECT |
| 10 | 5 (error or failure) | 14_Uncovered_Modules_Design.md (lines 240–243) | The KB gives `unreadable` for the read gate on an unparseable config, and `failed` when the app server fails. It does not say what `trustCodexProject` does with an unparseable config. | `trustCodexProject` (`src/codex-trust.ts:503`) reads projects through the Codex app server. The projects schema falls back to an empty map on a shape error (`:457-460`). An app-server failure returns `unavailable` or `failed` (`:444-449`). How the app server reports a TOML parse error was not traced. | PARTIAL (failure kinds right; the unparseable-config path not recorded) |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai skill list` with 500 skills. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | README.md (cognitive boundary: Codex runtime behaviour outside the repository) | Declined: teamai writes the trust entry and reads it back, but Codex's own decision is outside the repository. | Nothing to verify: trust is decided by the Codex runtime. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 2, 6, 7, 8, 9)
- PARTIAL: 2 (rows 4, 10)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 1, 3, 5)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **Build version (row 1).** The KB does not describe `oldestCodexBuildVersion` (`src/codex-trust.ts:184`).
- **Scope of `isAtSharedRoot` (row 3).** Not in the KB (`src/push-namespaces.ts:114`).
- **Suite cache location (row 4).** The KB does not give `suiteCacheDir` (`src/benchmark/suite-cache.ts:98`).
- **`heldAgentNames` (row 5).** Not in the KB; its caller is `src/doctor-delivery.ts:1487`.
- **Unparseable Codex config in `trustCodexProject` (row 10).** The KB does not say what the trust write does when the config cannot be parsed.

## Stop rule

Run 199 scored 58.3%. It does not add a set at or above 80%.
