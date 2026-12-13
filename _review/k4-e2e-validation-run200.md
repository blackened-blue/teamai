# K4 end-to-end validation, run 200

Method: questions in `_review/k4-questions-run200.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (locate, read gates, recall scoring, benchmark without-arms, scorer sync, tags, env set, request log retention) had not been read in this session before the questions were fixed.

Question-design note: row 11 was written as a knowledge-boundary question, but the knowledge base states the result cap (top five printed). Its answer is graded as CORRECT for that cap only. The row does not claim any timing or scaling figure.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (`locate.ts`, line 552); 40_Module_Detail_Scorers_Resources_Utils.md (line 466) | Not in the KB for `installOf`. The KB names `deliveryPlaceOf`, and mentions `installOf` only as part of reverse parsing. | `installOf` (`src/locate.ts:65`) returns an `Install` value built from the team's tool paths and the member's scope, tool roots and agent settings. | NOT_IN_KB |
| 2 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 28) | Not in the KB. The KB lists `readGateCheckName` as an export of `read-gates.ts` but does not say what it returns. | `readGateCheckName` (`src/read-gates.ts:41`) returns a check sentence per gate kind, such as "Codex trusts this project, so it loads its team <noun>". | NOT_IN_KB |
| 3 | 1 (component responsibility) | 15_Additional_Modules_Design.md (lines 43, 72); 34_Module_Detail_Root_C.md (line 120) | `isRelevantScore` belongs to recall and decides the `--check` verdict. `computeIdfBaseline` feeds the recall relevance threshold through the IDF baseline. | `isRelevantScore` (`src/recall.ts:125`) and `computeIdfBaseline` (`:154`) are used by `recall` (`:1294`). | CORRECT |
| 4 | 1 (component responsibility) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (line 420); 26_Module_Index_WikiEngine_Benchmark_CI.md (line 48) | A "without" arm runs with the arm's `team: without` paths removed from the team checkout, and the module checks that this changes what pull delivers. `armSources` is listed as an export of the module. | `withoutRefusal` (`src/benchmark/team-without.ts:54`) refuses when the revision cannot be listed or a path is absent or changes nothing. `armSources` is at `:133`. | CORRECT |
| 5 | 2 (call relationships) | 15_Additional_Modules_Design.md (line 321); 37_Module_Detail_WikiEngine_Benchmark_CI.md (line 431) | `syncScorersThenWorkflows` is called by `workflow-commands` and by the benchmark suite cache, and the benchmark arm workflow calls it too. | Callers: `src/workflow-commands.ts:878`, `src/benchmark/suite-cache.ts:39`, `src/benchmark/arm-workflow.ts:50`. | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 495); 23_Module_Index_Root_C.md (line 74) | `tagsSubscribe` is called by `teamai tags subscribe` (`src/index.ts:611-612`). | `src/index.ts:611-612` dynamically imports and calls `tagsSubscribe`. | CORRECT |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (line 870) | No. `envSet` takes no namespace. Without `--global` it writes the team secrets file, and with `--global` the machine secrets file. A namespace's env file is not written by `envSet`. | `envSet` (`src/env-commands.ts:80-83`) has options `stdin`, `fromEnv` and `global`, and no namespace. | CORRECT |
| 8 | 4 (where data is stored) | 38_Module_Detail_Providers_Dashboard_Maintenance.md (line 953); 12_Dashboard_Design.md (line 187) | `REQUEST_LOG_RETENTION_DAYS` limits the `previous` window of the token-cost view. The KB places `requests.jsonl` in the machine dashboard directory. It does not say the constant trims that file. | `REQUEST_LOG_RETENTION_DAYS` (`src/dashboard-collector.ts:150`, 90 days) sets the cutoff in `reconcileRequestLog` (`:1447`), which keeps the latest 90 days of `requests.jsonl`. | PARTIAL (the view use right; the trim of `requests.jsonl` not recorded) |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 494) | `tags.yaml` in the team repo, which is the member's local team checkout. The KB gives `tagsAdd`'s failure case, which leaves the file unchanged. | `tagsAdd` (`src/tags.ts:210`) loads and writes `tags.yaml` under the team checkout `repo.localPath` (`:224-236`). | CORRECT |
| 10 | 5 (error or failure) | 40_Module_Detail_Scorers_Resources_Utils.md (lines 374–375) | It formats a warning for an unknown scorer. The KB says a step naming an unknown scorer is logged as a warning and that nothing there fails the caller. It does not describe the message. | `formatUnknownScorer` (`src/scorers/team-sync.ts:19`) only builds the text, for example "step ... lists scorer ... which has no valid scorers/<name>.md; the step runs without it". The logging is in `syncScorersThenWorkflows` (`:125-129`). | PARTIAL (warning and no-failure rule right; the function's role and text not recorded) |
| 11 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (lines 122–123) | The output shows the top five results. The KB gives no timing or scaling for a 10,000-learning team. | `recall` slices the ranked results to five (`src/recall.ts:1504`). | CORRECT (cap only; no timing claimed) |
| 12 | 6 (knowledge boundary) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (line 420) | Declined: the "without" arm compares pull's delivery keys. It does not show what a member's AI tool does with the delivered files. | Nothing to verify in the repository: the tool's behaviour is outside it. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 3, 4, 5, 6, 7, 9, 11)
- PARTIAL: 2 (rows 8, 10)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 1, 2)
- BOUNDARY_OK: 1 (row 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 1) / 12 = 66.7% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

Note: row 11 is counted as CORRECT, not BOUNDARY_OK. Had it been counted as a declined boundary, the score would be the same (8 of 12).

## KB gaps

- **`installOf` (row 1).** The KB does not say what `installOf` returns (`src/locate.ts:65`).
- **`readGateCheckName` (row 2).** The KB does not say what it returns (`src/read-gates.ts:41`).
- **Request log trim (row 8).** The KB does not say that `reconcileRequestLog` keeps the latest 90 days of `requests.jsonl` (`src/dashboard-collector.ts:1447`).
- **`formatUnknownScorer` (row 10).** The KB does not say the function only formats the message, nor what the message says (`src/scorers/team-sync.ts:19`).

## Stop rule

Run 200 scored 66.7%. It does not add a set at or above 80%.
