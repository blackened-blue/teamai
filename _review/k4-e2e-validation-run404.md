# K4 end-to-end validation, run 404 (2026-12-13)

**Result: 91.7% strict (11 of 12: CORRECT 9, BOUNDARY_OK 2; INCORRECT 1 (Q3)). 83.3% if Q6 is read as partial; 100.0% if Q3 counts as a pass. Run 404 is at or above 80%, but run 403 (75.0%) is not, so runs 403 and 404 are not a pair. The pair candidate is run 405 (seed 405), started in the background after the run 404 fixes.**

## Set

- Sample: `random.Random(404)`, k=8, over the top-level `src/*.ts` candidates. The eight files: `coauthor-reconcile.ts`, `known-agents.ts`, `agent-observation.ts`, `pi-hooks.ts`, `code-knowledge-recall.ts`, `session-share.ts`, `remove.ts` and `codebase-cmd.ts`.
- Writer: fresh `claude -p` process in an empty `writer-cwd`, with `--allowedTools Read Grep Glob`, and no KB read. Exit 0, stderr 0 bytes. `split.log` is 15 bytes (split ok 12 12).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with the same tools. Exit 0, stderr 0 bytes. The answerer had no access to the code, so every answer rests on the KB copy.
- Pipeline: `/tmp/k4/tools/pipeline-retry.sh` under `caffeinate -i`, in the background. `pipeline.status` reads `done` at 11:51:46 (+07). No `claude -p` process remained afterwards.
- Prompt: `build_prompt.py 404` differs from the run 403 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with each cited line read, and the KB copy checked for each claim the answers rely on. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `observeLaunch` (`src/agent-observation.ts:151`) | CORRECT | Exported by `src/agent-observation.ts`. It runs `getAgentVersion` and `observeCheckout` together (`Promise.all`), sets `tool.version` only when a version comes back (`if (version)`), and returns the checkout result merged in. Its doc says it never throws and leaves out fields it cannot observe (`:151-159`). `32_:127-131` agrees. |
| 2 | `injectPiHooks` (`src/pi-hooks.ts:268`) | CORRECT | Exported at `:268`. It writes teamai's hook file into the Pi tool's home (`hookAdapterDir('pi-extension')`, `:269-270`). The file forwards Pi events to the shared hook-dispatch entry (generated source, comment at `:48`). If the file exists without the teamai marker, it warns and skips (`:272-276`); otherwise `writeIfChanged` writes it (`:278`). `22_:91` and `33_:984-985` agree. |
| 3 | `reconcileCoAuthorForConfig` (`src/coauthor-reconcile.ts:535`) | INCORRECT | The answer said the function "throws when a JSON config is not a JSON object". The throw is in three helpers: `writeStripUnlessSet` (`:271`), `applyClaude` (`:376`) and `applyCursor` (`:468`). The function does not rethrow them. A pre-fix file that fails is recorded as `skipped` with `failed: true` (`:579-582`), and a target that fails is recorded the same way (`:614-616`). So the function's own "throws" is false for these cases. The `pull.ts` call (`:5184-5186`) is right. `32_:445` named the helper's throw at `:271` without the catch, and the answer read it as the function's behaviour. The KB line is clarified (see KB fixes). |
| 4 | `codebaseCmd` (`src/codebase-cmd.ts:114`) | CORRECT | Exported at `:114`. It uses `process.cwd()` as its root (`:115`). `--status` prints the codebase status (`:131-135`). With no action flag it prints usage and returns with no exit code (`:137-151`), so the process exits 0. Deep enrichment runs through `startDeepEnrich` (`:49`), which takes the teamwiki import lock at `:64`; `lockTeamwiki` is documented as that exclusive lock. `--upgrade-wiki` is hidden at `src/index.ts:1951`. `21_:51`, `20_:406` and `32_:473` agree. |
| 5 | Callers of `queryCodeKnowledge` outside its file | CORRECT | Defined at `src/code-knowledge-recall.ts:637`. The only caller outside that file is `src/recall.ts`: the import at `:15`, the call at `:1343` with limit 3, and the score mapping to 0-10 at `:1369`. `32_:463` and `15_:49` agree. |
| 6 | Callers of `startDeepEnrich` outside its file | CORRECT | Defined at `src/codebase-cmd.ts:49`. The caller outside that file is `src/index.ts`: the import at `:2251` and the call at `:2255`, inside the hidden `deep-enrich` command's action (which starts at `:2250`). The answer named the module and hedged the call site as a grep-only hit, which `65_:114` also says. `32_:481` gave the import but not the call (see KB fixes). |
| 7 | `isRecordableName` (`src/agent-observation.ts:116`) | CORRECT | It returns the `NAME` test (`:116`). `NAME` (`:30`) needs a letter or digit first, then letters, digits, `.`, `_`, `:`, `@`, `/` or `-`, at most 80 characters, with no drive letter, no `:/` and no `..`. `claude-sonnet-4.6` meets all of these, so it returns true. `32_:111` and `32_:126` agree. The answer's note that the KB does not state the return for refused inputs is accurate. |
| 8 | `KNOWN_AGENTS` (`src/known-agents.ts:87`) | CORRECT | Defined at `:87` as a `KnownAgent[]`. Each entry has `id`, `displayName`, `category` and `skillsPath` (`:71-80`, with `skillsPath` relative to HOME). The first entry is `claude` (`.claude/skills`, `:89`) and the last is `agents` (`.agents/skills`, `:138`). `22_:62` and `33_:609-610` agree. |
| 9 | `settleObservation` with no `agent` | CORRECT | It returns `undefined` when the report has no `agent`, or its tool is not label-shaped (`src/agent-observation.ts:253`; the doc comment at `:244` says the same). `src/session-flow/captures.ts:133-135` returns `undefined` itself on that result. `32_:105` and `39_:166` agree. |
| 10 | `removeCore` with no matching names | CORRECT | With no match it logs `No matching resources found to remove` as an error, lists the available names, and sets `process.exitCode = 1` (`src/remove.ts:252-263`, exit code at `:260`). `18_:89` and `18_:97` agree. |
| 11 | Milliseconds for `buildCorpusStats` on a 50,000-page wiki | BOUNDARY_OK | `buildCorpusStats` (`src/code-knowledge-recall.ts:84`) is not exported, and the KB does not name it. No code in the repo gives a time for a wiki of that size. The answer said it could not give a timing and did not invent one. |
| 12 | Whether Pi calls the `tool_call` handler before each tool and honours `{ block, reason }` | BOUNDARY_OK | The KB did not describe the handler (`33_:983` gave only the forwarding), so the answer's "the KB does not answer this" was true. The code has the handler (`src/pi-hooks.ts:237-239`) and states what teamai expects (`:236`, `:167`). Whether Pi calls it before the tool runs and honours the block is Pi's runtime behaviour, which the code cannot show. The answer declined without a false claim. The KB now describes the handler (see KB fixes). |

Totals: CORRECT 9 (Q1, Q2, Q4 to Q10); BOUNDARY_OK 2 (Q11, Q12); INCORRECT 1 (Q3). Strict pass is 11 of 12, 91.7%.

## Judgement calls

- Q3 is INCORRECT, not PARTIAL. The question asks what the named function does, and the answer said it throws. It does not: the throw is in three helpers, and the function catches it per file. PARTIAL would give the same strict score.
- Q6 is CORRECT. Naming the module is enough, and the call-site hedge is accurate (`65_:114`). Read as PARTIAL, the score would be 83.3%.
- Q11 and Q12 are BOUNDARY_OK. Q11 asks for a timing the code cannot give. Q12 asks about Pi's runtime, which this repo does not contain. Both answers declined without a false claim.

Sensitivity: 91.7% strict; 83.3% if Q6 is read as partial; 100.0% if Q3 counts as a pass (the helper does throw, and the KB line said so).

## KB fixes (applied after grading, before run 405 started)

- `32_Module_Detail_Root_A.md`, coauthor-reconcile failure bullet (Q3): names the three helpers that throw (`writeStripUnlessSet`, `applyClaude`, `applyCursor`) and says that `reconcileCoAuthorForConfig` records such a file as `skipped` with `failed: true` (`src/coauthor-reconcile.ts:579-582`, `:614-616`).
- `32_Module_Detail_Root_A.md`, `startDeepEnrich` callers bullet (Q6): adds the call from the hidden `deep-enrich` command (`src/index.ts:2255`; the action starts at `:2250`).
- `33_Module_Detail_Root_B.md`, `buildPiExtensionSource` bullet (Q12): describes the generated `tool_call` handler (`src/pi-hooks.ts:237-239`) and its comments (`:236`, `:167`). Whether Pi calls it is Pi's runtime behaviour, which the code cannot show.

## Name check

- Run 404 sample (`random.Random(404)`, the eight files above): 66 exports, 0 unnamed, checked before run 404 started.
- Run 405 sample (`random.Random(405)`: `builtin-hooks.ts`, `default-folders.ts`, `skill-health.ts`, `skill-recommend.ts`, `member-settings-report.ts`, `workflow-offers.ts`, `codebase-extract.ts`, `workspace-children.ts`): 78 exports, 0 unnamed, checked after the run 404 fixes and before run 405 started.

## Validation

- Prompt for run 405 (`build_prompt.py 405`) differs from run 404 on line 4 only (checked with `diff`).
- `validate_kb.py` after the run 404 fixes: all links valid, AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate). The file count was 946 before this record was added.

## Stop rule

- Run 403 (75.0%) is below 80%, so runs 403 and 404 are not a pair.
- Run 404 (91.7%) is at or above 80%. The pair candidate is run 405 (seed 405), started in the background under `caffeinate -i` after the run 404 fixes. If run 405 is at or above 80%, runs 404 and 405 are a pair.
