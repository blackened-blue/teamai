# K4 end-to-end validation, run 212

Method: the candidate files were chosen by a fixed seed (`random.seed(212)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run212.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 482); 22_Module_Index_Root_B.md (line 60) | `buildDualContext` builds the AI prompt context: each iWiki page as `=== <docid> ===` plus its content cut to 5000 characters. | `buildDualContext` (`src/iwiki-dual.ts:38-42`) joins `=== docid ===` headers with each page's content, sliced to `MAX_CONTENT_PER_PAGE`. | CORRECT |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 235); 02_Default_Resources_Design.md (line 55) | `RECALL_AGENT` is the constant `'teamai-recall'`, the name of the shipped recall subagent file. | `RECALL_AGENT` (`src/builtin-agents.ts:42`). | CORRECT |
| 3 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 42) | `cacheCmd` shows the cache status and garbage-collects the cache index by size and age. | `cacheCmd` (`src/cache-cmd.ts:72`) serves `--cache-status` and `--cache-gc`. | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 212); 22_Module_Index_Root_B.md (line 35) | `buildAggregatedGraph` reads one graph per repository under `evidence/code` and merges them into one graph. | `buildAggregatedGraph` (`src/graph-aggregate.ts:21-45`) reads each per-repo `graph-index.json` and merges with `mergeGraphs`. | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (lines 218–219) | `buildAggregatedGraph` is called from `aggregateGlobalGraph` in the same module, `src/graph-aggregate.ts:450`. | `src/graph-aggregate.ts:450` is the only call; no other caller in `src`. | CORRECT |
| 6 | 2 (call relationships) | 21_Module_Index_Root_A.md (line 42); 32_Module_Detail_Root_A.md (line 284) | The command is `teamai cache`. | No `cache` command is registered. `cacheCmd` is started by the `import` command's `--cache-status` and `--cache-gc` options (`src/index.ts:1668`, `:1695-1715`). The KB's `teamai cache` is wrong. | INCORRECT |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 856); 21_Module_Index_Root_A.md (line 37) | Yes. A team agent with the same name replaces the shipped `teamai-recall` agent. | `builtinAgentsReplacedByTeam` (`src/builtin-agents.ts:62-95`) keeps every built-in agent name that the team's resolved agents deliver. | CORRECT |
| 8 | 4 (where data is stored) | 17_CLI_Behaviour_Sync_and_Setup.md (line 491); 59_Deep_Branches_Round15.md (line 111) | `{SKILL_DIR}` is replaced in `renderSkill`, which `skill get` calls. | `SKILL_DIR_PLACEHOLDER` (`src/skill-content.ts:30`) is replaced inside `renderSkill` (`src/skill-content.ts:444-445`). | CORRECT |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 482, 487) | `buildDualContext` reads no pages. It takes the documents it is given, and `import-iwiki.ts:160` passes them in. | `buildDualContext(docs)` (`src/iwiki-dual.ts:38`) only formats its argument; `src/import-iwiki.ts:160` is the caller. | CORRECT (premise corrected from the KB) |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (lines 212–213) | Partial: a per-repo file that fails to parse is skipped. The KB does not say what happens to a missing graph file. | `buildAggregatedGraph` (`src/graph-aggregate.ts:35-36`) skips a repo whose `graph-index.json` is missing; a parse or shape failure skips it through the `try` at `:41-43`. | PARTIAL (parse failure right; missing-file case not recorded) |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for clearing a 2 GB cache. The question also names `teamai cache`, which the code does not register. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (line 856) | Declined: the repository shows the replacement rule, not that every AI tool on a member's team delivers the team's agent. | Nothing to verify in the repository: delivery depends on each tool's install and the member's pull. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 3, 4, 5, 7, 8, 9)
- PARTIAL: 1 (row 10)
- INCORRECT: 1 (row 6)
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps and errors

- **Wrong command for `cacheCmd` (row 6, error).** `21_Module_Index_Root_A.md:42` and `32_Module_Detail_Root_A.md:284` say `teamai cache`. No such command exists; the entry point is the `import` command's `--cache-status` and `--cache-gc` (`src/index.ts:1668`, `:1695-1715`). Not fixed in this run.
- **Missing graph file (row 10).** The KB covers a parse failure (`33_Module_Detail_Root_B.md:213`) but not a missing per-repo graph, which is skipped at `src/graph-aggregate.ts:35-36`.

## Stop rule

This run is valid. Run 212 scored 83.3%, the first valid set at or above 80% after run 211 (66.7%). The rule needs two consecutive valid sets at or above 80%, so it is not met. One more valid set at or above 80% (run 213) would meet it.
