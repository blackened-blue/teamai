# K4 end-to-end validation, run 328

Purpose: the second set after the run 327 fixes. Run 327 is 83.3%, but run 328 is 58.3%, so runs 327 and 328 are not a pair. The next pair candidates are runs 329 and 330.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run328.md`). The population (216 files) and the sample were checked with `random.Random(328).sample(files, 8)`; the same method reproduces the sample. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/`, so it did not see the question file or the answer key. Grading read the code in `src/` (and `packages/tool-core` where a constant lives) and the knowledge-base lines each answer cited.

Scoring rule: as in runs 325 to 327. CORRECT and BOUNDARY_OK count as passes; PARTIAL, NOT_IN_KB and INCORRECT count as failures. An answer is INCORRECT when it states something the code does not support, even when the wrong wording came from a knowledge-base line. A correct answer that leaves out secondary branches is not marked down. A line citation that names an import where the call is one line away, or a doc comment where the function starts one line later, is a nit.

Chosen files: `src/cli.ts`, `src/hook-handlers.ts`, `src/migrate.ts`, `src/namespaced-entries.ts`, `src/opencode-version.ts`, `src/score-drain.ts`, `src/team-scripts.ts`, `src/teamai-only-files.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | none; nearby only: 38_Module_Detail_Providers_Dashboard_Maintenance.md:1104 (`failurePaths`, a different function) | Says the KB has no `describeEntryFailure`; gives no description of it. | `describeEntryFailure` is `src/namespaced-entries.ts:714`. Its switch (`:717-741`) handles broken-file, duplicate, two-namespaces and namespaces-unresolved. | NOT_IN_KB |
| 2 | 1 | 23_Module_Index_Root_C.md:49; 34_Module_Detail_Root_C.md:270; 19_CLI_Behaviour_Workflows_and_Scoring.md:353 | `Drain` is in `src/score-drain.ts:551`; `Drain.run` drains each scope in order; the command exits 1 when `Drain.hasFailed` is true. | `score-drain.ts:551` exports `Drain`. `hasFailed` (`:473-475`) is read at `src/score-commands.ts:248`, which sets exit code 1. | CORRECT |
| 3 | 1 | 23_Module_Index_Root_C.md:78; 34_Module_Detail_Root_C.md:583-584 | `judgeTeamaiOnlyFiles` is in `src/teamai-only-files.ts:52`; returns nothing unless the scope is project; "combines the MCP and instruction-file judgements". | `teamai-only-files.ts` merges four judges (`:55-60`). A file is teamai-only only when every judge that names it says so (`:62-65`). Labels are `tracked`, `unknown`, `teamai-only`, `mixed` (`:68-73`). The answer names two of the four judges and omits the merge rule. Not wrong, but incomplete. | PARTIAL |
| 4 | 1 | 46_Deep_Branches_Round2.md:230-238; 10_Hooks_Design.md:193 | `filterHandlersForConfig` is in `src/hook-handlers.ts:1472-1485`; no config keeps handlers whose `requiresConfig` is not true; an `http` repo drops `gitOnly` handlers; otherwise it returns the whole registry. | `hook-handlers.ts:1472-1485` matches: null config drops `requiresConfig` handlers, HTTP drops `gitOnly`, otherwise the same registry. | CORRECT |
| 5 | 2 | 62_Deep_Branches_Round18.md:132; 60_Deep_Branches_Round16.md:56 | `src/index.ts` calls `maybeMigrate({ dryRun })` at lines 178 and 182. Says the KB did not trace whether `autoDetectInit` in `src/push.ts` reaches it. | `index.ts:178` (lazy import) and `:182` (call). `maybeMigrate` is defined at `migrate.ts:578`. Grep finds no other call in non-test `src/`, and no call in `src/push.ts`. The open point is answered by the code, so the nit is only that the answer leaves it open. | CORRECT (nit) |
| 6 | 2 | 23_Module_Index_Root_C.md:78 (name only) | Says the KB names no caller for `keptOutByMcpExclude`. | `keptOutByMcpExclude` is `teamai-only-files.ts:98`. The only other caller is `pull.ts:4570`, which passes the files it is checking for exits. | NOT_IN_KB |
| 7 | 3 | 33_Module_Detail_Root_B.md:317 | Says the KB does not use `activeScope`. While a project is active, `eligibleUpvotes` drops explicit `user` hits; an `unknown` doc is kept and credited. No literal return value. | `hook-handlers.ts:683-691`: when `activeScope !== 'project'` it returns a copy of all adopted ids; with project it filters out `recalledDocScopes[id] === 'user'` (`:688-690`). The answer gives the allowed-input outcome in words and says it is not a literal value. | CORRECT (nit: no literal return value; see judgment calls) |
| 8 | 4 | none | Says the KB does not contain `WEBHOOK_EVENT_BY_HOOK`. | Module-private Map at `hook-handlers.ts:1274-1278`: `sessionstart` to `session-start`; `stop` and `sessionend` to `session-stop`. Lookup at `:1338`. | NOT_IN_KB |
| 9 | 5 | 34_Module_Detail_Root_C.md:574 | `runTeamScript` returns status `absent`, not an error, for a declared script whose file is missing (`team-scripts.ts:219-223` in `resolveScript`, `:119` in `runTeamScript`). | `resolveScript` (`team-scripts.ts:209-224`) returns `'absent'` when `fs.existsSync` is false (`:219-223`). `runTeamScript` passes that on as the absent status (`:119`). | CORRECT |
| 10 | 5 | none | Says the KB does not contain `keepScopedEntry` and it did not infer an answer. | `keepScopedEntry` is `namespaced-entries.ts:574`. The unknown-key branch (`:587-597`) returns `false`, so the entry is not delivered, and pushes an `unknown-key` notice naming each key. The caller passes `read.unknownKeys` (`:397`, call at `:399`). | NOT_IN_KB |
| 11 | 6 | 33_Module_Detail_Root_B.md:725, :727 | No duration or size limit in the KB. Describes the steps: dry run returns `dry-run`; a real run takes the sync and queue locks, returns `busy` if either is held, copies to staging, verifies, renames onto the partition, retires the legacy directory. | `migrate.ts:391-394` awaits `copyRegularTree` with no time limit; `:518-527` as cited. Dry run `:435`; busy `:443` and `:456`; rename `:544`. The answer declines the duration, which is the right boundary. | BOUNDARY_OK |
| 12 | 6 | 33_Module_Detail_Root_B.md:815-816; 22_Module_Index_Root_B.md:87; 42_Module_Detail_Tool_Packages.md:398 | Declines to say 1 or 2 for a member's machine; depends on the installed binary. Falls back to 2 (`ASSUMED_OPENCODE_MAJOR`) when the binary prints nothing or exits non-zero. | `src/opencode-version.ts:16-25` (probe, then `opencodeMajorOf`). `packages/tool-core/src/launch.ts:29` sets `ASSUMED_OPENCODE_MAJOR = 2`; `:33-38` falls back to it when the printed text holds no version number. The fallback claim is supported. | BOUNDARY_OK |

```
CORRECT:        5 / 12   (Q2, Q4, Q5, Q7, Q9)
PARTIAL:        1 / 12   (Q3)
INCORRECT:      0 / 12
NOT_IN_KB:      4 / 12   (Q1, Q6, Q8, Q10)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (5 + 2) / 12 = 58.3%
```

Scoring sensitivity: two judgment calls, and neither reaches 80%.
- Q7 is CORRECT. The answer gives the allowed-input outcome in words but no literal return value. Read as PARTIAL, the figure is 50.0%.
- Q3 is PARTIAL. The answer is not wrong; it names two of the four judges and omits the merge rule. Read as CORRECT, the figure is 66.7%.
- Four NOT_IN_KB answers cap this run at 8 / 12 = 66.7%, so run 328 is below 80% under any reading.

Fixes made in this run (after grading; the run 328 answers were not re-run):
- `33_Module_Detail_Root_B.md:317`: `eligibleUpvotes` returns a copy of all adopted ids unless `activeScope` is `project`; with `project` it removes `user` scopes (`src/hook-handlers.ts:683`, `:688-690`) (fix for Q7).
- `34_Module_Detail_Root_C.md:583`: `judgeTeamaiOnlyFiles` merges four judges (`src/teamai-only-files.ts:55-60`), the merge rule (`:62-65`) and the labels (`:68-73`) (fix for Q3).
- `33_Module_Detail_Root_B.md`, after the hook-handlers Callers bullet: `WEBHOOK_EVENT_BY_HOOK` (`src/hook-handlers.ts:1274-1278`; lookup `:1338`) (fix for Q8).
- `34_Module_Detail_Root_C.md`, before the teamai-only Callers bullet: `keptOutByMcpExclude` (`src/teamai-only-files.ts:98`; only caller `src/pull.ts:4570`) (fix for Q6).
- `33_Module_Detail_Root_B.md`, namespaced-entries section: `describeEntryFailure` (`src/namespaced-entries.ts:714`, switch `:717-741`) and `keepScopedEntry` (`:574`, unknown-key notice `:587-597`, call `:399`) (fixes for Q1 and Q10). The switch citation in the new bullet reads `:716-741`; correcting it to `:717-741` is a pending one-line nit fix, made after run 329 is answered.

Not yet measured: these fixes. Run 329 is the next set.

Link check (`validate_kb.py`): "All links valid (848 files checked)" after the run 328 fixes.

Stop rule: run 328 is 58.3%, below 80%. Run 327 (83.3%) came before it, so there is no pair. Runs 329 and 330 form the next pair if both are at or above 80%.
