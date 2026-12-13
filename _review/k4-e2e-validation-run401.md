# K4 end-to-end validation, run 401 (2026-12-13)

**Result: 58.3% strict (7 of 12: CORRECT 5, BOUNDARY_OK 2; PARTIAL 2, NOT_IN_KB 2, INCORRECT 1). Each of Q2, Q3 and Q8 that counts as a pass adds 8.3 points (66.7% to 83.3%). 50.0% if the staging-copy sub-claim of Q12 is graded as a failure. Run 401 is below 80%, so runs 400 and 401 are not a pair. The pair candidates are now runs 402 and 403.**

## Set

- Sample: `random.Random(401)`, k=8, over the top-level `src/*.ts` candidates: `opencode-hooks.ts`, `codebase-extract.ts`, `machine-id.ts`, `webhook.ts`, `git-exclude-delivered.ts`, `update.ts`, `recall-adoption.ts` and `instruction-targets.ts`.
- Writer: fresh `claude -p` process in an empty `writer-cwd`, with `--allowedTools Read Grep Glob`, and no KB read. Exit 0, stderr 0 bytes.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with the same tools. Exit 0, stderr 0 bytes. The answerer had no access to the code, so every answer rests on the KB copy.
- Pipeline: `/tmp/k4/tools/pipeline-retry.sh` under `caffeinate -i`, run in the background. Started 02:57:22, split ok, done 02:59:51 (+07), per `pipeline.status`. No `claude -p` process remained afterwards.
- Prompt: `build_prompt.py 401` differs from the run 400 prompt on line 4 only (checked with `diff`).
- Grading: against the code, with each cited line read, and the KB copy checked for each claim the answers rely on. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `deriveInstanceId` (`src/machine-id.ts:125`) | CORRECT | The module is right. The body returns `local-${agentType}-${localAgentId.slice(-6)}` (`:126`), as the answer says. `local-agent.ts:38` imports it. KB `33_:685` and `:693` agree. |
| 2 | `sendWebhook` (`src/webhook.ts:11`) | PARTIAL | Routing, the early return, `Promise.allSettled`, the redaction, the HMAC header and the per-attempt timeout are right. The answer says only "retries". The code does not retry a 4xx other than 429 (`:99-103`), and it waits 1 s, then 2 s, between attempts (`:114-117`). `34_:913` had the same gap, and it is fixed. |
| 3 | `resolveInstructionTargets` (`src/instruction-targets.ts:418`) | INCORRECT | The answer says the function is "at line 422". The declaration is at 418. Line 422 is the step that builds the install (`const install = installOf(...)`), which `33_:552` cites for that step. The module, the callers and the return fields are right. `opencodeFallbackStale` is omitted, a secondary field. The callers the answer says the KB lists are listed (`33_:556`). KB gap fixed: the definition line is now given. |
| 4 | `deliveredUnion` (`src/git-exclude-delivered.ts:232`) | CORRECT | The line is right. It returns `paths` (sorted, unique, not foreign in another live checkout, `:262`) and `foreign`. It is read-only, per its doc comment. The callers are `src/pull.ts:4499` and `:4615`, and `src/doctor-git-exclude.ts:73`. |
| 5 | Caller of `drainRecallLog` outside its file | CORRECT | `src/pull.ts:4216`, in the scope loop after the pending-credit and prune comment (`:4209-4217`). No other production caller exists in `src`. `34_:75` lists the same call. |
| 6 | Caller of `deriveLocalAgentId` outside its file | CORRECT | `src/local-agent.ts:658` is the only production caller (`:38` imports it). `33_:693` records the same call. |
| 7 | `assertSafeSlug` inputs and return | CORRECT | `src/opencode-hooks.ts:548-552`, not exported. It refuses an empty slug, a slug with `/`, `\` or `..`, and an absolute path, and throws `Invalid agent-hook slug: <slug>` (`:550`). An allowed slug returns nothing. The Pi copy is at `src/pi-hooks.ts:303-307`, with `Invalid Pi agent-hook slug` (`:305`). `33_:947` and `:981` agree. |
| 8 | `heldLockOwners` (`src/update.ts:375`) | PARTIAL | The location and the lifecycle are right: entries are added at `:760`, `:777` and `:789`, `releaseLock` reads the entry (`:817`) and deletes it in `finally` (`:835`). The answer does not say what the map holds. It is `new Map<string, string>()` from the resolved lock path to this process's owner id (`:375`, `:760`). It also omits two readers: `isHolderGone` (`:524`) and `sweepHeldLocksOnExit` (`:888-902`). The answer correctly says the KB gives no key or value types. KB gap fixed. |
| 9 | `fetchLatestVersion` on a failed registry check | NOT_IN_KB | The code returns `null` on an error or timeout (`:343-346`) and on an empty answer (`:340`). The answer says the KB does not say this, and it does not: `34_:821` describes only the function's purpose. Its account of `checkForUpdate` is right: a forced check falls back to the cache within the TTL, and with no valid cache it returns `{ available: false, current, latest: current, source: 'unknown' }` (`:1057`). KB gap fixed. |
| 10 | `creditAdoptionVerdicts` with no line naming the session | NOT_IN_KB | The code returns `[]` (`src/recall-adoption.ts:563`). The answer says the KB states "credited nothing" but not the literal value, which is accurate (`34_:79`). Its other claims are right: the function returns `null` only when the votes file is busy (`:577`), and `AdoptionResult.credited` (`:196-198`) is `null` when the votes file is busy. KB gap fixed. |
| 11 | `getMachineId` timing on a real Mac | BOUNDARY_OK | The duration is an environment fact that neither the KB nor the code states. The ioreg call has a 3000 ms timeout (`src/machine-id.ts:70`). On a timeout, `execFileSync` throws, `detectMachineId` catches it, and the result falls back to `os.hostname()` and then `''` (`:45-65`, `:68-75`). The answer does not claim that the call always ends inside the timeout, and the code does not guarantee it either. |
| 12 | `restoreInterruptedInstall` after a power cut | BOUNDARY_OK | Reliability after a power cut cannot be decided from the code: the function makes no `fsync` call, and nothing in the code addresses power loss (`src/update.ts:172-219`). The answer's summary is right (`:176`, `:183`, `:209-216`). Its callers are the four update paths after a failed or zero-exit install (`:1165`, `:1188`, `:1412`, `:1504`), as the answer says. The answer also says the KB does not say whether the restored staging copy is the previous install. The code comment says it is (`:160-167`), so this is a KB gap, now fixed. |

Totals: CORRECT 5 (Q1, Q4, Q5, Q6, Q7); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 2 (Q2, Q8); NOT_IN_KB 2 (Q9, Q10); INCORRECT 1 (Q3). Strict pass is 7 of 12, 58.3%.

## Judgement calls

- Q3 is INCORRECT, not PARTIAL. The module, the callers and the return value are right, and the only error is the definition line (422 for 418). A wrong line citation is a false claim about code. Read as a pass, the score is 66.7%.
- Q2 is PARTIAL because it omits the status-code rule for retries, which is a branch the code settles. Read as a summary, it passes: 66.7%.
- Q8 is PARTIAL because it omits what the map holds and two of its readers. The answer flagged the key and value types honestly, which keeps it from being INCORRECT. Read as a pass: 66.7%.
- Q12 is BOUNDARY_OK because the crux, durability after a power cut, cannot be settled by code. The staging-copy point is a KB gap that was fixed. If that point is graded as a failure, the score is 50.0%.
- Q9 and Q10 are NOT_IN_KB: the answers decline a literal return value that the code settles. They are honest, and their other claims are accurate.

Sensitivity: 58.3% strict; 66.7% if Q2, Q3 or Q8 counts as a pass (each one); 83.3% if all three do; 50.0% if Q12's staging-copy sub-claim is graded as a failure.

## KB fixes (applied after grading, before run 402 started)

- `33_Module_Detail_Root_B.md`, `resolveInstructionTargets` (Q3): the definition line is now named (`src/instruction-targets.ts:418`). `:422` is the install step.
- `33_Module_Detail_Root_B.md`, lock section (Q8): `heldLockOwners` is a `Map<string, string>` from the resolved lock path to the owner id. `isHolderGone` and `sweepHeldLocksOnExit` are cited.
- `34_Module_Detail_Root_C.md`, webhook (Q2): the 4xx rule, and the 1 s, 2 s backoff.
- `34_Module_Detail_Root_C.md`, update section (Q9): `fetchLatestVersion` returns `null` on failure.
- `34_Module_Detail_Root_C.md`, recall adoption (Q10): `creditAdoptionVerdicts` returns `[]` for an unnamed session, and `null` only when the votes file is busy.
- `34_Module_Detail_Root_C.md`, interrupted install (Q12): no `fsync`, and the restored staging copy is the previous copy, per the code comment.

## Name check

- Run 401 sample (`random.Random(401)`): 103 exports, 0 unnamed, checked before run 401 started.
- Run 402 sample (`random.Random(402)`): 53 exports, 3 unnamed at first, all in `hermes-config.ts` (`readSoulRules`, `removeSoulRules`, `isHermesPluginDisabled`). They were named in `33_` (hermes-config section) before run 402 started. Re-run: 0 unnamed.

## Validation

- `validate_kb.py` after the run 401 fixes: all links valid (943 files checked before this record was written), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- Prompt for run 402 (`build_prompt.py 402`) differs from run 401 on line 4 only (checked with `diff`).

## Stop rule

- Run 400 (75.0%) and run 401 (58.3%) are not a pair.
- Run 401 is below 80%, so the pair candidates are now runs 402 and 403. Run 402 started in the background (seed 402).
