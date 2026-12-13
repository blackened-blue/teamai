# K4 end-to-end validation, run 223

Purpose: a fresh confirmation round after run 222.

Method: the candidate files were chosen by a fixed seed (`random.seed(223)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run223.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 10_Hooks_Design.md (line 234); 55_Deep_Branches_Round11.md (line 90) | `isCodexTrustGatedTool` decides whether a tool's hooks are gated by Codex trust. Only `codex` is in the gate set. | `isCodexTrustGatedTool` (`src/hooks.ts:250-252`) checks `CODEX_TRUST_GATE_TOOLS`. | CORRECT |
| 2 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 50); 33_Module_Detail_Root_B.md (line 417) | `parseLearningDraft` parses the learning draft the AI wrote, in `import-mr.ts`. | `parseLearningDraft` is exported from `src/import-mr.ts`. | CORRECT |
| 3 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 71); 33_Module_Detail_Root_B.md (lines 621–623) | `mcpInject` injects the team's MCP servers. The KB records its options and caller, not which configs it writes. | `mcpInject` (`src/mcp-cmd.ts:159-167`) calls `reconcileMcpForConfig`. The target configs were not traced. | PARTIAL (the purpose is right; the write target is not in the KB) |
| 4 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 695) | `DefaultScorers` holds `NAMES`, `VARIABLES`, `isName`, `shipped`, `problems` and `fillIn`. | `DefaultScorers` (`src/default-scorers.ts:156`). | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 838) | `seedProjectAgentRoot` is called by `hook-handlers.ts` on session start. | Called at `src/hook-handlers.ts:143`, the only caller in `src/`. | CORRECT |
| 6 | 2 (call relationships) | Searched the KB for callers of `hookLimitProblem`; the only match is its definition (33_Module_Detail_Root_B.md, line 495). | Not in the KB. | Called at `src/doctor-delivery.ts:3130` and `src/pull.ts:4856`, besides `src/instruction-targets.ts:381`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | Searched the KB for `deliversInstructionsByHook`; no match. | Not in the KB. | `deliversInstructionsByHook` is true when the tool has a run-time block channel for the scope (`src/instruction-targets.ts:140-142`). | NOT_IN_KB |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 236); 19_CLI_Behaviour_Workflows_and_Scoring.md (line 384) | `saveSession` writes the local log to `<teamai home>/session-logs/<YYYY-MM>.md`. | Local log path from `getSessionLogsDir` (`src/types.ts:2102`), always written (`src/save-session.ts:83-90`). | CORRECT |
| 9 | 4 (where data is stored) | 22_Module_Index_Root_B.md (line 95); 33_Module_Detail_Root_B.md (lines 835–838) | `createProjectToolRoots` creates the tool roots, such as `.claude`, under the checkout. | `createProjectToolRoots` (`src/project-agent-root.ts:57-65`). | CORRECT |
| 10 | 5 (error or failure) | 22_Module_Index_Root_B.md (line 87); 33_Module_Detail_Root_B.md (line 778) | It returns V2 when the binary prints nothing or exits non-zero. | `opencodeMajorVersion` (`src/opencode-version.ts:16-24`), fallback per the comment at `:11-14`. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai mcp list` timing with 300 servers; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (lines 619–624) | Declined: the repository shows what teamai writes, not whether a server connects at run time. | Nothing to verify in the repository: connection is a runtime fact of the member's tool. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 4, 5, 8, 9, 10)
- PARTIAL: 1 (row 3)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 6, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `hookLimitProblem` (row 6).** Not in the KB. It is called from `src/doctor-delivery.ts:3130` and `src/pull.ts:4856`.
- **`deliversInstructionsByHook` (row 7).** Not in the KB. It is true when the tool has a run-time block channel for the scope (`src/instruction-targets.ts:140-142`).
- **Write target of `mcpInject` (row 3).** The KB does not say which configs `reconcileMcpForConfig` writes (`src/mcp-cmd.ts:164`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. The rule was recorded as met at runs 220 and 221. Runs 222 and 223 are both below 80%, so the recorded pair has not been reproduced in the two rounds since.

Open from earlier runs, not fixed: `describeToolHomeChange` callers (runs 218 and 220), `isNamespaceDir`, `hooksRemove` with invalid JSON, the iWiki token and endpoint, `loadFailure` (run 218), callers of `createDeliveryRecorder` and `sendWebhook`, the default-branch refusal in `explicitBranchRefusal`, and the `delivered-folders` marker text (run 221), the caller of `removeHermesA2aControl`, the direct callers of `entryFilePath`, and the missing-folder branch of `upgradeCodebaseWiki` (run 222).
