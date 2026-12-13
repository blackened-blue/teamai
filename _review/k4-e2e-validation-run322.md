# K4 end-to-end validation, run 322

Purpose: the first set after the run 321 fixes. Run 322 is below 80%, so there is no pair. The next pair candidate is runs 323 and 324.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run322.md`). The population (216 files) and the sample were re-checked with `random.Random(322).sample(files, 8)`. Seeds 321 and 322 reproduce runs 321's and 322's eight files. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/`, so it did not see the question file or the answer key. Grading read the code in `src/` and the knowledge-base lines each answer cited.

Scoring rule: CORRECT and BOUNDARY_OK count as passes; PARTIAL, NOT_IN_KB and INCORRECT count as failures. An answer is INCORRECT when it states something the code does not support, even when the wrong statement came from a knowledge-base line. A boundary answer that declines correctly but also states a wrong fact is INCORRECT.

Chosen files: `src/checkout-roles.ts`, `src/cursor-user-rules.ts`, `src/dsh-hooks.ts`, `src/git-exclude-notices.ts`, `src/local-agent.ts`, `src/skill-directory.ts`, `src/tool-registry.ts`, `src/votes.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 21_Module_Index_Root_A.md:43; 14_Uncovered_Modules_Design.md:116; 32_Module_Detail_Root_A.md:316 | Exported by `src/checkout-roles.ts`. Takes the `<file>.lock` lock, returns `unreadable` without writing, returns `busy` when the lock is not acquired, and writes the surviving entries plus this copy's key. A failed write throws. | `src/checkout-roles.ts:59-74`. The lock is `withFileLock` (`src/update.ts:845-875`), which releases the lock in a `finally`, so a throw from the write propagates. Matches. | CORRECT |
| 2 | 1 | 21_Module_Index_Root_A.md:66; 75_Deep_Branches_Round31.md:145-151 | Exported by `src/cursor-user-rules.ts`. Returns the rules text for the session-start hook, and null when the user or team config is missing, no rules directory applies, Cursor's walk reaches it, the text is empty, or the text is over 10,000 characters. | `src/cursor-user-rules.ts:63-83`. `cursorUserRulesText` returns null when both parts are empty (`:50-55`). The limit is `CURSOR_HOOK_CONTEXT_LIMIT = 10_000` (`src/hook-dispatch.ts:74`). All claims are true. The Cursor exclusion (`:67`) is not in the list. | CORRECT |
| 3 | 1 | 21_Module_Index_Root_A.md:87; 32_Module_Detail_Root_A.md:896-897 | Exported by `src/dsh-hooks.ts` (line 153). Writes the Claude-shaped config and mounts the plugin. Says it returns null when the agent is excluded, DSH is not installed, or `DSH_PERMISSION_MODE` is `danger-full-access`. Applies to the user's DSH installation under a project-scoped config. | `reconcileDshHooks` returns `Promise<void>` (`src/dsh-hooks.ts:153-156`) and never reads `DSH_PERMISSION_MODE`. The null conditions belong to `dshSandboxNote` (`:127-135`). The install check is in the caller (`src/hooks.ts:4425`). The KB line 896 that stated the null rule was wrong (fixed). The project-scope claim is correct (`:146-152`). | INCORRECT |
| 4 | 1 | 22_Module_Index_Root_B.md:31; 33_Module_Detail_Root_B.md:147-149 | Exported by `src/git-exclude-notices.ts`. A foreground run calls `warnOnce` and keeps nothing. A background run logs to `log.persist` and stores the message unless it is already there. | `src/git-exclude-notices.ts:134-145`. `isBackgroundPull` is at `:61-63`. Matches. | CORRECT |
| 5 | 2 | 32_Module_Detail_Root_A.md:900 | Names only `src/uninstall.ts` (line 583), following the KB callers list. | Three call sites: `src/doctor-delivery.ts:1295`, `src/instruction-targets.ts:301`, `src/uninstall.ts:583`. The answer named one of the three. The KB listed only uninstall (fixed). | PARTIAL |
| 6 | 2 | none | Says the KB does not contain `stageVotesMerge`, so no caller can be named. | Callers: `src/hook-handlers.ts:914` (in `votesPushHandler`) and `src/team-push.ts:1244`. The KB had no entry (fixed in 34, votes section). The writer key's `:933` and `:1289` are `confirmVotesSynced` calls, not callers of `stageVotesMerge`; the key is corrected here. | NOT_IN_KB |
| 7 | 3 | 15_Additional_Modules_Design.md:257; 34_Module_Detail_Root_C.md:451-453 | Refuses a target outside the base, a non-directory on the path, the skill's own link unless `keepSkillLink`, a broken link, a link leaving the base, and a link into another repository. Returns null for an allowed target. | `src/skill-directory.ts:21-59`. `allowsSkillDirectory` is `=== null` (`:62-64`). Matches. The block kind names are not in the answer, but the list is complete. | CORRECT |
| 8 | 4 | 32_Module_Detail_Root_A.md:315 | Defined at `src/checkout-roles.ts:20` as `{ attempts: 50, delayMs: 100 }`. Writers take the lock; readers take none. | `src/checkout-roles.ts:20`. Values match. Readers take no lock (`readCheckoutRoles`, `withCheckoutRole`). | CORRECT |
| 9 | 5 | 14_Uncovered_Modules_Design.md:120 | Returns the config without a role and calls `warnOnce` (`src/checkout-roles.ts:113`). Says the KB does not give the warning wording. No copy runs with a role until the file is fixed. | `src/checkout-roles.ts:105-121`. The return is correct. The warning names the file and the read error (`:113`). The answer did not report that content, and the KB did not state it (fixed in 14:120). | PARTIAL |
| 10 | 5 | 16_CLI_Command_Reference.md:407; 20_CLI_Behaviour_Knowledge_and_Dashboard.md:254, :261 | No `recallFeedback` in the KB. Says the KB does not cover a `--negative` document that is in neither file. | `src/votes.ts:841`. For `--negative` with the document in neither file, the warning `Document not found in votes: <id>` is logged (`:949-950`). Nothing is written, and the exit code is not set. The KB had no entry (fixed in 20 §3.4 and 34 votes section). | NOT_IN_KB |
| 11 | 6 | 81_Deep_Branches_Round37.md:33; 32_Module_Detail_Root_A.md:896 | `dshSandboxNote` is not in the KB, and the KB does not settle confinement. It declines the question, but repeats the KB claim that the DSH hook reconcile is skipped under `DSH_PERMISSION_MODE=danger-full-access`. | The decline is right: enforcement is runtime behaviour the code does not show. The skip claim is false: only `dshSandboxNote` reads `DSH_PERMISSION_MODE` (`src/dsh-hooks.ts:130`). The false claim came from KB line 896 (fixed). | INCORRECT |
| 12 | 6 | 14_Uncovered_Modules_Design.md:116, :134 | The KB gives no timing or scale. It says each write checks every recorded entry. Nothing covers several thousand entries. | `src/checkout-roles.ts:46-51`: one `pathExists` per entry, run through `Promise.all`. The wall-clock time depends on the filesystem and the entry count, and the source does not bound it. | BOUNDARY_OK |

```
CORRECT:        5 / 12   (Q1, Q2, Q4, Q7, Q8)
PARTIAL:        2 / 12   (Q5, Q9)
INCORRECT:      2 / 12   (Q3, Q11)
NOT_IN_KB:      2 / 12   (Q6, Q10)
BOUNDARY_OK:    1 / 2    (Q12; Q11 is INCORRECT)
E2E accuracy = (5 + 1) / 12 = 50.0%
```

Scoring sensitivity: if PARTIAL were counted as a pass, the score would be 8 / 12 (66.7%). That is not the rule in use. Both INCORRECT answers trace to one wrong KB line (`32_Module_Detail_Root_A.md:896`, the DSH skip rules). The PARTIAL answers left out a caller (Q5) and the warning content (Q9).

Fixes made in this run:
- `32_Module_Detail_Root_A.md`: the DSH "Skip rules" bullet is rewritten. `reconcileDshHooks` returns nothing, and its caller gates on DSH being installed or `removeAll` (`src/hooks.ts:4425-4426`). A new "Sandbox note" bullet describes `dshSandboxNote` (`src/dsh-hooks.ts:127-135`) and says the code does not show how DSH enforces the sandbox. The `reconcileDshHooks` caller line is corrected to `src/hooks.ts:4427`. The `isDshHooksMounted` callers now list `src/doctor-delivery.ts:1295` and `src/instruction-targets.ts:301` as well as uninstall.
- `34_Module_Detail_Root_C.md`: the votes section gets Staging, Confirm and Feedback command bullets (the `stageVotesMerge` callers, `confirmVotesSynced`, and `recallFeedback`).
- `14_Uncovered_Modules_Design.md`: the `withCheckoutRole` corrupt-file entry names the warning's content.
- `20_CLI_Behaviour_Knowledge_and_Dashboard.md`: section 3.4 names `recallFeedback` and its check. Four rows added to the table for the negative-feedback outcomes: not found, no upvote left, busy, and recorded.

Not yet measured: these fixes. A new question set is needed to test them.

Link check (`validate_kb.py`): all links valid, 836 files checked, after the run 322 fixes. The overall score still comes from the `_review/` file count and does not measure document quality.

Stop rule: run 322 is 50.0%, below 80%, so there is no pair. The next pair candidate is runs 323 and 324.
