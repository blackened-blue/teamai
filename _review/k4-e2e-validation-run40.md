# K4 E2E validation, run 40

Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Code paths are relative to the teamai-cli repository.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 34_Module_Detail_Root_C.md (score-commands.ts, score-drain.ts); 09_Sessions_and_Scoring_Design.md | `Drain.run` in score-drain.ts does the work; score-commands.ts keeps the routing, the scope and mode choice, the printing and the exit code | score-drain.ts:376 (`run`); score-commands.ts:243-249 (`drainHere`: reachedScopes, resolveRunMode, `Drain.print`, `exitCode = 1`); score-commands.ts:255-258 (routing) | CORRECT |
| 2 | Type 1 (component responsibility) | 63_Deep_Branches_Round19.md; 35_Module_Detail_Workflow_Core.md | `parse.ts` validates the `on_limit` value and its per-kind rules; `limits.ts` spends the allowances, which `allowancesOf` in `scope.ts` builds | parse.ts:1981-1983 (values), :1993-1996 (per kind); limits.ts:235 (`spentAllowances`), :310 (`spendAllowances`); scope.ts:57-67 | CORRECT |
| 3 | Type 1 (component responsibility) | 32_Module_Detail_Root_A.md (codex-trust.ts, hooks.ts); 18_CLI_Behaviour_Machine_and_Hooks.md; 50_Deep_Branches_Round6.md | The KB gives the helper `readCodexHookTrustForScope` reading through `readCodexHookTrust`, but does not name the check or describe the `codexHookTrust` builder | doctor.ts:771 (check name "Codex trusts the teamai hooks"); doctor.ts:750-751 (`codexHookTrust` calls `readCodexHookTrustForScope`); hooks.ts:5079-5089; codex-trust.ts:714 (`readCodexHookTrust`) | PARTIAL |
| 4 | Type 2 (call relationships) | 39_Module_Detail_Session_Flow_Pkg.md (`reachedScopes`); 34_Module_Detail_Root_C.md | Scopes come from `FinishedSessions.reachedScopes` (project config with its workspace children, then user config, each data home once); mode comes from `resolveRunMode(process.env)` | finished-sessions.ts:371-386; score-commands.ts:245; launch-context.ts:66 (`resolveRunMode`) | CORRECT |
| 5 | Type 2 (call relationships) | 38_Module_Detail_Providers_Dashboard_Maintenance.md (`ownerOf`) | A `projectAnchor` match wins; without a cwd the `dataHomeKey` decides; otherwise the project whose root holds the cwd, longest root first | workspaces.ts:37-60 (anchor match :38-40; cwd match and longest root :53-59) | CORRECT |
| 6 | Type 2 (call relationships) | 12_Dashboard_Design.md | `eventsStamp()` compares inode, size and mtime with the last pushed stamp once per second; a mismatch calls `schedulePush` | dashboard.ts:98-99 (stamp `ino:size:mtimeMs`); dashboard.ts:142-144 (1 s poll) | CORRECT |
| 7 | Type 3 (allowed or refused) | 19_CLI_Behaviour_Workflows_and_Scoring.md (score --drain refusals) | `--drain` with other flags is refused with "--drain goes alone", checked in score-commands.ts `flagConflict` at :154 | score-commands.ts:154; routing to `drainHere` only when no other option is set: score-commands.ts:255-258 | CORRECT |
| 8 | Type 3 (allowed or refused) | 63_Deep_Branches_Round19.md (parse-time rules) | Prompt and workflow steps may carry `on_limit`; the parser refuses it on a `for_each` step | parse.ts:1991-1992 (`for_each` refusal, verified). Not in the KB: parse.ts:748 and :1990 show `prompt_file` is also an allowed kind | PARTIAL |
| 9 | Type 4 (where data is stored) | 35_Module_Detail_Workflow_Core.md; 09_Sessions_and_Scoring_Design.md; 19_CLI_Behaviour_Workflows_and_Scoring.md | Run records, labels and archived captured sessions go to the teamai-reports branch, which the drain's output also names | workflow/records.ts `publishRunRecords`; scorers/label-store.ts:39 (`scores/<member>/<YYYY-MM>.jsonl`); score-drain.ts:500, :502, :504 (printed "teamai-reports") | CORRECT |
| 10 | Type 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md (label.ts); 28_Module_Index_Session_Scorers_Resources_Utils.md | The label subject schemas are in `src/scorers/label.ts`; a session subject is identified by `platform` and `sessionId` | label.ts:14 (`RunSubjectSchema`); label.ts:18 (`SessionSubjectSchema`: platform, sessionId) | CORRECT |
| 11 | Type 5 (error or failure) | 53_Deep_Branches_Round9.md; 34_Module_Detail_Root_C.md; 19_CLI_Behaviour_Workflows_and_Scoring.md | Each failed judgment is printed as one `log.error` line with its reason and a rerun command; the command exits 1 | score-drain.ts:498 (`log.error(failedText(...))`), :444-451 (`failedText`), :473-475 (`hasFailed`); score-commands.ts:248 (`process.exitCode = 1`) | CORRECT |
| 12 | Type 6 (knowledge boundary) | README.md ("Explicitly not covered"); 14_Uncovered_Modules_Design.md section 5 | Declined. Codex's internal `/hooks` review screen and its hash structure are outside the KB, which records only how teamai grants and reads trust | Not verified (boundary question) | BOUNDARY_OK |

## Statistics

- CORRECT: 9/12
- PARTIAL: 2/12 (Q3, Q8)
- INCORRECT: 0/12
- NOT_IN_KB: 0/12
- BOUNDARY_OK: 1/1
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (9 + 1) / 12 = 83.3%

## Knowledge base gaps

1. **Drain scope selection (34_Module_Detail_Root_C.md, score-commands section; 09_Sessions_and_Scoring_Design.md, Flow C).** Both say the drain covers "every scope the directory reaches" without naming the selector. The selector, `FinishedSessions.reachedScopes`, is described only in 39_Module_Detail_Session_Flow_Pkg.md. The component document should name it or cross-link to 39.
2. **Doctor Codex hook-trust check (18_CLI_Behaviour_Machine_and_Hooks.md; 50_Deep_Branches_Round6.md).** The check name "Codex trusts the teamai hooks" and the `codexHookTrust` builder are absent. 50 marks the builder as unverified.
3. **Allowed `on_limit` kinds (63_Deep_Branches_Round19.md).** The rule lists prompt and workflow steps and omits `prompt_file`, which the parser also accepts and which is named in its refusal message.
4. **Stale verification mark (53_Deep_Branches_Round9.md).** It still says the caller that turns `hasFailed` into the exit code is unverified. score-commands.ts:248 shows the caller, and 34 cites it.
5. **Minor citation drift (18_CLI_Behaviour_Machine_and_Hooks.md).** It cites doctor.ts:1248 for the `codex app-server` spawn. The call is at doctor.ts:1249, and :1248 is the comment above it.
