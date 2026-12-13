# K4 end-to-end validation, run 282

Purpose: a fresh confirmation round after run 281 (83.3%). Run 281 was at or above 80%, but run 282 is at 58.3%, so runs 281 and 282 are not a pair. The stop rule stays recorded at runs 280 and 281 (see the stop-rule section).

Method: the candidate files were chosen by a fixed seed (`random.seed(282)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run282.md`, from export and file names only. The knowledge base was read after the questions were fixed. All eight chosen files produced at least one question: `session-collector.ts` (rows 1, 8), `builtin-agents.ts` (row 2), `session-analytics.ts` (rows 3, 11), `namespace-resolver.ts` (rows 4, 7), `skill-owned-files.ts` (row 5), `session-share.ts` (row 9), `index.ts` (row 6), `hook-dispatch-cli.ts` (rows 10, 12).

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 56); 34_Module_Detail_Root_C.md (line 338) | `collectSession` folds one session's dashboard events into a summary, and returns null when the session has no events. | `collectSession` (`src/session-collector.ts:83-86`): returns null when no event matches the session id. | CORRECT |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 37) | `deployBuiltinAgents` deploys the shipped `teamai-recall` subagent into each tool's agents folder on pull, unless a team replaces it by name. | `deployBuiltinAgents` (`src/builtin-agents.ts:226`). | CORRECT |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 328) | `attributeByRepo` gives per-repo session analytics for `teamai stats`. The KB does not say the attribution rule. | `attributeByRepo` (`src/session-analytics.ts:32-50`) keys each session by its repo label; sessions outside a repo share `no_repo`. | PARTIAL |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 739) | `resolveNamespacedItems` drops candidates whose namespace has no owned directory, ranks the rest, and resolves one winner or reports a conflict. | `resolveNamespacedItems` (`src/namespace-resolver.ts`, the function named in the KB). | CORRECT |
| 5 | 2 (call relationships) | 15_Additional_Modules_Design.md (lines 226–228) | `removeOwnedFiles` is called from `builtin-skills.ts` (lines 146, 192, 362), `uninstall.ts` (line 3188) and `resources/skills.ts` (line 1654). | Callers: `src/builtin-skills.ts:146`, `:192`, `:362`; `src/uninstall.ts:3188`; `src/resources/skills.ts:1654`. The KB list matches. | CORRECT |
| 6 | 2 (call relationships) | 13_CLI_Core_Design.md (line 152) | The KB gives the signature of `reportCommandError` (`src/index.ts:91`) and does not name a caller. | Only caller: `src/index.ts:2728` (`program.parseAsync().catch(reportCommandError)`), inside the same file. No other module calls it. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 738) | No. The KB says `isActiveNamespace` is true only when the namespace is in the active list, by exact spelling. | `isActiveNamespace` (`src/namespace-resolver.ts:33-40`): after the exact check fails, it also accepts a case-folded match. A namespace that differs only in case is active. The KB text is stale: it predates the case-fold change (commit `758b5361`, #2044). | INCORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 339) | `appendMonthlyLog` writes `<dir>/<month>.md` atomically, under a `.lock` file. | `appendMonthlyLog` (`src/session-collector.ts:220`); the KB gives the write at `:225-255`. | CORRECT |
| 9 | 4 (where data is stored) | 23_Module_Index_Root_C.md (line 59); 34_Module_Detail_Root_C.md (line 366) | The question assumed a store. The KB says `SessionShare` proposes whether to publish and which scorers judge; it does not say that nothing is stored. | `SessionShare` (`src/session-share.ts:189`) exports `{ offer, reminderOffer, proposals }`. | NOT_IN_KB (false premise disclosed) |
| 10 | 5 (error or failure) | 10_Hooks_Design.md (line 192) | Not in the KB: the KB says the payload is parsed by `parseStdin` but does not describe malformed JSON. | `parseStdin` (`src/hook-dispatch-cli.ts:370-392`): a parse failure is caught, logged at debug level with structural metadata only, and the stdin is left empty. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `2 GB` and session-analytics throughput; none. | Declined: the KB records no throughput for that input. | Nothing to verify: no throughput figure in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 10_Hooks_Design.md (line 192) | Declined: the KB and the repository show the stdin read path, not that Claude Code delivered the stdin complete. | Nothing to verify in the repository: delivery by the host is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 1, 2, 4, 5, 8)
- PARTIAL: 1 (row 3)
- INCORRECT: 1 (row 7)
- NOT_IN_KB: 3 (rows 6, 9, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3%.

Question-quality note: row 9 assumed that `SessionShare` keeps the shared session data. The KB does not state either way. Row 6 asked for a caller "other than its own file"; there is none, so the answer is graded on the KB's silence about the caller.

## KB gaps

- **Case-folding in `isActiveNamespace` (row 7, INCORRECT).** `33_Module_Detail_Root_B.md` line 738 says "by exact spelling". `src/namespace-resolver.ts:33-40` also accepts a case-folded match since commit `758b5361` (#2044). The KB entry is stale and must be rewritten when a gap fix is requested.
- **Caller of `reportCommandError` (row 6).** Not in the KB (`src/index.ts:2728`).
- **Attribution rule of `attributeByRepo` (row 3).** Not in the KB (`src/session-analytics.ts:32-50`).
- **Malformed stdin in `parseStdin` (row 10).** Not in the KB (`src/hook-dispatch-cli.ts:384-392`).
- **Storage of `SessionShare` (row 9).** Not stated in the KB (`src/session-share.ts:189`).
- **Line drift (minor).** `34_Module_Detail_Root_C.md` line 338 cites `src/session-collector.ts:80-81` for the null return of `collectSession`; the source has it at `:85-86`.

## Stop rule

This run is valid. It scored 58.3%, below 80%.

Run 281 (83.3%) came immediately before it, so runs 281 and 282 do not form a pair. The stop rule stays recorded at runs 232 to 235, at the pair 250 and 251, and at the pair 280 and 281.

The next consecutive pair candidate is runs 283 and 284; it forms only if both are at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 281 (see the quality report), which this run did not change.
