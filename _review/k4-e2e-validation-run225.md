# K4 end-to-end validation, run 225

Purpose: a fresh confirmation round after the gap fixes for run 224.

Method: the candidate files were chosen by a fixed seed (`random.seed(225)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run225.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 64); 34_Module_Detail_Root_C.md (lines 416–419) | `installSkillZip` unpacks a skill package zip into the target skills directory and writes each file. The KB's module role is to unpack skill ZIPs there. | `installSkillZip` (`src/skill-command.ts:172-176`). | CORRECT |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 875) | `groupFactsByModule` groups the non-relation facts by top-level directory. | `groupFactsByModule` (`src/enrich-with-ai.ts:122`). | CORRECT |
| 3 | 1 (component responsibility) | 02_Default_Resources_Design.md (lines 140, 169–172); 21_Module_Index_Root_A.md (line 72) | `resolveDefaultDriver` resolves the driver named by `workflows.driver`, from the first config level that sets it, and defaults to `local`. | `resolveDefaultDriver` (`src/default-driver.ts:23-43`). | CORRECT |
| 4 | 1 (component responsibility) | 16_CLI_Command_Reference.md (line 190) | `sourceAddHttp` adds an HTTP source (report, sync, ack) alongside a git main repo. The KB records the command, `source add-http`, not the function name. | `sourceAddHttp` (`src/source.ts:751`), the handler of `source add-http`. | CORRECT (role via the command) |
| 5 | 2 (call relationships) | Searched the KB for callers of `materializeRef`; the only match is its definition (34_Module_Detail_Root_C.md, line 170). | Not in the KB. | The only call in `src` is at `src/review-branch.ts:1970`, in the same file. | NOT_IN_KB |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (line 524); 35_Module_Detail_Workflow_Core.md (line 1009) | `commandShell` is called from `workflow/place/setup.ts` and from the workflow command runner. | Called at `src/workflow/place/setup.ts:169` and `src/workflow/shell-command.ts:45` and `:117`. | CORRECT |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (line 488) | The KB says `sourceRemoveLocked` does not check whether a project is bound to the source. It does not say whether an installed source can be removed. | `sourceRemoveLocked` refuses when an installed skill has no recorded destination (`src/source.ts:574-578`) and when an installed skill has an ambiguous source claim (`:580-583`). | PARTIAL (the project-binding rule is right; the refusals on installed skills are not in the KB) |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 493) | `getSourceManifestPath` points to `installations/<sha256 id>.json` under the source directory. | `getSourceManifestPath` (`src/source.ts:149-155`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (lines 396–400); 23_Module_Index_Root_C.md (line 62) | `SHARED_INSTRUCTION_PREFERRED_DIR` is `agentsmd`, the preferred of the two shared-instruction directories. | `SHARED_INSTRUCTION_PREFERRED_DIR = 'agentsmd'` (`src/shared-instruction-source.ts:26`). | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 170) | Not in the KB. The KB says a missing entry is skipped and states that what happens when the ref does not resolve was not traced. | `materializeRef` (`src/review-branch.ts:1868-1882`) skips an entry whose content is null; the ref-level failure path was not traced in this run. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai skill install` timing with a 200 MB zip; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. The KB records a 50 MB cap (34_Module_Detail_Root_C.md, line 419). | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (lines 396–400) | Declined: the repository shows the directories and the read order, not which AI tools read them. | Nothing to verify in the repository: each tool's reading is a runtime fact of that tool. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 6, 8, 9)
- PARTIAL: 1 (row 7)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 5, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `materializeRef` (row 5).** Not in the KB. Its only call in `src` is `src/review-branch.ts:1970`, in the same file.
- **Refusals in `sourceRemove` for installed skills (row 7).** The KB does not say that removal is refused for an installed skill with no recorded destination (`src/source.ts:574-578`) or with an ambiguous source claim (`:580-583`).
- **Ref that does not resolve in `materializeRef` (row 10).** The KB marks it as not traced, and this run did not trace it either (`src/review-branch.ts:1868`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. The rule was recorded as met at runs 220 and 221. Runs 222 to 225 are all below 80%, so the recorded pair has not held in the four rounds since.

Open from earlier runs, not fixed: the backlog from runs 218 to 223 (see the quality report), which this run did not change.
