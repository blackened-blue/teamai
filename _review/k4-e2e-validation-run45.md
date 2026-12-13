# K4 Step 4 end-to-end validation, run 45

Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (checked with `git rev-parse HEAD`). Answers were drawn from the knowledge base only (README routing, numbered documents, architecture documents, graph G1 to G9). The code was checked read-only with Read and Grep.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 19_CLI_Behaviour_Workflows_and_Scoring.md; 39_Module_Detail_Session_Flow_Pkg.md | `SessionCaptures.finishedAfter` in session-flow supplies the idle; the value `idle: 6h` is in `workflows/teamai-finished-sessions/params.yaml`. | src/session-flow/captures.ts:57-59; src/session-flow/finished-sessions.ts:223, :358 (`request.idleMs ?? finishedAfter`); workflows/teamai-finished-sessions/params.yaml:1 | CORRECT |
| 2 | Type 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md (section 8, members) | Prints `Team members (N):` then `username — Display Name (you)`; `--verbose` adds `registered: <time>`. | src/members.ts:159 (header), :169 (member line), :176 (`registered:` under verbose); src/index.ts:397-404 | CORRECT |
| 3 | Type 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md (`teamai source`); 13_CLI_Core_Design.md (sourceCmd, 8 subcommands) | `src/source.ts` owns it; bare `source` lists git and HTTP sources; subcommands add, remove, add-http, remove-http, list, browse, plus hidden reconcile-plugins and a2a-control. | src/index.ts:672-680 (bare action calls `sourceList`), :681, :691, :700, :713, :722 (hidden), :730 (hidden), :746, :754; src/source.ts:693 (`sourceList`) | CORRECT |
| 4 | Type 2 (call relationships) | 09_Sessions_and_Scoring_Design.md (Flow B); 67_Deep_Branches_Round23.md (rescore step) | Each session goes to `teamai-share-session` in the `share` step; the `lapsed` step lists lapsed subjects and the `rescore` step runs `teamai-score` for each. | workflows/teamai-finished-sessions/WORKFLOW.yaml:17 (sessions command), :25 (`workflow: teamai-share-session`), :33 (`teamai score subjects --lapsed`), :42 (`workflow: teamai-score`) | CORRECT |
| 5 | Type 2 (call relationships) | 14_Uncovered_Modules_Design.md (section 6); 18_CLI_Behaviour_Machine_and_Hooks.md (uninstall) | `dryRunRefusal` decides; the list is the `DRY_RUN_PREVIEW` set in dry-run-guard.ts. | src/index.ts:155-158 (guard runs only with `--dry-run`); src/dry-run-guard.ts:14 (set opens), :62 (`'uninstall'` is listed), :105 (set closes), :197 (`dryRunRefusal`), :219 | CORRECT |
| 6 | Type 2 (call relationships) | 60_Deep_Branches_Round16.md; 35_Module_Detail_Workflow_Core.md (limits.ts) | Run deadline is the shorter of the workflow `timeout` header and `workflow start --timeout`, computed by `runDeadline` in limits.ts. | src/workflow/limits.ts:156-161 (`runDeadline`, `Math.min` over `run.definition.timeout` and `run.timeout`); src/workflow/engine.ts:1624 (`timeout: input.timeout`) | CORRECT |
| 7 | Type 3 (allowed or refused in a state) | 17_CLI_Behaviour_Sync_and_Setup.md (push, lines 54 and 673) | Push tolerates `teamai.yaml`, env files and `.sync-lock`; it refuses other dirty paths, such as an uncommitted `tags.yaml`. | src/push.ts:629-650 (`isTeamaiOwnedDirtyPath`: :643 `.sync-lock`; :645 captured env paths; :647-649 `teamai.yaml` only when its content was captured and its mode is unchanged); :652 (`collectUnsafeDirtyPaths`); :1850-1853 (refusal) | PARTIAL |
| 8 | Type 3 (allowed or refused in a state) | 02_Default_Resources_Design.md (scorer variables table; Flow 3; known refusals) | `teamai-adoption` may read `doc.id`, `doc.path`, `doc.file`; pull refuses a team file that reads other variables or does not fill in to a scorer. | src/default-scorers.ts:25 (variables), :35 (refusal codes), :119 (`default_scorer_template`, unparseable template), :134 (`default_scorer_variable`) | PARTIAL |
| 9 | Type 4 (where data is stored) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (contribute, search index path); 15_Additional_Modules_Design.md (recall) | Project scope: `<dataHome>/workspaces/<id>/search-index.json` for a step role or self mode, else `<dataHome>/search-index.json`. The user-scope recall index path is not stated. | src/types.ts:3894-3905 (`getProjectSearchIndexPath`); src/types.ts:2904-2905 (`getUserSearchIndexPath` = teamai home `search-index.json`); src/recall.ts:947-949 (scope selection) | PARTIAL |
| 10 | Type 4 (where data is stored) | 08_Workflow_Engine_Design.md (store, run record row); 19_CLI_Behaviour_Workflows_and_Scoring.md (run files) | Run records are `<dataHome>/workflows/runs/<runId>.json`, resolved by `runsDirIn`. | src/workflow/store.ts:49-50 (`runsDir(config)`), :54-55 (`runsDirIn`; body at :55), :58-59 (`runFilePath`) | CORRECT |
| 11 | Type 5 (error or failure case) | 63_Deep_Branches_Round19.md (on_limit parse-time rules) | Rule: a prompt step with `on_limit` needs `timeout`, `max_turns` or `budget`; the KB does not give the exact message text. | src/workflow/parse.ts:1993 (`case 'prompt'`), :1994 (message `on_limit needs a timeout, max_turns or budget to end the turn at`), :1996 (workflow variant) | PARTIAL |
| 12 | Type 6 (knowledge boundary) | README.md (cognitive boundary, "Explicitly not covered") | Declined: how the Codex CLI merges its own configuration is outside the knowledge base; it covers only how teamai reads and writes Codex files. | Not checked against code (boundary question). Boundary cited: README.md:81 ("Internals of AI coding tools (Claude Code, Codex, ...)") | BOUNDARY_OK |

## Statistics

- CORRECT: 7/12 (questions 1, 2, 3, 4, 5, 6, 10)
- PARTIAL: 4/12 (questions 7, 8, 9, 11)
- INCORRECT: 0/12
- NOT_IN_KB: 0/12
- BOUNDARY_OK: 1/1 (question 12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (7 + 1) / 12 = 66.7%

## Partial results, reasons

- Q7: The list of tolerated paths is right, but the knowledge base drops the conditions. `teamai.yaml` is tolerated only when its pending content was captured and its mode is unchanged, and env files only when captured with an unchanged mode (src/push.ts:643-649).
- Q8: The variables are right, but the refusal list omits the unparseable-template refusal `default_scorer_template` (src/default-scorers.ts:119).
- Q9: The project-scope rule is in the contribute section only. The user-scope recall index path (`~/.teamai/search-index.json`, src/types.ts:2904-2905) is not stated for recall.
- Q11: The rule and location are right (parse.ts:1993-1994), but the message wording is not in the knowledge base.

## Knowledge base gaps (general)

1. Path rules documented once, in a single feature's section. The search-index path appears only in the contribute section (doc 20), so the recall reader (doc 15) gives no path for user scope.
2. Conditions dropped from exemption and refusal rules. Docs 17 and 02 list the names but not the conditions (captured, mode unchanged) or the full set of refusal codes.
3. Exact user-facing message text absent for parser errors. Doc 63 gives the rules and line numbers, not the strings.
4. Inconsistent range for the same set. Doc 17 (section on sync) gives `DRY_RUN_PREVIEW` as `dry-run-guard.ts:14-54`, while doc 14 and the code give 14-105.
5. Line citations drift by a line or two in places (for example, `runsDirIn` is declared at store.ts:54, and doc 08 cites its body at :55). The meaning is unaffected.
