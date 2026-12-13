# K4 end-to-end validation, run 283

Purpose: a fresh confirmation round after run 282 (58.3%). Runs 282 and 283 are not a pair. Run 283 starts a pair candidate only if run 284 is also at or above 80%.

Method: the candidate files were chosen by a fixed seed (`random.seed(283)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run283.md`, from export and file names only. The knowledge base was read after the questions were fixed. All eight chosen files produced at least one question: `skill-use.ts` (rows 1, 11), `api-key.ts` (row 8), `command-shell.ts` (row 2), `post-pull.ts` (rows 3, 12), `env-resolution.ts` (row 4), `member-env.ts` (row 6), `team-ref.ts` (rows 5, 10), `roles.ts` (rows 7, 9).

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 39_Module_Detail_Session_Flow_Pkg.md (line 523) | `usedSkills` returns the sorted team skill names that the session and its subagents loaded, counting a candidate only when it was delivered at that message's time. | `usedSkills` (`src/skill-use.ts:469-491`). | CORRECT |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 61); 32_Module_Detail_Root_A.md (line 520) | `commandShell` picks Git Bash on Windows (cached), and otherwise the platform shell with `shell: true`, with a warning when Git Bash is not found. | `commandShell` (`src/command-shell.ts:12-22`). | CORRECT |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (lines 836–841); 22_Module_Index_Root_B.md (line 94) | `runPostPull` runs the team's `scripts.postPull` entrypoint under `process.execPath` in the repo, with `TEAMAI_REPO` and a timeout set, within a 90-second wait budget. | `runPostPull` (`src/post-pull.ts:167`); the budget constant `POST_PULL_BUDGET_SEC = 90` (`src/post-pull.ts:42-48`), as the KB states. | CORRECT |
| 4 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 951) | `effectiveTeamEnvVariables` merges the inherited and team variables so that the declared one wins over the inherited one. | `effectiveTeamEnvVariables` (`src/env-resolution.ts:264`): inherited variables are added first, then the team variables replace them by key. | CORRECT |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md (line 546) | The KB gives the git call inside `resolveTeamRef` but names no caller. | Callers outside its own file: `src/benchmark/start.ts:393` and `:621`. Within the file: `src/team-ref.ts:160`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 678) | The KB says `memberEnvironmentWithoutScope` uses an empty scope for an unreadable config, and names no caller. | Callers: `src/mcp-reconcile.ts:253`, `src/env-exec.ts:157`, `:168`, `:177`. | NOT_IN_KB |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md (line 226) | No. `ROLE_ID` is `^[A-Za-z0-9][A-Za-z0-9._-]*$`, so a space is not allowed. | `isRoleId` (`src/roles.ts:57-59`) tests `ROLE_ID` (`src/roles.ts:52`). | CORRECT |
| 8 | 4 (where data is stored) | 32_Module_Detail_Root_A.md (line 172) | `getApiKeyPath` points at `<user home>/.teamai/apikey`. | `getApiKeyPath` (`src/api-key.ts:22-24`). | CORRECT |
| 9 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (line 227) | `loadRolesManifest` reads `<repo>/manifest/roles.yaml`. | `loadRolesManifest` (`src/roles.ts:145-146`). | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (line 544) | `teamRefBlocker` returns a reason only for four cases: no workspace, user scope or `inheritUserScope`, self mode, and HTTP. Detached HEAD is not one of them. | `teamRefBlocker` (`src/team-ref.ts:19-30`) checks only those four and otherwise returns null; it does not read git HEAD. Detached HEAD is handled in the pull transition (`src/team-ref.ts:100-104`, `:172-177`), not here. | CORRECT (the KB lists the blocker's cases; detached HEAD is outside them) |
| 11 | 6 (knowledge boundary) | Searched the KB for `2,000` members and `skill-use` throughput; none. | Declined: the KB records no tracking count for that input. | Nothing to verify: no capacity figure in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 33_Module_Detail_Root_B.md (lines 836–841) | Declined: the KB and the repository give the budget and the script call, not a measured finish time on a member's machine. | Nothing to verify in the repository: run time on a member's machine is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 8 (rows 1, 2, 3, 4, 7, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 5, 6)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (8 + 2) / 12 = 83.3%.

## KB gaps

- **Callers of `resolveTeamRef` (row 5).** Not in the KB (`src/benchmark/start.ts:393`, `:621`).
- **Callers of `memberEnvironmentWithoutScope` (row 6).** Not in the KB (`src/mcp-reconcile.ts:253`; `src/env-exec.ts:157`, `:168`, `:177`).

## Stop rule

This run is valid. It scored 83.3%, at or above 80%.

Run 282 (58.3%) came immediately before it, so runs 282 and 283 do not form a pair. The stop rule stays recorded at runs 280 and 281, at the pair 250 and 251, and at runs 232 to 235.

The pair is runs 283 and 284: it forms only if run 284 is also at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 282 (see the quality report), which this run did not change.
