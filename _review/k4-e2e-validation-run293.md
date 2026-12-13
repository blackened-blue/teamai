# K4 end-to-end validation, run 293

Purpose: the first of two rounds after run 292 (66.7%). Runs 292 and 293 are not a pair, because both are below 80%. Run 293 cannot start a pair, so the next pair candidate is runs 294 and 295.

Method: the candidate files were chosen with `random.Random(293).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, in `_review/k4-questions-run293.md`. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory and told to read only that directory. The grading was done by reading the code in `src/`.

Independence caveat: the answering agent's first grep matched lines from `_review/k4-questions-*` and `_review/k4-e2e-validation-*`. The agent says it used none of them as a source. The result is not fully independent of the question file for that reason.

Chosen files: `src/namespace-resolver.ts`, `src/models-cmd.ts`, `src/codebase.ts`, `src/dry-run-guard.ts`, `src/opencode-version.ts`, `src/pid-monitor.ts`, `src/launch-registry.ts`, `src/codebase-wiki-lint.ts`. Files with questions: `namespace-resolver.ts` (rows 1, 2, 5), `codebase.ts` (row 3), `pid-monitor.ts` (rows 4, 10), `launch-registry.ts` (rows 6, 8), `dry-run-guard.ts` (row 7), `opencode-version.ts` (row 9), `models-cmd.ts` (row 11), and row 12 is a boundary question about `walkToNonShell` in `pid-monitor.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 33_Module_Detail_Root_B.md:738 | `isActiveNamespace` matches by exact spelling only. | Exact match first, then a case-folded match (`src/namespace-resolver.ts:33-40`). The KB was wrong and is fixed in 33. | INCORRECT (KB defect) |
| 2 | 1 | 33_Module_Detail_Root_B.md:736 | `resolveRootOverrides` returns the root item each owned namespaced item replaces (`:229-245`). | Matches the code. | CORRECT |
| 3 | 1 | 32_Module_Detail_Root_A.md:462 | `gatherRepoContext` gathers recent commits, file tree, package deps, entry commands and doc summaries under caps. | Matches `src/codebase.ts:18-28, 33-136`. | CORRECT |
| 4 | 1 | 33_Module_Detail_Root_B.md:818-825 | The KB does not say what `parseProcessTable` parses. | The KB says where the table comes from (`ps` or `Get-CimInstance`), but not the row format (`pid ppid comm`, `src/pid-monitor.ts:40-46`). | PARTIAL |
| 5 | 2 | 33_Module_Detail_Root_B.md:740 | Only `namespaced-entries.ts` calls it. | Seven modules call it (`namespaced-entries.ts`, `resources/resolver.ts`, `benchmark/suite-cache.ts`, `resources/desired.ts`, `resources/agents.ts`, `models/aliases.ts`, `scorers/cache.ts`). The KB was incomplete and is fixed in 33. | INCORRECT (KB defect) |
| 6 | 2 | 33_Module_Detail_Root_B.md:558 | `codex-trust.ts` and `session-flow/adapters/index.ts` call `executablesOf`. | Matches `src/codex-trust.ts:115, 117` and `src/session-flow/adapters/index.ts:15, 37, 120`. | CORRECT |
| 7 | 3 | 32_Module_Detail_Root_A.md:854 | No refusal for listed commands; special cases are refused first. | Matches `src/dry-run-guard.ts:197-219`: `DRY_RUN_PREVIEW.has(path)` returns no refusal. | CORRECT |
| 8 | 4 | 33_Module_Detail_Root_B.md:554, :557 | The adapters are in the table at `src/launch-registry.ts:13`, read by `launchAdapterOf`. | Matches `src/launch-registry.ts:13-28, 54-56`. | CORRECT |
| 9 | 5 | 33_Module_Detail_Root_B.md:788 | Returns V2 when the binary prints nothing or exits non-zero; a binary that does not start is not described. | Code (`src/opencode-version.ts:3-9`) also covers absence and a 5 s timeout. The KB omits both. | PARTIAL |
| 10 | 5 | 22_Module_Index_Root_B.md:92 | The KB does not describe the return value. | Code returns `undefined` when the parent is unreadable or not positive (`src/pid-monitor.ts:137-165`). The KB was missing it and is fixed in 33. | NOT_IN_KB |
| 11 | 6 | README.md:93-94 | Cannot be answered from the KB; no performance figures. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | README.md:93 | Cannot be answered from the KB; no runtime verification on IDE or Windows. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        5 / 12   (Q2, Q3, Q6, Q7, Q8)
PARTIAL:        2 / 12   (Q4, Q9)
INCORRECT:      2 / 12   (Q1, Q5; both KB defects, fixed)
NOT_IN_KB:      1 / 12   (Q10; KB gap, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (5 + 2) / 12 = 58.3%
```

Fixes made in this run: `33_Module_Detail_Root_B.md` (isActiveNamespace matching, the full caller list of resolveNamespacedItems, and getParentPid's return value).
