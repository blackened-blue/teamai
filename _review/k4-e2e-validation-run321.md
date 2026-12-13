# K4 end-to-end validation, run 321

Purpose: the first K4 run after the K3 closeout (`_review/k3-closeout-2026-12-10.md`). Run 321 is below 80%, so there is no pair. The next pair candidate is runs 322 and 323.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run321.md`). The population (216 files) and the sample were re-checked with `random.Random(321).sample(files, 8)`. Seed 320 reproduces run 320's eight files, which confirms the sample size. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/`. Earlier runs ran in the knowledge-base directory and relied on the prompt to keep out `_review/`. The question file and the answer key stayed outside the copy during answering. Grading read the code in `src/` and the knowledge-base lines each answer cited.

Scoring rule: CORRECT and BOUNDARY_OK count as passes; PARTIAL and NOT_IN_KB count as failures. This is the same rule as runs 319 and 320.

Chosen files: `src/codex-team-hooks.ts`, `src/folder-markers.ts`, `src/import-from-mr.ts`, `src/import.ts`, `src/instruction-targets.ts`, `src/mcp-git-exclude.ts`, `src/read-gates.ts`, `src/skill-recommend.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 69_Deep_Branches_Round25.md:91-96; 21_Module_Index_Root_A.md:59 | One dispatcher group per event; skips gone projects; removes an event with no wanted slot; writes nothing when no entry is needed and the file is missing. Does not say how the timeout is chosen. | `src/codex-team-hooks.ts:199-254`. Each event takes the largest hook timeout (default 600 s, 1 for `SessionEnd`, `:79-81`, `:211-214`). The KB states this at 69:91-96 and the answer did not include it. | PARTIAL |
| 2 | 1 | 33_Module_Detail_Root_B.md:109-110; 22_Module_Index_Root_B.md:29 | Returns false for a null marker; exact name match against the `readdir` listing; any read error returns false, with ENOENT and ENOTDIR silent and other errors logged at debug level. | `src/folder-markers.ts:38-51` matches. | CORRECT |
| 3 | 1 | 22_Module_Index_Root_B.md:59 | Says the KB has only the index entry, and describes the function as choosing instruction files for installed tools. | The KB also has a detailed entry at 33_Module_Detail_Root_B.md:514 that the answer missed, so the claim about the KB is wrong. The code (`src/instruction-targets.ts:418-493`) also returns hook channels, stale files and the OpenCode fallback. The answer covers only the file choice. | PARTIAL |
| 4 | 1 | 23_Module_Index_Root_C.md:69; 34_Module_Detail_Root_C.md:481 | Suggests team skills a member has not tried, after pull. Takes team stats and delivered names. Returns an empty list for empty stats. Does not give the 30% threshold or the cap of five. | `src/skill-recommend.ts:61-68, 77`: delivered, not known, at least 30%, capped at five. The KB did not contain the threshold or the cap. Fixed in 34 (Selection bullet). | PARTIAL |
| 5 | 2 | 69_Deep_Branches_Round25.md:113; 32_Module_Detail_Root_A.md:512 | `src/index.ts` calls `runCodexDispatcher` in the `hook-dispatch --tool codex --team-hooks` path, lines 1492-1500. No other caller is recorded. | `src/index.ts:1499-1500` calls it. No other caller found by grep. | CORRECT |
| 6 | 2 | none | The KB does not mention `holdsOnlyInstructionBlocks`. | Caller: `src/teamai-only-files.ts:6` and `:87`. The KB had no entry. Fixed in 34 (Instruction files bullet) and 33 (definition bullet). | NOT_IN_KB |
| 7 | 3 | 33_Module_Detail_Root_B.md:362 | Refuses input that is not a positive integer, with the message. Allows positive integers. The KB does not say what it returns for an allowed input. | Refusal is correct (`src/import.ts:72-73`). Return value (`src/import.ts:69-70, 76`): `undefined` when no value is given, else the parsed number. The KB did not state the return value. Fixed in 33 (`parseMaxFiles` bullet). | PARTIAL |
| 8 | 4 | 33_Module_Detail_Root_B.md:108; 22_Module_Index_Root_B.md:29 | Defined in `src/folder-markers.ts` (lines 19-31). Twelve entries mapping each folder type to its marker file, for example `rules` to `RULE.md`. | `src/folder-markers.ts:19-32`. Entries and examples match. | CORRECT |
| 9 | 5 | none | The KB does not contain `dispatchedCodexHooks`. The answer offers `runCodexDispatcher` instead. | `src/codex-team-hooks.ts:118-125`: with no record, `hooksFor` returns `record?.hooks`, which is `undefined`. `runsFromCodexDispatcher` is then false. The KB had no entry. Fixed in 32 (Read bullet). | NOT_IN_KB |
| 10 | 5 | 32_Module_Detail_Root_A.md:508; 69_Deep_Branches_Round25.md:87 | The writer waits up to 3 s for the lock, then returns false. Hedges that the KB does not name `setCodexDispatcherHooks` at those lines. | `src/codex-team-hooks.ts:145-150`: the function returns false after the 3-second deadline, with no write. 69:87 states "the call returns false". The hedge does not change the answer. | CORRECT |
| 11 | 6 | 42_Module_Detail_Tool_Packages.md:131-132; 34_Module_Detail_Root_C.md:40 | The KB does not confirm the verdict for newer Claude Code releases and cites no boundary after 2.1.316. | `src/read-gates.ts:441-500` documents 2.1.316 in its comment and makes no version check. Behaviour in later releases is a runtime fact the code does not show. | BOUNDARY_OK |
| 12 | 6 | 33_Module_Detail_Root_B.md:655 | The KB gives no timing for `findMcpGitExcludes` and does not discuss 500 checkouts. | `src/mcp-git-exclude.ts:182-201`. The cost depends on the repositories and the machine, and the source does not bound it. | BOUNDARY_OK |

```
CORRECT:        4 / 12   (Q2, Q5, Q8, Q10)
PARTIAL:        4 / 12   (Q1, Q3, Q4, Q7)
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q6, Q9)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (4 + 2) / 12 = 50.0%
```

Scoring sensitivity: if PARTIAL were counted as a pass, the score would be 10 / 12 (83.3%). That is not the rule in use. Each PARTIAL answer left out a part the question asked for: a rule in Q1 and Q4, a return value in Q7, and a wrong claim about the KB in Q3.

Fixes made in this run:
- `32_Module_Detail_Root_A.md`: codex-team-hooks section gets a Read bullet (`dispatchedCodexHooks`) and a Reconcile bullet (the timeout and skip rules of `reconcileCodexDispatchers`).
- `33_Module_Detail_Root_B.md`: `parseMaxFiles` return value; OpenCode user-scope fallback in the `resolveInstructionTargets` entry; `holdsOnlyInstructionBlocks` definition.
- `34_Module_Detail_Root_C.md`: skill-recommend Selection bullet (30% threshold, cap of five); teamai-only-files Instruction files bullet (caller of `holdsOnlyInstructionBlocks`).

Not yet measured: these fixes. A new question set is needed to test them.

Link check (`validate_kb.py`): all links valid, 835 files checked, after the run 321 fixes. The overall score still comes from the `_review/` file count and does not measure document quality.

Stop rule: run 321 is 50.0%, below 80%, so there is no pair. The next pair candidate is runs 322 and 323.
