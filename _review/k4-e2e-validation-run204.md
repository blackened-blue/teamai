# K4 end-to-end validation, run 204

Method: questions in `_review/k4-questions-run204.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (codebase extract slug, Kiro hooks, local agent routes and endpoints, workflow skill shadowing, deep enrich, recall log, dry-run guard) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (lines 404–405); 06_Codebase_Knowledge_Design.md (line 59) | `defaultProjectSlug` gives the project slug when no project is named. The KB does not give the rule. | `defaultProjectSlug` (`src/codebase-extract.ts:611`) returns the folder name when the checkout has no anchors. With a checkout it reads the `origin` remote and derives the slug from it. | PARTIAL (use right; the derivation not recorded) |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 491–492) | `ownsKiroHooks` tells whether `teamai.json` is teamai's own file. The KB does not say how ownership is decided. | `ownsKiroHooks` (`src/kiro-hooks.ts:85`) reads `kiroHookFile()` and parses its hook list with a schema. A missing file returns false. | PARTIAL (purpose right; the parse-based check not recorded) |
| 3 | 1 (component responsibility) | Searched for `resolveRoute` and `DEFAULT_ROUTES`; the KB mentions only the endpoint check. | Not in the KB. | `resolveRoute` (`src/local-agent.ts:613`) returns the member's non-empty route override, normalised to a leading slash, or `DEFAULT_ROUTES[name]`. | NOT_IN_KB |
| 4 | 1 (component responsibility) | 36_Module_Detail_Workflow_Runtime.md (lines 615–617) | `shadowedWorkflowSkills` lists the workflow skills that another skill covers. | `shadowedWorkflowSkills` (`src/workflow/discovery/workflow-skills.ts:233`) collects a line for each placement where the skill directory holds a skill that is not teamai's. | CORRECT |
| 5 | 2 (call relationships) | 21_Module_Index_Root_A.md (line 51); 32_Module_Detail_Root_A.md (lines 394–398) | `startDeepEnrich` is started by `teamai codebase`, under the team wiki lock. | Called from `src/codebase-cmd.ts:242` (the `codebase` command) and `src/index.ts:2255` (the hidden deep-enrich target). | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (lines 65–66) | `recordToolCall` in recall adoption appends the lines. The KB does not name the other callers of `appendRecallLines`. | `appendRecallLines` (`src/recall-log.ts:184`) is called from `src/recall-adoption.ts:142`, `:498` and `:523`, and `appendRecallLine` from `src/recall.ts:890`. | PARTIAL (recall adoption right; the recall caller not recorded) |
| 7 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md (lines 259, 261) | Yes. `NO_DRY_RUN_PREVIEW` lists commands that refuse `--dry-run`, each with a reason. | `dryRunRefusal` (`src/dry-run-guard.ts:197`) returns the refusal for any path not in `DRY_RUN_PREVIEW`. `NO_DRY_RUN_PREVIEW` entries are such commands. | CORRECT |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 65) | The log path is given by `recallLogPath`. The KB does not give the path. | `recallLogPath` (`src/recall-log.ts:170-175`) returns `<data home>/dashboard/recall.jsonl`, or the teamai home for a historical project config with no project root. | PARTIAL (function named; the file location not recorded) |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 491–492) | `teamai-team.json` under the Kiro hook adapter directory. | `kiroTeamHookFile` (`src/kiro-hooks.ts:34-36`) joins `hookAdapterDir('kiro-hooks')` with `teamai-team.json`. | CORRECT |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 869) | `assertHttpEndpoint` throws for a value that is not an http(s) URL. It checks only the protocol, so plain HTTP to a remote host passes. The KB states the throw rule, and the protocol-only check follows from it. | `assertHttpEndpoint` (`src/local-agent.ts:588-598`) throws for an unparseable URL or any protocol other than `http:` and `https:`. | CORRECT |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai codebase` on a repository of that size. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (lines 491–494) | Declined: teamai writes the Kiro hook files, but the repository does not show that Kiro loads them. | Nothing to verify in the repository: loading happens in the Kiro tool. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 4, 5, 7, 9, 10)
- PARTIAL: 4 (rows 1, 2, 6, 8)
- INCORRECT: 0
- NOT_IN_KB: 1 (row 3)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

Note on row 10: the KB states the throw rule, not that plain HTTP is accepted. The answer is marked correct because the protocol-only rule follows from the stated text. A reader who needs the explicit statement should find it in the code (`src/local-agent.ts:588-598`).

## KB gaps

- **Project slug rule (row 1).** The KB does not say the slug comes from the `origin` remote, or from the folder name without one (`src/codebase-extract.ts:611`).
- **Kiro ownership check (row 2).** The KB does not say how `ownsKiroHooks` decides (`src/kiro-hooks.ts:85`).
- **Route overrides (row 3).** Not in the KB (`src/local-agent.ts:613`).
- **Recall log file (row 8).** The KB does not give `dashboard/recall.jsonl` (`src/recall-log.ts:170-175`).

## Stop rule

Run 204 scored 58.3%. It does not add a set at or above 80%.
