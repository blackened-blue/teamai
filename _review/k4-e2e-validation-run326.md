# K4 end-to-end validation, run 326

Purpose: the pair check for run 325 (83.3%). Run 326 is 50.0%, below 80%, so runs 325 and 326 are not a pair.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run326.md`). The population (216 files) and the sample were re-checked with `random.Random(326).sample(files, 8)`; seeds 325 and 326 reproduce the chosen files of their runs. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/`, so it did not see the question file or the answer key. Grading read the code in `src/` and the knowledge-base lines each answer cited.

Scoring rule: as in run 325. CORRECT and BOUNDARY_OK count as passes; PARTIAL, NOT_IN_KB and INCORRECT count as failures. An answer is INCORRECT when it states something the code does not support, even when the wrong wording came from a knowledge-base line. A correct answer that leaves out secondary branches is not marked down. A line citation that names an import where the call is one line away is a nit.

Chosen files: `src/builtin-agents.ts`, `src/cli-skill-names.ts`, `src/codebase-freshness.ts`, `src/hook-command.ts`, `src/known-agents.ts`, `src/migrate.ts`, `src/mr-hint.ts`, `src/version.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 21_Module_Index_Root_A.md:37; 02_Default_Resources_Design.md:136; 32_Module_Detail_Root_A.md:246 | Exported by `src/builtin-agents.ts`. Renders one tool's agent file from `(stem, tool, scope)`; returns `undefined` before reading any file when the stem is not in `BUILTIN_AGENT_NAMES`. | `builtin-agents.ts:160` is the export and `:161` returns `undefined` for a stem outside the set, before any read (`:166`). An unreadable bundled file also gives `undefined` (`:168`), and an unparseable shipped file throws (`:173`). The answer omits those two branches, which are secondary. KB 32:246 matches. | CORRECT |
| 2 | 1 | 33_Module_Detail_Root_B.md:548, :554 | Seeds each enabled agent's tool folder; for non-self project scope also seeds the HOME hook root; never seeds an explicitly disabled agent. Says the KB does not mark it exported. | `known-agents.ts:187` is the export. But `:217` (`if (!selfMode && !isCustom) continue;`) skips built-in tools outside self mode and seeds only custom agents, so "each enabled agent's tool folder" is false for non-self mode. KB 33:554 said the same, so the KB line was wrong. The HOME hook root (`:191-206`) and the disabled filter (`:209-210`) are right. | INCORRECT |
| 3 | 1 | 21_Module_Index_Root_A.md:46; 32_Module_Detail_Root_A.md:355-357 | Exported by `src/cli-skill-names.ts`; membership test over both sets; push, pull cleanup and uninstall use it; recorded caller `src/push.ts:2390`. | `cli-skill-names.ts:36-37` is the membership test. `push.ts:2390` is the guard. Other callers exist (`uninstall.ts:1222, :2177, :3186`; `resources/skills.ts:1168, :1611`; `agent-skills.ts:112`), so "push, pull cleanup and uninstall" is accurate. The KB lists only push. | CORRECT |
| 4 | 1 | 21_Module_Index_Root_A.md:53; 32_Module_Detail_Root_A.md:446, :450; 20_CLI_Behaviour_Knowledge_and_Dashboard.md:238; 57_Deep_Branches_Round13.md:30 | Exported by `src/codebase-freshness.ts` (342 to 393); a read-only check of each page's sources against a local git checkout; called from `src/recall.ts:1507` after the `--check` early return; a failure there marks the sources `unknown`. | `codebase-freshness.ts:342` is the export and `:393` closes it. The module has no write call. The checkout comparison is at `:373` and `:390`. The call is `recall.ts:1507`, and its `.catch` marks each visible source `unknown`. The answer omits the unresolved-wiki-root branch (`:351-368`), which is secondary. | CORRECT |
| 5 | 2 | 62_Deep_Branches_Round18.md:128, :132; 60_Deep_Branches_Round16.md:56 | Only `src/index.ts` calls it, at 178 and 182, in the migration hook; the hook runs for `init`, `pull` and `push`; notes that `autoDetectInit` was not traced. | The only caller outside `migrate.ts` is `index.ts`. `:178` is the dynamic import and `:182` the call (nit). `MIGRATION_TRIGGER_COMMANDS` is `init, pull, push` (`index.ts:25`), and `triggersMigration` also includes `queuesLearnings` (`:35`, `:58-59`: `contribute` and `import`). The answer omits those, which is secondary. | CORRECT |
| 6 | 2 | 33_Module_Detail_Root_B.md:748; 18_CLI_Behaviour_Machine_and_Hooks.md:659, :661-662 | The KB names no caller outside `mr-hint.ts`. The `prompt-submit` registry lists an `mr-hint-pending` handler, but the handler bodies were not opened, so it is not confirmed as the caller. | The caller is `hook-handlers.ts:1048-1056` (`mrHintPendingHandler`): the import is at `:1053` and the call, with the session id from stdin, at `:1055`. The KB did not name it, so the answer is honest and the question is answerable only from the code. | NOT_IN_KB |
| 7 | 3 | 33_Module_Detail_Root_B.md:750; 22_Module_Index_Root_B.md:80 | Refuses any remote it does not recognise and returns null for it (`mr-hint.ts:163-165`). Says the KB does not state the return for a recognised remote. | The four patterns are at `mr-hint.ts:169, :176, :183, :190`. They return `{ provider: 'tgit' \| 'github', owner, repo }` at `:172, :179, :186, :193`, and null at `:196`. The answer gives the null case only. | PARTIAL |
| 8 | 4 | 32_Module_Detail_Root_A.md:246; 02_Default_Resources_Design.md:55 | The KB does not define `BUILTIN_AGENT_NAMES`; its only mention is the membership check in `shippedAgentRender`. | `builtin-agents.ts:42` is `RECALL_AGENT = 'teamai-recall'`; `:49` is `new Set<string>([RECALL_AGENT])`, with its doc comment at `:44-48`. The KB had no definition, so the answer is honest. | NOT_IN_KB |
| 9 | 5 | 40_Module_Detail_Scorers_Resources_Utils.md:966, :1475; 37_Module_Detail_WikiEngine_Benchmark_CI.md:417 | No `loadCache` in the KB; `loadCacheIndex` and `loadCachedSuite` are different functions; the answer does not state the missing-file return. | `loadCache` is at `mr-hint.ts:103`. A missing or malformed file returns `{ hintedMrIds: [], updatedAt: now }` (`:114-116`), and a file older than `CACHE_TTL_MS` (30 days, `:40`) returns the same empty cache (`:109-111`). The KB stated only the 30-day rule (33:752). | NOT_IN_KB |
| 10 | 5 | 62_Deep_Branches_Round18.md:154-155 | Says `retireLegacy` refuses when the directory holds self-mode team knowledge; says the KB does not say whether the refusal is a return or a thrown error; marks the claim "Not verified". | `migrate.ts:790` is `retireLegacy`. It throws an `Error` at `:791-798` when `holdsSelfKnowledge` finds self-mode team knowledge, so the rename at `:809` never runs. The answer states the refusal but not the throw or the missing rename. | PARTIAL |
| 11 | 6 | 33_Module_Detail_Root_B.md:276-277 | No duration in the KB. On timeout the run is marked timed out; on Windows `taskkill.exe /pid <pid> /T /F` runs and the run waits for it before returning; no time limit is recorded, so the gap cannot be given in milliseconds. | `hook-command.ts:63` marks the timeout; `:69` spawns taskkill; the run finishes on its `error` (`:74`) or `close` (`:75`) event, and no timer bounds that wait. The answer's claims are right and its refusal to give a number is the correct boundary. | BOUNDARY_OK |
| 12 | 6 | none | The KB has no entry for `listGitHubMergedMRsViaREST` and no cap or pagination limit, so the count cannot be derived from it. | The function (`mr-hint.ts:301`) makes one request with `per_page=${limit}` (`:310`), and `limit` is `max_mrs` (`:530`). The page-size cap and rate limit are outside the code, so the count is not settled. The answer declines from the KB alone, which is the correct behaviour for a KB-only answer. | BOUNDARY_OK |

```
CORRECT:        4 / 12   (Q1, Q3, Q4, Q5)
PARTIAL:        2 / 12   (Q7, Q10)
INCORRECT:      1 / 12   (Q2)
NOT_IN_KB:      3 / 12   (Q6, Q8, Q9)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (4 + 2) / 12 = 50.0%
```

Scoring sensitivity: three judgment calls.
- Q2 is INCORRECT: the answer says every enabled agent's folder is seeded, and the code skips built-in tools outside self mode. Read as PARTIAL, the figure is still 50.0%, because both count as failures.
- Q1 is CORRECT, though it omits the unreadable-file and unparseable-file branches. Read as PARTIAL, the figure is 41.7%.
- Q12 is BOUNDARY_OK: the answer declines from the knowledge base alone, and the key says the code does not settle the count either. Read as NOT_IN_KB, the figure is 41.7%.

Fixes made in this run (after grading; the run 326 answers were not re-run):
- `33_Module_Detail_Root_B.md:554`: names the self-mode skip (`known-agents.ts:217`), the disabled filter (`:209-210`) and the return (`:232`) (fix for Q2).
- `33_Module_Detail_Root_B.md:748`: names the only caller, `hook-handlers.ts:1053` and `:1055` (fix for Q6).
- `33_Module_Detail_Root_B.md:750`: gives the recognised-remote return shapes (`mr-hint.ts:172, :179, :186, :193`) and null (`:196`) (fix for Q7).
- `33_Module_Detail_Root_B.md:752`: names `loadCache` (`:103`) and its missing-file return (`:114-116`) (fix for Q9).
- `33_Module_Detail_Root_B.md`, mr-hint section: a new `listGitHubMergedMRsViaREST` bullet (one request, `per_page=limit`, `max_mrs`) (boundary answer improved for Q12).
- `32_Module_Detail_Root_A.md:249`: a `BUILTIN_AGENT_NAMES` bullet (`builtin-agents.ts:49`, doc comment `:44-48`) (fix for Q8).
- `62_Deep_Branches_Round18.md:154-155`: `retireLegacy` throws (`migrate.ts:791-798`), moved out of the "Not verified" list (fix for Q10).

Not yet measured: these fixes. Run 327 is the next set.

Link check (`validate_kb.py`): "All links valid (844 files checked)" after the run 326 fixes.

Stop rule: run 326 is 50.0%, below 80%. Runs 325 and 326 are not a pair. The next pair candidates are runs 327 and 328: both must be at or above 80%.
