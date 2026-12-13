# K4 end-to-end validation, run 205

Method: questions in `_review/k4-questions-run205.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (MR comments, read rejections, git hook status, usage stats, session save, source installation records and removal) had not been read in this session before the questions were fixed.

Question-design note: row 10 assumed a rejections file that does not exist. `readRejections` reads the merge request's remote state. The row is graded CORRECT because the answer corrects the premise, and the KB states it.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (lines 71–75) | `parseMrUrl` reads the owner, repository and merge request number from a GitHub, GitLab or TGit URL by the provider's pattern. It throws `Cannot parse MR URL` for an unknown shape. The KB does not give the return shape. | `parseMrUrl` (`src/ci/mr-comment.ts:55`) matches the patterns at `:57`, `:65` and `:73` and throws at `:89`. | PARTIAL (patterns and throw right; the return shape not recorded) |
| 2 | 1 (component responsibility) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (lines 87, 97) | `shouldWrite` returns true when the marker is not in the rejected set, so a rejected suggestion is not written again. | `shouldWrite` (`src/ci/read-rejections.ts:301-302`) returns `!rejectedIds.has(markerId)`. | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 191–192) | `gitHookStatus` reports the state of the git hook: `not-a-repository`, `not-configured`, or `disabled` with the event or hook that disabled it. | `gitHookStatus` (`src/git-hook.ts:139-169`) returns these reasons. | CORRECT |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (lines 477–478) | `aggregateUsage` folds usage events into per-skill statistics. | `aggregateUsage` (`src/stats.ts:24`) folds usage events into skill stats. | CORRECT |
| 5 | 2 (call relationships) | 19_CLI_Behaviour_Workflows_and_Scoring.md (line 58); 23_Module_Index_Root_C.md (line 46) | `saveSession` is run by `teamai session save`. | `src/index.ts:1406` imports and calls `saveSession` from `src/save-session.ts` for the `session save` command. | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 466) | `listInstallationRecords` reads the installation records under the source directory. The KB does not name its caller. | `listInstallationRecords` (`src/source.ts:132`) is called from `src/uninstall.ts:1093-1094`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (lines 466–470); 64_Deep_Branches_Round20.md | Not in the KB. The KB covers the refusal of `source add` and `remove` on a detached team clone, but not bound projects. | `sourceRemove` (`src/source.ts:551-600`) does not check bound projects. It keeps the shared clone and manifests when other projects may use them (`:680`). Bound projects are listed by `sourceList` (`:737`). | NOT_IN_KB |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 881); 34_Module_Detail_Root_C.md (line 466) | `installations/<sha256>.json` under the source directory. | `getSourceManifestPath` (`src/source.ts:149-155`) returns that path. | CORRECT |
| 9 | 4 (where data is stored) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (lines 75–81) | The KB says a failed TGit inline review comment falls back to a plain note, and that comments are posted to the merge request. It does not say where the individual comments are attached. | `postIndividualComments` writes review comments on the merge request, and a TGit inline failure falls back to a plain note (`src/ci/mr-comment.ts:683-686`). The attachment point per provider was not traced. | PARTIAL (merge request and fallback right; the attachment per provider not recorded) |
| 10 | 5 (error or failure) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (lines 87–98) | No file exists. `readRejections` reads the merge request's remote state: marker comments and their reactions. A marker with no reaction counts as approved. | `readRejections` (`src/ci/read-rejections.ts:274`) does not read a local file. Its failures are a missing token (`:70`, `:207-211`), a failed reaction request (`:106-108`) and a missing merge request (`:148`, `:152`). | CORRECT (premise corrected from the KB) |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no rate for `teamai ci`. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 37_Module_Detail_WikiEngine_Benchmark_CI.md (lines 71–81) | Declined: the repository shows that teamai posts the comment, not that a reviewer reads it. | Nothing to verify in the repository: reading happens on the provider. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 2, 3, 4, 5, 8, 10)
- PARTIAL: 2 (rows 1, 9)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 6, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

## KB gaps

- **Return shape of `parseMrUrl` (row 1).** Not recorded (`src/ci/mr-comment.ts:55`).
- **Attachment of individual comments (row 9).** Not recorded per provider (`src/ci/mr-comment.ts`).
- **Callers of `listInstallationRecords` (row 6).** `src/uninstall.ts:1093` is not recorded.
- **Bound projects on source removal (row 7).** The KB does not say whether removal checks bound projects (`src/source.ts:680`).

## Stop rule

Run 205 scored 66.7%. It does not add a set at or above 80%.
