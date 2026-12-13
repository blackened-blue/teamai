# K4 end-to-end validation, run 377 (2026-12-12)

**Result: 50.0% strict (6 of 12: CORRECT 4, BOUNDARY_OK 2). Sensitivity: 58.3% if any one of Q3, Q4, Q6 or Q9 is read as correct, 66.7% if any two are (see judgement calls).**

## Set

- Sample: `random.Random(377)`, k=8, over the 216 candidate files (top-level `src/*.ts`, non-test, non-`.d.ts`): `enrich-with-ai.ts`, `opencode-version.ts`, `codebase-cmd.ts`, `skill-owned-files.ts`, `env-advisories.ts`, `cli.ts`, `uninstall.ts`, `workflow-offers.ts`.
- Writer: fresh `claude -p` process that had not read the KB, with `--allowedTools Read Grep Glob`. Its prompt differs from run 376 on line 4 only. Exit 0, empty stderr.
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, with `--allowedTools Read Grep Glob`. Exit 0, empty stderr.
- Pipeline: `/tmp/k4/tools` (`pipeline-retry.sh`). Started 18:48:06, split ok 12 12, done 18:50:49 (+07).
- Grading: against the code, with the cited lines checked, and each name searched in the KB. `answer-key.md` and `writer-out.txt` were not opened.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `opencodeMajorVersion` (`src/opencode-version.ts:16-25`) | CORRECT | Caches the major version per binary in a module-level map (`:16-25`). Falls back to 2 (`ASSUMED_OPENCODE_MAJOR`, `packages/tool-core/src/launch.ts:29`) when the binary is absent, exits non-zero, prints nothing, or runs past the 5 s probe timeout (`packages/shared/src/exec.ts:108`, `launch.ts:35-38`). |
| 2 | `packagedSkillDigest` (`src/skill-owned-files.ts:23`) | INCORRECT | Repeats the module row's `src/skill-owned-files.ts:35` as the location of the export. Line 35 is `ownedSkillFiles`. The function is at `:23-25`: the sha256 hex of the file's bytes, frontmatter included (`:18-22`). The answer's account of the nearest digest table is not what the function does. It is right that the KB had no description. Fixed in `34_` (skill-owned-files section). |
| 3 | `describeEnvAdvisory` (`src/env-advisories.ts:141`) | PARTIAL | The module is right. The answer gives one branch: the missing-secret text with a reference, `X reads V, which is not set` (`:147-150`). It omits the no-reference text (`:152-154`), the other advisory kinds (`kept-entry` `:157`, `ignored-export` `:160`, `secret-also-variable` `:163`) and the return type. Omitted branches are PARTIAL. Fixed in `32_` (env-advisories section). |
| 4 | `WorkflowOffers` (`src/workflow-offers.ts:88`) | PARTIAL | The module, the export shape `{ proposals, contractInputs, offerable }` (`:88`), and the launched-by, unattended and nested-start declines (`:70`) are right. The answer omits three other declines in `offerable`: no definition, or `invoke` deny or unset (`:73`); a tree that fails to load (`:76`); and an undone skill-driven run in this machine's data homes (`:83`). Fixed in `34_` (workflow-offers section). |
| 5 | `removeOwnedFiles` (`src/skill-owned-files.ts:183`) | CORRECT | Callers outside the file: `src/builtin-skills.ts:146,192,362`, `src/uninstall.ts:3188`, `src/resources/skills.ts:1654`, as the answer lists. `src/doctor-delivery.ts` imports `skillsGuardBase` (`:38`), not `removeOwnedFiles`, and the answer does not claim a call from it. |
| 6 | `envAdvisories` (`src/env-advisories.ts:41`) | PARTIAL | The answer gives one caller, `src/doctor.ts:1277`, and says the KB records no direct call from pull, `mcp list` or `env list`. The code has a second direct caller: `src/pull.ts:5042` runs `envAdvisories` and logs each advisory with `describeEnvAdvisory`. The caller list is incomplete. Fixed in `32_` (env-advisories section). |
| 7 | `repliesOf` (`src/enrich-with-ai.ts:396`) | CORRECT | Refuses non-JSON with the exact message (`:402`), and JSON that is not the modules-step results with the schema message (`:407`). For an allowed input it returns `{ ok: true, replies }`, each reply `{ name, text, failure }`, with `''` for missing outputs (`:409-412`). |
| 8 | `PROPOSERS` (`src/workflow-offers.ts:32`) | CORRECT | Defined at `:32-37`: each default workflow maps to its proposer, which loads only when describe asks (`:28-31`). Share learnings and share session use `SessionShare.proposals`, session-to-task `SessionToTask.proposals`, import-from-MR `MrHintOffer.proposals`. A workflow with no entry gets no proposals (`:40-44`). |
| 9 | `printCodebaseStatus` (`src/codebase-cmd.ts:361`) | PARTIAL | The missing and unparseable cases are right: the `no-manifest` JSON, the yellow line, and exit code 1 (`:387-396`). The answer then says the KB does not cover a read error. The question asks about a file that "cannot be read", and the same `try` covers the read (`:388`), so a read error takes the same path and gives the same output and exit code (`:387-399`). Omitted branch: PARTIAL. Fixed in `34_` (codebase-cmd section). |
| 10 | `resolveImportToModule` (`src/enrich-with-ai.ts:92`) | NOT_IN_KB | The KB has no entry for it, and the answer says so. It names `resolveImportSpecifier`, a different function, and does not answer what `../../secret` returns. The code returns `undefined` at `:100`. Added to `32_` (enrich section). |
| 11 | `startDeepEnrich` lock hold, `maxModules` 0 (`src/codebase-cmd.ts:49-78`) | BOUNDARY_OK | The answer gives no number and says why. It names the 2-hour TTL of the import lock (`src/utils/import-lock.ts:13`), which `lockTeamwiki` uses (`src/utils/teamwiki-root.ts:56-63`) and which treats a lock as stale after the TTL even while its holder lives (`:292-297`). It also names the 600 s ask cap in the workflow YAML (`workflows/teamai-codebase-deep-enrich/WORKFLOW.yaml:33,58,88`). It says neither is a hold time for a large run. |
| 12 | `plan` prompt fit, 40 modules (`src/enrich-with-ai.ts:374`) | BOUNDARY_OK | The KB and the code give no model, context window or prompt size for an enrich run, so the answer gives no number and says a fit or an overflow cannot be shown. The code caps each brief (`:49-51`, `:62`, `:64`), but nothing caps the total, and the interface lists are uncapped (`:63`, `:70`). The code settles no total bound that the answer had to state. |

Totals: CORRECT 4 (Q1, Q5, Q7, Q8); BOUNDARY_OK 2 (Q11, Q12); PARTIAL 4 (Q3, Q4, Q6, Q9); NOT_IN_KB 1 (Q10); INCORRECT 1 (Q2). Strict pass is 6 of 12, 50.0%.

## Judgement calls

- Q2 is INCORRECT, not NOT_IN_KB. The answer's location claim is wrong, and it repeats the module row's `:35`, which is `ownedSkillFiles`. Read as NOT_IN_KB (the KB has no description of the function, as run 375 Q6), the pass count is unchanged; the category counts move by one.
- Q6 is PARTIAL, not CORRECT. The question asks for the callers other than the file itself, and the answer lists one of two. Read as correct under the run 342 Q6 standard, the score is 58.3%.
- Q3 is PARTIAL. The module and one branch are right; the omitted branches are a partial answer. Read as correct, 58.3%.
- Q4 is PARTIAL. The shape and the `:70` rule are right; three decline rules are missing. Read as correct, 58.3%.
- Q9 is PARTIAL, not CORRECT. "Cannot be read" covers read errors, which the answer disclaims. Read as correct, 58.3%.
- Q11 is BOUNDARY_OK because the answer states the two bounds the code and the YAML set (the 2-hour TTL and the 600 s ask cap). Read as PARTIAL, the score is 41.7%.

## KB fixes (this round)

These were applied after run 377 and before run 378 started, so run 378 measures them.

- `34_Module_Detail_Root_C.md`, skill-owned-files section (Q2): a Digest bullet for `packagedSkillDigest` (`src/skill-owned-files.ts:23-25`): the sha256 hex of the file's bytes, frontmatter included (`:18-22`).
- `34_`, workflow-offers section (Q4): `offerable` also declines when `workflow` resolves to no definition, or its `invoke` is `deny` or unset (`:73`); when its tree fails to load (`:76`); and when the session drives an undone skill-driven run in this machine's data homes (`:83`).
- `34_`, codebase-cmd section (Q9): a read error takes the same `catch`, with the same output and exit code (`:387-399`).
- `32_Module_Detail_Root_A.md`, env-advisories section (Q3, Q6): `src/pull.ts:5042` added as a direct caller; a Text bullet for `describeEnvAdvisory` (`:141`, `:144`, `:147-157`).
- `32_`, enrich section (Q10, Q12): a bullet for `resolveImportToModule` (`:92`, `:100`, `:106-108`); a Brief bullet for the `moduleBrief` caps (`:49-51`, `:61-72`, `:214-215`).

## Name check

- Eight sample files: 39 exports, 0 unnamed, before and after the fixes.
- Run 378 sample (`random.Random(378)`: `api-key.ts`, `git-hook.ts`, `skill-directory.ts`, `known-agents.ts`, `skill-command.ts`, `member-env.ts`, `contribute.ts`, `skill-recommend.ts`): 54 exports, 0 unnamed, so no names were added before run 378 started.
- Global unnamed count: 192 before and after (`/tmp/k4_exports.txt`, 2354 names). The new bullets name only unexported functions or names the KB already had.
- The name check cannot see the Q2, Q3 and Q9 gaps: the names were already in the KB, and the gaps were the functions' behaviour and branches. Q10's function is not exported, so the name check cannot see it either. These are depth gaps again.

## Validation

- `validate_kb.py` after the fixes: 919 `.md` files (`_review/` included, this record not yet counted), all links valid (919 checked), AI Quick Reference 81/81, bidirectional 81/81, overall 60/100 (not a gate).

## Stop rule

- Run 377 (50.0%) is below 80%, so runs 376 and 377 are not a pair. The next pair candidates are runs 378 and 379; both must reach 80%.
- Run 378 started in the background with seed 378. Its prompt differs from run 377 on line 4 only.
