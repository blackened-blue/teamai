# K4 E2E validation, run 39

Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (checked at HEAD `56fabd9e`). Read-only: no repository file or CLI run was changed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 59_Deep_Branches_Round15.md (line 107) | `SKILL_ALIASES` in `src/skill-content.ts` maps `join` and `learnings` to `setup` and `share`, applied as a fallback after the exact name fails. | skill-content.ts:44-53 (map; KB says 44-51), :297 exact match, :301 alias lookup, :302-306 alias target lookup | CORRECT (KB range for the map is short by two lines) |
| 2 | Type 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 208) | `readSelfModeMarker` in `bootstrap.ts` reads `.teamai/teamai.yaml` and returns null for empty content; the KB does not say what a parse failure or a file without `mode: self` returns. | bootstrap.ts:37-38 (schema requires `mode: z.literal('self')`), :52 (empty content returns null), :55-58 (returns only when the schema parses), :60-62 (parse errors caught, return null), :64 | PARTIAL: KB omits the parse-error and non-self branches; both return null in code |
| 3 | Type 1 (component responsibility) | 35_Module_Detail_Workflow_Core.md (lines 585, 589) | KB names `loopProblems` as the reporter of the `needs` key, but only for wait cycles; the function for a plain needs cycle is not named in the KB. | parse.ts:2218 (`graphDiagnostics`), :2258 (needs-cycle diagnostic at the cycle's first declared step); loop.ts:111-113 (needs cycle reported elsewhere), :171 (early return), :178 (`needs` key for wait cycles) | NOT_IN_KB: the KB covers only the wait-cycle path; `graphDiagnostics` appears only in a read list (35_Module_Detail_Workflow_Core.md:715) |
| 4 | Type 2 (call relationships) | 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 448); 21_Module_Index_Root_A.md (line 51) | `startDeepEnrich` in `codebase-cmd` runs `teamai-codebase-deep-enrich` with no publish, under the teamwiki import lock. | codebase-cmd.ts:49 (`startDeepEnrich`; KB cites :114, which is `codebaseCmd`), :64 (`lockTeamwiki`), :70 (`runShortcut` of the workflow); utils/teamwiki-root.ts:56 (`lockTeamwiki`) | CORRECT (citation drift: :114 is the handler line) |
| 5 | Type 2 (call relationships) | 47_Deep_Branches_Round3.md (section 6) | The last step of `teamai-share-learnings` runs `teamai-share-session`; the KB does not state the hop from there to `teamai-score`. | workflows/teamai-share-learnings.yaml:22-25 (`share-session`, `needs: []`, workflow `teamai-share-session`); workflows/teamai-share-session.yaml:14-16 (`score` step, `needs: []`, workflow `teamai-score`) | PARTIAL: the first hop and last step are right; the scoring hop is missing from the KB |
| 6 | Type 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks.md (lines 616-618) | `hooks inject` calls `trustCodexForScope` after the reconcile, even when it failed; the KB gives no skip condition. | hooks-cmd.ts:159-165 (call in `finally`), :161 (`if (!options.dryRun)` guard), :162 (`trustCodexForScope`); :163 (`--silent` only suppresses the report) | PARTIAL: the call and its run-after-failure behaviour are right; the dry-run skip at :161 is missing |
| 7 | Type 3 (allowed or refused in a state) | 17_CLI_Behaviour_Sync_and_Setup.md (line 182) | `teamai init` refuses a repo whose `.teamai/teamai.yaml` declares `mode: self`, exits 1, and removes the clone if this run made it. | init.ts:2573-2576 (`isSelfModeTeam` check, clone removed when `clonedThisRun`), :2578-2582 (error and `process.exit(1)`) | CORRECT |
| 8 | Type 3 (allowed or refused in a state) | 51_Deep_Branches_Round7.md (section 8) | A real pull keeps an edited delivered copy and names it; `--force` does not change that decision; the KB gives no dry-run line. | skills.ts:1509-1511 (`keepsEditedCopy` skip); delivered-copies.ts:679-690 (keep path); :598 (`judgeCopy` takes no force input); :842 (`reportKept`); pull.ts:2895 (`reportKeptCopies` not gated on dry run) | PARTIAL: real-pull behaviour matches; the dry-run line is not in the KB (code suggests the same kept info line; not run) |
| 9 | Type 4 (where data is stored or written) | 40_Module_Detail_Scorers_Resources_Utils.md (lines 128-131, 293) | A scorer attempt's evidence lives in `<scoresDir>/evidence/<attempt>`; the KB does not say where benchmark-pass evidence is stored, and its frozen-plan path is marked not verified. | scorers/evidence.ts:30-32 (`evidenceDirOf`), :43 (`removeSubjectEvidence`); score-subjects.ts:168, :182 and score-labels.ts:293 (removal of settled or expired subjects); src/benchmark/ has no evidence path of its own | PARTIAL: the scorer half is correct; the benchmark half is not answered |
| 10 | Type 4 (where data is stored or written) | 61_Deep_Branches_Round17.md (lines 101-108) | Project scope outside self mode writes to the user home base and the manifest `~/.teamai/managed-hooks.json`. | types.ts:4097 (`resolveHookScope`), :4107-4108 (home branch: `getUserHome()`, `getUserManagedHooksPath()`), :4050-4051 (`getTeamaiHome('user')/managed-hooks.json`) | CORRECT |
| 11 | Type 5 (error or failure case) | 12_Dashboard_Design.md (lines 173, 199); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 76) | On a busy port, `teamai dashboard` prints `Port <n> is already in use.` with two hints and exits 1. | dashboard.ts:1026 (`EADDRINUSE`), :1027 (error line), :1028-1029 (two hints), :1030 (`process.exit(1)`) | CORRECT |
| 12 | Type 6 (knowledge boundary) | README.md (cognitive boundary, "Explicitly not covered") | The KB does not cover oxlint's rule-visitor order or its scheduling structure; it covers only teamai's own plugin. | Not verified against code (boundary question) | BOUNDARY_OK |

## Statistics

- CORRECT: 5/12 (Nos. 1, 4, 7, 10, 11)
- PARTIAL: 5/12 (Nos. 2, 5, 6, 8, 9)
- INCORRECT: 0/12
- NOT_IN_KB: 1/12 (No. 3)
- BOUNDARY_OK: 1/1 (No. 12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (5 + 1) / 12 = 50.0%

## Knowledge base gaps

1. **Citation drift in index rows.** The module index (21_Module_Index_Root_A.md) gives `codebase-cmd.ts:114` for a row that also lists `startDeepEnrich`; line 114 is `codebaseCmd`. Document 1 (`skill-content.ts`) gives the alias map as 44-51; it spans 44-53.
2. **Needs-only cycle diagnostic.** Document 35 covers the wait-cycle path in `loopProblems` but never explains the needs-only cycle, which `graphDiagnostics` (parse.ts:2218-2258) reports at the first declared step. The function appears only in a read list.
3. **Guard conditions for hooks inject.** Document 18 says Codex trust runs after a failed reconcile, but omits the dry-run guard at hooks-cmd.ts:161.
4. **Dry-run output for kept copies.** Document 51 describes the real-pull keep path only; the dry-run output is not covered.
5. **Benchmark evidence.** Document 19 marks the frozen-plan storage path not verified, and no document states where benchmark evidence is kept or removed.
6. **Self-mode marker failure paths.** Document 32 gives the empty-content return only, not the parse-error or non-self returns.
7. **Share-learnings chain.** Document 47 and document 09 do not state the full path from `teamai-share-learnings` through `teamai-share-session` to `teamai-score`.
