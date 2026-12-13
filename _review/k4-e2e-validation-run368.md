# K4 end-to-end validation, run 368 (2026-12-12)

**Result: 58.3% strict (7 of 12: CORRECT 7, BOUNDARY_OK 0). Sensitivity: 66.7% if Q9 or Q12 counts as correct; 75.0% if both do.**

## Set

- Sample: `random.Random(368)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `namespace-resolver.ts`, `recall-provenance.ts`, `builtin-skills.ts`, `bridged-team-hooks.ts`, `digest.ts`, `teamai-only-files.ts`, `codebase-freshness.ts`, `mr-hint.ts`. The writer prompt was built from this list.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is run 367's with only the rule-1 file list changed (`diff`: line 4 only). Exit 0, no stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/` (95 `.md` files), with `--allowedTools Read Grep Glob`.
- Pipeline: started 13:54:46, split ok, done 13:56:57 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`; `writer.err` and `answers.err` are empty.
- Grading: against the code, with the cited KB lines checked. `answer-key.md` was not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `resolveNamespacedItems` (`namespace-resolver.ts:146`) | PARTIAL | Exported. The drop of candidates in inactive namespaces (`:166-167`), the order by rank then source (`:152-154`), the single-candidate case (`:182-183`) and the two-candidate conflict rule (`:184-185`) are right. Omitted: a root candidate with one namespace candidate resolves to the namespace item, with `replaces` set to the root (`:190-191`); a root candidate with two namespace candidates is a conflict between the two namespace candidates (`:186-189`); the return is `{ kind: 'resolved', items }` or the first conflict (`:195-202`, `firstConflict` at `:209-213`). Fixed in `33_` (`:845`). |
| 2 | `deployBuiltinSkills` (`builtin-skills.ts:272`) | PARTIAL | Exported. The one shipped skill is right: `skills/` holds only `teamai`. The return is the count of deployed skills (`:397`). Omitted: the skips. A tool with no skills folder (`:290`), a tool not installed (`:293-298`) and an excluded agent (`:305`) get nothing; when no shipped skill is found the tool goes to `toolsMissingSkills` (`:307-310`). A dry run writes nothing (`:342-347`). Legacy trees are pruned only when every shipped skill is in place for that tool (`:389-390`). "To each tool's skills folder" overstates the scope. Fixed in `21_` (row at `:40`). |
| 3 | `runBridgedTeamHooks` (`bridged-team-hooks.ts:376`) | CORRECT | Exported. It runs the tool's team hooks for the event from one Claude-shaped file per tool, and answers in the host's shape. `BridgeReply` has `code`, `stdout` and `stderr` (`:291-295`). It throws when the tool has no bridge (`:379`). Nit: the Hermes first-turn case, which runs `SessionStart` as well (`:394-395`), is not described; the answer did not claim otherwise. |
| 4 | `judgeTeamaiOnlyFiles` (`teamai-only-files.ts:52`) | CORRECT | Exported. Read-only; project scope only (`:53`). Four judges: MCP configs, internal Claude instructions, Codex hooks, OpenCode instructions (`:55-60`). A file is teamai-only only when every judge that names it agrees (`:62-65`). Labels: `tracked`, `teamai-only`, `mixed`, `unknown` (`:68-74`). Nit: a file git says is outside the repo is left out, not labeled `unknown` (`:71-72`). |
| 5 | callers of `annotateCodebaseSourceFreshness` (`codebase-freshness.ts:342`) | CORRECT | The only caller outside the module is `recall.ts:1507`, after the `--check` early return (`:1496-1501`). A failure there marks codebase sources `unknown` (`:1507-1510`). |
| 6 | callers of `readRecallObservation` (`recall-provenance.ts:54`) | NOT_IN_KB | The answer said the KB names no caller. The code has one: `workflow/steps/prompt.ts:657`, which takes `undefined` when the read fails (`.catch(() => undefined)`). Fixed in `34_` (`:102`). |
| 7 | `safeRelativePath` (`codebase-freshness.ts:37`) | CORRECT | Refuses a NUL byte (`:38`); a leading `/` or a drive letter, after backslashes become slashes (`:39-41`); an empty or `.` value unless `allowEmpty` (`:43`); any `.` or `..` segment (`:46`). `docs\guide//intro.md` becomes `docs/guide/intro.md` (`:47-49`). Not exported, and the answer did not say it was. |
| 8 | `BRIDGES` (`bridged-team-hooks.ts:42`) | CORRECT | Not exported. Maps each hook adapter id to a `Bridge`, or to `null` for `dsh-hooks` (`:78`). A `Bridge` has a reply format (`bridge`, `kiro` or `hermes`) and a map from the host's tool names to Claude's (`:35-39`). |
| 9 | `readManifest` (`codebase-freshness.ts:101`) | INCORRECT | Judgement call. An absent file gives `missing` (`:121-127`). But the answer says `missing` needs "no link on its path" to be dangling. The code checks only the manifest path itself: `lstat` there succeeds for a dangling link, and that gives `invalid` (`:123-125`). A dangling link in a parent directory makes both `realpath` and `lstat` fail with `ENOENT`, so the result is `missing`. The answer predicts `invalid` for that case. The KB line `52_:162` had the same gap. Fixed there. If counted correct, it passes. |
| 10 | `takePendingMrHint` (`mr-hint.ts:620`) | CORRECT | With no pending file, the rename fails and the function returns `null` (`:624-628`). It also returns `null` when the hint is off, or when all its MRs were shown already (`:633-637`). The file is moved aside before it is read, so only one prompt takes it (`:621-625`). |
| 11 | `listGitHubMergedMRs` (`mr-hint.ts:350`) | CORRECT | Tries `gh pr list` first, with an 8 s timeout (`:359-368`). Uses the result only when the exit status is 0 and stdout is not empty (`:371`). Otherwise, or when spawning throws, falls back to the REST path (`:385-391`). Which path a member gets depends on `gh` on that machine, which the code cannot settle. The answer says so. |
| 12 | `getRecentSessions` (`digest.ts:210`) | INCORRECT | The verdict is right: no timing, no figure, no measurement. But the answer says the readdir at `digest.ts:213-215` belongs to "a different function". It is inside `getRecentSessions` (`:210-237`; the readdir is at `:215`). The function has no age filter, although its doc comment says "the past week" (`:207-209`), and no cap on the file count. It reads every `.md` file in every user folder (`:215-230`). The KB line `32_:865` gave the lines without the function name. Fixed there. If counted as BOUNDARY_OK, it passes. |

Totals: CORRECT 7 (Q3, Q4, Q5, Q7, Q8, Q10, Q11); PARTIAL 2 (Q1, Q2); NOT_IN_KB 1 (Q6); INCORRECT 2 (Q9, Q12); BOUNDARY_OK 0. Strict pass is 7 of 12, 58.3%.

## Judgement calls

- Q9 is INCORRECT: the answer's rule is wrong for a dangling link in a parent directory. 66.7% if counted correct.
- Q12 is INCORRECT, not BOUNDARY_OK: the verdict is right, but the answer names the wrong function for the readdir. 66.7% if counted BOUNDARY_OK.
- Q2 is PARTIAL: "each tool" is broader than the code, and the skip and prune rules are omitted.
- Q3 and Q4 are CORRECT with nits: the Hermes first-turn case and the outside-repo case are not described, and the answers do not claim otherwise.

## KB fixes (this round)

- `33_Module_Detail_Root_B.md` (`:845`): `resolveNamespacedItems` root replacement, the three-candidate case, and the return shape (Q1).
- `21_Module_Index_Root_A.md` (`:40`): `deployBuiltinSkills` skip and prune rules (Q2).
- `34_Module_Detail_Root_C.md` (`:102`): the `readRecallObservation` caller, `workflow/steps/prompt.ts:657` (Q6).
- `52_Deep_Branches_Round8.md` (`:162`): `readManifest` missing versus invalid, with the dangling-link cases (Q9).
- `32_Module_Detail_Root_A.md` (`:865`): `getRecentSessions` named; no age filter and no cap (Q12).
- `22_Module_Index_Root_B.md` (`:80`, `:81`): the 11 unnamed exports of the eight files, nine in `namespace-resolver.ts` and two in `mr-hint.ts`.

These fixes were applied before run 369 started, so run 369 measures them.

## Name check

- Eight sample files: 66 exports, 11 unnamed before this round (`MRSummary`, `RemoteRepo`, and nine in `namespace-resolver.ts`). 0 after.
- Global unnamed count: 238 before, 227 after (`/tmp/k4_exports.txt`, 2354 names).

## Validation

- `validate_kb.py`: all links valid (911 files; the validator walks the whole KB, `_review/` included); AI Quick Reference 81/81; bidirectional 81/81; overall 60/100 (not a gate).

## Stop rule

- Run 368 (58.3%) is below 80%, so runs 367 and 368 are not a pair. The next pair candidates are runs 369 and 370; both must reach 80%.
