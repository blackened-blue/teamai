# K4 end-to-end validation, run 211

Method: the candidate files were chosen by a fixed seed (`random.seed(211)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run211.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 392); 22_Module_Index_Root_B.md (line 50) | `fetchMR` routes an MR URL to its provider's fetcher by host. The KB does not say what data it returns. | `fetchMR` (`src/import-mr.ts:19`) routes by the URL host and returns `MRData`. The fields of `MRData` were not traced. | PARTIAL (routing right; the returned data not recorded) |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 858) | `tagsList` prints the member's subscriptions and the tag table from the team repo. | `tagsList` (`src/tags.ts:55`) reads `tags.yaml` and prints. | CORRECT |
| 3 | 1 (component responsibility) | Searched for `salvageStdinFields`; no passage in the KB. | Not in the KB. | `salvageStdinFields` (`src/hook-dispatch-cli.ts:130`) recovers the string fields from raw stdin that did not parse as JSON, using a pattern match per salvageable field. | NOT_IN_KB |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 824) | `isFilePush` is true when `--file` or `--path` is given. | `isFilePush` (`src/push-file.ts:47-48`) returns true when either option is set. | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 363, 392) | `fetchMR` is called by the MR import draft step, `src/import-from-mr.ts:99`. | `src/import-from-mr.ts:99` is the only caller. | CORRECT |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 827) | `isFilePush` is called by `src/index.ts`, which chooses `pushFile` or `push`. | `src/index.ts:257` and `:263` call it. | CORRECT |
| 7 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md (line 33); 23_Module_Index_Root_C.md (line 29) | No. `assertNotReadOnly` refuses write commands, including push, when the team repo is a read-only HTTP source. | `assertNotReadOnly` is called in `src/push-file.ts:131` and `src/push.ts:1297`, and throws for `repo.kind === 'http'`. | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 486 area); 33_Module_Detail_Root_B.md (line 858) | The tags are in `tags.yaml` in the team repo. | `tagsList` reads `tags.yaml` under the team repo path (`src/tags.ts:63`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 231); 23_Module_Index_Root_C.md (line 46) | With `--push`, the summary is pushed to `sessions/<user>/<month>.md` in the team repo. It is also kept in a local monthly log. The KB does not give the local log's path. | `saveSession` (`src/save-session.ts`) pushes `sessions/<user>/<month>.md` (`:171`) and keeps the local log (`:149`). The local path was not traced. | PARTIAL (team path right; the local log path not recorded) |
| 10 | 5 (error or failure) | Searched the KB for a not-found merge request; the KB describes only the unsupported-URL error for `fetchMR`. | Not in the KB for a merge request that cannot be found. A reader might wrongly apply the unsupported-URL error here. | `fetchMR` (`src/import-mr.ts:55`) throws `Unsupported MR URL` for an unroutable URL. A missing merge request is reported by the provider fetcher, not traced here. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai import mr` with 300 threads. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 392) | Declined: the repository shows how threads are fetched, not that the provider returns all of them. | Nothing to verify in the repository: completeness depends on the provider's API at run time. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 2, 4, 5, 6, 7, 8)
- PARTIAL: 2 (rows 1, 9)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 3, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7%.

## KB gaps

- **`fetchMR` return data (row 1).** The KB does not describe `MRData` (`src/import-mr.ts:19`).
- **`salvageStdinFields` (row 3).** Not in the KB (`src/hook-dispatch-cli.ts:130`).
- **Local session log path (row 9).** The KB does not give the local monthly log path (`src/save-session.ts:149`).
- **Missing merge request (row 10).** The KB does not say what `fetchMR` does when the provider cannot find the merge request.

## Stop rule

This run is valid. Run 211 scored 66.7%. The stop rule needs two consecutive valid sets at or above 80%, and run 210 (91.7%) was followed by a set below 80%, so the rule is not met.
