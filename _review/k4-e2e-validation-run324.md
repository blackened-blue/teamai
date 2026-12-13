# K4 end-to-end validation, run 324

Purpose: the set after the run 323 fixes. Run 324 is below 80%, so there is no pair. The next pair candidate is runs 325 and 326.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run324.md`). The population (216 files) and the sample were re-checked with `random.Random(324).sample(files, 8)`. Seeds 321 to 324 reproduce the eight files of their runs. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/`, so it did not see the question file or the answer key. Grading read the code in `src/` and the knowledge-base lines each answer cited.

Scoring rule: CORRECT and BOUNDARY_OK count as passes; PARTIAL, NOT_IN_KB and INCORRECT count as failures. An answer is INCORRECT when it states something the code does not support, even when the wrong wording came from a knowledge-base line. An answer is CORRECT when its main claims are right; a correct answer that leaves out secondary branches is not marked down. A line range that ends one line late, with the function itself correctly located, is a nit and is not marked down.

Chosen files: `src/code-knowledge-recall.ts`, `src/dashboard.ts`, `src/locate.ts`, `src/models-cmd.ts`, `src/project-agent-root.ts`, `src/recall.ts`, `src/skill-owned-files.ts`, `src/workflow-drive.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 21_Module_Index_Root_A.md:50; 32_Module_Detail_Root_A.md:397; 15_Additional_Modules_Design.md:49 | Exported by `src/code-knowledge-recall.ts` (line 637). BM25 with a graph boost. Returns `[]` when no wiki page loads. Called by `src/recall.ts`, which imports it at line 15 and calls it with `limit: 3`. | Export at `src/code-knowledge-recall.ts:637`; empty return at `:645`. The call is at `src/recall.ts:1343`, and the import at `:15` is correct. No other non-test caller. | CORRECT |
| 2 | 1 | 23_Module_Index_Root_C.md:97; 34_Module_Detail_Root_C.md:790 | Says `definedDrive` appears only in the module index, as an export of `src/workflow-drive.ts:19`, with no description. | `definedDrive` is at `src/workflow-drive.ts:34`. Line 19 is `driveRun`. The module is right and the knowledge base gave no description of `definedDrive`, but the line `:19` is a false statement. | INCORRECT |
| 3 | 1 | 22_Module_Index_Root_B.md:95; 33_Module_Detail_Root_B.md:876 | Exported by `src/project-agent-root.ts` (line 57). Creates the tool roots under the checkout. Returns early for an empty tool list (`:63-65`) or no project config (`:69`). Creates each root with `ensureDir` (`:99`). | `src/project-agent-root.ts:57`, `:65`, `:69` and `:99` all match. | CORRECT |
| 4 | 1 | 23_Module_Index_Root_C.md:68; 15_Additional_Modules_Design.md:231 | Exported by `src/skill-owned-files.ts` (`:35-54`). Builds the owned map from `PACKAGED_SKILL_DIGESTS` (`src/packaged-skill-digests.ts:12`). Used by pull's prune and uninstall. | The function ends at `:53`; `:54` is blank (nit, corrected to 35-53 in 15). Callers: `src/resources/skills.ts:1654`, `src/uninstall.ts:3188`, `src/builtin-skills.ts`. The digest constant at `packaged-skill-digests.ts:12` matches. | CORRECT |
| 5 | 2 | 33_Module_Detail_Root_B.md:879 | `src/hook-handlers.ts` calls it on session start, at line 143. | `src/hook-handlers.ts:143` is the only non-test caller. It sits in `pullHandler`, which is registered for `session-start` (`src/hook-handlers.ts:1360`). | CORRECT |
| 6 | 2 | 14_Uncovered_Modules_Design.md:293; 19_CLI_Behaviour_Workflows_and_Scoring.md:140 | No direct call in the knowledge base. `refusedDriver` at `src/workflow-commands.ts:1122-1123` turns a rejected driver into `unsupportedDriver` (message at `src/workflow-drive.ts:44-46`). The first claim sits under a "Not verified" heading. | `workflow-commands.ts` calls `unsupportedDriver` at `:1123`, `:1129` and `:1134`, all inside `refusedDriver`. The answer names the module and one of the three lines, which is enough. The "Not verified" heading is true (14:292). | CORRECT |
| 7 | 3 | none | The knowledge base does not contain `modelAgentOf`. Nearest entry: `ModelAgentSchema` (`src/models/profile.ts:33-43`). | `modelAgentOf` is at `src/models-cmd.ts:229-240`. The knowledge base had no entry (fixed in 33, models-cmd section). | NOT_IN_KB |
| 8 | 4 | none | `SHARED_AGENT_SKILLS_PATH` does not appear in the knowledge base. | `src/locate.ts:312-313` holds `.agents/skills`. The knowledge base had no entry (fixed in 33, locate section). | NOT_IN_KB |
| 9 | 5 | 33_Module_Detail_Root_B.md:736 | Throws `--api-key-stdin expects piped stdin` on a terminal (`src/models-cmd.ts:253`); `No API key was provided on stdin` when the value is empty (`:256`). | Lines 253 and 256 match, and the knowledge-base line says the same. | CORRECT |
| 10 | 5 | 19_CLI_Behaviour_Workflows_and_Scoring.md:122, :124; 16_CLI_Command_Reference.md:267 | The knowledge base does not name `modelsRemove`. Documents the `teamai models remove <profile>` refusal `Unknown local model profile: <id>` (`src/models-cmd.ts:712`), with writes at `:716-717`. | Lines 712, 716 and 717 match. The same knowledge-base entry (19:122) also documents the team read-only refusal at `src/models-cmd.ts:707`, which the answer omits. A reference such as `team:x` also names no local profile, so the answer covers only one of the two outcomes the question asks about. | PARTIAL |
| 11 | 6 | 12_Dashboard_Design.md:19; 12_Dashboard_Design.md:207 | Declines: no CPU figure. States the 1000 ms stat poll (`src/dashboard.ts:142-144`) and the busy-disk `fs.watch` reason. | The poll (`:142-144`) and the comment (`:138-139`) are correct. The decline is right and no false claim is made. | BOUNDARY_OK |
| 12 | 6 | 45_Deep_Branches_Config_Stores_Ledger.md:55 | Declines: no seconds figure. Says the index is rebuilt when its stored fingerprint differs (`src/recall.ts:974`), with no timing. | The decline is right. The knowledge-base row gave only one of the three rebuild conditions in `src/recall.ts:974` (missing, legacy, or children fingerprint differs), so the row was corrected in 45:55. The answer repeats the row, which is not a false claim. | BOUNDARY_OK |

```
CORRECT:        6 / 12   (Q1, Q3, Q4, Q5, Q6, Q9)
PARTIAL:        1 / 12   (Q10)
INCORRECT:      1 / 12   (Q2)
NOT_IN_KB:      2 / 12   (Q7, Q8)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (6 + 2) / 12 = 66.7%
```

Scoring sensitivity: Q10 is the one judgment that moves the figure. If the question were read as only the unknown-id case, Q10 would be CORRECT and the score 9 / 12 (75.0%). Q2 is INCORRECT because of a wrong line (`:19` is `driveRun`, not `definedDrive`). Either way the score is below 80%.

Fixes made in this run:
- `33_Module_Detail_Root_B.md`: the locate section gets `SHARED_AGENT_SKILLS_PATH` (`src/locate.ts:312-313`, and its use at `:1034-1036`). The models-cmd section gets `modelAgentOf` (`src/models-cmd.ts:229-240`, the instance refusal at `:235-237`, and the unknown-agent refusal at `:239`).
- `34_Module_Detail_Root_C.md`: the workflow-drive section gets `definedDrive` (`src/workflow-drive.ts:34-41`, and the `runtimes` rule at `:38`).
- `14_Uncovered_Modules_Design.md:293`: the three `unsupportedDriver` call lines in `refusedDriver` are named (`:1123`, `:1129`, `:1134`).
- `15_Additional_Modules_Design.md`: the `queryCodeKnowledge` call range now starts at its call line (`src/recall.ts:1343-1372`); the `ownedSkillFiles` range is `35-53`.
- `45_Deep_Branches_Config_Stores_Ledger.md:55`: the recall rebuild row lists all three conditions (`src/recall.ts:974`).

Not yet measured: these fixes. A new question set is needed to test them.

Link check (`validate_kb.py`): all links valid, 840 files checked, after the run 324 fixes. The overall score still comes from the `_review/` file count and does not measure document quality.

Stop rule: run 324 is 66.7%, below 80%, so there is no pair. The next pair candidate is runs 325 and 326.
