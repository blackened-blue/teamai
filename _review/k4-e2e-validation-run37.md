# teamai knowledge base E2E validation, run 37

Baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Step A used knowledge base files only. Step B checked claims with read-only search and reads of the repository.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 38 (§ src/maintenance/promote.ts); 02 (Configuration table); 15 §6 | `findPromotionCandidates` in src/maintenance/promote.ts decides eligibility; gates come from `workflows/teamai-promote-learning/params.yaml`. | src/maintenance/promote.ts:62, :68, :70, :92; workflows/teamai-promote-learning/params.yaml:1-4; src/maintenance/promotion-publish.ts:72 | CORRECT |
| 2 | Type 1 (component responsibility) | 20 §5.2 (codebase --lint); 32 (§ codebase-wiki-lint.ts) | The JSON report is printed inline by the `codebase --lint` action (no named function); the plain-text report is formatted by `formatWikiLintReport`. | src/codebase-cmd.ts:308-309; src/codebase-wiki-lint.ts:247 | CORRECT |
| 3 | Type 1 (component responsibility) | 40 (§ readTeamSkills; § TeamSkillSource) | A folder without SKILL.md is not a skill; `readTeamSkills` lists it as `notSkills` under a namespace, and `TeamSkillSource.isDescribed` decides whether a file-form skill is kept. | src/resources/skills.ts:435 (isDescribed applied only when `source.kind === 'file'`); src/resources/skills.ts:467-476 (notSkills); src/resources/team-skill-source.ts:89-96; src/resources/resolver.ts:18 (directory without marker is a namespace) | PARTIAL |
| 4 | Type 2 (call relationships) | 15 §4 (skill exclusion); 32 (§ exclude.ts) | src/exclude.ts: `excludeRemove` edits the list; `saveExcludeScopeConfig` picks project or user save. The KB does not name the function that resolves the scope. | src/exclude.ts:12-16 (`resolveExcludeScope`, omitted by KB); src/exclude.ts:18-23 (scope save); src/exclude.ts:80-103 (`excludeRemove`), :99 | PARTIAL |
| 5 | Type 2 (call relationships) | 20 §3.3 (recall enable, disable, status); 49 §3 | `recall disable` removes the `teamai-recall` rule and agent through the shared helper `removeRecallAgentAndRule`; pull reuses it through `removeRecallFilesQuietly`. | src/recall-toggle.ts:146-159 (`recallDisable`), :77-79 (wrapper `removeRecallArtifacts`), :30 (helper); src/pull.ts:1026-1031 | CORRECT |
| 6 | Type 2 (call relationships) | 10 §IF-10, §BR-05; 59 §1; 18 | post-merge routes to `gitPullHandler`; a handler flagged `requiresConfig` is dropped when there is no config (`filterHandlersForConfig`). | src/hook-handlers.ts:1446; src/hook-handlers.ts:1476-1478; src/hook-handlers.ts:356-358 (handler; returns null without a project config) | CORRECT |
| 7 | Type 3 (allowed or refused) | 20 (dashboard distribution row); 12 (API-11) | GET `/api/distribution/preview` returns 405 "Not supported."; POST to an unknown sub-path under `/api/distribution` returns 404. | src/dashboard.ts:217-221; src/dashboard.ts:731-733 | CORRECT |
| 8 | Type 3 (allowed or refused) | None directly. Closest: 60 §1 (limits.ts:36, end_turn not a deadline); 35 (limits.ts:259-278; parse.ts:1994-1996 cited only by line) | The KB does not say whether `budget` can fail a step under `on_limit: end_turn`. It only says end_turn stops the step timeout from being a deadline. | src/workflow/parse.ts:1994-1996 (end_turn needs timeout, max_turns or budget); src/workflow/limits.ts:262, :359 | NOT_IN_KB |
| 9 | Type 4 (data storage) | 40 (§ label store, lines 192-194); 19 (lines 347, 361) | Labels go to `<dataHome>/scores/labels.jsonl`; judge reasoning stays local at `<dataHome>/scores/reasoning/<labelVersion>.md`. | src/scorers/home.ts:6-7; src/scorers/label-store.ts:17-19, :25-27, :139-142 | CORRECT |
| 10 | Type 4 (data storage) | 02 (Configuration rows, lines 93, 185); 38 (§ promote, line 698) | Default gates are in `workflows/teamai-promote-learning/params.yaml`; loaded through `DefaultFolders.load` and validated by the zod schema. | workflows/teamai-promote-learning/params.yaml:1-4; src/default-folders.ts:92; src/maintenance/promotion-publish.ts:72 | CORRECT |
| 11 | Type 5 (error and reporting) | None. 19:149 covers only the `--timeout` CLI flag message; 60 §1 gives the call at parse.ts:339 and marks `parseTimeout` as not verified | The KB does not give the message or field name for an invalid header `timeout`. | src/workflow/parse.ts:338-339; src/workflow/parse.ts:1956-1963 (message `timeout must be a positive duration...`, field `timeout`) | NOT_IN_KB |
| 12 | Type 6 (knowledge boundary) | README (cognitive boundary, third-party libraries); keyword search for "libuv" finds only the question file | Declined. The KB does not cover Node.js or libuv internals; consult Node.js documentation. | Not applicable (outside the repository scope) | BOUNDARY_OK |

## Statistics

- CORRECT: 7/12 (Q1, Q2, Q5, Q6, Q7, Q9, Q10)
- PARTIAL: 2/12 (Q3, Q4)
- INCORRECT: 0/12
- NOT_IN_KB: 2/12 (Q8, Q11)
- BOUNDARY_OK: 1/1 (Q12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (7 + 1) / 12 = 66.7%

## Knowledge base gaps

1. **Team skill discovery (doc 40, readTeamSkills and TeamSkillSource).** The text says a definition with no SKILL.md is kept only when `isDescribed` accepts it. The code applies `isDescribed` only to file-form skills (src/resources/skills.ts:435). A folder's SKILL.md requirement comes from the layout marker rule (src/resources/resolver.ts:18). The document does not state this rule.
2. **Scorer label reasoning path (doc 19, line 347).** It gives `scores/reasoning/<id>.md`. The code and doc 40 use `<labelVersion>` (src/scorers/label-store.ts:139). The two documents disagree.
3. **Skill exclusion scope (doc 15 §4 and doc 32).** The scope resolver (`resolveExcludeScope`, src/exclude.ts:12-16) is not named. The document starts at the save step.
4. **Workflow header timeout (docs 35, 60, 19).** The diagnostic message and field for an invalid header `timeout` (src/workflow/parse.ts:1956-1963) are not documented. `parseTimeout` is marked not verified. The only message documented is for the `--timeout` CLI flag, which a reader can confuse with the header.
5. **Budget under `on_limit: end_turn` (docs 35, 60).** The document does not say whether budget exhaustion fails the step. The rule that end_turn needs a timeout, max_turns or budget (src/workflow/parse.ts:1994-1996) and the limits path (src/workflow/limits.ts:262, :359) are not explained. Doc 60 already marks the end_turn prompt path as not verified.
6. **Codebase lint JSON output (doc 20 §5.2).** The JSON printer is an inline branch with no function name. The document gives only line numbers. This is minor.
