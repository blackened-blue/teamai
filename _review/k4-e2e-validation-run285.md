# K4 end-to-end validation, run 285

Purpose: a fresh confirmation round after run 284 (91.7%). Runs 284 and 285 are consecutive and both at or above 80%, so they form a pair.

Method: the candidate files were chosen by a fixed seed (`random.seed(285)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run285.md`, from export and file names only. The knowledge base was read after the questions were fixed. All eight chosen files produced at least one question: `recall-provenance.ts` (row 1), `git-exclude-notices.ts` (rows 2, 7, 9), `installations.ts` (rows 3, 8), `rebuild-wiki-index.ts` (row 4), `recall-toggle.ts` (row 5), `member-settings-report.ts` (rows 6, 12), `code-knowledge-recall.ts` (row 11), and `env-exec.ts` (row 10).

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 93) | `recordRecallIndexes` appends one provenance line per query, only when the recall trace flag is set, a run directory is set, and the attempt marker parses. It never writes query text or paths. | `recordRecallIndexes` (`src/recall-provenance.ts:33-41`). | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 147) | `noticeGitExclude` shows a foreground warning once and keeps nothing; a background run logs the message and queues it for the next interactive pull, once. | `noticeGitExclude` (`src/git-exclude-notices.ts:134-144`). | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 493, 940) | `describeInstallation` builds the record for one teamai copy: its prefix, whether Volta manages it (which selects the `volta` install method), and the time it was seen. | `describeInstallation` (`src/installations.ts:88-90`). | CORRECT |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (lines 55–60); 23_Module_Index_Root_C.md (line 30) | `rebuildWikiIndex` rebuilds `router.md` and `index.md` from the per-project evidence manifests, and writes `hot.md` only when it does not exist. | `rebuildWikiIndex` (`src/rebuild-wiki-index.ts:34-53`); writes at `:201`, `:250`, `:252-253` as the KB gives them. | CORRECT |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 120) | `recallDisable` is called from `src/index.ts` (the KB gives `:1632`). | Caller: `src/index.ts:1633`; no other caller in `src`. | CORRECT (module correct; KB line one off) |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 687) | `memberSettingsReport` is called from `doctor.ts` (`:1303`). | Callers: `src/doctor.ts:1303` and `src/dashboard/member-settings.ts:18`. The KB names only `doctor.ts`. | PARTIAL |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 144) | Yes. `isBackgroundPull` is true when the run is `silent` or a git hook. | `isBackgroundPull` (`src/git-exclude-notices.ts:61-63`). | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 489); 18_CLI_Behaviour_Machine_and_Hooks.md (line 431) | `installationsPath` is `installations.json` in the teamai home (`~/.teamai/installations.json` by default). | `installationsPath` (`src/installations.ts:44-46`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 137, 148–150) | `recordGitExcludeFailure` stores the failure in `git-exclude-notices.json` in the state home, replacing `lastFailure` with the message and time, and also writes it to the persistent log. | `recordGitExcludeFailure` (`src/git-exclude-notices.ts:148-151`). | CORRECT |
| 10 | 5 (error or failure) | Searched the KB for `terminalReachesCommand`; no hit. This is the same function as run 281 row 10, which was also not in the KB. | Not in the KB: the KB does not say what happens when the process groups cannot be read. | `terminalReachesCommand` (`src/env-exec.ts:74-80`): when `ownGroups()` returns undefined, the expression is false. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `10 GB` and query throughput; none. | Declined: the KB records no query rate or size limit for `queryCodeKnowledge`. | Nothing to verify: no throughput figure in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | Searched the KB for machine-only setting display; none specific. | Declined: the KB and the repository show how levels are reported, not what one member's dashboard displays. | Nothing to verify in the repository: what a member sees is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 3, 4, 5, 7, 8, 9)
- PARTIAL: 1 (row 6)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

Question-quality note: row 10 repeats run 281 row 10 (`terminalReachesCommand`). The seeded sample picked the same function again, and the gap is still open.

## KB gaps

- **Second caller of `memberSettingsReport` (row 6).** The KB names only `doctor.ts`. `src/dashboard/member-settings.ts:18` also calls it.
- **Line drift (row 5).** `34_Module_Detail_Root_C.md` line 120 gives `src/index.ts:1632` for `recallDisable`; the call is at `:1633`.
- **Unreadable process groups in `terminalReachesCommand` (row 10).** Still not in the KB (`src/env-exec.ts:74-80`); open since run 281.

## Stop rule

This run is valid. It scored 83.3%, at or above 80%.

Run 284 (91.7%) came immediately before it. Runs 284 and 285 are consecutive, both at or above 80%, so they form a pair, and the stop rule is met again. The stop rule was already recorded at runs 280 and 281, at runs 283 and 284, at the pair 250 and 251, and at runs 232 to 235.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 284 (see the quality report), which this run did not change.
