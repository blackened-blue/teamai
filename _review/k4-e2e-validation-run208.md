# K4 end-to-end validation, run 208

Method: questions in `_review/k4-questions-run208.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers.

Selection note: this set draws on code-knowledge recall, learning contribution, the dashboard summary, the MR hint and codebase import. It does not use the tool-adapter modules of run 207, so it is a closer sample of the wider codebase. It is still a small set chosen by the same session.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 80) | Not in the KB for the parsing rules. The KB names `mr-hint.ts` and `parseRemoteToRepo` but not its return on failure. | `parseRemoteToRepo` (`src/mr-hint.ts:165`) returns a repository object for a recognised remote and `null` otherwise. | NOT_IN_KB |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 844) | `groupFactsByModule` groups non-relation facts by top-level directory. | `groupFactsByModule` (`src/enrich-with-ai.ts:123-133`) skips relation facts and keys on the first path segment. | CORRECT |
| 3 | 1 (component responsibility) | 15_Additional_Modules_Design.md (line 96) | At `route` depth it returns the first page with score 10. | `queryCodeKnowledge` (`src/code-knowledge-recall.ts:647-656`) returns `pages[0]` with `score: 10` at route depth. | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 347) | It throws when the evidence for the slug came from a checkout without an origin remote, so the evidence is not replaced. | `localCheckoutSlug` (`src/import-codebase.ts:298-300`) throws that message. | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 546) | `resolveLearningsSubdir` is called by `import-from-mr`. The KB does not name the other caller. | Called from `src/import-from-mr.ts:253` and from `src/utils/learnings-publish.ts:283`. | PARTIAL (import-from-mr right; the learnings publish caller not recorded) |
| 6 | 2 (call relationships) | 12_Dashboard_Design.md (line 120) | `/api/kb-summary` calls `getVizSummary`. | `src/dashboard.ts:990-991` imports and calls `getVizSummary` on a cache miss. | CORRECT |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (line 541) | No. The subdirectory is the single active learnings namespace, or none. With two active namespaces, none is used. | `resolveLearningsSubdir` (`src/contribute.ts:45-47`) uses a namespace only when exactly one is active, and otherwise `''`. | CORRECT |
| 8 | 4 (where data is stored) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 204) | `router.md`: `route` loads only the router page. | `loadWikiPages` (`src/code-knowledge-recall.ts:355-363`) loads only `router.md` at route depth. | CORRECT |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 608) | In memory, in the dashboard server, for 30 seconds (`KB_SUMMARY_TTL_MS`). | `KB_SUMMARY_TTL_MS = 30_000` (`src/dashboard.ts:45`), used by the cache at `:983-993`. | CORRECT |
| 10 | 5 (error or failure) | 15_Additional_Modules_Design.md (lines 49, 96) | Not in the KB. The KB describes the route and BM25 paths and the recall fallback when retrieval throws, not an empty wiki. | `queryCodeKnowledge` (`src/code-knowledge-recall.ts:645`) returns `[]` when no pages load. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for the summary with 10,000 pages. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 15_Additional_Modules_Design.md (line 96) | Declined: the repository shows how answers are retrieved, not whether a retrieved answer matches the current code. | Nothing to verify in the repository: correctness against the running code is a judgement, not a source fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 2, 3, 4, 6, 7, 8, 9)
- PARTIAL: 1 (row 5)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 1, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0% (target ≥ 80%: NOT met).

## KB gaps

- **`parseRemoteToRepo` failure (row 1).** The KB does not say it returns `null` for an unrecognised remote (`src/mr-hint.ts:165`).
- **Empty wiki (row 10).** The KB does not say `queryCodeKnowledge` returns `[]` when no pages load (`src/code-knowledge-recall.ts:645`).
- **Learnings publish caller (row 5).** `src/utils/learnings-publish.ts:283` is not recorded.

## Stop rule

Run 208 scored 75.0%. The stop rule needs two consecutive sets at or above 80%. Run 207 was 91.7% but on a tool-adapter-heavy set, and this run is 75.0%, so the rule is not met.
