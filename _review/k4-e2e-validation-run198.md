# K4 end-to-end validation, run 198

Method: questions in `_review/k4-questions-run198.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (namespace resolver, default workflows, session store directories, agent format, workflow retry, shortcut callers, doctor delivery) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`namespace-resolver.ts`, lines 682–683) | `activeNamespaceRank` orders active namespaces, and `resolveNamespacedItems` orders candidates by rank and then by source. The KB does not define the rank. | `activeNamespaceRank` (`src/namespace-resolver.ts:48-56`) gives 0 for no namespace, the position in the active list for an exact match, and a case-folded match otherwise. | PARTIAL (ordering use right; the rank definition not recorded) |
| 2 | 1 (component responsibility) | 02_Default_Resources_Design.md (lines 11–16) | Not in the KB. The KB names `default-workflows.ts` as the default workflow reader but does not describe `RunOriginSchema`. | `RunOriginSchema` (`src/default-workflows.ts:106`) is a union on `source`: `team` (with optional revision and version) or `default` (with the teamai version). | NOT_IN_KB |
| 3 | 1 (component responsibility) | 39_Module_Detail_Session_Flow_Pkg.md (lines 123–130) | `storeDirOf` returns the session-store directory for a built-in platform, the instance home joined with the store directory for an instance platform, and `''` otherwise. | `storeDirOf` (`src/session-flow/adapters/index.ts:147-155`) matches this. | CORRECT |
| 4 | 1 (component responsibility) | 40_Module_Detail_Scorers_Resources_Utils.md (lines 436–442, 468) | `parseAgentYaml(content, filename)` parses the content it is given, which is the canonical agent YAML. The KB does not say where that content comes from for a pull. | `parseAgentYaml` (`src/resources/agent-format.ts:145`) takes the content and filename; the reader of the canonical YAML is in `src/resources/agents.ts`, not traced here. | PARTIAL (function right; the source of the content not recorded) |
| 5 | 2 (call relationships) | 06_Codebase_Knowledge_Design.md (lines 13, 23, 38) | `runShortcut` is called by `teamai import --dir`, through `ImportFromRepo.start`. | `runShortcut` is called from `src/import-from-repo.ts:144`, `src/import-from-mr.ts:422`, `src/import-local.ts:338`, `src/ci/extract-mr.ts:405`, `src/codebase-cmd.ts:70` and `src/index.ts:2314`, `:2461`. The KB lists only the import path. | PARTIAL (one caller right; the others not recorded) |
| 6 | 2 (call relationships) | Searched for `resolveRootOverrides`; no passage. | Not in the KB. | `resolveRootOverrides` is in `src/namespace-resolver.ts`; its callers were not traced in this run. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 76_Deep_Branches_Round32.md (lines 100–101, 108–113); 19_CLI_Behaviour_Workflows_and_Scoring.md (line 130) | The retry looks up the run's owner configuration by run id, not by the current directory. The KB does not say whether a run started by another member, on another machine, can be retried. | `workflowRetry` (`src/workflow-commands.ts:1343`) goes through `workflowControl` and `readyRunConfig`, which use `runOwner` with `allowRemote: false` (`:1267`, `:413`, `:391-410`). | PARTIAL (lookup right; the cross-member case not recorded) |
| 8 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md (lines 440–441) | `agentFileExtensionForTool` decides it per tool: copilot uses `.agent.md`, codex, codex-internal and tcodex use `.toml`, kiro uses `.json`, and every other tool uses `.md`. | `agentFileExtensionForTool` (`src/resources/agent-format.ts:40-53`) matches this. | CORRECT |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (lines 737–740) | Not in the KB. The KB names `buildSkillDirChecks` and its callers, but not where it looks for a skill directory. | `buildSkillDirChecks` (`src/doctor-delivery.ts:460`) reads the writable skill locations of each tool, then compares them with the record of the delivering checkout. | NOT_IN_KB |
| 10 | 5 (error or failure) | 40_Module_Detail_Scorers_Resources_Utils.md (line 441) | A YAML parse error returns `{ ok: false, reason }`. | `parseAgentYaml` returns `{ ok: false, reason }` on a YAML parse error (`src/resources/agent-format.ts:151`). | CORRECT |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai workflow start`. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | README.md (cognitive boundary: AI tool behaviour outside the repository) | Declined: the repository shows what teamai writes, not that a tool reads it. | Nothing to verify: a tool's reading is outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 3 (rows 3, 8, 10)
- PARTIAL: 4 (rows 1, 4, 5, 7)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 2, 6, 9)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (3 + 2) / 12 = 41.7% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **Namespace rank (row 1).** The KB does not define `activeNamespaceRank` (`src/namespace-resolver.ts:48-56`).
- **`RunOriginSchema` (row 2).** The KB does not describe the run origin union (`src/default-workflows.ts:106-110`).
- **Agent YAML content source (row 4).** The KB does not say where the canonical agent YAML content is read for a pull.
- **Shortcut callers (row 5).** The KB lists `teamai import --dir` only; `runShortcut` has at least six callers.
- **`resolveRootOverrides` (row 6).** Not in the KB.
- **Cross-member retry (row 7).** The KB does not say whether a run started elsewhere is found by `runOwner`.
- **Skill directory check (row 9).** The KB does not say which directories `buildSkillDirChecks` reads.

## Stop rule

Run 198 scored 41.7%. It does not add a set at or above 80%.
