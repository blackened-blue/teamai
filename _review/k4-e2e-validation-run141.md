# K4 E2E validation, run 141

Scope: answers from the knowledge base only (`knowledge/README.md` routing, then the documents it points to). No source repository was read. Code baseline per README: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Code verification was not performed for any row.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `40_Module_Detail_Scorers_Resources_Utils.md`, section `src/resources/inherited-folders.ts` (`merge` :42, export :75) | `merge` replaces teamai's files with each team file of the same language family, and returns the merged `files` sorted by path. | not checked | pending |
| 2 | 1 (component responsibility) | `40_Module_Detail_Scorers_Resources_Utils.md`, section `src/resources/folder-files.ts` (export :82) | Partial: the KB names `FolderFiles` with `read`, `describe` and `text` only. It does not say what `text` changes, in what order, or which rule its doc comment names. | not checked | pending |
| 3 | 1 (component responsibility) | `41_Module_Detail_Packages_Core.md`, section `entries-under.ts` (:10, :17, :21) | A symlink to a folder is listed as an entry but not entered, because only `isDirectory()` entries are descended, so links out of `dir` are not followed. The doc-comment reason against Node's recursive `readdir` is not recorded. | not checked | pending |
| 4 | 2 (call relationships) | `07_Resource_Sync_Design.md`, sections "Gotchas" (line 101) and "Monitoring" (line 157); `17_CLI_Behaviour_Sync_and_Setup.md`, `--team-ref` table (line 344) | With `--team-ref` and `--dry-run`, pull prints "--team-ref cannot be previewed: a dry run would show the workspace's current team revision..." and exits 1 at `src/pull.ts:3793`. The early exit (:3790) comes before `resetWarnOnce()` (:3797-3800), so that call is not reached. The KB does not say whether `process.exitCode` is set. | not checked | pending |
| 5 | 2 (call relationships) | `33_Module_Detail_Root_B.md`, section `hook-fast-path.ts` (:242-248); `10_Hooks_Design.md`, BR-04 and Flow B step 6 | Two cases hand stdin to the full dispatch: a `prompt-submit` with a foreground answer waiting, or a payload that is not a JSON object. BR-04 also lists "no session id". The call in `hook-dispatch-cli.ts` that picks it up is not named; step 6 says only "the handed-off stdin". | not checked | pending |
| 6 | 3 (allowed or refused) | `40_Module_Detail_Scorers_Resources_Utils.md`, section `inherited-folders.ts` (`merge` :42, `strayMessage`) | The file is a stray and is left out of `files`, unless the team also replaces the marker. Pull prints the `strayMessage` text. The KB does not say where else the file goes, and does not define "replaces the marker" against "holds no file of the marker's family". | not checked | pending |
| 7 | 3 (allowed or refused) | `40_Module_Detail_Scorers_Resources_Utils.md`, section `src/utils/tags.ts` (:46-60); `17_CLI_Behaviour_Sync_and_Setup.md`, section 11 (line 646); `66_Deep_Branches_Round22.md` (line 207) | `filterByTags` logic is not documented. The KB says a subscribed machine syncs only tagged skills, which suggests `alpha` (tag `backend`, not subscribed) is skipped and `beta` (no tag) is skipped. This is inferred, not stated. | not checked | pending |
| 8 | 4 (where data is stored) | `40_Module_Detail_Scorers_Resources_Utils.md`, section `src/utils/warn-once.ts` (`shown` :8, `warnOnce` :11-17, `resetWarnOnce` :41); `07_Resource_Sync_Design.md` (line 157) | The record is a module-level set named `shown`, held in memory. It holds the messages shown in the run. It lasts until `resetWarnOnce()` clears it, which `pull()` calls at its start. | not checked | pending |
| 9 | 4 (where data is stored) | `40_Module_Detail_Scorers_Resources_Utils.md`, section `src/utils/hook-stdin.ts` (:79, :84); `28_Module_Index_Session_Scorers_Resources_Utils.md` (line 174) | Partial: the KB names `handOffHookStdin` and `takeHandedOffHookStdin` but does not record the global name, or why a global is used instead of a module variable. | not checked | pending |
| 10 | 5 (error or failure) | `40_Module_Detail_Scorers_Resources_Utils.md`, section `src/utils/warn-once.ts` (`errorOnce` :20) | Uncertain: the KB says `errorOnce` "follows the same pattern" as `warnOnce`, which prints nothing for a repeat. It does not say whether `errorOnce` shares the `shown` set or at what level it logs. | not checked | pending |
| 11 | 5 (error or failure) | `40_Module_Detail_Scorers_Resources_Utils.md`, section `src/utils/hook-stdin.ts` (`STDIN_READ_TIMEOUT_MS` :21, `readStdin` :24-32); `10_Hooks_Design.md` (line 164) | `readStdin` returns the chunks read before the 1000 ms deadline, and `''` for a TTY. The KB does not say what happens to the stream when the deadline passes. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, section "Explicitly not covered" (performance, load and latency figures) | Declined: the knowledge base has no performance or latency figures, and says benchmarks are described, not measured. No median time is given. | not checked | pending |

## KB gaps

1. Q2: the transform applied by `FolderFiles.text` and its order, plus the rule its doc comment names (`src/resources/folder-files.ts`).
2. Q3: the doc-comment reason for avoiding Node's recursive `readdir` (`packages/shared/src/entries-under.ts`).
3. Q5: the call in `src/hook-dispatch-cli.ts` that calls `takeHandedOffHookStdin`. The KB also conflicts with itself: `33_Module_Detail_Root_B.md` lists only "not a JSON object" as a hand-off case, while `10_Hooks_Design.md` BR-04 adds "no session id". The KB's sequence diagram also places `readStdin` after `argvVerdict`, so the other full-dispatch cases (Windows, `FULL_DISPATCH_TOOLS`, attempt marker, `TodoWrite`) are decided before stdin is read. The Q5 scope is not stated.
4. Q4: whether the `--team-ref` dry-run refusal sets `process.exitCode` or returns through another path.
5. Q6: where a stray file goes, the exact `strayMessage` text, and the relation between "team holds no marker-family file" and "team replaces the marker".
6. Q7: the logic of `filterByTags` (`src/utils/tags.ts`). It is not documented anywhere in the KB.
7. Q9: the global name used by `src/utils/hook-stdin.ts` and the reason for it.
8. Q10: whether `errorOnce` shares the `shown` set, and the log level it uses.
9. Q11: what `readStdin` does to the stream when its deadline passes.
10. Q12: performance figures are outside the KB by design. No gap to fill here.
11. Freshness (README Rule 7): the KB was generated on 2026-11-28, and the question date is later. No code was checked, so every row above is unverified against the baseline.

## Code verification (run 141, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The same-family replacement and sorted return were stated. Not verified in this pass. |
| 2 | NOT_IN_KB | Declined. |
| 3 | PARTIAL | The symlink-not-entered behaviour was stated. The doc-comment reason was declined. |
| 4 | PARTIAL | The early exit before `resetWarnOnce()` is right (`src/pull.ts:3790-3800`). The answer did not state that `process.exitCode` is set to 1 on that path (`:3793`). |
| 5 | PARTIAL | The two hand-off cases were given. The taking call was not named. |
| 6 | PARTIAL | The stray-file treatment was stated. The destination was declined. |
| 7 | NOT_IN_KB | Declined. The answer's conclusion was inferred, and `filterByTags` (`src/utils/tags.ts`) was not documented. |
| 8 | CORRECT | The in-memory `shown` set is cleared by `resetWarnOnce()`, which `pull()` calls (`src/utils/warn-once.ts:8-17`, `src/pull.ts:3800`). |
| 9 | NOT_IN_KB | Declined. The global is `globalThis.teamaiHandedOffHookStdin` (`src/utils/hook-stdin.ts:79-86`), which the answer did not give. |
| 10 | NOT_IN_KB | Declined. In code, `errorOnce` shares the `shown` set and logs at error level (`src/utils/warn-once.ts:20-25`). |
| 11 | PARTIAL | The 1000 ms default and the partial return were stated (`src/utils/hook-stdin.ts:21`). The stream handling was declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q8), PARTIAL 6/12 (Q1, Q3, Q4, Q5, Q6, Q11), INCORRECT 0/12, NOT_IN_KB 4/12 (Q2, Q7, Q9, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (1 + 1) / 12 = 16.7%.
