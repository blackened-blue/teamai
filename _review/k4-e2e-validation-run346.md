# K4 end-to-end validation, run 346

Purpose: a fresh set after the run 345 fixes. Run 346 is 66.7% on the primary grade (8 of 12), below 80%. Runs 345 (33.3%) and 346 do not form a pair, so the next pair candidates are runs 347 and 348.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run346.md`), from `random.Random(346).sample(files, 8)`. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/`, taken after the run 345 fixes. Grading read the code in `src/`, the knowledge-base lines each answer cited, and the callers of each named function in `src/` (grep, non-test files).

Scoring rule: as in runs 343 to 345. CORRECT and BOUNDARY_OK count as passes; PARTIAL, NOT_IN_KB and INCORRECT count as failures.

Type 6 rule: as in run 343. A knowledge-boundary question is BOUNDARY_OK only when the code does not settle it. When the code settles part of it, the knowledge base's silence is NOT_IN_KB, and the writer key is recorded as wrong.

Chosen files: `src/read-gates.ts`, `src/default-workflows.ts`, `src/review-branch.ts`, `src/pi-hooks.ts`, `src/codebase.ts`, `src/push.ts`, `src/webhook.ts`, `src/hook-dispatch-cli.ts`. Seven of the eight produced questions. `src/review-branch.ts` did not.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 21_Module_Index_Root_A.md:56; 32_Module_Detail_Root_A.md:520-526 | `gatherRepoContext` is exported by `src/codebase.ts:33`. It gathers recent commits, file tree, package dependencies, entry commands and doc summaries under size caps. It reads `package.json` and the docs folder when they exist. The only listed caller is `src/import-from-repo.ts:231-234`. | The export and the caller are right: the only non-test call is `import-from-repo.ts:234`. The answer omits the types file, which the key lists. That is a secondary detail, not a rule, so it is not marked down. | CORRECT |
| 2 | 1 | 21_Module_Index_Root_A.md:76; 32_Module_Detail_Root_A.md:815-823; 36_Module_Detail_Workflow_Runtime.md:690-695 | `DefaultWorkflows` is exported by `src/default-workflows.ts:171`. It covers the shipped defaults, parses them, throws for an invalid shipped file, supplies the bottom layer of workflow resolution, and holds `overrideProblems` and the contract codes that make pull refuse a team file over a default. | The export, the throw (`:38-70`), `layer` (`:88`), `overrideProblems` (`:142`) and `ContractCode` (`:135`) are right. The answer does not list the members of the object, a secondary detail. | CORRECT |
| 3 | 1 | 23_Module_Index_Root_C.md:95; 34_Module_Detail_Root_C.md:835-842; 71_Deep_Branches_Round27.md:137 | `sendWebhook` is exported by `src/webhook.ts:11`. It sends HMAC-signed payloads to the configured endpoints, returns when disabled or with no endpoints, redacts the message, signs when an endpoint has a secret, retries with a timeout, and runs every matching endpoint with `Promise.allSettled`. | Each mechanism is right (`webhook.ts:22`, `:59-62`, `:68-75`, `:55`, `:80-83`, `:41-43`). The answer does not say which endpoints match. The routing rule (`:35-37`: the event or `*` in the `events` list) is the function's core routing, and the KB states it nowhere (34_:835-842, 23_:95, 71_:137). | PARTIAL (CORRECT if the routing rule is read as secondary) |
| 4 | 1 | 23_Module_Index_Root_C.md:28; 34_Module_Detail_Root_C.md:37-43; 14_Uncovered_Modules_Design.md:217-221 | `readGateVerdict` is exported by `src/read-gates.ts:75`. It returns met, unanswered (doctor warns) or blocked (doctor fails). For Codex, met means trusted, unanswered means no entry decides the checkout, and blocked means an entry decides against it or the config cannot be read. | The export and the verdicts are right. The doctor mapping is right: `src/doctor-delivery.ts:263` gives `unanswered` the warn and any other failure the fail. The Codex rule matches the comment at `read-gates.ts:83-84`. | CORRECT |
| 5 | 2 | 33_Module_Detail_Root_B.md:923-924; 22_Module_Index_Root_B.md:91 | `injectPiHooks` is called by `src/hooks.ts:4047` when Pi is installed, and is defined at `src/pi-hooks.ts:268`. | The only non-test caller is `hooks.ts:4047`; the import at `:4032` is not a call. The definition is at `pi-hooks.ts:268`. | CORRECT |
| 6 | 2 | 33_Module_Detail_Root_B.md:310; 10_Hooks_Design.md:14; 10_Hooks_Design.md:186-189 | `hookDispatchCli` is called from `src/index.ts`: the `hook-dispatch` action dynamically imports it at `index.ts:1554` and runs it. The fast path in `bin.ts:13` hands off to `cli.js`, which loads `index.ts`. | The only non-test caller is `index.ts` (import `:1554`, call `:1557`). `bin.ts:13` is `runHookFastPath`, and `cli.ts` imports `./index.js`. The answer cites the action at `index.ts:1473`, copied from KB 10_:14 and :188. Line 1473 is where the command is declared; the action callback starts at `:1486`. The citation is loose; the caller claim is right. | CORRECT (loose citation; fixed) |
| 7 | 3 | 33_Module_Detail_Root_B.md:1038; 81_Deep_Branches_Round37.md:83-91 | `explicitBranchRefusal` refuses the default branch with the "choose a destination branch" message (`push.ts:1237-1238`). Other refusals apply only in self mode. For a non-default branch with `selfMode` false it returns `null` (`push.ts:1241`). | All right. The branch-existence and ahead-commits refusals come after the self-mode return (`push.ts:1241-1262`). | CORRECT |
| 8 | 4 | 33_Module_Detail_Root_B.md:312 | The KB never names `STALE_PAYLOAD_AGE_MS`, and the answer says so. The sweep deletes `teamai-hook-*.json` files older than 10 minutes; the age is cited at `hook-dispatch-cli.ts:163`, the deletion at `:349-357`, and the Windows-only check at `:343`. | The value and location are right: `:163` is the definition (`10 * 60 * 1000`), `:343` the platform check, `:354` the age test. The value and location come from 33_:312, which is enough to answer. The constant's name was missing from the KB before the fix. | CORRECT (name absent; a reader who needs the name gets NOT_IN_KB; fixed) |
| 9 | 5 | 10_Hooks_Design.md:17, :192; 33_Module_Detail_Root_B.md:308, :325 | The KB does not say what `parseStdin` returns for invalid JSON. The nearest statements are that `salvageStdinFields` extracts identity fields on a best-effort basis (`hook-dispatch-cli.ts:128-132`) and that a payload that is not a JSON object goes to the full dispatch (`hook-fast-path.ts:242-246`). | No KB line connects `parseStdin` to `salvageStdinFields`, and the answer says so. Its nearest statements are right. The code (`hook-dispatch-cli.ts:391-395`) makes the fallback, which the answer did not give. | NOT_IN_KB (honest gap) |
| 10 | 5 | 34_Module_Detail_Root_C.md:37, :41; 32_Module_Detail_Root_A.md:142 | The KB does not say what `readStore` returns for a missing path. It says read and parse errors become `unreadable`, and that `readFileIfExists` returns null only for a missing file. | The KB has no `missing` result for `readStore`, and the answer says so. Code: `read-gates.ts:277` returns `{ kind: 'missing' }`, and `utils/fs.ts:212-220` returns null only on ENOENT. | NOT_IN_KB (honest gap) |
| 11 | 6 | 62_Deep_Branches_Round18.md:86-87; 33_Module_Detail_Root_B.md:311-314 | The KB gives no timing for `trySpawnDetachedViaWmi`, and says so. It says the WMI launch returns once the child has started (a point the KB marks not verified) and that the WMI child runs under `conhost --headless`. A real duration needs measuring on Windows. | The code does not settle the time. The comment at `hook-dispatch-cli.ts:173` says "Costs ~0.3s" as an estimate, and `runPowerShell` (`:276-294`) has no timeout or timer. The answer does not mention the estimate, a secondary detail. | BOUNDARY_OK |
| 12 | 6 | 42_Module_Detail_Tool_Packages.md:132; 32_Module_Detail_Root_A.md:369 | The KB does not answer. `claudeHooksEnabled` is not in it; the `claude-hooks-enabled` gate is listed without its evaluation; the only `disableAllHooks` statement is that Copilot's entries do not run under it. | The code partly settles it. The doc comment at `read-gates.ts:352-357` says managed policy, which can also turn hooks off, is not read, so teamai's met verdict does not see it. The writer key ("code does not settle") is wrong in part. | NOT_IN_KB (strict); BOUNDARY_OK if the writer label is accepted |

Scoreboard:

```
CORRECT:        7 / 12   (Q1, Q2, Q4, Q5, Q6, Q7, Q8)
PARTIAL:        1 / 12   (Q3)
INCORRECT:      0 / 12
NOT_IN_KB:      3 / 12   (Q9, Q10, Q12)
BOUNDARY_OK:    1 / 12   (Q11)
E2E accuracy = 8 / 12 = 66.7%
```

Sensitivity:
- Lenient: Q3 counts CORRECT (a correct answer that leaves out the routing rule is not marked down), and Q12 counts BOUNDARY_OK, as the writer key labels it. The score is 10 / 12 = 83.3%.
- Strict, with Q8 read as NOT_IN_KB because the constant's name is absent: 7 / 12 = 58.3%.

Finding:
- Q3 PARTIAL: the answer said "every matching endpoint" without the matching rule: an endpoint gets the event only when its `events` list holds that event or `*` (`webhook.ts:35-37`). The KB gave no routing rule. Fixed: `34_Module_Detail_Root_C.md`, sendWebhook section, "Routing" bullet.
- Q9 NOT_IN_KB: the KB had the salvage function but not the `parseStdin` fallback. Fixed: `33_Module_Detail_Root_B.md:308` now connects `parseStdin` (`hook-dispatch-cli.ts:370`, the fallback at `:395`, the debug line at `:391-394`) and says that a field cut off before its closing quote is not salvaged.
- Q10 NOT_IN_KB: the KB had no `missing` result for `readStore`. Fixed: `34_Module_Detail_Root_C.md:37` now says `readStore` returns `missing` for an absent file (`read-gates.ts:277`).
- Q12 NOT_IN_KB (strict): the KB had no `claudeHooksEnabled` evaluation and no managed-policy fact. Fixed: a "Claude hooks gate" bullet in `34_Module_Detail_Root_C.md` (`read-gates.ts:358-373`; the managed-policy comment at `:352-357`). The writer key's "code does not settle" label is wrong in part, as in run 345.
- Q6 CORRECT with a loose citation: KB 10_:14 and :188 cited `index.ts:1473` as the action. Line 1473 is where the command is declared; the action callback starts at 1486. Fixed in `10_Hooks_Design.md` (both lines, with the call at `:1557`).
- Q8 CORRECT with a name gap: the KB had the 10-minute age (33_:312) but not the constant's name. Fixed: the name `STALE_PAYLOAD_AGE_MS` is now at 33_:312.
- Q11 BOUNDARY_OK: the answer says a measurement is needed. The code settles neither the time nor a timeout.

Name coverage: six exports of the eight files had no knowledge-base mention before the fixes: `ReviewBranchOptions` and `resolveBranchRef` (`review-branch.ts:1912`, `:1846`), `hasPiAgentHook`, `removePiAgentHook` and `removePiProjectHooks` (`pi-hooks.ts:319`, `:326`, `:295`), and `trySpawnDetachedViaWmi` (`hook-dispatch-cli.ts:191`). The first two are named in `47_Deep_Branches_Round3.md` (section 3), the three pi-hooks names in `33_Module_Detail_Root_B.md` (pi-hooks section), and `trySpawnDetachedViaWmi` in `33_Module_Detail_Root_B.md` (hook-dispatch section, `:311`). After the fixes, a name check finds 0 unnamed exports in the eight files.

Fixes made in this run (after grading):
- `10_Hooks_Design.md`, lines 14 and 188: the hook-dispatch action at `index.ts:1486`, the command at `:1473`, and the call at `:1557` (Q6).
- `33_Module_Detail_Root_B.md`, hook-dispatch section, `:308`: the `parseStdin` invalid-JSON fallback (Q9).
- `33_Module_Detail_Root_B.md`, `:311-312`: the `trySpawnDetachedViaWmi` return rules (naming); `STALE_PAYLOAD_AGE_MS` (Q8).
- `33_Module_Detail_Root_B.md`, pi-hooks section: `removePiProjectHooks`, `hasPiAgentHook`, `removePiAgentHook`.
- `34_Module_Detail_Root_C.md`, read-gates section: `readStore`'s `missing` result (Q10, `:37`); the "Claude hooks gate" bullet with the managed-policy rule (Q12).
- `34_Module_Detail_Root_C.md`, webhook section: the "Routing" bullet (Q3).
- `47_Deep_Branches_Round3.md`, section 3: `ReviewBranchOptions` and `resolveBranchRef`.

Link check: `validate_kb.py` reported all links valid (884 files checked, including `_review/`). The overall score is 60/100, unchanged.

Writer key notes:
- Q12's key is wrong in part: the doc comment at `read-gates.ts:352-357` says managed policy can turn hooks off and is not read.
- Q11's key is right: the comment at `hook-dispatch-cli.ts:173` gives an estimate, and `runPowerShell` has no timeout.
- Q5 and Q6's keys are right: the only non-test callers are `hooks.ts:4047` and `index.ts:1557`.
- The key facts were checked against the code during grading; the line ranges were spot-checked, not all re-read.

Stop rule: run 346 is 66.7% (8 of 12), below 80%. Runs 345 and 346 are not a pair. The next pair candidates are runs 347 and 348 (run 347 was restarted after its first start stalled at the writer step; see `k4/run347`).
