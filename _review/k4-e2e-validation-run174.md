# K4 e2e validation, run 174

Method: knowledge base only. Entry point README.md (routing rules 1 to 4), then the documents the routing points to. No file in the teamai-cli source repository was read. Code verification is left as "not checked" and results as "pending", as the request asked.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md, section tool-openclaw (src/facts.ts, src/index.ts); 29_Module_Index_Packages_A.md, tool-openclaw rows; 04_Tool_Adapters_Design.md, Core mechanisms | Partial: facts.ts holds tools, a detector and platforms {} with no sessions, while index.ts (family) also holds tokens {}, so facts leaves out tokens; the KB does not confirm that family carries tools and detect. facts.ts is consumed by packages/tool-definitions/src/facts.ts (import at :11, BUILT_IN_FACTS at :24), which loads every family's facts on every command. | not checked | pending |
| 2 | 1 (component responsibility) | 34_Module_Detail_Root_C.md, section "Team ref pin" parts 2 (ref acceptance) and 5 (missing teamai.yaml) | resolveTeamRef throws TeamRefError (src/team-ref.ts:11), "Team ref X is not a branch, tag or commit of the team repo that holds teamai.yaml. Branches: ... Push it, or check the name."; the KB says a branch name is tried first and fails in commitWithManifest, so the tag X is not tried (the KB states branches resolve before tags). | not checked | pending |
| 3 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md, tool-openclaw, src/detect.ts; 29_Module_Index_Packages_A.md, detect.ts row | Declined in part: the probe is `openclaw --version`, and read takes the leading [\d.]+ match (detect.ts:5); the KB does not say whether that match is anchored at the start, so it cannot settle whether "OpenClaw 2026.10.9" gives "2026.10.9" or nothing. | not checked | pending |
| 4 | 2 (call relationships) | 37_Module_Detail_WikiEngine_Benchmark_CI.md, src/benchmark/trial.ts section (line 382) and the call-site note near line 843; 34_Module_Detail_Root_C.md, team-ref.ts section (Callers and Pull use) | Two direct calls: src/pull.ts:3968 (in pull, whose entry is at pull.ts:3777; the KB does not record where pull ends) and src/benchmark/trial.ts:125, inside the exported trialBlocker (trial.ts:123). status.ts and benchmark/start.ts import from team-ref.ts but are not recorded as calling teamRefBlocker. | not checked | pending |
| 5 | 2 (call relationships) | 34_Module_Detail_Root_C.md, team-ref.ts section, parts 1 (Transition) and 4 (Checkout behaviour with a dirty tree) | Both run, in this order: the uncommitted-changes check (checkClean, team-ref.ts:164) first, then the submodule clearing (clearSubmodules, :165), then git checkout --detach (:166); the fetch (:109) and resolveTeamRef (:160) run earlier. | not checked | pending |
| 6 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md, team-ref.ts section, parts 1 (Transition) and 3 (Local config field); 17_CLI_Behaviour_Sync_and_Setup.md, pull refusals table (--team-ref row) | The pin does not survive: main is the default branch, so resolveTeamRef is skipped, transitionTeamRepo returns transition 'unpinned', and pull deletes repo.ref from the local config (pull.ts:267-270); the blocker allows this case (no user-scope install). The KB does not record the label text for this branch. | not checked | pending |
| 7 | 3 (allowed or refused) | 34_Module_Detail_Root_C.md, team-ref.ts section (Blocker bullet, team-ref.ts:19-31); 17_CLI_Behaviour_Sync_and_Setup.md, pull refusals table | With a self-mode project config and inheritUserScope true, teamRefBlocker returns the user-scope message ("--team-ref pins one workspace, but this team also reaches it through user scope...") because the user-scope/inheritUserScope check (:22-23) precedes self mode (:26). With a null project config, it returns "--team-ref needs a teamai workspace here. Run teamai init --scope workspace here first." because the no-workspace check (:20) is first; the KB does not record the exact condition on line 20. | not checked | pending |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md, team-ref.ts section part 3 (pull.ts:264-266, save at config.ts:996) and the self-mode partition note (getDataHome, types.ts:3881-3883); 59_Deep_Branches_Round15.md, data table row for config.yaml; 49_Deep_Branches_Round5.md (getDataHome, types.ts:3876-3884) | getDataHome (src/types.ts:3876-3884) decides the directory: localConfig.dataHome when set, otherwise getTeamaiHome for project scope, which is <projectRoot>/.teamai; the file written is config.yaml. The body of saveLocalConfigForScope (config.ts:996-1005) is not traced in the KB. | not checked | pending |
| 9 | 4 (where data is stored) | 33_Module_Detail_Root_B.md, section openclaw-home.ts; 34_Module_Detail_Root_C.md, section tool-home.ts; 42_Module_Detail_Tool_Packages.md, tool-openclaw, definitions.ts | Declined: the KB has no openclawState in tool-home.ts. It records resolveOpenclawStateDir (openclaw-home.ts:33-34) returning toolHome('openclaw'), and the variable names OPENCLAW_STATE_DIR, OPENCLAW_HOME and OPENCLAW_PROFILE (tool-registry.ts:142-143), but not their precedence or the resulting path. | not checked | pending |
| 10 | 5 (error or failure) | 42_Module_Detail_Tool_Packages.md, tool-openclaw, definitions.ts line 31 (gate names only); 34_Module_Detail_Root_C.md, section read-gates.ts | Declined: the KB names the gate openclaw-hooks-enabled but does not record its read-gates.ts logic, its verdict for an unparsable openclaw.json, or its fix text. The generic rule (a parse error becomes an unreadable store result) does not settle the openclaw verdict. | not checked | pending |
| 11 | 5 (error or failure) | 34_Module_Detail_Root_C.md, team-ref.ts section parts 1 (Transition) and 4 (rethrow and printing); 59_Deep_Branches_Round15.md, fetch timeout path; 01_Shared_Utilities_Design.md, git.ts row (GitStalledError) | Declined in part: the KB names no class for a network error from the fetch at team-ref.ts:109; it records TeamFetchTimeout only when the 5000 ms cap aborts, and GitStalledError only for a no-output stall. For a workspace pinned to v1, the KB says any error is rethrown when ref is defined (:187-188), printed as "[scope] Pull failed: <message>" with exit 1 (pull.ts:1926-1927, 1936), because a pinned workspace always exits 1. | not checked | pending |
| 12 | 6 (knowledge boundary) | 00 README.md, Cognitive boundary, "Explicitly not covered" table (performance, load and latency figures) | Declined: the KB has no performance or latency figures for git fetch and no maintainer measurements; the only timing on this path is the 5000 ms fetch cap, a code constant, not a measurement of a 200 MB clone. | not checked | pending |

## KB gaps

- No openclawState symbol in tool-home.ts (Q9). The KB covers resolveOpenclawStateDir in openclaw-home.ts and the variable names, but not the precedence among OPENCLAW_STATE_DIR, OPENCLAW_HOME and OPENCLAW_PROFILE.
- The openclaw-hooks-enabled gate is absent from the read-gates.ts section, so its verdict and fix text are unknown (Q10).
- The fields of family in tool-openclaw/src/index.ts are not listed; the KB does not confirm that family carries tools and detect (Q1).
- The regex anchoring in tool-openclaw/src/detect.ts:5 is not recorded (Q3).
- The condition of the "no workspace" branch in teamRefBlocker (team-ref.ts:20) is not recorded (Q7).
- The label text returned for an unpin to the default branch is not recorded (Q6).
- The error class of a network failure in the fetch at team-ref.ts:109 is not recorded, and it is unclear whether that fetch sits inside the rethrow handler at :187-188 (Q11).
- The body of saveLocalConfigForScope (config.ts:996-1005) is not traced (Q8).
- The end line of the pull function is not recorded, so the enclosing function of the call at pull.ts:3968 is inferred from its entry line 3777 (Q4).
- Performance and latency figures are outside the knowledge base by design (Q12).

## Code verification (run 174, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `facts` leaves out tokens relative to `family` as stated. The `family` field list was not confirmed. |
| 2 | CORRECT | A branch whose tree lacks `teamai.yaml` throws `invalid()` before any tag is tried (`src/team-ref.ts:49`, `:58`). |
| 3 | PARTIAL | The probe is `openclaw --version` (`packages/tool-openclaw/src/detect.ts:5`). The regex is anchored with `^`, so `OpenClaw 2026.10.9` reads as an empty string. The answer declined this. |
| 4 | CORRECT | The only production callers are `src/pull.ts:3968` (in `pull`) and `src/benchmark/trial.ts:125` (in `trialBlocker`). |
| 5 | CORRECT | The order is `checkClean`, then `clearSubmodules`, then `git checkout --detach` (`src/team-ref.ts:160-167`). |
| 6 | CORRECT | The transition is `unpinned` (`src/team-ref.ts:182`), and `repo.ref` is deleted (`src/pull.ts:267-268`). |
| 7 | CORRECT | `inheritUserScope` returns the user-scope block first (`src/team-ref.ts:22-23`). A null project returns the no-workspace message (`:20`). |
| 8 | PARTIAL | `getDataHome` decides the directory (`src/types.ts:3876-3884`). The body of `saveLocalConfigForScope` was not traced. |
| 9 | NOT_IN_KB | Declined. |
| 10 | NOT_IN_KB | Declined. |
| 11 | PARTIAL | The fetch error class was declined. The pinned-workspace exit code was stated and not checked here. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 5/12 (Q2, Q4, Q5, Q6, Q7), PARTIAL 4/12 (Q1, Q3, Q8, Q11), INCORRECT 0/12, NOT_IN_KB 2/12 (Q9, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (5 + 1) / 12 = 50.0%.
