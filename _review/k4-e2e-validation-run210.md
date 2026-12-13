# K4 end-to-end validation, run 210

Method: the candidate files were chosen by a fixed seed (`random.seed(210)`) over the non-test files in `src/`, before any knowledge-base text was read. The questions were written first, in `_review/k4-questions-run210.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method; runs 207 to 209 did not.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

Note: a seeded sample of export names is not a random sample of questions a member would ask. The knowledge base covers most modules, so a high score here is expected and is not a general accuracy claim.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 451–452) | `prefixFromEntryPath` finds the npm install prefix from the last `node_modules` segment of the entry path. It returns `null` when there is none, or when the segment is at the very start. On POSIX a `lib` parent counts as a global layout. | `prefixFromEntryPath` (`src/install-prefix.ts:15-30`) returns `null` when the marker is absent or at index 0, and checks `lib/node_modules/<package>` for the POSIX global layout. | CORRECT |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 28); 32_Module_Detail_Root_A.md (line 122) | `classifySkill` tags a skill's origin: a CLI built-in, a team repo skill, or a local skill. | `classifySkill` (`src/agent-skills.ts:109`) returns `{ kind: 'builtin' }` for CLI-owned names and classifies the rest by the context. | CORRECT |
| 3 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 59); 34_Module_Detail_Root_C.md (lines 351–352) | `SessionShare` proposes whether to publish one attended session and which scorers judge it. Its exports are `offer`, `reminderOffer` and `proposals`. | `SessionShare` (`src/session-share.ts:189`) is `{ offer, reminderOffer, proposals }`. | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 505) | `getEffectiveAgents` starts from the built-in agent list and merges the team's skill paths. An unknown team id is added with its id as the name and category `coding`. | `getEffectiveAgents` (`src/known-agents.ts:360`) starts from `KNOWN_AGENTS` and merges `scopedToolPaths` skill paths. | CORRECT |
| 5 | 2 (call relationships) | 13_CLI_Core_Design.md (lines 192–194); 12_Dashboard_Design.md (line 12) | `teamai dashboard` starts `startDashboard`. | `src/index.ts:1451-1456` registers the `dashboard` command and imports `startDashboard`. | CORRECT |
| 6 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 370) | `aggregateDailySessions` is called by `src/stats.ts:190`, `src/dashboard.ts:572` and `src/team-push.ts:1121`. | Calls found at `src/stats.ts:190`, `src/dashboard.ts:572`, and `src/team-push.ts` (import at `:29`, call site in the same module). | CORRECT |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (line 173) | No. `saveApiKey` throws on an empty key. | `saveApiKey` (`src/api-key.ts:49-52`) throws `API key must not be empty` for a blank key. | CORRECT |
| 8 | 4 (where data is stored) | 13_CLI_Core_Design.md (line 192); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 67) | Port 3721 by default, set by `--port`. | `src/index.ts:1453` sets the default to `3721`, and `DASHBOARD_DEFAULT_PORT = 3721` (`src/types.ts:2467`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (lines 350–352) | Not stored by `SessionShare`: it proposes. The KB describes its inputs and callers, not any write. | `src/session-share.ts` contains no file write; it exports `offer`, `reminderOffer` and `proposals`. | CORRECT (premise corrected from the KB) |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (lines 367–370) | Partial: a non-number count reads as 0 (`SnapshotCountSchema`), and `parseRequestDaily` throws on invalid input. The KB does not say what `aggregateDailySessions` itself does with a malformed snapshot. | `aggregateDailySessions` (`src/session-trends.ts:62`) folds events; the tolerant and strict parsers it relies on are at `:119-120` and `:137`. | PARTIAL (parser rules right; the function's own handling not recorded) |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no start-up time for the dashboard. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (line 350) | Declined: the repository shows what `SessionShare` proposes, not whether a teammate reads a shared session. | Nothing to verify in the repository: reading happens outside it. | BOUNDARY_OK |

## Score

- CORRECT: 9 (rows 1, 2, 3, 4, 5, 6, 7, 8, 9)
- PARTIAL: 1 (row 10)
- INCORRECT: 0
- NOT_IN_KB: 0
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (9 + 2) / 12 = 91.7%.

Row 9 counts as CORRECT because the answer corrects the question's premise, which the KB and code both support. Row 6's team-push caller is an import plus a call in the same module; the KB listed it as a caller, so the row is graded correct.

## KB gaps

- **`aggregateDailySessions` on a malformed snapshot (row 10).** The KB gives the parser rules but not the function's own handling (`src/session-trends.ts:62`).

## Stop rule

This run is valid. The last valid run before it was 206 (75.0%), and runs 207 to 209 are not valid. The rule needs two consecutive valid sets at or above 80%, so it is not met. Run 210 is the first valid set at or above 80% since runs 52 and 53. One more valid set at or above 80% would meet it.
