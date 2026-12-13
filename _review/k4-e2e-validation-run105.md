# K4 E2E validation, run 105

Scope: answers from the knowledge base only. Routing started at `README.md`. No source repository was read. Questions: `_review/k4-questions-run105.md` (12 questions).

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 07_Resource_Sync_Design.md (Flow C, Configuration); 17_CLI_Behaviour_Sync_and_Setup.md §4.1, §4.3 | Declined in part: the KB cites only team-ref.ts:109 (git fetch) and team-ref.ts:19-35 (blocker and pin message); the teamai-reports and teamai-learnings branch handling and the commit rule for a pin are not recorded. | not checked | pending |
| 2 | 1 (component responsibility) | 19_CLI_Behaviour_Workflows_and_Scoring.md §5 (score verbs); 09_Sessions_and_Scoring_Design.md Configuration (store and control inputs) | Partial: `score report --labels --control` is valid only in a teamai-try-scorer step, returns {answer, text} and stores nothing (score-verbs.ts:263-265; index.ts:1145); the inputs it reads to build the answer are not recorded. | not checked | pending |
| 3 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §7.1 (ci verbs and write table) | `ci write` updates the teamwiki if a source changed, writes the learning and commits and pushes it; `ci artifacts` only writes `<dir>/learning.md` and commits nothing. | not checked | pending |
| 4 | 2 (call relationships) | 09_Sessions_and_Scoring_Design.md Flow A (steps 2-3) and Interface table; 19_CLI_Behaviour_Workflows_and_Scoring.md §5 | Likely `score(options)` (score-commands.ts:260-266), which returns a try, and `startTry()`, which starts teamai-try-scorer (judging-workflows.ts:13); the condition that routes a file path to a try is not recorded, so this is not confirmed. | not checked | pending |
| 5 | 2 (call relationships) | 17_CLI_Behaviour_Sync_and_Setup.md §5.1 | Partial: the pinned-ref notice is at status.ts:82, above the "Team repo status:" header (status.ts:87); the two git lookups behind that line are not recorded. | not checked | pending |
| 6 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md §4.3, §4.5; 07 Flow A step 2 | Refused, not previewed: `pull()` rejects `--team-ref` with `--dry-run` at src/pull.ts:3790 with a "cannot be previewed" message and exit 1. | not checked | pending |
| 7 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md §4.3 (teamRefBlocker rows) | Uncertain: the KB lists a user-scope message and a self-mode message from team-ref.ts:19-31 but does not record which runs first or how inheritUserScope maps to the user-scope branch. | not checked | pending |
| 8 | 4 (where data is stored) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §7.1 (ci write, Writes table, observations C2 and C3) | Written to `<team repo>/learnings/<YYYY-MM-DD>-<title>.md`, title cut to 50 characters with no random suffix; with preview the file is not created, although "Learning written" is still logged. | not checked | pending |
| 9 | 4 (where data is stored) | 07_Resource_Sync_Design.md Configuration; 17_CLI_Behaviour_Sync_and_Setup.md §4.1, §4.4 | Declined: the KB has only the "Pinned to team ref" message (team-ref.ts:33-35); no file or config field that stores the workspace pin is recorded. | not checked | pending |
| 10 | 5 (error or failure) | 19_CLI_Behaviour_Workflows_and_Scoring.md §5 (score refusals); 09_Sessions_and_Scoring_Design.md Flow A | Declined in part: the KB lists score refusals but no missing-scorer-file check, and does not say whether the file is read. | not checked | pending |
| 11 | 5 (error or failure) | 07_Resource_Sync_Design.md Flow A; 17_CLI_Behaviour_Sync_and_Setup.md §4.3, §4.4 | Partial: a failed refresh on a pinned workspace exits 1 with "[scope] Pull failed: <message>" (pull.ts:1927, 1936); the module that raises the error for "nope", its message list, and whether HEAD moves are not recorded. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary (Performance, load and latency figures not covered) | Declined: the KB records no latency or load figures, so no seconds value for `teamai status` can be given. | not checked | pending |

## KB gaps

1. `resolveTeamRef` (src/team-ref.ts): how the teamai-reports and teamai-learnings branches are treated, and what a commit must contain to be accepted as a pin (Q1).
2. The condition in `score(options)` that sends a `--scorer` file to a try run, the check for a missing scorer file, and the inputs `score report` reads (Q2, Q4, Q10). Routing pointed to 09 only; the score verbs are described in 19 §5.
3. The two git lookups behind the pinned-ref line in `teamai status` (Q5).
4. The order of the `teamRefBlocker` branches, and how `inheritUserScope` maps onto the user-scope branch (Q7).
5. Where a workspace's team-ref pin is stored, as file and field (Q9). The routing for a config question points to 07 Configuration, which does not list it.
6. The error source and message list for an unknown `--team-ref` value, and whether HEAD moves on failure (Q11).
7. Latency and performance figures: outside the KB by design (Q12).
8. Naming risk: 14_Uncovered_Modules_Design.md §3 "Team revision pin" describes `RunState.teamPin` for workflow runs, not the workspace `--team-ref` pin. The KB does not say that the two differ, so a reader could confuse them.

## Code verification (run 105, by the session that graded it, 2026-12-04)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined in part. `resolveTeamRef` checks `refs/remotes/origin/<ref>` and `refs/tags/<ref>`, and a commit must contain `teamai.yaml` (`src/team-ref.ts`, `commitWithManifest`). The teamai-reports and teamai-learnings branches were not recorded. |
| 2 | PARTIAL | `report` returns `{answer, text, warnings}` and writes nothing (`src/score-verbs.ts:263-265`). The inputs it reads to build the answer were not given. |
| 3 | CORRECT | `ci write` commits and pushes (`src/ci/extract-mr.ts:166`, `pushRepoDirectly`). `ci artifacts` writes only `learning.md` into the directory and commits nothing (`:369-373`). |
| 4 | PARTIAL | `startTry` is at `src/score-commands.ts:344`, not `judging-workflows.ts:13` as the answer said. `score` calls it at `:265`. The condition that routes a file to a try run (`:189`) was not recorded. |
| 5 | PARTIAL | The notice is at `src/status.ts:82` and the header at `:87`, so the position is right. The two lookups (`getHeadRev`, `getDefaultBranch`) were not named. |
| 6 | CORRECT | `src/pull.ts:3790` refuses `--team-ref` with `--dry-run` ("cannot be previewed"). The exit status was not re-checked. |
| 7 | NOT_IN_KB | Declined. In `teamRefBlocker`, the user-scope branch (`inheritUserScope` or the same remote as the user config) runs before the self-mode branch (`src/team-ref.ts:19-31`). The KB does not record this order. |
| 8 | CORRECT | The file is `learnings/<YYYY-MM-DD>-<title>.md`, the title is cut to 50 characters with no random suffix (`src/ci/extract-mr.ts:136-148`). With dry run the file is not written, but `Learning written` is still logged (`:152-153`). |
| 9 | NOT_IN_KB | Declined. The pin is `repo.ref` in the local config (`src/types.ts:1032-1033`, set at `src/pull.ts:264-266`). The KB does not record it. |
| 10 | NOT_IN_KB | Declined. The missing-file check was not located. |
| 11 | PARTIAL | `[scope] Pull failed` with exit 1 is right (`src/pull.ts:1927`, `:1936`). The raising module is `TeamRefError` in `team-ref.ts`; the message list and HEAD behaviour were not given. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q3, Q6, Q8), PARTIAL 4/12 (Q2, Q4, Q5, Q11), INCORRECT 0/12, NOT_IN_KB 4/12 (Q1, Q7, Q9, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
