# K4 end-to-end validation, run 388 (2026-12-13)

**Result: 50.0% strict (6 of 12: CORRECT 5, BOUNDARY_OK 1; PARTIAL 2, NOT_IN_KB 3, INCORRECT 1). 58.3% if Q3 or Q11 counts as correct, 66.7% if both do. Run 388 is below 80%, so runs 387 and 388 are not a pair. The pair candidates are now runs 389 and 390.**

## Set

- Sample: `random.Random(388)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `version.ts`, `import-repo.ts`, `import-from-repo.ts`, `import-repo-list.ts`, `session-to-task.ts`, `webhook-formatters.ts`, `default-drivers.ts`, `session-owners.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from the run 387 prompt on line 4 only. Exit 0, empty stderr, split ok (12 questions, 12 keys).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`), under `caffeinate -i`. Started 01:14:58, split ok, done 01:16:49 (+07). One pipeline in the run directory.
- Grading: against the code, with the cited lines checked and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `detectCrossRepoEdges` (`src/import-repo.ts:51`) | NOT_IN_KB | The module is right. The answer quotes the KB accurately (only "cross-repository edge detection" and the aggregator caller) and declines the inputs, outputs and logic. The code settles them: it matches node labels across two graphs and returns `DEPENDS_ON` edges with `crossOriginPairs` (`:45-88`). KB `33_` gets the matching rule. |
| 2 | `ImportFromRepo` (`src/import-from-repo.ts:544`) | INCORRECT | Repeats a wrong KB row (`22_`): it says stage, publish and finish run per item. Only `finish-item` runs per item (`workflows/teamai-import-from-repo/WORKFLOW.yaml:82`); `finish` runs once for the batch (`:93-97`; `src/import-from-repo.ts:421-425`). The answer also calls the export "the default workflow", but it is the set of verbs the workflow runs. The `start` lock is right (`src/import-from-repo.ts:127-130`). KB `22_:47` is fixed. |
| 3 | `readSessionOwners` (`src/session-owners.ts:372`) | PARTIAL | The module, the line (the detail file's 372 is right; the index's 382 is `readSessionOwnerState`) and the `readFileSafe` read are right. Omits the missing-file branch: a dry run returns the snapshot-built map and writes nothing, and a real read seeds the file from the snapshots with an exclusive create (`src/session-owners.ts:388-398`). KB `34_` gets the branch. |
| 4 | `teamaiBin` (`src/default-drivers.ts:37`) | CORRECT | The four `undefined` cases match: an unreadable or unparseable manifest (`:42-43`), a missing entry (`:48`), an entry outside the package and a non-regular file (`:51`). It returns the resolved absolute path (`:53`). |
| 5 | `compareVersions` callers | CORRECT | Outside `version.ts`: `src/installations.ts:187` and `src/update.ts:1042`, `:1066`, `:1140`. `update.ts:42` is a re-export, not a call. |
| 6 | `recordSessionOwners` callers | CORRECT | The only caller is `src/team-push.ts:1159`, which passes `dataHomeKey(getDataHome(...))` (`:1159-1162`). |
| 7 | `importFromRepoList` (`src/import-repo-list.ts:61`) | CORRECT | Refuses a concurrency that is not a safe integer of at least 1, with `--concurrency must be a positive safe integer` (`:64-65`). The default is 3 (`:62`). A dry run previews each entry, starts no run, and returns `{ kind: 'preview', summary, failed }` (`:83-98`). |
| 8 | `EVENT_LABELS` (`src/webhook-formatters.ts:138`) | NOT_IN_KB | The answer searched the KB and found no name. The code defines a map of six event labels (`:138-145`). KB `34_` gets the map and its fallback. |
| 9 | `solutionProposal` (`src/session-to-task.ts:56`) | NOT_IN_KB | The KB does not name it. The code returns a no-value proposal when `head` is null (`:59`). KB `34_` gets the branches. |
| 10 | `repoSourceOf` (`src/import-repo.ts:234`) | CORRECT | Throws `Unsupported repo URL: ${url}` when no provider matches (`:237`). |
| 11 | `fetchRepo` clone of a 2 GB repository | PARTIAL | The depth-1 default is right, and the answer gives no duration, which the code cannot predict. It omits a bound the code settles: the clone command has a 180 s wall-clock cap (`src/clone.ts:280`, `:305`; the `runCommand` timer at `:114-117`). The answer must state the bound (duration rule), as run 384 Q11 did not. KB `33_:480` is fixed. |
| 12 | Feishu endpoint and `formatFeishuMessage` (`src/webhook-formatters.ts:25`) | BOUNDARY_OK | A prediction about an external endpoint's response, which the code cannot make. The answer declines and gives accurate reference points: the body shape (`FeishuMessage`, `:5`), and the sender's rules (`response.ok` is success, `src/webhook.ts:93`; a 4xx other than 429 is not retried, `:99`). |

Totals: CORRECT 5 (Q4, Q5, Q6, Q7, Q10); BOUNDARY_OK 1 (Q12); PARTIAL 2 (Q3, Q11); NOT_IN_KB 3 (Q1, Q8, Q9); INCORRECT 1 (Q2). Strict pass is 6 of 12, 50.0%.

## Judgement calls

- Q2 is INCORRECT, not PARTIAL: the answer repeats a KB row that gives the per-item verbs wrongly, and the code contradicts that row. Read as PARTIAL, the strict score stays 50.0%, because PARTIAL also fails.
- Q11 is PARTIAL under the duration rule: the code sets a 180 s bound, and the answer does not state it. Read as CORRECT, the strict score is 58.3%.
- Q3 is PARTIAL: the answer's read path is right, but the missing-file branch (seed or dry-run map) is not stated. Read as CORRECT, the strict score is 58.3%.
- Q1 is NOT_IN_KB, not PARTIAL: the answer quotes the KB accurately, and the code (not the KB) holds the logic.
- Sensitivity: 58.3% if Q3 or Q11 counts as correct; 66.7% if both do.

## KB fixes (applied after run 388 grading, before run 389 starts)

- `33_Module_Detail_Root_B.md`, `detectCrossRepoEdges` caller note (Q1): inputs, the case-insensitive label match, and the `crossOriginPairs` origin pair.
- `33_Module_Detail_Root_B.md`, `fetchRepo` entry (Q11): the 180 s clone cap and its `Command timed out` failure.
- `34_Module_Detail_Root_C.md`, `webhook-formatters.ts` section (Q8): the `EVENT_LABELS` map and its fallback.
- `34_Module_Detail_Root_C.md`, `session-to-task.ts` section (Q9): the `solutionProposal` branches.
- `34_Module_Detail_Root_C.md`, `session-owners` reads (Q3): the missing-file seed and the dry-run path.
- `22_Module_Index_Root_B.md`, the `src/import-from-repo.ts` row (Q2): the per-item and batch verbs. This was the wrong KB line the answer repeated.

## Name check

- Run 388 sample (`random.Random(388)`): 55 exports, 2 unnamed before the round (`FeishuMessage`, `WecomMessage`, in `webhook-formatters.ts`). They were named in `34_Module_Detail_Root_C.md` before run 388 started. Re-check: 0.
- Run 389 sample (`random.Random(389)`: `session-collector.ts`, `score-commands.ts`, `import-local.ts`, `recall-log.ts`, `update.ts`, `lint-resource-graph.ts`, `pull.ts`, `doctor-scorers.ts`): 90 exports, 16 unnamed before the round, all in `pull.ts` (`settleLateUsageReport`, `CheckoutRecord`, `addPushBaseRev`, `CheckoutBases`, `userScopeRecord`, `DeliveryGap`, `TeamDelivery`, `recordedAgentModels`, `deliverySelection`, `PullDelivery`, `compileCulture`, `compileClaudemd`, `resolveInstructionBlocks`, `compileDirectRecallRulesBlock`, `compileRecallRulesBlock`, `liveDeliveredLists`). They were named under `## pull.ts` in `33_Module_Detail_Root_B.md` before run 389 started. Re-check: 0.

## Validation

- `validate_kb.py` after the run 388 fixes and names: all links valid (930 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- Prompt for run 389 (`build_prompt.py 389`) differs from run 388 on line 4 only.

## Stop rule

- Run 387 (33.3%) and run 388 (50.0%) are not a pair.
- The pair candidates are now runs 389 and 390. Both must reach 80%. Run 389 started at 01:20:40 (+07) under `caffeinate -i` (seed 389).
