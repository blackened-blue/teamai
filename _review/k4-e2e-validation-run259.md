# K4 end-to-end validation, run 259

Purpose: a fresh confirmation round after run 258.

Method: the candidate files were chosen by a fixed seed (`random.seed(259)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run259.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 02_Default_Resources_Design.md (line 136) | `shippedAgentRender` renders the shipped agent file for one tool, from the stem, tool and scope. | `shippedAgentRender` is in `src/builtin-agents.ts` (`:160`). | CORRECT |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (line 692) | `compareVersions` returns -1, 0 or 1. Numeric cores compare part by part, and a prerelease sorts below its release. | `compareVersions` (`src/version.ts:7-27`). | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 889) | `isFilePush` is true when `--file` or `--path` is given. | `isFilePush` (`src/push-file.ts:47-49`). | CORRECT |
| 4 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 50); 15_Additional_Modules_Design.md (line 96) | `queryCodeKnowledge` searches the codebase knowledge pages with BM25, adds a graph boost, and returns the scored matches up to a limit or a token budget. | `queryCodeKnowledge` (`src/code-knowledge-recall.ts:637-672`). | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (lines 625, 906) | `isSafeNamespaceSegment` is called by `push.ts` at line 145. | Callers in other modules: `push.ts:145`, `contribute.ts:52, 409`, `namespaced-entries.ts:842`, `push-namespaces.ts:266, 317`, `review-branch.ts:624, 636`, `resources/resolver.ts:214`, `resources/agents.ts`, `utils/learnings-roots.ts:228`, `scorers/settings.ts:263`, `scorers/cache.ts:206`, `workflow/cache.ts`. The KB names one. | PARTIAL (the KB names one of many callers) |
| 6 | 2 (call relationships) | Searched the KB for `refreshOpenClawTeamHooks`; no passage. | The KB does not describe `refreshOpenClawTeamHooks` or its callers. | Caller: `src/hooks.ts:3414-3415`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 22_Module_Index_Root_B.md (line 70); 33_Module_Detail_Root_B.md (line 620) | No. A namespace segment with a separator is rejected. The KB says the rule forbids separators, and `isSafeNamespaceSegment` rejects an unsafe character. | `isSafeNamespaceSegment` (`src/manifest-schema.ts:55-60`); `UNSAFE_SEGMENT` (`:25`) contains `/` and `\`. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 771) | `resolveOpenClawHooksDir` is `<OpenClaw state dir>/hooks` for `openclaw`, and `~/.<tool>/hooks` for other tools. | `resolveOpenClawHooksDir` (`src/openclaw-hooks.ts:51-55`). | CORRECT |
| 9 | 4 (where data is stored) | 15_Additional_Modules_Design.md (line 108); 34_Module_Detail_Root_C.md (line 803) | The team's secret values are in the team file, `<teamai home>/secrets/teams/<sha256 of the repo identity>.json`. | `getTeamSecretsPath` (`src/secret-store.ts:63-67`) returns the file for the repo identity. | CORRECT |
| 10 | 5 (error or failure) | Searched the KB for the no-names message of `remove`; none. The KB's `teamai remove` section (18_CLI_Behaviour_Machine_and_Hooks.md, lines 73–80) does not cover it. | The KB does not describe the no-names case. | `remove` (`src/remove.ts:28-33`) prints `No resource names provided` and sets exit code 1. | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai push` timing for one file on a slow network; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 22_Module_Index_Root_B.md (line 85) | Declined: the repository shows the hook files written, not whether the OpenClaw gateway reloaded them. | Nothing to verify in the repository: a gateway's reload is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 1, 2, 3, 4, 7, 8, 9)
- PARTIAL: 1 (row 5)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 6, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **Callers of `isSafeNamespaceSegment` (row 5).** The KB names `push.ts:145` only. Eleven more modules call it.
- **`refreshOpenClawTeamHooks` (row 6).** The KB does not describe it or its caller (`src/openclaw-hooks.ts:211`, `src/hooks.ts:3414`).
- **`remove` with no names (row 10).** The KB does not describe the no-names error (`src/remove.ts:28-33`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 258 (75.0%) came immediately before it, so runs 258 and 259 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 260 and 261 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 258 (see the quality report), which this run did not change.
