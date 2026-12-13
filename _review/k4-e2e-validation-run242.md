# K4 end-to-end validation, run 242

Purpose: a fresh confirmation round after run 241.

Method: the candidate files were chosen by a fixed seed (`random.seed(242)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run242.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 55_Deep_Branches_Round11.md (line 90); 10_Hooks_Design.md (line 234) | `isCodexTrustGatedTool` checks whether a tool is one of the trust-gated tools, which is only `codex`. | `isCodexTrustGatedTool` (`src/hooks.ts:250-252`) returns `CODEX_TRUST_GATE_TOOLS.has(baseToolOf(tool))`. | CORRECT |
| 2 | 1 (component responsibility) | 10_Hooks_Design.md (lines 14, 54) | `src/bin.ts` is the executable entry. It runs the hook fast path before it loads the CLI bundle. | `src/bin.ts:3` imports `runHookFastPath`; `:13` calls it; `:33` imports `./cli.js`. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 778–780) | `buildPluginSource` builds the OpenCode plugin source, and throws `Cannot resolve the teamai CLI entry` when there is no CLI entry. | `buildPluginSource` (`src/opencode-hooks.ts:92-93`). | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 836–838); 22_Module_Index_Root_B.md (line 94) | `runDeclaredPostPull` runs the team's `postPull` script at the end of a pull. It does nothing when there is no team config, no declared script, or no file at the script path. | `runDeclaredPostPull` (`src/post-pull.ts:83-110`). | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for callers of `effectiveRoles`. 34_Module_Detail_Root_C.md (line 218) gives its return rule and names no caller. | The KB names no caller of `effectiveRoles` outside its module. | Callers are in `src/roles-cmd.ts:212` and `:278`, both in the same module. | NOT_IN_KB |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (lines 450–455) | The KB names no caller of `calculateTeamHealth` outside its module. | Caller: `src/digest.ts:523`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (lines 836–837) | No: `runPostPull` does not read `COLD_PULL_WORST_CASE_MS`. It waits its fixed `POST_PULL_BUDGET_SEC` (90 s), and the cold-pull constant has no reader in `src`. | `COLD_PULL_WORST_CASE_MS` (`src/post-pull.ts:40`) has no reader in `src`, only in `src/__tests__/post-pull.test.ts:82`. `POST_PULL_BUDGET_SEC` (`:48`) is passed to `runPostPull` at `:108`. | CORRECT (premise narrowed from the KB) |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 756) | `OMP_HOOK_FILE` is `teamai-hooks.ts`, written under `hookAdapterDir('omp-extension')`. | `OMP_HOOK_FILE` (`src/omp-hooks.ts:50`); the path is joined at `:315`. | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 778) | `opencodeMcpFile` returns `<project>/.opencode/teamai-mcp.json`. | `opencodeMcpFile` (`src/opencode-hooks.ts:51-52`). | CORRECT |
| 10 | 5 (error or failure) | Searched the KB for `removeOmpHooks`; no passage. | The KB does not describe `removeOmpHooks`. | `removeOmpHooks` (`src/omp-hooks.ts:331-337`) returns without removing when `hasOmpHooks` is false. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai roles set` timing with 10,000 members; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 778) | Declined: the repository shows the plugin file and its path, not whether an editor loaded it. | Nothing to verify in the repository: plugin loading in a running editor is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 7, 8, 9)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 5, 6, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `effectiveRoles` (row 5).** The KB names none. The calls are at `src/roles-cmd.ts:212` and `:278`.
- **Callers of `calculateTeamHealth` (row 6).** The KB names none. The caller is at `src/digest.ts:523`.
- **`removeOmpHooks` (row 10).** The KB does not describe it (`src/omp-hooks.ts:331-337`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. Runs 240 and 241 also scored 75.0%, so the last three valid runs are not a pair at or above 80%. The stop rule remains recorded as met at runs 232 to 235. A new consecutive pair needs runs 242 and 243 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 241 (see the quality report), which this run did not change.
