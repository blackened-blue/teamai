# K4 end-to-end validation, run 364 (2026-12-12)

**Result: 50.0% strict (6 of 12: CORRECT 5, BOUNDARY_OK 1). Sensitivity: 66.7% if Q4 and Q9 both count as correct.**

## Set

- Sample: `random.Random(364)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `types.ts`, `agent-observation.ts`, `code-knowledge-recall.ts`, `opencode-hooks.ts`, `agent-version.ts`, `autocompact-reconcile.ts`, `default-driver.ts`, `hooks.ts`. The seed reproduces the list in the writer prompt, in order.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 363 template with only the rule-1 file list changed (`diff`: line 4 only). Exit 0, no stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/` (95 `.md` files), limited to Read, Grep and Glob. The copy was taken after the run 363 fixes.
- Pipeline: started 13:21:53, done 13:24:37 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`; `writer.err` and `answers.err` are empty.
- Grading: against the code, with the cited KB lines checked. The writer key was not used as the reference.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `settleObservation` (`agent-observation.ts:246`) | CORRECT | Exported. Returns `undefined` when the report has no agent or its tool is not label-shaped (`:253`). Model and effort are kept only in name shapes; `team` and `project` only with a COMMIT revision (`:255-263`). Stamps the teamai version and the driver kind, and adds a fingerprint when one is made (`:288`, `:292-294`). Omitted: the version is kept only when the reported tool matches (`:264`), and `applied` only when the step has a definition (`:270-274`). |
| 2 | `extractSourceDescriptions` (`code-knowledge-recall.ts:455`) | NOT_IN_KB | Exported. The answer gave the signature and said the KB gives no behaviour. The code matches the full source path, then a `` `file: `` line with the basename, then the basename (`:464-487`). `desc` is the first non-blank line after the nearest `### ` heading, cut to 40 characters; `{ path }` alone otherwise (`:489-519`). Fixed in `32_`. |
| 3 | `injectOpencodeHooks` (`opencode-hooks.ts:480`) | CORRECT | Exported. Warns and returns when the CLI entry does not resolve (`:483-487`), and writes only when the content changed (`:491`). The plugin forwards OpenCode events to `teamai hook-dispatch` (`:72-73`). The one caller, `hooks.ts:3868`, passes `'user'`. |
| 4 | `reconcileAutoCompactForConfig` (`autocompact-reconcile.ts:537`) | PARTIAL | Exported. The per-tool files (`FILE_OF`, `:56`) and the record path (`:100`) are right, and it reconciles and keeps a record. Omitted: the per-target rules (unreadable skipped, `:551-553`; a member-set value left alone, `:557`; removal; `already applied`) and the return value `{ changes, managed }`. Fixed in `32_`. |
| 5 | callers of `getAgentVersion` (`agent-version.ts:63`) | PARTIAL | Named 3 of the 6 callers outside the file. Missed `doctor-delivery.ts:3035`, `local-agent.ts:3386` and `builtin-hooks.ts:578`. The KB caller list (32_:161) had two. Fixed in `32_`. |
| 6 | callers of `resolveAutoCompactTokens` (`types.ts:397`) | NOT_IN_KB | The name is not in the KB. Callers: `autocompact-reconcile.ts:544` and `member-settings-report.ts:431`. Fixed in `32_`. |
| 7 | `parseInstallScope` (`types.ts:99`) | CORRECT | Accepts `user`, `workspace` and `project` (`:95`). Any other value throws `Invalid scope "<value>"…` (`:102`). `'workspace'` returns `project` (`:96`). The answer attributed the refusal to the schema; the Error is thrown by `parseInstallScope` at `:102`. That is a minor mis-attribution. |
| 8 | `VERSION_CACHE` (`agent-version.ts:17`) | CORRECT | A non-exported `Map` keyed by agent type. A failed probe caches `''` (`:77`). `clearVersionCache` empties it (`:84-86`). The KB described the same Map (`32_:156`) without the constant's name; the name is added there. |
| 9 | `loadAutoCompactRecord` on a non-ok read (`autocompact-reconcile.ts:103`) | PARTIAL | Any non-ok read returns `{}` (`:106`): a missing file, or JSON that does not parse or is not an object (`src/utils/fs.ts:331-345`). Non-string values are dropped (`:108-112`). The answer named missing and non-object, left out unparseable JSON, and did not generalise to the other non-ok outcomes. Fixed in `32_:210`. |
| 10 | `parseRows` (`autocompact-reconcile.ts:338`) | NOT_IN_KB | Not exported, and not named in the KB. A `null` source gives `[]` (`:339`); a YAML parse error gives `null` (`:342`). Fixed in `32_`. |
| 11 | `observeLaunch` with a slow version probe (`agent-observation.ts:152`) | CORRECT | Type 6. `probeBinary` caps the probe at 5 s (`packages/shared/src/exec.ts:108`) and returns `''` on a timeout, which `getAgentVersion` caches (`agent-version.ts:77`). The answer gave the ~5 s version bound and said the total depends on `observeCheckout`, which these lines do not bound. |
| 12 | `queryCodeKnowledge` at `lookup` on 20,000 pages (`code-knowledge-recall.ts:637`) | BOUNDARY_OK | Type 6. The code gives no seconds, and the answer gives none. The 20,000 figure is the `lookup` token budget (`:685`, `:708`), which caps the output size. It does not bound the work: every page under `evidence/code` is loaded (`:643`) and scored (`:671-681`). |

Totals: CORRECT 5 (Q1, Q3, Q7, Q8, Q11); BOUNDARY_OK 1 (Q12); PARTIAL 3 (Q4, Q5, Q9); NOT_IN_KB 3 (Q2, Q6, Q10); INCORRECT 0. Strict pass is 6 of 12, 50.0%.

## Judgement calls

- Q1 is CORRECT although it omits the version gate and the `applied` rule. Those are secondary conditions; the output is right.
- Q4 is PARTIAL, not NOT_IN_KB: the answer gave the function's purpose and the per-tool files, but not its per-target rules or return value. 66.7% if read leniently.
- Q7 is CORRECT: the refusal set and the `'workspace'` result are right. The attribution to the schema is loose.
- Q8 is CORRECT: the answer located the Map through the KB, which describes it without naming the constant.
- Q9 is PARTIAL: the answer did not say that every non-ok read returns `{}`, and it left out unparseable JSON. 66.7% if read leniently.
- Q11 is CORRECT: the code bounds the version side at 5 s, and the answer gave that bound without claiming the total.
- Q12 is BOUNDARY_OK: the token budget caps output size, not time, and the answer did not claim otherwise.

## KB fixes (this round)

- `32_Module_Detail_Root_A.md`: the `VERSION_CACHE` name (Q8); the six `getAgentVersion` callers (Q5); the `loadAutoCompactRecord` non-ok rule and the `resolveAutoCompactTokens` callers (Q9, Q6); `parseRows` and the `reconcileAutoCompactForConfig` per-target rules and return (Q10, Q4); the `extractSourceDescriptions` matching and `desc` rules (Q2).
- Index rows (names of the eight files): `23_Module_Index_Root_C.md` (types.ts: 169 names), `22_Module_Index_Root_B.md` (hooks.ts: 37), `21_Module_Index_Root_A.md` (agent-observation.ts: 5; autocompact-reconcile.ts: 3; default-driver.ts: 3). `resolveAutoCompactTokens` is named by its bullet in `32_`.

These fixes were applied before run 365 started, so run 365 measures them.

## Name check

- Eight sample files: 392 exports, 218 unnamed before this round (`types.ts` 170, `hooks.ts` 37, `agent-observation.ts` 5, `autocompact-reconcile.ts` 3, `default-driver.ts` 3). 0 after.
- Global unnamed count: 484 before, 266 after (`/tmp/k4_exports.txt`, 2354 names).

## Validation

- `validate_kb.py`: all links valid (906 files); AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 364 (50.0%) is below 80%, so runs 363 and 364 are not a pair. The next pair candidates are runs 365 and 366; both must reach 80%.
