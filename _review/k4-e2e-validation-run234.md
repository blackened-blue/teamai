# K4 end-to-end validation, run 234

Purpose: a fresh confirmation round after run 233.

Method: the candidate files were chosen by a fixed seed (`random.seed(234)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run234.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 46) | `ImportFromMr` imports a merge request: its verbs fetch the MR, keep the learning the AI drafted, and publish the accepted ones. | `ImportFromMr` (`src/import-from-mr.ts`), called from `src/import.ts:235`. | CORRECT |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 657) | `resolvesTeamEnv` decides whether a team env is resolved, and the KB says only for a team that has one. | `resolvesTeamEnv` (`src/env-resolution.ts:189-191`) is false only for an `http` repo without a project scope that inherits the user scope. A team with a git or self repo always resolves. | PARTIAL (the KB's gloss "only for a team that has one" does not state the `http` rule) |
| 3 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 841) | `ensureBundledRuntimeOnPath` does nothing off Windows or when `git` already resolves, and otherwise puts the bundled `cmd` folders on PATH. | `ensureBundledRuntimeOnPath` (`src/bundled-runtime.ts:272-298`). | CORRECT |
| 4 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 93) | `recordRecallIndexes` appends one line per query with each index's provenance, only when the trace flag is `1`. | `recordRecallIndexes` (`src/recall-provenance.ts:33-40`). | CORRECT |
| 5 | 2 (call relationships) | 04_Tool_Adapters_Design.md (line 159) | `launchAdapterOf` is used by `src/workflow/runtimes/sources.ts`. | Call: `src/workflow/runtimes/sources.ts:42`, and also `:145-147`. | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (lines 437–446) | The KB names `describeSkillDirectoryBlock` and the callers of `allowsSkillDirectory`, not `describeSkippedSkillDirectory`. | Callers: `src/builtin-skills.ts:330`, `src/doctor-delivery.ts:485`, `src/resources/skills.ts:1465`, `src/workflow/discovery/workflow-skills.ts:147`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 15_Additional_Modules_Design.md (line 257) | Yes: `allowsSkillDirectory` is true whenever `findSkillDirectoryBlock` finds no block. It checks paths and links, not a declaration. | `allowsSkillDirectory` is `findSkillDirectoryBlock(...) === null` (`src/skill-directory.ts:62-63`). | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 92) | `RECALL_TRACE_ENV` names the environment variable `TEAMAI_BENCHMARK_RECALL_TRACE`. | `RECALL_TRACE_ENV` (`src/recall-provenance.ts:26`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 793) | `WorkOutcomeSchema` stores nothing. It is a union of outcome records: a commit with a `sha`, a PR with a `url`, or a learning with an `id`. | `WorkOutcomeSchema` (`src/outcomes.ts:12-16`). | CORRECT (premise corrected from the KB) |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md (line 835) | `resetBundledRuntimeCache` clears the two in-process shell caches. With nothing cached, it sets them to undefined again and does nothing else. | `resetBundledRuntimeCache` (`src/bundled-runtime.ts:30-33`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai import --from-mr` timing with 300 changed files; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 04_Tool_Adapters_Design.md (line 159) | Declined: the repository shows which executable a launch adapter resolves, not what a launched tool actually started with. | Nothing to verify in the repository: the tool's start is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 3, 4, 5, 7, 8, 9, 10)
- PARTIAL: 1 (row 2)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 6)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **`resolvesTeamEnv` rule (row 2).** The KB gloss "only for a team that has one" is imprecise. The code decides by repo kind and scope (`src/env-resolution.ts:189-191`). `33_Module_Detail_Root_B.md` line 657 should state the `http` rule.
- **Callers of `describeSkippedSkillDirectory` (row 6).** Not in the KB. The KB covers its sibling `describeSkillDirectoryBlock`. The four callers are `src/builtin-skills.ts:330`, `src/doctor-delivery.ts:485`, `src/resources/skills.ts:1465` and `src/workflow/discovery/workflow-skills.ts:147`.

## Stop rule

This run is valid. It scored 83.3%, at or above 80%. Run 233 (83.3%) came immediately before it, so runs 233 and 234 are two consecutive valid sets at or above 80%.

Caveat: runs 233 and 234 are in the same session, and the questions, answers and grading were written by the same session, as for every run since run 186. The stop rule is met on the recorded definition, not as an independent check. Run 232 (91.7%) also precedes run 233, so runs 232 to 234 are three consecutive valid sets at or above 80%.

Open from earlier runs, not fixed: the backlog from runs 218 to 233 (see the quality report), which this run did not change.
