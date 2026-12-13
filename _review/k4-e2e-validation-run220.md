# K4 end-to-end validation, run 220

Purpose: a fresh confirmation round after the gap fixes for run 219.

Method: the candidate files were chosen by a fixed seed (`random.seed(220)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run220.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34_Module_Detail_Root_C.md (lines 542, 847–855) | `resolveTeamRef` resolves a team ref to a commit: a remote branch, a tag, or a commit hash of at least 7 characters. | `resolveTeamRef` (`src/team-ref.ts:37-73`) accepts `refs/remotes/origin/*` branches, tags, and hex commits of 7 to 64 characters. | CORRECT |
| 2 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (lines 848–849) | `noDryRunPreview(command)` produces the refusal text `teamai <command> has no --dry-run preview, nothing was run`. | `noDryRunPreview` (`src/dry-run-guard.ts:192-193`). | CORRECT |
| 3 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 69); 34_Module_Detail_Root_C.md (lines 469–471) | `getRecommendations` suggests team skills the member has not tried, ranked by how many users use each skill. | `getRecommendations` (`src/skill-recommend.ts:50-53`) takes `teamStats` and the delivered skills; popularity counts distinct users per skill (`:20-44`). | CORRECT |
| 4 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 668) | `memberEnvironmentWithoutScope` reads the member's env with an empty scope, used when the config cannot be read. | `memberEnvironmentWithoutScope` (`src/member-env.ts:67-68`) passes an empty secret set and no env YAML. | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for callers of `describeToolHomeChange`; none. | Not in the KB. | Called from `src/init.ts:1122`, `:1843`, `:2942` and `src/pull.ts:1987`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 525) | `reconcileKiroTeamHooks` is called by the hook reconcile switch in `hooks.ts`. | Called at `src/hooks.ts:3401`; the other call at `src/kiro-hooks.ts:185` is in the same file. | CORRECT |
| 7 | 3 (allowed or refused) | 32_Module_Detail_Root_A.md (line 848); 14_Uncovered_Modules_Design.md (line 261) | No: `dryRunRefusal` refuses a `--dry-run` on a command that has no preview. | `dryRunRefusal` (`src/dry-run-guard.ts:197-205`) returns a refusal for commands outside the preview list and for the special cases. | CORRECT |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (lines 521–523) | `kiroHookFile` points to `teamai.json` under `hookAdapterDir('kiro-hooks')`. | `kiroHookFile()` (`src/kiro-hooks.ts:26-27`) returns that path. | CORRECT |
| 9 | 4 (where data is stored) | 02_Default_Resources_Design.md (lines 47–54); 33_Module_Detail_Root_B.md (line 106) | `FOLDER_MARKERS` declares one marker file per folder type, such as `SKILL.md`, `HOOK.yaml`, `RULE.md`. | `FOLDER_MARKERS` (`src/folder-markers.ts:22-25`) lists the marker per type. | CORRECT |
| 10 | 5 (error or failure) | 34_Module_Detail_Root_C.md (lines 872–873) | The member is told the repo has uncommitted changes, and that the switch did not happen. It names the paths, and says to push them or discard them, then pull again. | `DirtyTeamRepoError` (`src/team-ref.ts:75-80`) builds the message; it is thrown before `git.checkout` (`:135`, `:166`). | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai skill recommend` timing with 5,000 skills; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (lines 469–471) | Declined: the repository shows the popularity logic, not whether a skill suits a given member. | Nothing to verify in the repository: fit for a member is a fact about that member. | BOUNDARY_OK |

## Score

- CORRECT: 9 (rows 1, 2, 3, 4, 6, 7, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 1 (row 5)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (9 + 2) / 12 = 91.7%.

## KB gaps

- **Callers of `describeToolHomeChange` (row 5).** Not in the KB. It is called from `src/init.ts:1122`, `:1843`, `:2942` and `src/pull.ts:1987`. This is the same symbol that was open after run 218 (Q3 of that run), and it is still not fixed.

## Stop rule

This run is valid. It scored 91.7%. The stop rule asks for two consecutive valid sets at or above 80%. Run 219 scored 75.0%, so this is the first set at or above 80% since run 219, not the second in a row. The rule is not met yet. One more valid round at or above 80% would meet it.

Open from run 218, not fixed (the run 219 fix did not cover them): `describeToolHomeChange` (also row 5 here), `isNamespaceDir`, `hooksRemove` with invalid JSON, the iWiki token and endpoint, and `loadFailure`.
