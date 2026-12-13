# K4 end-to-end validation, run 319

Purpose: the round after run 318 (50.0%). Runs 318 and 319 are not a pair, because run 318 is below 80%.

Method: the questions were written by a fresh subagent that had not read the knowledge base (`_review/k4-questions-run319.md`). The population (216 files) and the sample were checked by re-running `random.Random(319).sample`. The answering agent was a fresh `claude -p` process started in the knowledge-base directory, with Read, Grep and Glob only, and the questions in its prompt. The question file was kept outside the knowledge base until the answers were finished. The grading was done by reading the code in `src/`.

Deviation: herdr was not used. The herdr server was not running, and starting it opens the interactive app.

Independence: the answering agent could in principle read `_review/`, but the question file was outside the knowledge base during answering. The subagent that wrote the questions did not read the knowledge base.

Chosen files: `src/default-driver.ts`, `src/builtin-agents.ts`, `src/uninstall.ts`, `src/skill-cmd.ts`, `src/projects-cmd.ts`, `src/tools.ts`, `src/review-cmd.ts`, `src/resource-namespaces.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 21_Module_Index_Root_A.md:72; 32_Module_Detail_Root_A.md:677-681 | Returns `unassigned` for `none`, else `drive` or `awaits`; says the knowledge base does not explain the difference. | Export at `src/default-driver.ts:80`. Returns `drive` when `drivesHere` is true, `awaits` when false (`src/default-driver.ts:86`). The knowledge base had the drive check (`:676`) but its default bullet did not state the rule. Fixed in 32. | PARTIAL |
| 2 | 1 | 32_Module_Detail_Root_A.md:242-253 | Deploys `teamai-recall` into each tool's agents folder on pull; removes stale sibling files; a team agent of the same name replaces it (`builtinAgentsReplacedByTeam`). | Export at `src/builtin-agents.ts:226`; stale-sibling removal at `:336`; replacement rule at `:310-315`. | CORRECT |
| 3 | 1 | 23_Module_Index_Root_C.md:63; 34_Module_Detail_Root_C.md:417-424 | `skillShow` in `src/skill-cmd.ts` (line 52) prints a card; a skill not found logs a message and exits 1. | Export at `src/skill-cmd.ts:52`; not-found branches set `process.exitCode = 1` (`:71-78`, `:107-112`). | CORRECT |
| 4 | 1 | 23_Module_Index_Root_C.md:41; 34_Module_Detail_Root_C.md:181-187 | `reviewCmd` in `src/review-cmd.ts` (line 192) implements list, show, apply and reject; apply uses `patchManagedSection`, refuses a missing target file or empty content; `--max-risk` is validated. | Export at `src/review-cmd.ts:192`; `patchManagedSection` at `:167`, file written only when not a dry run (`:172`); refusals at `:150`, `:156`, `:163`; max-risk error at `:199`. | CORRECT |
| 5 | 2 | 10_Hooks_Design.md:204; 34_Module_Detail_Root_C.md:664; 54_Deep_Branches_Round10.md:52 | `src/index.ts` calls `uninstall`; registered at line 775; dynamic import and call at lines 782-783. | `.command('uninstall')` at `src/index.ts:775`; import and call at `:782-783`. Test files also call it; the production caller is `index.ts`. | CORRECT |
| 6 | 2 | 73_Deep_Branches_Round29.md:38; 34_Module_Detail_Root_C.md:152 | `src/projects.ts` (lines 297-301) is the other caller of `withStepRoleKnowledge`. | Caller at `src/projects.ts:299-301`. No test calls it. | CORRECT |
| 7 | 3 | 32_Module_Detail_Root_A.md:673-675; 02_Default_Resources_Design.md:169-172 | Refuses an unparsable value, the `skill` driver, and the host driver for a run not on that host; a refused value is skipped with a warning and the next level decides; falls back to `local`. | `src/default-driver.ts:27`, `:30`, `:32-33`; fallback at `:39`; level loop in `src/workflow/kept-setting.ts:31-41`. | CORRECT |
| 8 | 4 | 04_Tool_Adapters_Design.md:26, 173, 180; 34_Module_Detail_Root_C.md:640 | `STEP_LAUNCH_ADAPTERS` in `src/tools.ts:52` holds `claude`, `codex`, `opencode`, `codebuddy`, `agy`; a step naming another tool cannot run. | Definition matches. The run gate is `isLaunchTool` over the launch registry's step tools (`src/launch-registry.ts:92`; used at `src/workflow/runtimes/sources.ts:42`). A compile-time test ties that set to this list (`src/__tests__/tools.type-test.ts:102`). The claim holds. | CORRECT |
| 9 | 5 | 02_Default_Resources_Design.md:136; 32_Module_Detail_Root_A.md:245-249 | The knowledge base has the signature and callers but not the unknown-stem branch. | `src/builtin-agents.ts:160-161` returns `undefined` for a name not in `BUILTIN_AGENT_NAMES`. Fixed in 32 (new "Unknown stem" bullet). | NOT_IN_KB |
| 10 | 5 | 17_CLI_Behaviour_Sync_and_Setup.md:611-617 | Prints the unknown-project message and exits 1; does not say whether one unknown id aborts the whole command. | `src/projects-cmd.ts:135-141` returns at the first unknown id with exit code 1; the save is at `:156`, after the check. Fixed in 17. | PARTIAL |
| 11 | 6 | README.md:93-94; 72_Deep_Branches_Round28.md:73-85 | Cannot be answered from the knowledge base; it records no performance figures. | Knowledge-boundary question. The answer is correct. | BOUNDARY_OK |
| 12 | 6 | 34_Module_Detail_Root_C.md:147-155; README.md:93 | Cannot be established; the source alone cannot prove the same result on two operating systems. | Knowledge-boundary question. The answer is correct. | BOUNDARY_OK |

```
CORRECT:        7 / 12   (Q2, Q3, Q4, Q5, Q6, Q7, Q8)
PARTIAL:        2 / 12   (Q1, Q10)
INCORRECT:      0 / 12
NOT_IN_KB:      1 / 12   (Q9)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (7 + 2) / 12 = 75.0%
```

Scoring note: runs 285 to 292 counted CORRECT and BOUNDARY_OK. Run 318 counted CORRECT and PARTIAL. This run uses the first rule. Under the second rule it is also 75.0% (7 + 2).

Fixes made in this run:
- `32_Module_Detail_Root_A.md`: the default-decision bullet now states the rule (`drive` when `drivesHere` is true, `awaits` when false). New "Unknown stem" bullet for `shippedAgentRender`.
- `17_CLI_Behaviour_Sync_and_Setup.md`: the `projects set` section says the first unknown id returns before the save, so nothing is written.

Not yet measured: these fixes. A new question set is needed to test them.

Link check (`validate_kb.py`): all links valid, 829 `.md` files checked (95 knowledge-base documents and 734 `_review/` process files). The overall score is 60/100, because the validator counts `_review/` process files. It does not measure document quality.

Stop rule: run 319 is below 80%, so there is no pair. The next run is 320.
