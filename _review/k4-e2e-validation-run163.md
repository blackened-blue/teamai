# K4 E2E validation, run 163

Method: answered from the knowledge base only, starting at `README.md` and following its routing. Source repositories were not read. Questions are in `_review/k4-questions-run163.md`. Items the knowledge base does not cover are declined, not inferred.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `22_Module_Index_Root_B.md` (plugin-lifecycle row); `33_Module_Detail_Root_B.md` §plugin-lifecycle.ts; `64_Deep_Branches_Round20.md` (uninstall steps `:7492-7494`) | KB lists plugin-lifecycle exports as reconcilePlugins, PluginDescriptor, commandFingerprint, with no uninstall-all export; the teardown it names is teardownLocalAgentPluginState (local-agent.ts:7270), body not verified; no record of a desired-list comparison. Partly answered. | not checked | pending |
| 2 | 1 (component responsibility) | `30_Module_Index_Packages_B.md` (confined.ts row); `35_Module_Detail_Workflow_Core.md` §confined-launch.ts | KB names runConfined (confined.ts:494) but not the refusal for an unreachable level or the ConfinedEnd converter; declined. Nearest workflow-side names (confinedToolLevel :74; decideConfined hold, confined-place.ts :207-216) are not confirmed as this refusal. | not checked | pending |
| 3 | 1 (component responsibility) | `33_Module_Detail_Root_B.md` §post-pull.ts; `40_Module_Detail_Scorers_Resources_Utils.md` (assertSafePath, :1243) | KB gives the order (existence check :90-93 before containment :96-99) but records no reason for it; the "why" is declined. | not checked | pending |
| 4 | 2 (call relationships) | `33_Module_Detail_Root_B.md` §post-pull.ts; `40_Module_Detail_Scorers_Resources_Utils.md` (:1243) | Calls in order: team config (:83), declared script (:86), existsSync (:90-93), assertSafePath (:96-99), which throws "Path traversal detected"; the error is caught and logged as postPull: skipped (:109-110); runPostPull (:108) is never reached. | not checked | pending |
| 5 | 2 (call relationships) | `33_Module_Detail_Root_B.md` §plugin-lifecycle.ts; `73_Deep_Branches_Round29.md` §3 (Phase B) | KB covers reconcilePlugins reading local state first (:130) and that an uninstall failure only warns with no cooldown write (:212-221); it does not give the ordered dependency calls or the manifest write. Declined. | not checked | pending |
| 6 | 3 (allowed or refused) | No document matched. Searched for get-config, install_cmd, update_cmd, uninstall_cmd, mylab, substitution. | Not covered: no get-config response parsing, substitution variables or these field rules are recorded. Declined. | not checked | pending |
| 7 | 3 (allowed or refused) | `35_Module_Detail_Workflow_Core.md` §confined-launch.ts; `41_Module_Detail_Packages_Core.md` §probeVersion | Not covered: no level-check rule for verified is recorded, and no effect of an empty version probe. probeVersion returns '' only when its temp folder cannot be made (:129). Declined. | not checked | pending |
| 8 | 4 (where data is stored) | `73_Deep_Branches_Round29.md` §3 (PluginState, plugin-lifecycle.ts:24-42); `33_Module_Detail_Root_B.md` §plugin-lifecycle.ts; `64_Deep_Branches_Round20.md` (plugin state kept at :7643) | KB gives PluginState fields and that a ready plugin updates when its version or command fingerprint changes (:153-165), and that plugin state sits in the local-agent home. Not covered: the file name, the fingerprint inputs and order, and which command is excluded. Partly declined. | not checked | pending |
| 9 | 4 (where data is stored) | `35_Module_Detail_Workflow_Core.md` §confined-launch.ts (State paths) | runConfined makes a temp dir under os.tmpdir() named teamai-confined-*, and removes it in finally (confined.ts:495, :524), so a failed run also removes it. | not checked | pending |
| 10 | 5 (error or failure) | `35_Module_Detail_Workflow_Core.md` §confined-launch.ts (Failure conditions) | release failure returns `{ ok: false, code: login_not_written_back, message }` unchanged (:184); the only shape listed with reply is success (:221). The caller therefore gets no reply, inferred from the return shapes; the KB does not state it. | not checked | pending |
| 11 | 5 (error or failure) | `33_Module_Detail_Root_B.md` §post-pull.ts; `18_CLI_Behaviour_Machine_and_Hooks.md` (:153, :713); `41_Module_Detail_Packages_Core.md` (detachChild, post-pull.ts:199) | POST_PULL_BUDGET_SEC is 90 s, the time pull waits. A timed-out team script is not killed, only detached and logged as still running; post-pull uses the same detachChild, which is an inference. The post-pull log line and whether pull reports failure are not recorded. Partly answered. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` §Cognitive boundary, "Explicitly not covered" (performance figures; runtime behaviour not verified) | Declined: the KB has no measured latency or Windows job-object figures, and runtime behaviour was never verified by running the CLI. | not checked | pending |

## KB gaps

- **Plugin teardown on uninstall:** no record of an exported function that removes every tracked plugin. The body of `teardownLocalAgentPluginState` (local-agent.ts:7270) is marked not verified, and no desired-list comparison is recorded.
- **reconcilePlugins call order:** the ordered dependency calls from uninstall attempt to manifest write are not listed. The Phase B uninstall path is only partly covered.
- **Plugin state record:** the storage file name, the fingerprint inputs and their order, and which command is excluded from the fingerprint are not recorded.
- **runtime-tools confined.ts:** the refusal for a tool that cannot reach the requested level, and the ConfinedEnd type and its converter, are not recorded. Two runConfined functions exist (src/workflow/confined-launch.ts:195 and packages/runtime-tools/src/confined.ts:494), and the KB does not say which one answers which question.
- **Confined level rules:** the rule for the verified level and the effect of an empty version probe are not recorded.
- **Post-pull check order:** the KB gives the order of the checks but not the reason for it.
- **Post-pull budget:** the kill behaviour is recorded for team scripts, not directly for post-pull. The post-pull log line, the failure report, and the effect of the interactive option are not recorded.
- **get-config substitution:** no coverage at all of get-config response parsing or its substitution variables.
- **Measured timings (WorkBuddy on Windows):** outside the KB's scope by design.
- **Routing:** the README routing table has no row for plugin-lifecycle or post-pull. They were reached through the module index (`22_Module_Index_Root_B.md`) and the module detail documents (`33_Module_Detail_Root_B.md`). A routing row for them would help the next run.

## Code verification (run 163, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. The uninstall-all function and the desired-list comparison were not answered. |
| 2 | NOT_IN_KB | Declined. The level refusal is in `packages/runtime-tools/src/confined.ts:444-448`. The answer named `runConfined` correctly at `:494` but did not give the refusal. |
| 3 | PARTIAL | The order is right: existence check at `src/post-pull.ts:90`, containment at `:99`. The reason was declined. |
| 4 | CORRECT | Calls in order: `existsSync` (`src/post-pull.ts:90`), `assertSafePath` (`:99`), which throws and is caught and logged as skipped (`:110`). `runPostPull` (`:108`) is not reached. |
| 5 | NOT_IN_KB | Declined. |
| 6 | NOT_IN_KB | Declined. No KB document matched. |
| 7 | NOT_IN_KB | Declined. Code: a non-verified isolation with a `verified` request is refused with `has no verified judge profile` (`packages/runtime-tools/src/confined.ts:444-448`). |
| 8 | PARTIAL | The fingerprint is checked and backfilled (`src/plugin-lifecycle.ts:155`, `:172-175`). The file name and the fingerprint inputs were declined. |
| 9 | CORRECT | `os.tmpdir()` with prefix `teamai-confined-` (`packages/runtime-tools/src/confined.ts:495`), removed in `finally` (`:524`). |
| 10 | PARTIAL | The `login_not_written_back` shape from the release hook is right (`src/workflow/confined-launch.ts:184`). Whether the reply reaches the caller was inferred, not stated in the KB. |
| 11 | PARTIAL | The 90 s budget (`src/post-pull.ts:48`) and the detach-not-kill rule (`:199`) are right. The debug log is at `:200`. The failure report was not answered. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q4, Q9), PARTIAL 4/12 (Q3, Q8, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 5/12 (Q1, Q2, Q5, Q6, Q7), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
