# K4 end-to-end validation, run 380 (2026-12-12)

**Result: 33.3% strict (4 of 12: CORRECT 3, BOUNDARY_OK 1). At most 75.0% under any lenient reading. Run 380 is below 80%, so runs 379 and 380 are not a pair. The pair candidates are now runs 381 and 382.**

## Set

- Sample: `random.Random(380)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `codex-trust.ts`, `hooks-cmd.ts`, `types.ts`, `read-only.ts`, `launch-context.ts`, `push-file.ts`, `workflow-drive.ts`, `workspace-children.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from the run 379 prompt on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Done 19:49:56 (+07).
- Grading: against the code, with the cited lines checked and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `trustCodexHooks` (`src/codex-trust.ts:586`) | INCORRECT | The core is right: it writes `currentHash` as `trusted_hash` (`:609-613`), calls `ensureProjectTrusted` (`:484-496`) and returns `project-untrusted` (`:616`). But it says a requested hook that is not loaded returns `failed`. The code guards that branch with `level !== 'untrusted'` (`:597`), so an untrusted project with a missing hook returns `project-untrusted`. The answer repeats the over-general line of `14_:244`. Fixed in `14_:244`. |
| 2 | `definedDrive` (`src/workflow-drive.ts:34-41`) | CORRECT | `tools` is `{ default: tool, ...tools }` when there is an opened tool, and `runtimes` is set only when `opened` exists. KB `34_:915` and `23_:99` match. |
| 3 | `explainRunMode` (`src/launch-context.ts:43-55`) | CORRECT | The valid-mode-first rule, the `CI` rule and the kept `ignored` match the code. "Its only caller recorded" is true of the KB (`33_:626`). The code has a second caller, `src/dashboard/session-sharing.ts:157`, which the KB now names. |
| 4 | `readWorkspaceChildren` (`src/workspace-children.ts:83-131`) | PARTIAL | The main rules are right: the pass-through for a non-project scope (`:86`), the `children` object (`:125`), self-mode and other-remote children to `leftOut` (`:116-119`), depth 3 and the sort (`:92`). It omits the branches in `45_:32-38`: an unreadable child config goes to `leftOut` (`:100-103`), a child with the workspace's own anchor is skipped (`:109`), and anchors are de-duplicated (`:113-114`). |
| 5 | `assertNotReadOnly` with op `'teamai remove'` | NOT_IN_KB | The KB lists the eight call sites (`34_:51`), including `src/remove.ts:46`, but records no op strings. The answer says so. Fixed in `34_:51`, which now gives each call site's op. |
| 6 | `resolveRunMode` with an env spread from `process.env` | NOT_IN_KB | The answer says "None found", which is false: `src/workflow/conformance-interpreter.ts:299` calls `resolveRunMode({ ...process.env, ...env })`. A false side claim beside a KB gap is still NOT_IN_KB. Fixed in the `33_` launch-context bullets. |
| 7 | `parseInstallScope` refusals and `'workspace'` (`src/types.ts:99-104`) | NOT_IN_KB | The KB says only that `parseInstallScope` maps a string to a scope (`34_:772`), and the answer says so. The code throws `Invalid scope "<value>". Use "workspace" or "user".` (`:102`) for a value outside `user`, `workspace` and `project`, and returns `project` for `workspace` (`:96`, `:104`). Fixed in `34_:772`. |
| 8 | `DEFAULT_TOOL_PATHS` (`src/types.ts:478`) | CORRECT | The claude entry has `.claude/skills` and `.claude/rules`, and codex's user-scope `claudemd` is `.codex/AGENTS.md` (`:492`). `scripts/tool-support.ts:244` builds one row per key. KB `34_:771` and `43_:358` match. |
| 9 | `removeOwnedCodexProjectTrust` with no record | PARTIAL | A missing record is not touched, and the answer says the KB gives no return value. That is true, and the code returns `{ kind: 'kept' }` (`:524`). By the run 342 Q7 precedent this is PARTIAL. Fixed in `14_:238`, which now gives the return shapes. |
| 10 | `destinationOf('../secrets.yaml')` and its exit code | PARTIAL | The refusal is right, and exit code 2 comes from `refuse(destination.refusal, 2)` (`src/push-file.ts:116`, `:87-89`). The answer says the KB gives no refusal shape. The code returns `{ refusal }` (`:66-67`). Fixed in `33_:1065`. |
| 11 | `hooksList` duration with twenty tools | BOUNDARY_OK | The code settles no duration bound on this path. `hooksList` (`src/hooks-cmd.ts:189`) reads settings and artifact files and calls `getHookStatus`. `adapterHookArtifacts` (`:72`) only builds an OpenCode path. The binary probe `opencodeMajorVersion` (`src/opencode-version.ts:16`) is reached only through `opencodeDeliversThroughPlugin` (`src/opencode-hooks.ts:524`), which `hooksList` does not call. The answer gives no number and says why. |
| 12 | `initialize` within 10 s in `openAppServer` | PARTIAL | The answer names the 10 s constant but says the KB does not show that it applies to `initialize`. The code gives every request a 10 s timer, `initialize` included (`request`, `src/codex-trust.ts:369-386`; `:395`), and a failed `initialize` closes the server (`:399-401`). The answer does not state this, so it is PARTIAL, as in run 379 Q11. Fixed in `14_:250`. |

Totals: CORRECT 3 (Q2, Q3, Q8); BOUNDARY_OK 1 (Q11); PARTIAL 4 (Q4, Q9, Q10, Q12); INCORRECT 1 (Q1); NOT_IN_KB 3 (Q5, Q6, Q7). Strict pass is 4 of 12, 33.3%.

## Judgement calls

- Q1 is INCORRECT, not PARTIAL. The answer states an unconditional `failed` rule that the code reverses for an untrusted project, and it repeats the wrong line of `14_:244`, the same pattern as run 379 Q4. Read as PARTIAL, the score is still 33.3%, because both grades fail.
- Q9 and Q10 are PARTIAL, not NOT_IN_KB. Each answer says the KB gives no return value or refusal shape, and that is a gap in one part of an answer whose other parts are right (run 342 Q7 precedent).
- Q11 is BOUNDARY_OK. Checked by reading the path: `adapterHookArtifacts` does not probe the binary, and no timeout is set on the path.
- Q12 is PARTIAL, as in run 379 Q11. The code settles the bound (a 10 s timer on every request), and the answer does not state it.
- Lenient ceiling: 9 of 12 = 75.0%, if every PARTIAL and INCORRECT counted as a pass. Q5, Q6 and Q7 are clear KB gaps, so they cannot pass.

## KB fixes (this round)

These were applied after run 380 and before run 381 starts, so run 381 measures them.

- `14_Uncovered_Modules_Design.md:238`: the `removeOwnedCodexProjectTrust` return shapes (`kept`, `removed`, and the `unavailable` or `failed` results) (Q9).
- `14_:244`: a requested hook that did not load gives `failed` only when the project is not `untrusted` (Q1).
- `14_:250`: the 10 s timer on every app-server request, `initialize` included, and the close after a failed `initialize` (Q12).
- `34_Module_Detail_Root_C.md:51`: the op string of each `assertNotReadOnly` call site (Q5).
- `34_:772`: the `parseInstallScope` refusal and its return values (Q7).
- `33_Module_Detail_Root_B.md`, launch-context callers: `src/dashboard/session-sharing.ts:157` for `explainRunMode` (Q3), and the `resolveRunMode` caller that spreads `process.env` at `src/workflow/conformance-interpreter.ts:299` (Q6).
- `33_:1065`: the `destinationOf` refusal shape `{ refusal }`, and exit code 2 from `pushFile` (Q10).
- `32_Module_Detail_Root_A.md`, codebase-upgrade-wiki.ts section: the `UpgradeCodebaseWikiOptions` interface (`src/codebase-upgrade-wiki.ts:14-18`). Found by the run 381 name check, not by run 380.

## Name check

- Run 380 sample (`random.Random(380)`): 324 exports, 9 unnamed before the round, all in `workspace-children.ts` (`ChildSelection`, `selectedProjects`, `safeDeliveredLearningsNamespaces`, `HeldBackItem`, `unionMemberItems`, `findAncestorWorkspaces`, `OwnedInstructionExcludes`, `ownedInstructionExcludesOf`, `syncWorkspaceInstructionExcludes`). Named in `34_Module_Detail_Root_C.md` before run 380 started. Re-check: 0 unnamed.
- Run 381 sample (`random.Random(381)`: `namespace-resolver.ts`, `models-cmd.ts`, `recall-log.ts`, `bin.ts`, `digest.ts`, `codebase-upgrade-wiki.ts`, `git-exclude-notices.ts`, `secret-store.ts`): 71 exports, 1 unnamed (`UpgradeCodebaseWikiOptions`). Named in `32_` before run 381 started. Re-check: 0 unnamed.

## Validation

- `validate_kb.py` after the run 380 fixes: 922 `.md` files, all links valid (922 checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).
- The prompt for run 381 rebuilt with `/tmp/k4/tools/build_prompt.py` differs from the run 380 prompt on line 4 only. The run 380 prompt rebuilds byte for byte.

## Stop rule

- Run 380 (33.3%) is below 80%, so runs 379 (58.3%) and 380 do not form a pair. Run 378 (91.7%) and run 379 were not a pair either.
- The next pair candidates are runs 381 and 382. Run 381 started in the background (task `bz1x6lo6g`, seed 381).
