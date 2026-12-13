# K4 end-to-end validation, run 245

Purpose: a fresh confirmation round after run 244.

Method: the candidate files were chosen by a fixed seed (`random.seed(245)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run245.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 492) | `isCodexTeamHookDispatcher` checks whether a hook command matches the dispatcher command, `teamai hook-dispatch <event> --tool codex --team-hooks`. | `isCodexTeamHookDispatcher` (`src/codex-team-hooks.ts:89-91`) returns `DISPATCHER_COMMAND.test(command)`. | CORRECT |
| 2 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 32) | The module is `src/git-exclude.ts`, which owns the marked exclude blocks. The KB does not say how `encodeOwnerSegment` encodes the owner name. | `encodeOwnerSegment` (`src/git-exclude.ts:55`) encodes the name's UTF-8 bytes. | PARTIAL (module correct; the encoding is not in the KB) |
| 3 | 1 (component responsibility) | 19_CLI_Behaviour_Workflows_and_Scoring.md (line 36); 33_Module_Detail_Root_B.md (line 719) | `modelsSwitch` points agents at a model profile and writes agent settings and the switch manifest. | `modelsSwitch` (`src/models-cmd.ts:644`) chooses a profile, then loads its values for the target. | CORRECT |
| 4 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 44) | `claudeHookUsesPowerShell` decides whether a Claude hook runs under PowerShell. | `claudeHookUsesPowerShell` (`src/claude-hook-host.ts:135`) takes the platform and the Git Bash path. | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for callers of `resolveVizRoot`. 34_Module_Detail_Root_C.md (line 707) gives its behaviour and names no caller. | The KB names no caller of `resolveVizRoot` outside its module. | All callers are in `src/viz.ts` (`:645`, `:666`, `:679`). | NOT_IN_KB |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 524) | `tagsSubscribe` is called from `src/index.ts`. | Call: `src/index.ts:612`. | CORRECT |
| 7 | 3 (allowed or refused) | Searched the KB for `untrackResolvedMcpFiles`; no passage. The module index (22_Module_Index_Root_B.md, line 74) describes the sidecar only as the record of files teamai wrote. | The KB does not describe `untrackResolvedMcpFiles`. | `untrackResolvedMcpFiles` (`src/mcp-resolved-files.ts:147-156`) changes only entries whose tool list includes the tool it is given. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 123, 164) | `gitExcludeFile` resolves the repository's exclude file, normally `.git/info/exclude`, and returns null when git cannot say. | `gitExcludeFile` (`src/git-exclude.ts:242`). | CORRECT |
| 9 | 4 (where data is stored) | 22_Module_Index_Root_B.md (line 32) | `MCP_EXCLUDE_START` marks the block inside the clone's `info/exclude`. | `MCP_EXCLUDE_START` (`src/git-exclude.ts:45`) is a comment line in the exclude file. | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 332) | The KB says `hooksRemove` removes each hook entry through `reconcileHooks` and warns when some are left. It does not say what happens when the hooks file is missing. | `hooksRemove` (`src/hooks-cmd.ts:374`) reads the local config first; the missing-file branch is not in the KB. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai viz` timing with 50,000 learnings; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 32_Module_Detail_Root_A.md (line 316) | Declined: the repository shows the hook markers, not whether a Copilot hook ran in an editor. | Nothing to verify in the repository: a hook's run in a member's editor is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 1, 3, 4, 6, 8, 9)
- PARTIAL: 1 (row 2)
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 5, 7, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7%.

## KB gaps

- **`encodeOwnerSegment` (row 2).** The KB does not describe the encoding (`src/git-exclude.ts:55`).
- **Callers of `resolveVizRoot` (row 5).** The KB names none. Every caller is in `src/viz.ts`.
- **`untrackResolvedMcpFiles` (row 7).** The KB does not describe it (`src/mcp-resolved-files.ts:147-156`).
- **`hooksRemove` with a missing hooks file (row 10).** The KB does not describe this branch (`src/hooks-cmd.ts:374`).

## Stop rule

This run is valid. It scored 66.7%, below 80%. Runs 240 to 245 contain no consecutive pair at or above 80%. The stop rule remains recorded as met at runs 232 to 235. Run 245 is itself below 80%, so a new consecutive pair needs runs 246 and 247 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 244 (see the quality report), which this run did not change.
