# K4 end-to-end validation, run 344

Purpose: a fresh set after the run 343 fixes (see `_review/k4-e2e-validation-run343.md`). Run 344 is 58.3% on the primary grade (7 of 12), below 80%. Runs 343 (75.0%) and 344 do not form a pair, so the next pair candidates are runs 345 and 346.

Method: the questions were written by a fresh `claude -p` process that did not read the knowledge base (`_review/k4-questions-run344.md`). The sample was checked with `random.Random(344).sample(files, 8)` over the 216 files, and it matches the writer's list. The answering agent was a fresh `claude -p` process with `--allowedTools Read Grep Glob`, run in a copy of the knowledge base that excludes `_review/`, taken after the run 343 fixes and before the run 344 fixes. Grading read the code in `src/` and the knowledge-base lines each answer cited.

Scoring rule: as in run 343. CORRECT and BOUNDARY_OK count as passes; PARTIAL, NOT_IN_KB and INCORRECT count as failures.

Type 6 rule: as in run 343. A knowledge-boundary question is BOUNDARY_OK only when the code does not settle it. When the code settles part of it, the knowledge base's silence is NOT_IN_KB.

Chosen files: `src/index.ts`, `src/install-prefix.ts`, `src/codebase-freshness.ts`, `src/git-hook.ts`, `src/session-owners.ts`, `src/plugin-lifecycle.ts`, `src/session-share.ts`, `src/version.ts`. Six of the eight produced questions (`version.ts`, `plugin-lifecycle.ts`, `install-prefix.ts`, `session-share.ts`, `git-hook.ts`, `codebase-freshness.ts`). `index.ts` and `session-owners.ts` did not.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 23_Module_Index_Root_C.md:90, :88; 34_Module_Detail_Root_C.md:768 | `compareVersions` is in `src/version.ts:7`. It returns -1, 0 or 1, compares numeric cores part by part with missing parts as 0, and sorts a prerelease below its release. The answer also notes that the `update.ts` row of the index lists the name. | `version.ts:7-30`; prerelease below release at `:24-27`. | CORRECT |
| 2 | 1 | 22_Module_Index_Root_B.md:93; 33_Module_Detail_Root_B.md:934-935 | `reconcilePlugins` is in `plugin-lifecycle.ts:126`. It installs unready plugins outside the 10-minute cooldown and updates a ready plugin whose version or command fingerprint changed. Its caller is `local-agent.ts:1941`. | Phase B (uninstall of plugins no longer desired, `:207-222`) is not described. The second caller `local-agent.ts:2049` is not named. | PARTIAL |
| 3 | 1 | 33_Module_Detail_Root_B.md:500-501; 18_CLI_Behaviour_Machine_and_Hooks.md:429 | `prefixFromEntryPath` is in `install-prefix.ts:17`. It takes the last `node_modules` segment, returns null when there is none or it is at the start, and then checks the POSIX `lib` layout and the flat layout. | `install-prefix.ts:17-40` matches. The return shape `{ prefix, global }` is not stated. | CORRECT (nit) |
| 4 | 1 | 23_Module_Index_Root_C.md:59; 34_Module_Detail_Root_C.md:383-384 | `SessionShare` is exported at `session-share.ts:189` as `{ offer, reminderOffer, proposals }`. Its callers are `workflow-offers.ts:26`, `hook-handlers.ts:720` and `contribute-check.ts:888`. | Export at `:189`; the three callers were verified. | CORRECT |
| 5 | 2 | 33_Module_Detail_Root_B.md:215; 55_Deep_Branches_Round11.md:75, :81 | The only outside caller is `hooks.ts`. `installProjectGitHook` imports `installGitHook` at line 5690 and calls it at lines 5690 and 5694. | `hooks.ts:5688-5698`: the import is at `:5690` and the call is at `:5694`. The answer copied the wrong KB line `33_:215`, which gave `:5690` for the call. | INCORRECT (wrong KB line; fixed at `33_:215`) |
| 6 | 2 | none | "The knowledge base does not contain `isNewCheckout`." | Definition `git-hook.ts:409`; caller `hook-handlers.ts:294`. | NOT_IN_KB (name absent from the KB; added) |
| 7 | 3 | 32_Module_Detail_Root_A.md:488 | `safeRelativePath` (`codebase-freshness.ts:37-50`) refuses NUL, a leading `/` or a drive letter, an empty or `.` value unless `allowEmpty`, and `.`/`..` segments. `docs//guide/intro.md` gives `docs/guide/intro.md`. | `codebase-freshness.ts:37-50` verified, including the empty-segment drop. | CORRECT |
| 8 | 4 | 33_Module_Detail_Root_B.md:195; 22_Module_Index_Root_B.md:33; 57_Deep_Branches_Round13.md:83 | `GIT_HOOK_EVENTS` is at `src/git-hook.ts:35` and holds `['post-checkout', 'post-merge', 'post-rewrite']`. | `git-hook.ts:35` as stated; `GitHookEvent` at `:37`. | CORRECT |
| 9 | 5 | 52_Deep_Branches_Round8.md:159-162; 32_Module_Detail_Root_A.md:486; 38_Module_Detail_Providers_Dashboard_Maintenance.md:885 | `readManifest` returns `missing` for an absent manifest. A dangling symlink gives `invalid`, which the answer labels as its own inference. | `codebase-freshness.ts:102-129`: ENOENT with no `lstat` error gives `missing`; a dangling symlink gives `invalid`. | CORRECT |
| 10 | 5 | 33_Module_Detail_Root_B.md:207 | `gitHookStatus` throws `Could not inspect the <event> hook: ...` when `git hook list <event>` exits non-zero, and returns no status. | Throw at `git-hook.ts:156-158`. The one caller, `doctor.ts:1049`, wraps the call in `.catch(() => null)`. | CORRECT |
| 11 | 6 | 33_Module_Detail_Root_B.md:931-933; 34_Module_Detail_Root_C.md:727, :744; 48_Deep_Branches_Round4.md:150 | The KB has no `INSTALL_TIMEOUT_MS` and no install duration. The answer gives the plugin timing constants (`plugin-lifecycle.ts:73-79`) and says the KB does not show whether the 5 minutes applies to `installCmd`. | The cap applies: `INSTALL_TIMEOUT_MS` (`:73`) is passed to `execCommand` for `installCmd` at `:146`, which rejects on timeout (`:59-62`). The real duration on a member's machine is not settled. | PARTIAL (under the type 6 rule the silence could be NOT_IN_KB; both are failures) |
| 12 | 6 | 33_Module_Detail_Root_B.md:206; 38_Module_Detail_Providers_Dashboard_Maintenance.md:110 | The KB gives no cold-start duration for `readGitVersion`. The answer says the 10-second `git --version` timeout belongs to `ensureInstalled()` and so does not answer the question. | `readGitVersion` (`git-hook.ts:130-136`) runs `git --version` through `gitIn` (`:104`, `timeoutMs: 10_000`), so the 10 s cap applies to this call. The dismissal is wrong. | NOT_IN_KB (the cap is settled by the code; INCORRECT if the dismissal counts as a false claim) |

Scoreboard:

```
CORRECT:        7 / 12   (Q1, Q3, Q4, Q7, Q8, Q9, Q10)
PARTIAL:        2 / 12   (Q2, Q11)
INCORRECT:      1 / 12   (Q5)
NOT_IN_KB:      2 / 12   (Q6, Q12)
BOUNDARY_OK:    0 / 12
E2E accuracy = 7 / 12 = 58.3%
```

Sensitivity:
- Lenient: Q2 and Q5 count CORRECT (Q2's Phase B omission is a secondary reading; Q5 has the right caller file and the wrong lines), and Q11 and Q12 count BOUNDARY_OK, as the writer key labels them. The score is 11 / 12 = 91.7%.
- Under the type 6 rule, Q11 and Q12 stay failures even on the lenient reading when the code settles the cap, so the 91.7% figure depends on accepting the writer key's labels.

Finding:
- Q5 INCORRECT: `33_Module_Detail_Root_B.md:215` gave `:5690` as the call line. `:5690` is the dynamic import, and `:5694` is the call. Fixed there.
- Q6 NOT_IN_KB: `isNewCheckout` had no mention in the KB. Added to the git-hook section (definition `git-hook.ts:409`, caller `hook-handlers.ts:294`).
- Q2 PARTIAL: the KB had neither Phase B (uninstall, `plugin-lifecycle.ts:207-222`) nor the second caller `local-agent.ts:2049`. Added to the plugin-lifecycle section.
- Q12 NOT_IN_KB: the KB gave the 10 s `git --version` cap only for `ensureInstalled()`. `readGitVersion` also runs its `git --version` through `gitIn` with the same cap. Added.
- Q11 PARTIAL: the KB did not say the 5-minute cap applies to `installCmd`. Added.

Writer key notes:
- The keys for Q11 and Q12 say "The code does not settle this." The code settles the cap in each (`plugin-lifecycle.ts:146`, `git-hook.ts:104`). The real duration is not settled.
- The Q2 key includes Phase B. The answer omitted it, and the KB did not record it.
- The Q5 key's line 5694 is the call. The KB's `:5690` is the dynamic import.

Fixes made (after grading; run 345 started after them):
- `33_Module_Detail_Root_B.md`, git-hook section: `isNewCheckout` (definition and caller); `readGitVersion`'s 10 s cap through `gitIn`; the installGitHook call line (`:215`) corrected.
- `33_Module_Detail_Root_B.md`, plugin-lifecycle section: the install cap through `execCommand`; the callers `local-agent.ts:1941` and `:2049`; the Phase B bullet (`:207-222`); the unnamed exports `ReconcileDeps`, `PluginConfig`, `parseGetConfig`, `substituteVars` and `unresolvedPlaceholders`.

Name coverage: the eight run 344 files have 0 unnamed exports after the fixes. The count before the fixes was not recorded.

Link check: `validate_kb.py` reported all links valid after the run 344 fixes. The score of 60/100 is unchanged.

Stop rule: run 344 is 58.3% (7 of 12), below 80%. Runs 343 and 344 do not form a pair. The next pair candidates are runs 345 and 346.
