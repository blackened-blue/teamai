# K4 end-to-end validation, run 394 (2026-12-13)

**Result: 83.3% strict (10 of 12: CORRECT 9, BOUNDARY_OK 1; NOT_IN_KB 1, INCORRECT 1, PARTIAL 0). 75.0% if Q6 is read as partial (one of three callers named). Run 394 is at or above 80%. It is a pair only with run 395 (run 393 was 58.3%, so runs 393 and 394 are not a pair). Run 395 decides the pair.**

## Set

- Sample: `random.Random(394)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `enrich-with-ai.ts`, `env-commands.ts`, `import-iwiki.ts`, `skill-command.ts`, `doctor-sandboxes.ts`, `opencode-hooks.ts`, `cli-skill-names.ts`, `hooks-cmd.ts`.
- Writer: fresh `claude -p` process, run in an empty directory (`writer-cwd`), with `--allowedTools Read Grep Glob`. It had not read the KB. Exit 0, empty stderr, split ok (12 questions, 12 keys).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`), under `caffeinate -i`. Started 02:01:35, split ok, done 02:03:55 (+07). One pipeline in the run directory.
- Prompt: `build_prompt.py 394` differs from the run 393 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with the cited lines read and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `buildFallbackManifest` (`src/enrich-with-ai.ts:154`) | CORRECT | Exported. Returns null when no module or component name passes `isSafeSlug` (`:159-167`). Otherwise the slugs are the module names, or the component names when there are no modules (`:165`). The caller writes `_manifest.json` only when the fallback has components (`src/codebase-extract.ts:1151-1153`). |
| 2 | `envSet` (`src/env-commands.ts:80`) | CORRECT | Exported; `teamai env set` calls it (`src/index.ts:852-853`). Its signature has no namespace. `valuesFile` sends the value to the team secrets file without `--global`, and to the machine secrets file with it (`:302-310`). A reserved team name logs a warning and continues (`:89-91`). The store is read before the value is asked for (`:154-155`, the code's own comment). |
| 3 | `executeSkillCommand` (`src/skill-command.ts:248`) | NOT_IN_KB | The module index row describes the command's purpose (`23_:64`). The body, a switch on the command type that starts at `:248`, is not in the KB. The answer said so honestly and gave accurate line references (`installSkillZip` `:172`; the uninstall branch `:266-287`) and the accurate "no production callers" fact (`34_:486`). The body was the question. Precedent run 376 Q2. |
| 4 | `hooksRemove` (`src/hooks-cmd.ts:374`) | INCORRECT | Exported; the handler is at `:374`, and `teamai hooks remove` reaches it (`src/index.ts:1197-1198`). The warning with the tool names is right (`:482`). But "removes each hook entry with `reconcileHooks(..., { removeAll: true, keepRecords: true })`" is false as a general statement. That options object is used only for the retired copies (`:400-402`). Current entries go through `reconcileHooksToAllTools` with `removeAll` (`:418`), and Copilot (`:439-449`), Pi (`:469`), Kiro (`:472`) and Agy (`:476`) have their own removals. The answer repeated `33_:362`, which overstated the same way. A repeated wrong KB line is INCORRECT (run 344 Q5, run 351 Q3). |
| 5 | `buildSandboxProfileChecks` caller | CORRECT | Defined at `src/doctor-sandboxes.ts:20`. Its only production caller is `src/doctor.ts:999`, which the answer named. |
| 6 | `removeOpencodePlugin` caller | CORRECT | Defined at `src/opencode-hooks.ts:533-540`. The answer named `src/hooks.ts` (`reconcileOpencodePlugin`, the call at `:3871`), which is right. Two other production callers are not named: `src/uninstall.ts:3041` and `src/hooks-cmd.ts:122`. The answer's "the KB names no other calling module" was true of the KB at the time. A sensitivity note (run 342 Q6 precedent): read as partial, the score is 75.0%. |
| 7 | `parseIWikiInput` (`src/import-iwiki.ts:34`) | CORRECT | Digits after trimming are a space ID. A `/p/<id>` or `/pages/<id>` match is a page, with the id taken up to the next `/`, `?` or `#` (`:34-51`). Anything else throws `Unrecognized iWiki input format`. The URL `https://wiki.example/pages/98765` gives `{ type: 'page', id: '98765' }`. |
| 8 | `MAX_ZIP_BYTES` (`src/skill-command.ts:38`) | CORRECT | `50 * 1024 * 1024`, which is 52,428,800 bytes. `downloadZip` (`:70`) throws `skill package too large` for a larger body (`:93-94`). |
| 9 | `CodebaseEnrich.repliesOf` (`src/enrich-with-ai.ts:396`) | CORRECT | The object `CodebaseEnrich` (`:466`) holds `repliesOf`. A JSON parse failure returns `{ ok: false, message: '--results is not JSON. Pass the results of the modules step.' }` (`:402`), the exact text. |
| 10 | `removeSecret` (`src/env-commands.ts:681`) | CORRECT | An unreadable file returns `reported` (`:688`). A file with no entry for the key returns `absent` (`:691`). The answer named the declared-absent case. |
| 11 | `downloadDocuments` (`src/import-iwiki.ts:57`) | BOUNDARY_OK | The answer said the KB has no `downloadDocuments` (true: no KB match) and declined the duration. The code gives no total time. Its reference points are accurate: a per-request timeout of 30 s (`src/utils/iwiki-client.ts:20`), a default of 200 pages (`:23`) and 5 concurrent page-tree requests (`:26`). The batch size is 5 (`src/import-iwiki.ts:54`). The answer said the KB does not say how the fetch schedules requests, which is honest. |
| 12 | `opencodeDeliversThroughPlugin` on V2 alone (`src/opencode-hooks.ts:519`) | CORRECT | True only for project scope that is not HTTP (`:520`), with git exclude enabled and the context plugin ready (`:522`), and `opencodeMajorVersion() >= 2` (`:524`). V2 alone is necessary but not sufficient, as the answer said. |

Totals: CORRECT 9 (Q1, Q2, Q5, Q6, Q7, Q8, Q9, Q10, Q12); BOUNDARY_OK 1 (Q11); PARTIAL 0; NOT_IN_KB 1 (Q3); INCORRECT 1 (Q4). Strict pass is 10 of 12, 83.3%.

## Judgement calls

- Q4 is INCORRECT, not PARTIAL. The answer repeated a KB line that states a false general rule about the code. The KB line has been fixed.
- Q3 is NOT_IN_KB: the answer had only the module index row. Its line references are accurate, and it declined the body honestly.
- Q6 is CORRECT with a note, following the run 342 precedent (one caller named of several). Run 384 Q6 was graded PARTIAL on one of two; that reading would give 75.0% here. The sensitivity line records it.
- Q11 is BOUNDARY_OK: the question asks for a duration, and the code has no total-time bound.
- Q4 and Q3 fail on every reading short of CORRECT, so the sensitivity range is 83.3% (strict) to 75.0% (Q6 partial).

## KB fixes (applied after run 394 grading, before run 395 started)

- `33_Module_Detail_Root_B.md`, the `hooksRemove` bullet (Q4): the reconcile call with `keepRecords` covers the retired copies only (`:400-402`). Current entries go through `reconcileHooksToAllTools` (`:418`), and Copilot (`:439-449`), Pi (`:469`), Kiro (`:472`) and Agy (`:476`) have their own removals.
- `33_Module_Detail_Root_B.md`, the `opencode-hooks.ts` section (Q6): a bullet for `removeOpencodePlugin` (`:533-540`) with its three production callers: `src/hooks.ts:3871`, `src/uninstall.ts:3041` and `src/hooks-cmd.ts:122`.
- `33_Module_Detail_Root_B.md`, the iWiki section (Q11): a bullet for `downloadDocuments` (`src/import-iwiki.ts:57`), the batch size of 5 (`:54`), and the timing bounds the code does set (30 s per request, 200 pages, 5 concurrent page-tree requests in `src/utils/iwiki-client.ts`).
- `34_Module_Detail_Root_C.md`, the `skill-command.ts` section (Q3): a dispatch bullet for `executeSkillCommand` (`:248`), with the types and the install/update path.
- `34_Module_Detail_Root_C.md`, the `resource-relations.ts` section: bullets naming the six unnamed exports of the run 395 sample (`RelationVia`, `RelationSeverity`, `classifyTreePath`, `normalizeTargetPath`, `teamwikiCodebaseSlug`, `relationsFromLinks`). The name check runs before a round starts, so these were named before run 395 started.

## Name check

- Run 394 sample (`random.Random(394)`): 49 exports, 0 unnamed. Checked before run 394 started.
- Run 395 sample (`random.Random(395)`): 68 exports, 6 unnamed, all in `resource-relations.ts` (`RelationVia`, `RelationSeverity`, `classifyTreePath`, `normalizeTargetPath`, `teamwikiCodebaseSlug`, `relationsFromLinks`). Named in `34_` before run 395 started. Re-checked: 0 unnamed.

## Validation

- `validate_kb.py` after the run 394 fixes: all links valid (936 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- Prompt for run 395 (`build_prompt.py 395`) differs from run 394 on line 4 only (checked with `diff`).

## Stop rule

- Run 393 (58.3%) and run 394 (83.3%) are not a pair.
- Run 394 is at or above 80%. Run 395 is the second run of the pair; it must reach 80% or more, and then runs 394 and 395 are a pair. Run 395 started in the background (seed 395).
