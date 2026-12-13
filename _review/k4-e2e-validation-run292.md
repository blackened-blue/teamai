# K4 end-to-end validation, run 292

Purpose: a fresh confirmation round after run 291 (58.3%). Runs 291 and 292 are not a pair, because run 291 is below 80%. Run 292 cannot start a pair, because it is below 80%. The next pair candidate is runs 293 and 294.

Method: the candidate files were chosen by a fixed seed (`random.seed(292)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run292.md`, from export and file names only. The knowledge base was read after the questions were fixed. Seven of the eight chosen files produced questions: `tool-home.ts` (row 1), `contribute.ts` (rows 2, 11), `tool-home-record.ts` (rows 3, 8), `git-hook.ts` (rows 4, 7, 10), `copilot-hook-claim.ts` (rows 5, 12), `session-analytics.ts` (row 6), and `workflow-published-runs.ts` (row 9). `src/hook-handlers.ts` was chosen but contributed no question.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 595) | `toolHome(tool, host)` returns the moved home for the tool if one is recorded, otherwise the default home. | `toolHome` (`src/tool-home.ts:282-284`): `movedToolHome(tool, host) ?? defaultToolHome(tool, host)`. | CORRECT |
| 2 | 1 (component responsibility) | 73_Deep_Branches_Round29.md (line 56) | `rebuildIndexAfterContribute` rebuilds the search index after a contribution, and it indexes the delivered learnings namespaces. The KB does not name the docs or rules directories. | `rebuildIndexAfterContribute` (`src/contribute.ts:68-92`): it builds the index over the learnings directories, the learnings namespaces, and the docs and rules directories when they exist. | PARTIAL |
| 3 | 1 (component responsibility) | Searched the KB for `describeToolHomeChange`; no hit. | Not in the KB. | `describeToolHomeChange` (`src/tool-home-record.ts:146-150`). | NOT_IN_KB |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 198–199) | `gitHookStatus` reports whether the teamai git hook for an event is installed, and the reason when it is not: for example `not-a-repository` or `not-configured`. | `gitHookStatus` (`src/git-hook.ts:139`) returns a `GitHookStatus` with `installed` and a `reason`. | CORRECT |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 579) | `claimCopilotHookEvent` is called from `src/hook-dispatch-cli.ts:616`. | Callers: `src/hook-dispatch-cli.ts:616`. | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (lines 328–329) | `attributeByRepo` is called by `src/stats.ts:410`. | Callers: `src/stats.ts:410`. | CORRECT |
| 7 | 3 (allowed or refused) | Searched the KB for `guardedGitHookLine`; no hit. | Not in the KB: the KB does not say whether the line is guarded. | `guardedGitHookLine` (`src/git-hook.ts:61-63`): the line is `command -v teamai ... && teamai hook-dispatch ... || true`, so a machine without teamai does nothing and the hook exit status is not affected. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (lines 585, 587) | `recordToolHomes` stores the record in `~/.teamai/tool-homes.json`, written under the lock `tool-homes.json.lock`. | `toolHomesPath` (`src/tool-home.ts:468-470`), and the lock is `${file}.lock` (`src/tool-home-record.ts:129`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (lines 782–783) | `PublishedRuns` lists the running runs from the snapshots under `<reports dir>/<SNAPSHOTS_DIR>`. | `list` (`src/workflow-published-runs.ts:114-116`): `path.join(getReportsDir(config), SNAPSHOTS_DIR)`, and a missing directory gives an empty list. | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 199); 49_Deep_Branches_Round5.md (lines 132, 137–140) | The KB says `describeMissingGitHook` gives the fix text for the `not-configured` reason. It gives the advice text for the `hooks-path` reason, and does not give the text for a missing hook as such. | `describeMissingGitHook` (`src/git-hook.ts:177-216`): one text per reason, for example `disabled` (names the config key and the `git config` command) and `hooks-path` and `other-hook` (names the hook manager and the Git 2.54 upgrade). | PARTIAL |
| 11 | 6 (knowledge boundary) | Searched the KB for `contribute` throughput at 10,000 members; none. | Declined: the KB records no contributions-per-minute figure for that team size. | Nothing to verify: no throughput figure in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 10_Hooks_Design.md (line 232) | Declined: the repository shows the claim is an exclusive file create (`flag: 'wx'`), but that a laptop runs two processes at once and only one wins is a runtime fact the repository alone does not prove. | `claimCopilotHookEvent` (`src/copilot-hook-claim.ts:60-74`) creates the claim file with `wx`, and returns false on `EEXIST`. | BOUNDARY_OK |

## Score

- CORRECT: 6 (rows 1, 4, 5, 6, 8, 9)
- PARTIAL: 2 (rows 2, 10)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 3, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (6 + 2) / 12 = 66.7%.

## KB gaps

- **`describeToolHomeChange` (row 3).** Not in the KB (`src/tool-home-record.ts:146-150`).
- **`guardedGitHookLine` guard (row 7).** The KB does not describe the guard (`src/git-hook.ts:61-63`).
- **`rebuildIndexAfterContribute` scope (row 2).** The KB names the learnings namespaces only; it does not name the docs and rules directories (`src/contribute.ts:68-92`).
- **`describeMissingGitHook` text for a missing hook (row 10).** The KB gives no text for the `not-configured` reason (`src/git-hook.ts:177-216`).

## Stop rule

This run is valid. It scored 66.7%, below 80%.

Run 291 (58.3%) came immediately before it, so runs 291 and 292 do not form a pair. The stop rule stays recorded at runs 280 and 281, at runs 283 to 286, at the pair 250 and 251, and at runs 232 to 235.

The next pair candidate is runs 293 and 294. It forms only if both are at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 291 (see the quality report), which this run did not change.
