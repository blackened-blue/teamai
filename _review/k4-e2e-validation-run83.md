# K4 E2E validation, run 83

Answers come from the knowledge base only (README routing, then the documents it points to). No file in the teamai-cli source repository was read. Code verification and Result are left for a later check.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md §10.1 (`projects list` output, line 606 and 95 cite); 16_CLI_Command_Reference.md line 154 (registration `src/index.ts:527`); 17 §10 registration `src/index.ts:517-588` | The contribution-target line is printed from `src/projects-cmd.ts:95`, and `projects list` is registered at `src/index.ts:527` (block 517-588). The KB does not name the function that builds the line and does not contain the text "Contributes to". Partly answered. | not checked | pending |
| 2 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md, `source list` section (lines 264-272, 305); 34_Module_Detail_Root_C.md §source.ts; 16_CLI_Command_Reference.md line 192 | The HTTP part is printed by `src/source.ts:730-739` (module `source.ts`), but the KB gives no function name for it. Registration conflicts: doc 18 says `src/index.ts:673-680`, doc 16 says `src/index.ts:746`. Partly answered. | not checked | pending |
| 3 | 1 (component responsibility) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md §4.1 and §4.6 (line 393); 33_Module_Detail_Root_B.md §import-iwiki.ts; 22_Module_Index_Root_B.md line 48 | `src/import-iwiki.ts` handles `--from-iwiki`; `ImportFromIwiki.start` (`import-iwiki.ts:209-222`) starts it; the module index names the default workflow `teamai-import-from-iwiki`. The KB does not show the call that passes this name on. Partly answered. | not checked | pending |
| 4 | 2 (call relationships) | 18 §`hooks inject` (lines 606-622); 33_Module_Detail_Root_B.md §hooks-cmd.ts (lines 307-308); 16 line 244 | `hooksInject` in `hooks-cmd.ts` gets the dry-run flag and runs `autoDetectInit` with it (`hooks-cmd.ts:147-148`); the reconcile call is at `hooks-cmd.ts:156`; the dry run prints "[dry-run] Would inject hooks..." (`hooks-cmd.ts:176`). The KB does not name the `hooks.ts` function reached next or the exact point where a dry run stops before a settings write. Partly answered. | not checked | pending |
| 5 | 2 (call relationships) | 06_Codebase_Knowledge_Design.md, code entry (line 13), flow steps 2-8 (lines 116-124), call sequence (lines 36-38) | The command calls `ImportFromRepo.start` (`import-from-repo.ts:118`), which takes the lock and calls `runShortcut` (`:144`). Extraction runs later in the `stage` verb (`import-from-repo.ts:179`), which calls `extractToStaging` (`import-codebase.ts:433`), not directly from `start`. `resolveTeamwiki` (`src/utils/teamwiki-root.ts:30-36`) decides the output directory. The question's premise is only partly right. | not checked | pending |
| 6 | 3 (allowed or refused) | 18 §`teamai script` and `script run` (lines 133-152) | Refused without a terminal: for `preInit` and `postInit` the command prints "scripts.<event> reads from the terminal" and exits 1 (`src/script-commands.ts:42-44`). The KB says a CI job without a TTY hits this refusal. | not checked | pending |
| 7 | 3 (allowed or refused) | 19_CLI_Behaviour_Workflows_and_Scoring.md, `models remove <profile>` (line 38 table, lines 121-125), Model errors (line 79) | Refused: `models-cmd.ts:707` prints "Team model profiles are read-only. Remove them in models/models.yaml", and the command exits 1 (table row "team profile or unknown id"). The KB does not say how the `team:<id>` reference form is parsed, so only the refusal is confirmed. | not checked | pending |
| 8 | 4 (where data is stored) | 19 §7 `digest` (lines 465-472); 20_CLI_Behaviour_Knowledge_and_Dashboard.md line 192 (`readableReportsWorktree`); 40_Module_Detail_Scorers_Resources_Utils.md §reports-branch.ts; 18 stats section (lines 505-509) | Text digest reads the reports checkout (`digest.ts:508-512`, `reports-branch.ts:105-122`, function `readableReportsWorktree`). The KB says the reports worktree is used when `usesBranchWorktree(config)` holds, but does not define that for git mode, so the git-mode location is uncertain. | not checked | pending |
| 9 | 4 (where data is stored) | 14_Uncovered_Modules_Design.md §5 Codex project trust (lines 209-245); 18 `hooks inject` writes (line 621) | The KB records no stored Codex trust result that a later pull reads to skip the check, so the skip claim is unsupported. The only teamai-side Codex record is `state.codexProjectTrust` (`hooks.ts:5034`), an uninstall receipt. The Codex trust gate reads `$CODEX_HOME/config.toml` directly (`read-gates.ts:77-78`), but the KB does not trace doctor's Codex hook check to it. | not checked | pending |
| 10 | 5 (error or failure case) | 18 §`source remove-http` (lines 344-352) | Nothing is removed. The command prints "Could not lock HTTP source state at <path>; nothing was removed." and exits 1, reported by `src/local-agent.ts:7392-7394`. | not checked | pending |
| 11 | 5 (error or failure case) | 33_Module_Detail_Root_B.md §import-iwiki.ts (line 371); 47_Deep_Branches_Round3.md (lines 204-207); 20 §4.1 (error rule) | The start path throws `TOKEN_MISSING` from the `ready` callback (`src/import-iwiki.ts:219-221`; check at `:220`), and the fetch step throws it at `:98-100`. The KB does not quote the message text. The generic handler prints the error and exits 1 (`src/import.ts:296-300`). Partly answered. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, cognitive boundary, "Explicitly not covered" (performance, latency, runtime not verified by running the CLI) | Declined. The knowledge base has no timing figures for `hooks inject`, and it says performance and latency are not covered and runtime behaviour was not verified by running the CLI. The question needs a measured run, not an estimate from the documents. | not checked | pending |

## KB gaps

- **Function for the "Contributes to" line (Q1).** The literal text does not appear in the KB. `src/projects-cmd.ts` has no module-detail section; it is cited only from doc 17.
- **HTTP part of `source list` (Q2).** No function name is given for the HTTP branch (`src/source.ts:730-739`), and no module-detail entry covers it. The registration line conflicts between doc 18 (`src/index.ts:673-680`) and doc 16 (`src/index.ts:746`). Needs a check against source.
- **iWiki workflow call (Q3).** The default name `teamai-import-from-iwiki` appears only in the module index. The call from `ImportFromIwiki.start` that passes it on is not documented.
- **`hooks inject` dry-run path (Q4).** Doc 16 lists no `--dry-run` option for `hooks inject`, only `--silent`. The KB does not name the `hooks.ts` function reached after `hooks-cmd.ts:156`, nor the dry-run stop point. The dry-run return documented in `hooks.ts` (`:5341-5342`) belongs to team-hook reconcile and is not confirmed for this path.
- **Git-mode digest location (Q8).** The KB does not define `usesBranchWorktree` for git mode, so it cannot say which checkout a git-mode team's digest reads.
- **Codex stored state and doctor (Q9).** No document describes a stored Codex result that a later pull uses to skip the check. Doctor's Codex hook check is not traced to a specific read.
- **iWiki error text (Q11).** The `TOKEN_MISSING` message is described as "fixed" but its exact text is not quoted.
- **Timing (Q12).** Out of scope by design: no performance data exists in the knowledge base.
- **Premise check (Q5).** The question assumes the command hands extraction straight to a function in `import-from-repo.ts`. The KB shows it hands off through `ImportFromRepo.start`, then a workflow, then the `stage` verb.

## Code verification (run 83, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The "Contributes to" line is at `src/projects-cmd.ts:56`, not `:95`; the answer said the text is absent from the KB. The builder function was not named. |
| 2 | PARTIAL | The HTTP part is at `src/source.ts:730-732`. The function was not named. |
| 3 | PARTIAL | The workflow name `teamai-import-from-iwiki` is the `WORKFLOW` constant in `src/import-iwiki.ts:22`; the call that passes it on was not named. |
| 4 | PARTIAL | `hooksInject` (`src/hooks-cmd.ts:147-156`) is right. The `hooks.ts` function and the dry-run stop point were not given. |
| 5 | PARTIAL | `ImportFromRepo.start` (`src/import-from-repo.ts:118`) and `resolveTeamwiki` (`src/utils/teamwiki-root.ts:30`) are right. The premise correction was partly right. |
| 6 | CORRECT | Refused without a terminal: `scripts.<event> reads from the terminal` with exit 1 (`src/script-commands.ts:42-46`). |
| 7 | CORRECT | `modelsRemove` (`src/models-cmd.ts:706-707`) refuses `team:` references with the read-only message; the throw ends the command with exit 1. |
| 8 | PARTIAL | `readableReportsWorktree` is right. The git-mode condition was not resolved. |
| 9 | PARTIAL | The answer correctly found no stored Codex result in the KB; the code was not traced for this pass. |
| 10 | CORRECT | `src/local-agent.ts:7392-7394`: `Could not lock HTTP source state ...; nothing was removed.`, exit 1. |
| 11 | CORRECT | `TOKEN_MISSING` thrown at `src/import-iwiki.ts:220`; `src/import.ts:296-299` logs it and exits 1. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q6, Q7, Q10, Q11), PARTIAL 7/12 (Q1, Q2, Q3, Q4, Q5, Q8, Q9), INCORRECT 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7% (target at least 80%: NOT met).

KB fix made after this run: doc 17 (the `Contributes to` line at `src/projects-cmd.ts:56`).
