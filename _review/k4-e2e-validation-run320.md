# K4 end-to-end validation, run 320

Purpose: the round after run 319 (75.0%). Run 320 is below 80%, so there is no pair. Runs 321 and 322 must both reach 80% for the stop rule.

Method: the questions were written by a fresh subagent that had not read the knowledge base (`_review/k4-questions-run320.md`). The population (216 files) and the sample were checked by re-running `random.Random(320).sample`. The answering agent was a fresh `claude -p` process started in the knowledge-base directory, with the Read, Grep and Glob tools only (`--allowedTools Read,Grep,Glob`), and the questions in its prompt. Its prompt forbade `_review/` and any path outside the knowledge base, but the harness did not enforce that. The question file and the answer key stayed outside the knowledge base during answering. Grading read the code in `src/`.

Scoring rule: CORRECT and BOUNDARY_OK count as passes; PARTIAL and NOT_IN_KB count as failures. This is the rule of the run 319 record. Runs 285 to 292 and 318 used other rules, so the record is not consistent across those runs.

Chosen files: `src/mcp-reconcile.ts`, `src/package-info.ts`, `src/save-session.ts`, `src/coauthor-reconcile.ts`, `src/mcp-cmd.ts`, `src/pull.ts`, `src/hook-fast-path.ts`, `src/codebase-freshness.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 22_Module_Index_Root_B.md:89; 33_Module_Detail_Root_B.md:825; 02_Default_Resources_Design.md:81 | `packageRoot` is exported by `src/package-info.ts`; it resolves the real path and returns `<module dir>/..`. | `src/package-info.ts:38-49`: `realpathSync`, falling back to the module path; returns `path.join(moduleDir, '..')`. | CORRECT |
| 2 | 1 | 23_Module_Index_Root_C.md:46; 34_Module_Detail_Root_C.md:239-244; 39_Module_Detail_Session_Flow_Pkg.md:556-558, 581-585 | `saveSession` in `src/save-session.ts` writes a scrubbed monthly summary to the local log and pushes with `--push`. It also names `SyncManager.saveSession` at `src/session-flow/sync.ts:747`. | Export at `src/save-session.ts:55`. The local log is always written. The push runs only with `--push`, and only when the session is valuable or `--force` is set (`:106-107`). The KB states this gate at 34:244; the answer left it out. `sync.ts:747` is a `SyncManager` method (class at `:734`). | PARTIAL |
| 3 | 1 | 21_Module_Index_Root_A.md:49; 32_Module_Detail_Root_A.md:382-385, 391 | `reconcileCoAuthorForConfig` at `src/coauthor-reconcile.ts:535`, signature `(teamConfig, localConfig, state)`, idempotent; caller `src/pull.ts:5184-5186`. | Signature at `:535-539`. Caller at `src/pull.ts:5186`. | CORRECT |
| 4 | 1 | 21_Module_Index_Root_A.md:53; 20_CLI_Behaviour_Knowledge_and_Dashboard.md:238; 57_Deep_Branches_Round13.md:54 | `annotateCodebaseSourceFreshness` at `src/codebase-freshness.ts:342` marks sources current, stale, missing or unknown; recall calls it at `src/recall.ts:1507`; a failure marks sources unknown; nothing is written to disk. | Export at `:342`. Call at `src/recall.ts:1507`; the catch at `:1507-1512` sets `unknown`. Reads only. | CORRECT |
| 5 | 2 | 33_Module_Detail_Root_B.md:645-646 | `src/index.ts` calls `mcpInject` at lines 1223-1224; the function is in `src/mcp-cmd.ts`. | `src/index.ts:1223-1224`; definition at `src/mcp-cmd.ts:159`. No other production caller. | CORRECT |
| 6 | 2 | 33_Module_Detail_Root_B.md:312; 13_CLI_Core_Design.md:52; 10_Hooks_Design.md:14 | `src/bin.ts` imports `runHookFastPath` at line 3 and calls it at line 13, before the CLI bundle loads. | `src/bin.ts:3, 13, 20`. No other production caller. | CORRECT |
| 7 | 3 | 33_Module_Detail_Root_B.md:660; 15_Additional_Modules_Design.md:162-165 | Refuses a stdio command outside `allowedCommands` and a URL host outside `allowedHosts`. Says the KB does not give the return value for a server it lets through. | Refusal rules are correct (`src/mcp-reconcile.ts:294-306`). The return is `null` for a server it lets through (`:305`; JSDoc `:308`). An empty list refuses nothing (`:277`, `:298`). The KB had neither the return value nor the empty-list rule. Fixed in 33 (line 660). | PARTIAL |
| 8 | 4 | 33_Module_Detail_Root_B.md:304 | `HTTP_ENDPOINT_ENVS` in `src/hook-fast-path.ts:43`: `TEAMAI_HTTP_ENDPOINT`, `TEAMAI_ENDPOINT`, `TEAMAI_API_BASE_URL`. | Confirmed at `src/hook-fast-path.ts:43`. | CORRECT |
| 9 | 5 | 33_Module_Detail_Root_B.md:914; 37_Module_Detail_WikiEngine_Benchmark_CI.md:395 | The KB does not say what `teamDelivery` returns without a record. | `src/pull.ts:1400-1424`: with no record it returns `{ complete: false, key, gap: 'no_record' }`, with no `record` field. The KB had no body for it (33:914 listed it as not read). Fixed in 14 (Verdict bullet) and in the 33:914 list. | NOT_IN_KB |
| 10 | 5 | 21_Module_Index_Root_A.md:49; 32_Module_Detail_Root_A.md:387, 389 | The KB names `coAuthorLocalSettingsFiles` only in the module index and does not describe it. | `src/coauthor-reconcile.ts:501-527`: project scope only; a Claude `settings.local.json` whose `managed[file]` is `false` and which is not valid JSON gives `{ kind: 'unreadable', file }` (`readJsonObject` returns `invalid`, `src/utils/fs.ts:331-345`). Open since run 279. Fixed in 32 (Project settings files bullet). | NOT_IN_KB |
| 11 | 6 | 57_Deep_Branches_Round13.md:33-34 | The KB gives no timing; it describes only the per-source hashing. | No timing or benchmark in the code; the speed depends on the machine, the disk and the wiki size. | BOUNDARY_OK |
| 12 | 6 | 32_Module_Detail_Root_A.md:386; 15_Additional_Modules_Design.md:140 | The KB does not contain `writeCodexAtomic`, so it cannot establish the Windows and macOS permissions. The Windows `0o600` question stays open. | The function exists: `src/mcp-reconcile.ts:5035-5048` (mode `0o600`, chmod, no platform branch). The source alone cannot establish Windows behaviour, which is Node and OS behaviour. The answer's "the Codex write uses plain writeFile" refers to `src/coauthor-reconcile.ts:455`, a different path. The answer key's evidence "not in code" was wrong and is corrected here. KB gap fixed in 33 (writeCodexAtomic bullet). | BOUNDARY_OK |

```
CORRECT:        6 / 12   (Q1, Q3, Q4, Q5, Q6, Q8)
PARTIAL:        2 / 12   (Q2, Q7)
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q9, Q10)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (6 + 2) / 12 = 66.7%
```

Scoring sensitivity: if PARTIAL were counted as a pass, the score would be 10 / 12 (83.3%). That is not the rule in use. A PARTIAL answer missed part of the question.

Fixes made in this run:
- `14_Uncovered_Modules_Design.md`: new "Verdict" bullet for `teamDelivery` (complete result, and the gap codes in the order checked).
- `32_Module_Detail_Root_A.md`: new "Project settings files" bullet for `coAuthorLocalSettingsFiles`.
- `33_Module_Detail_Root_B.md`: `teamMcpRefusal` return value and empty-list rule; new `writeCodexAtomic` bullet; `teamDelivery` removed from the not-read list.

Recurring gaps: `coAuthorLocalSettingsFiles` was an open gap since run 279, and `teamMcpRefusal`'s return value was recorded as open in runs 227 and 266. Both are fixed now.

Not yet measured: these fixes. A new question set is needed to test them.

Link check (`validate_kb.py`): all links valid, 831 files checked, after the run 320 fixes. The overall score is 60/100 because the validator counts `_review/` process files. It does not measure document quality.

Stop rule: run 320 is 66.7%, below 80%, so there is no pair. Runs 321 and 322 must both reach 80%.
