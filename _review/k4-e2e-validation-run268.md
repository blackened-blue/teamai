# K4 end-to-end validation, run 268

Purpose: a fresh confirmation round after run 267.

Method: the candidate files were chosen by a fixed seed (`random.seed(268)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run268.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | Searched the KB for `describeUnknownTracking`; none. The module's KB row (23_Module_Index_Root_C.md, line 78) describes the judgement of unknown tracking, not the message. | The KB does not describe `describeUnknownTracking`. | `describeUnknownTracking` (`src/teamai-only-files.ts:114`) returns the message that git could not say whether it tracks the file, with the git error. | NOT_IN_KB |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 846); 22_Module_Index_Root_B.md (line 95) | `seedInheritedCheckoutRoots` seeds the tool roots inherited from the main checkout, and returns `seeded`, `not-needed` or `source-missing`. | `seedInheritedCheckoutRoots` (`src/project-agent-root.ts:152-163`). | CORRECT |
| 3 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md (line 221) | `readGateVerdict` returns `MET` when the tool trusts the project, `unanswered` when Codex has no entry for the checkout, and `blocked` when an entry decides against it or the config cannot be read. | `readGateVerdict` (`src/read-gates.ts:75-85`). | CORRECT |
| 4 | 1 (component responsibility) | 62_Deep_Branches_Round18.md (line 88) | `mergeHookOutputs` returns null for no outputs and the single output for one. For several, it joins the `followup_message` values, or the `additionalContext` values when the event names agree, and otherwise returns the first output. | `mergeHookOutputs` (`src/hook-dispatch.ts:136-179`). | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 243) | `builtinAgentsReplacedByTeam` is called from `recall-toggle.ts` (the KB gives lines 122 and 129). The KB does not name the other caller. | Callers in other modules: `src/recall-toggle.ts:132` (the KB's lines differ from the source), `src/resources/agents.ts:433`. The same-file call is `src/builtin-agents.ts:256`. | PARTIAL (the KB names one of two callers in other modules, with lines that differ from the source) |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 800) | The KB lists `src/status.ts`, `src/doctor.ts`, `src/env-commands.ts`, `src/init.ts`, `src/contribute.ts` and `src/namespaced-entries.ts` as importers. These are import lines, not call sites. | Call sites in other modules include `src/doctor.ts:791`, `src/env-commands.ts:276`, `src/init.ts:1205`, `src/contribute.ts:398`, `src/pull.ts:3984`, `src/config.ts:1553`, `src/dashboard.ts:684`, and about twenty more. | PARTIAL (the KB names some importers; most call sites are not named) |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 936) | Yes. `assertHttpEndpoint` checks only the scheme: it throws `Endpoint must be an http(s) URL` for anything other than `http:` or `https:`, so a plain `http://` endpoint passes whatever its host. | `assertHttpEndpoint` (`src/local-agent.ts:588-600`): the check is on `parsed.protocol` only. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 282); 75_Deep_Branches_Round31.md (line 151) | `CURSOR_HOOK_CONTEXT_LIMIT` is 10,000 characters, the most Cursor accepts as `additional_context`. | `CURSOR_HOOK_CONTEXT_LIMIT = 10_000` (`src/hook-dispatch.ts:74`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 571–573) | `loadLocalAgentConfig` reads `config.json` under the local-agent home. A file with `disabled: true` gives null. | `loadLocalAgentConfig` (`src/local-agent.ts:1032-1038`) reads `getConfigPath()`. | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 281) | When a handler reply is not a valid object, the parse error is caught and `mergeHookOutputs` returns the first handler output unchanged. | `mergeHookOutputs` catch branch (`src/hook-dispatch.ts:151-154`) returns `outputs[0]`. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai pull` timing with 20 workspace children; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 75_Deep_Branches_Round31.md (line 151) | Declined: the repository shows the hook's context limit and the size check, not whether Cursor applied the context to a session. | Nothing to verify in the repository: Cursor's use of additional context is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 2, 3, 4, 7, 8, 9, 10)
- PARTIAL: 2 (rows 5, 6)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 1)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **`describeUnknownTracking` (row 1).** The KB does not describe the message (`src/teamai-only-files.ts:114`).
- **Callers of `builtinAgentsReplacedByTeam` (row 5).** The KB names `recall-toggle.ts` with line numbers that differ from the source (`:122`, `:129` in the KB; `:132` in the source). It does not name `src/resources/agents.ts:433`.
- **Call sites of `readWorkspaceChildren` (row 6).** The KB lists importers, not call sites, and misses most call sites (`src/pull.ts:3984`, `src/config.ts:1553`, `src/dashboard.ts:684`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 267 (75.0%) came immediately before it, so runs 267 and 268 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 269 and 270 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 267 (see the quality report), which this run did not change.
