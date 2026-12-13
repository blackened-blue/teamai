# K4 end-to-end validation, run 341

Purpose: a fresh set after the run 340 fixes. Run 341 is 66.7% on the strict grade, below 80%, so there is no pair. Runs 328 to 341 are all below 80%. The next pair candidates are runs 342 and 343.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run341.md`). The population (216 files) and the sample were checked with `random.Random(341).sample(files, 8)`, which matches the file list in the writer prompt. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/` and was taken at the start of the run. Grading read the code in `src/` and the knowledge-base lines each answer cited.

Scoring rule: as in runs 325 to 340. CORRECT and BOUNDARY_OK count as passes; PARTIAL, NOT_IN_KB and INCORRECT count as failures. An answer is INCORRECT when it states something the code does not support, including a false claim taken from a wrong knowledge-base line. A correct answer that leaves out secondary branches or a secondary detail is not marked down. A question with two cases is PARTIAL when the answer settles one case and says the knowledge base is silent on the other.

Chosen files: `src/recall-quality.ts`, `src/graph-aggregate.ts`, `src/rebuild-wiki-index.ts`, `src/copilot-hook-claim.ts`, `src/cache-cmd.ts`, `src/bridged-team-hooks.ts`, `src/read-gates.ts`, `src/env-reserved.ts`. All eight produced questions.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 23_Module_Index_Root_C.md:34; 34_Module_Detail_Root_C.md:109, :133 | `recordRecallQuality` records the hit count and top score per session, read back for the Stop hook. The KB says it swallows errors and is skipped when `TEAMAI_RECALL_DISABLED=1` or `--dry-run` is set. | `recall-quality.ts:114-144` (the body is in a try from 115, the catch is at 141-143). Its reader is called from `contribute-check.ts:438`, the Stop-hook check. The env and dry-run check is in the caller at `recall.ts:1533-1535`, and the answer repeats the KB's wording on it. | CORRECT |
| 2 | 1 | 22_Module_Index_Root_B.md:35; 33_Module_Detail_Root_B.md:228, :234 | `scopeGlobalGraph` removes withheld codebases' nodes and edges. It returns null when there is no global graph or ownership is not confirmed. It throws on a per-repo validation failure or a withheld codebase with zero nodes and zero edges. | The null cases are right: `graph-aggregate.ts:206`, `:352-354`, and the doc comment at 190-192. The throws are wrong. Both raise inside the per-repo `try` (`:285-344`) and are caught at `:344`, so the function returns null and does not throw. The answer repeated KB line 234, which was wrong. | INCORRECT |
| 3 | 1 | 23_Module_Index_Root_C.md:30; 34_Module_Detail_Root_C.md:57, :59-61 | `rebuildWikiIndex` reads the overview, manifest and domains files and the graph counts. It overwrites `router.md` and `index.md`, creates `hot.md` only when it is absent, and returns without writing when `evidence/code` is missing. | `rebuild-wiki-index.ts:34` (export), `:37` (early return), `:201` (router.md), `:250` (index.md), `:252-254` (hot.md), `:152-160` (graph counts). The answer's list of reads is shorter than the code's, but it claims nothing false. | CORRECT |
| 4 | 1 | 21_Module_Index_Root_A.md:65; 32_Module_Detail_Root_A.md:633-641; 10_Hooks_Design.md:63 | `claimCopilotHookEvent` lets the first copy of a built-in Copilot hook run each event. It claims an exclusive file keyed by a SHA-256 of the session, event, matcher and payload, and returns false when the claim exists. Caller: `hook-dispatch-cli.ts:616`. | `copilot-hook-claim.ts:60` (export), `:66` (key), `:68-75` (`wx` write; EEXIST returns false). The only non-test caller is `hook-dispatch-cli.ts:616`. | CORRECT |
| 5 | 2 | 32_Module_Detail_Root_A.md:328, :334-335; 20_CLI_Behaviour_Knowledge_and_Dashboard.md:398 | `src/index.ts`, lines 1704-1705: the `--cache-status` and `--cache-gc` dispatch. | `index.ts:1703` (condition), `:1704` (dynamic import), `:1705` (call). Grep finds no other non-test caller. | CORRECT |
| 6 | 2 | 34_Module_Detail_Root_C.md:43 | Only `src/doctor-delivery.ts`. `readGateChecks` calls `readGateVerdict` at lines 256-258, and the import is at line 32. | `doctor-delivery.ts:32` (import), `:258` (call). Grep finds no other caller in `src/`. | CORRECT |
| 7 | 3 | 15_Additional_Modules_Design.md:123; 32_Module_Detail_Root_A.md:1024-1025 | The KB does not list every reserved key; it gives examples (`BASH_ENV`, `ENV`, `ZDOTDIR`, `HOME`, `PWD`, `PROMPT_COMMAND`, `IFS`, `UID`, the zsh arrays). The check is case-insensitive, with the `__TEAMAI_` prefix and env.sh markers. The KB is silent on `API_URL`. | `env-reserved.ts:17-23` (the full list) and `:25-31` (the check). `API_URL` returns false: it is not on the list, has no prefix, and does not match the marker regex (`env-sh-exports.ts:43`). The answer's examples are real, but the full list is missing and the `API_URL` case is not answered. | PARTIAL |
| 8 | 4 | 32_Module_Detail_Root_A.md:257 | The KB has no `BRIDGES` definition (an exact-name search finds none). The closest item is `BRIDGED_TEAM_HOOK_EVENTS`. | `bridged-team-hooks.ts:42` (non-exported `BRIDGES`), `:27-39` (the `Bridge` and reply types), `:78` (`dsh-hooks` is null). The KB had no `BRIDGES` entry, and the answer says so. | NOT_IN_KB |
| 9 | 5 | 34_Module_Detail_Root_C.md:105, :109 | With no cache, `readCache` returns null for a missing file, so `readRecallQuality` returns null. A cache with zero hits and zero misses also returns null (KB line 109). | `recall-quality.ts:151-156`: a null `readCache` result returns null (`:152-154`), and both counts at zero return null (`:156`). Both results are right. The no-cache result is inferred from the read path, and the answer says so. | CORRECT |
| 10 | 5 | 21_Module_Index_Root_A.md:36; 32_Module_Detail_Root_A.md:261, :264 | The KB does not document what `bridgedTeamHookEvents` returns or logs. For an invalid file it documents only the `readTeamHooks` status `invalid`. | `bridged-team-hooks.ts:140-148`: an invalid file gives an empty Map and a `log.warn`; a missing file gives an empty Map silently (`:120`). The answer's statement that the KB is silent is accurate. | NOT_IN_KB |
| 11 | 6 | 33_Module_Detail_Root_B.md:235 | The KB gives no timing for `aggregateGlobalGraph`. It describes the behaviour only. | No timing in the code. `graph-aggregate.ts:14-16` says each call rescans every per-repo graph (O(n)), with no measured time. | BOUNDARY_OK |
| 12 | 6 | 32_Module_Detail_Root_A.md:637-638 | The KB does not say whether Copilot CLI gives every hook of an event the same timestamp, and it has no note on Copilot versions. | `copilot-hook-claim.ts:7-11`: the same-timestamp behaviour was read from Copilot CLI 0.0.411. The code cannot settle other versions, and the answer claims nothing the code does not support. | BOUNDARY_OK |

```
CORRECT:        6 / 12   (Q1, Q3, Q4, Q5, Q6, Q9)
PARTIAL:        1 / 12   (Q7)
INCORRECT:      1 / 12   (Q2)
NOT_IN_KB:      2 / 12   (Q8, Q10)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (6 + 2) / 12 = 66.7%
```

Sensitivity: Q7 is a judgment call. The examples are real knowledge-base facts, but the answer does not give the full reserved set, and it says the knowledge base is silent on `API_URL`. Read leniently (the examples and the check rules are enough), it is CORRECT and the score is 75.0%. Q9 is also a judgment call. The no-cache result is not stated for `readRecallQuality` itself; it follows from the module's read path through `readCache` (KB line 105), and the answer says so. Read strictly (the knowledge base must state it for `readRecallQuality`), it is PARTIAL and the score is 58.3%. Q1 is counted correct: the skip is coded in the caller (`recall.ts:1533-1535`), and the answer's "skipped" describes a call that the caller does not make in those cases.

Finding: four answers failed. Q2 is the one wrong claim: `33_Module_Detail_Root_B.md:234` said `scopeGlobalGraph` throws for a per-repo graph that fails validation, and for a withheld codebase with zero nodes and zero edges. Both raise inside a per-repo `try` (`src/graph-aggregate.ts:285-344`) and are caught, so the function returns null. The answer repeated the line. Q7 gave real examples but not the full reserved list, and did not answer the `API_URL` case that the code settles. Q8 and Q10 asked about names the knowledge base did not record (`BRIDGES`, and what `bridgedTeamHookEvents` returns and logs).

Writer key: no errors found on re-reading (see `_review/k4-questions-run341.md`).

Fixes made in this run (after grading; not yet measured):
- `33_Module_Detail_Root_B.md`, graph-aggregate: `scopeGlobalGraph` does not throw for either case; both are caught inside the per-repo `try`, and the function returns null (Q2).
- `32_Module_Detail_Root_A.md` and `15_Additional_Modules_Design.md`, env-reserved: the full reserved list and the `API_URL` result (Q7).
- `32_Module_Detail_Root_A.md`, bridged-team-hooks: the `BRIDGES` map (Q8), the `BridgeReply` type (a name), and the `bridgedTeamHookEvents` return and log (Q10).
- `34_Module_Detail_Root_C.md`, recall-quality: `readRecallQuality` returns null when `readCache` does, stated directly (Q9).
- `34_Module_Detail_Root_C.md`, rebuild-wiki-index: the `index.md` facts read and the `dependency-paths.md` call-chain read (a gap the writer key found).
- `32_Module_Detail_Root_A.md`, copilot-hook-claim: the payload timestamp note with its Copilot CLI 0.0.411 source (Q12 boundary); cache-cmd: `CacheCmdOptions` named.

Name coverage: the eight files have 24 exports. Before this round 2 had no knowledge-base mention (`CacheCmdOptions`, `BridgeReply`); after the fixes all 24 are named (grep check, 0 unnamed).

Link check (`validate_kb.py`): All links valid (874 files checked, before these two record files were written) after the run 341 fixes. The overall score of 60/100 is unchanged; it comes from search-anchor and README index coverage, which this round did not touch.

Stop rule: run 341 is 66.7% (75.0% if Q7 is read leniently; 58.3% if Q9 is read strictly), below 80%, so there is no pair. Runs 328 to 341 are all below 80%. The next pair candidates are runs 342 and 343. Run 342 started after these fixes (its pipeline copied the knowledge base after them) and is recorded when it finishes.
