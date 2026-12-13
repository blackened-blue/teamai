# K4 end-to-end validation, run 398 (2026-12-13)

**Result: 41.7% strict (5 of 12: CORRECT 3, BOUNDARY_OK 2; PARTIAL 4, NOT_IN_KB 3, INCORRECT 0). 50.0% if Q3 counts as a pass (its module is not named); 58.3% if Q3 and Q4 do; 66.7% if Q5 also does. Run 398 is below 80%, so runs 397 and 398 are not a pair. The pair candidates are runs 399 and 400.**

## Set

- Sample: `random.Random(398)`, k=8, over the top-level `src/*.ts` candidates: `known-agents.ts`, `machine-id.ts`, `dsh-hooks.ts`, `resource-relations.ts`, `mcp-reconcile.ts`, `import.ts`, `member-settings-report.ts`, `skill-owned-files.ts`.
- Writer: fresh `claude -p` process in an empty `writer-cwd`, with `--allowedTools Read Grep Glob`, and no KB read. Exit 0, stderr 0 bytes.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with the same tools. Exit 0, stderr 0 bytes. The answerer had no access to the code, so every answer rests on the KB copy.
- Pipeline: `/tmp/k4/tools/pipeline-retry.sh` under `caffeinate -i`. Started 02:33:00, split ok, done 02:35:02 (+07), per `pipeline.status`. No pipeline `claude -p` process remained afterwards.
- Prompt: `build_prompt.py 398` differs from the run 397 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with each cited line read, and the KB copy checked for the claims each answer relies on. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `detectInstalledAgents` (`src/known-agents.ts:400`) | PARTIAL | The answer does not name the module. Its description leaves out one branch: for a registered id whose `locate` gives no own directory, the code uses the base joined to `skillsPath`, with the gate-root check (`:420-425`). The KB bullet `33_:609` had the same gap; fixed. |
| 2 | `deriveInstanceId` (`src/machine-id.ts:125-127`) | CORRECT | Returns `local-<agentType>-<last six characters of localAgentId>` (`:126`). The module is named through the index entry (`22_:68`), which the answer cites. |
| 3 | `reconcileDshHooks` (`src/dsh-hooks.ts:153`) | PARTIAL | The answer does not name the module. Its description is accurate: it passes `manifestPath`, `removeAll`, `builtinOverride` and `heldTeamHookIds` to `reconcileHooks` (`:160-165`), and returns nothing. Its caller `src/hooks.ts:4425-4427` reconciles only when `removeAll` is set or DSH is installed, and `skipInstalled` (`:4204`, `:4426`) skips it when the built-in hooks are already installed. |
| 4 | `resolveMcpTargets` (`src/mcp-reconcile.ts:646`) | PARTIAL | The answer does not name the module. Its description is accurate: tools come from `toolPaths`, plus `DEFAULT_TOOL_PATHS` when fallbacks are included (`:659-662`); channels `none` and `unknown` are skipped (`:671`); `locate` finds the file (`:672`). The answer correctly says the KB marks this section "Not verified" (`15_:183`). |
| 5 | Callers of `deriveLocalAgentId` outside its file | NOT_IN_KB | The answer names `src/local-agent.ts`, but only as the importer (`:38`), and declines to confirm a call. The KB records only the import (`33_:693`). The code has the call at `src/local-agent.ts:658`. KB gap fixed. The module is right, so a lenient reading passes it. |
| 6 | Callers of `removeOwnedFiles` outside its file | CORRECT | `src/builtin-skills.ts:146, 192, 362`; `src/uninstall.ts:3188` (the only caller that passes `generatedStub`); `src/resources/skills.ts:1654`. Each matches the code. |
| 7 | `normalizeTargetPath` for `skills/billing/SKILL.md` | PARTIAL | False claim about the KB. The answer says the KB does not contain `normalizeTargetPath`, and that it has no entry for `skills/billing/SKILL.md`. `34_:179` documents the function, including the skill rule (it strips `/SKILL.md`, `:125-127`), which covers that path. The code agrees (`src/resource-relations.ts:112`). |
| 8 | `KNOWN_AGENTS` (`src/known-agents.ts:87`) | CORRECT | A registry array of `KnownAgent` entries, each with `id`, `displayName`, `category` and `skillsPath`. The categories are `coding`, `lobster` and `central`. The first entry is `claude` with `.claude/skills` (`:89`), and the last is `agents` with `.agents/skills` (`:138`). |
| 9 | `readDshPatchDoc` on a duplicate `serverName` | NOT_IN_KB | The KB does not contain the function, which is true. The nearest entry, `dshMcpPatchId` (`40_:668`), is described accurately. The code (`src/mcp-reconcile.ts:963-999`) returns `null` for a second instance whose `serverName` is taken (`:991`). KB gap fixed (a `readDshPatchDoc` bullet in the `mcp-reconcile.ts` section of `33_`). |
| 10 | `readYamlObject` on a YAML parse error | NOT_IN_KB | The KB does not contain the function, which is true. The answer's pointer to `parseYamlObject` (`39_:895`) is accurate, and it says that function is different. The code (`src/member-settings-report.ts:218-224`) returns `{}` in the `catch` at `:221-222`. KB gap fixed (a `readYamlObject` bullet in `33_`). |
| 11 | `detectMachineId` timing and timeout | BOUNDARY_OK | The stated facts match the code: `ioreg -rd1 -c IOPlatformExpertDevice` with a 3000 ms timeout (`src/machine-id.ts:68-71`), reading `IOPlatformUUID` (`:73`), with a hostname and empty-string fallback (`:60-64`). How long the call takes, and whether it ever times out, depend on the machine, so the answer declined those points honestly. KB gap: a timeout is an error that takes the same fallback (fixed). |
| 12 | `walkFiles` time and memory for 100,000 files | BOUNDARY_OK | The location (`src/skill-owned-files.ts:94-108`) and the `__pycache__` behaviour are accurate. The comment at `:86-93` says the walk deliberately includes `__pycache__`, unlike the shared walker. Time and memory depend on the disk and the machine, and the KB has no figures for them (checked by grep). |

Totals: CORRECT 3 (Q2, Q6, Q8); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 4 (Q1, Q3, Q4, Q7); NOT_IN_KB 3 (Q5, Q9, Q10); INCORRECT 0. Strict pass is 5 of 12, 41.7%.

## Judgement calls

- **Module names (Q1, Q3, Q4).** The question asks "which module exports X", so an answer that describes X but does not name its module is PARTIAL. Q3 and Q4 are otherwise accurate, so they are the lenient-reading cases. Q1 also leaves out a branch, so it stays PARTIAL under either reading.
- Q2 is CORRECT: the module is named through the index entry the answer cites (`22_:68`).
- Q5 is NOT_IN_KB, not CORRECT. The answer names the right module but declines to confirm the call. The module is right, so a lenient reading passes it.
- Q7 is PARTIAL, not INCORRECT. The false claim is about the KB, not about the code, so it follows the run 395 Q5 rule.
- Q9 and Q10 are NOT_IN_KB: the KB lacks both functions, and the answers say so accurately. The code settles both, so the gaps are fixed.
- Q11 and Q12 are BOUNDARY_OK: the answers state accurate code facts and decline the environment-dependent figures.

Sensitivity: 41.7% strict; 50.0% if Q3 counts as a pass; 58.3% if Q3 and Q4 do; 66.7% if Q5 also does. Q1 and Q7 fail under every reading.

## KB fixes (applied after grading, before run 399 started)

- `33_Module_Detail_Root_B.md`, `detectInstalledAgents` (Q1): the fallback for a registered id with no own directory is added (`src/known-agents.ts:420-425`).
- `33_Module_Detail_Root_B.md`, `machine-id.ts` callers (Q5): `deriveLocalAgentId` is called at `src/local-agent.ts:658`, and `deriveInstanceId` at `:1797`, `:1825` and `:3208`.
- `33_Module_Detail_Root_B.md`, `detectMachineId` (Q11): a timeout is an error thrown by `execFileSync`, so it takes the same fallback (`src/machine-id.ts:48-62`, `:67-75`).
- `33_Module_Detail_Root_B.md`, the `mcp-reconcile.ts` section (Q9): a `readDshPatchDoc` bullet, including the `null` return for a duplicate `serverName` (`src/mcp-reconcile.ts:963-999`, `:991`).
- `33_Module_Detail_Root_B.md`, the `member-settings-report.ts` section (Q10): a `readYamlObject` bullet (`src/member-settings-report.ts:218-224`).

## Name check

- Run 398 sample (`random.Random(398)`): 136 exports. The first check found 2 unnamed (`dsh-hooks.ts`: `resolveDshHomePatchPath`, `DshHookReconcileOptions`). Both were named in the `dsh-hooks.ts` section before the run started. Re-run: 0 unnamed.
- Run 399 sample (`random.Random(399)`): 66 exports, 0 unnamed, checked after the run 398 fixes and before run 399 started.

## Validation

- `validate_kb.py` after the run 398 fixes: all links valid (940 files checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- Prompt for run 399 (`build_prompt.py 399`) differs from run 398 on line 4 only (checked with `diff`).

## Stop rule

- Run 397 (66.7%) and run 398 (41.7%) are not a pair.
- Run 398 is below 80%, so the pair candidates are now runs 399 and 400. Run 399 started in the background (seed 399).
