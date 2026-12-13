# K4 E2E validation, run 166

Answers come from the knowledge base only. Routing: README.md routing table, then the component document, the module index and module detail for file-level questions. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 22_Module_Index_Root_B.md (row src/opencode-version.ts); 33_Module_Detail_Root_B.md §opencode-version.ts (:720-723) | Memo is a per-process Map keyed by binary name (the cached promise of opencodeMajorVersion); the header-comment reason for a separate module is not recorded, so that part is declined. | not checked | pending |
| 2 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md §runtime-protocol state-root.ts (:410-412) and §runtime-paseo main.ts (:439); 42 not needed | runtimeStateRoot(home) in packages/runtime-protocol/src/state-root.ts returns <home>/.teamai/runtime-state; `teamai uninstall` removes it; runtime-paseo (journal at .../paseo) and runtime-sandbox (journal-root.ts :829-831, .../sandbox) place folders under it; runtime-t3 is not confirmed in the KB. | not checked | pending |
| 3 | 1 (component responsibility) | 01_Shared_Utilities_Design.md §exec.ts (probeVersion :122); 41_Module_Detail_Packages_Core.md §exec.ts (:122-148) | probeVersion creates a mkdtemp folder `teamai-version-*` under the OS temp dir, points XDG_DATA/CACHE/STATE into it, and removes it with rm -r in a finally block (:146). | not checked | pending |
| 4 | 2 (call relationships) | 33_Module_Detail_Root_B.md §opencode-version.ts (Callers line, confined-launch.ts:169-170); 42_Module_Detail_Tool_Packages.md §tool-opencode src/launch.ts (:41) | The KB names the call site (workflow/confined-launch.ts passes it as opencodeMajor) and that OpenCode launch adds --standalone at major 2 or later; it does not record the condition for asking the host or any value for other tools, so those parts are declined. | not checked | pending |
| 5 | 2 (call relationships) | 32_Module_Detail_Root_A.md §dsh-hooks.ts (:128-130, :150-153, callers); 10_Hooks_Design.md §Architecture (reconcileHooks :3501) | The KB gives reconcileDshHooks's skip rules and callers but not the calls after reconcileHooks or which of them rewrite cordis.patch.yml; declined. | not checked | pending |
| 6 | 3 (allowed or refused) | 04_Tool_Adapters_Design.md §Core Flows and §Common Issues (step.ts:108, STEP_LAUNCH_ADAPTERS src/tools.ts:52); 42 §tool-kiro (definitions.ts:29); 08_Workflow_Engine_Design.md §Error codes (tool_unsupported) | A step naming kiro is refused with tool_unsupported unless kiro is in STEP_LAUNCH_ADAPTERS, which the KB lists as claude, codex, opencode, codebuddy, agy (kiro absent); whether the run record keeps kiro as the tool is not documented (08 describes RunState only). Partly answered. | not checked | pending |
| 7 | 3 (allowed or refused) | 42_Module_Detail_Tool_Packages.md §tool-qoder (definitions.ts:74; launch.ts comment :3); 04 §Interface Design (ToolDescriptor launch field, definition.ts:451) | No: Qoder CN has `launch: 'none'` and no launch profile; the descriptor's `launch` field decides, and only qodercli has a launch profile in the KB. | not checked | pending |
| 8 | 4 (where data is stored) | 41_Module_Detail_Packages_Core.md §runtime-paseo main.ts (:439) and §runtime-protocol state-root.ts (:7-9); 01_Shared_Utilities_Design.md §home.ts (getUserHome, home.ts:42-44) | The Paseo journal is at H/.teamai/runtime-state/paseo, under the root returned by runtimeStateRoot (state-root.ts); this holds only when no install-home override is set. | not checked | pending |
| 9 | 4 (where data is stored) | 32_Module_Detail_Root_A.md §dsh-hooks.ts (:20-23, :61-63, :110-113) and §autocompact-reconcile.ts (:56); 42 §tool-dsh (definitions.ts:7, :22, :25) | The DSH home is ~/.dsh, moved by DSH_HOME; the mount reads cordis.patch.yml under it, but the KB also names hooks.json (DSH_HOOK_CONFIG_FILE) and does not say which file holds the mounted row, so the exact location is uncertain. | not checked | pending |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md §dsh-hooks.ts (:61-63, :110-113); 41_Module_Detail_Packages_Core.md §shared yaml.ts (:16-26) | Not answered: the KB says the mounted check parses the patch file and returns empty when unreadable, and parseYaml throws the first document error, but records nothing on rewrite or run failure for invalid YAML in the DSH mount path; declined. | not checked | pending |
| 11 | 5 (error or failure) | 33_Module_Detail_Root_B.md §opencode-version.ts (:720-723); 41_Module_Detail_Packages_Core.md §shared exec.ts (probeBinary :102-116, timeout 5 s at :108) | A second call for the same binary in the same run returns the cached promise without probing again; a probe that prints nothing or fails resolves to ASSUMED_OPENCODE_MAJOR = 2; the timeout case resolving to 2 is inferred from these two statements, not stated by the KB. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md §Cognitive boundary declaration (Explicitly not covered: performance, load and latency figures; runtime behaviour not verified by running the CLI); 42 §tool-qoder (launch.ts:7) | Declined: the KB has no latency or timing figure for qodercli and records only its headless arguments (`-p <prompt>`), so no seconds value can be given. | not checked | pending |

## KB gaps

- The reason in opencode-version.ts's header comment for living in its own module (Q1) is not recorded.
- The condition under which the confined launch asks for OpenCode's major version, and the value used for other tools (Q4), are not recorded; only the call site at confined-launch.ts:169-170 is.
- The call order inside reconcileDshHooks after reconcileHooks, and which calls rewrite cordis.patch.yml (Q5), are not recorded.
- Whether a workflow step's run record keeps the tool name (Q6): 08 describes RunState without a per-step tool field.
- Conflicting statements on tool_unsupported (Q6): 04 describes it as "no launch profile", while its Common Issues entry and 08 check STEP_LAUNCH_ADAPTERS; kiro has a launch value but is absent from that list, and the KB does not reconcile the two.
- Two accounts of probeVersion (Q3, Q11): 01 says it runs probeBinary with a 5 s timeout; 41 describes its temp folder and XDG variables without mentioning probeBinary. Not reconciled.
- Which file holds the DSH hook row (Q9): dsh-hooks.ts reads cordis.patch.yml for the mount and names hooks.json as DSH_HOOK_CONFIG_FILE; the KB does not explain the split.
- The DSH behaviour on an invalid YAML patch file during mount (Q10) is not recorded.
- The runtime-t3 state folder under runtimeStateRoot (Q2) is not confirmed by the sections read.
- Qoder CLI latency (Q12) is outside the KB by design (no performance or runtime-timing figures).

## Code verification (run 166, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The memo is a module-level `Map<string, Promise<number>>` (`src/opencode-version.ts:8`). The header reason was declined. |
| 2 | PARTIAL | `runtimeStateRoot` is the root, and paseo and sandbox place folders under it. The `runtime-t3` folder was declined. |
| 3 | CORRECT | `probeVersion` makes a `teamai-version-` temp folder (`packages/shared/src/exec.ts:127`) and removes it in `finally` (`:146`). |
| 4 | NOT_IN_KB | Declined. |
| 5 | NOT_IN_KB | Declined. |
| 6 | PARTIAL | `STEP_LAUNCH_ADAPTERS` is `claude, codex, opencode, codebuddy, agy`, which excludes kiro (`src/tools.ts:52`). The run-record question was not answered. |
| 7 | CORRECT | Qoder's definition has `launch: 'none'` (`packages/tool-qoder/src/definitions.ts:74`), so the launch field decides. |
| 8 | CORRECT | Paseo's journal is under `runtimeStateRoot(getUserHome())/paseo` (`packages/runtime-paseo/src/main.ts:32`). |
| 9 | PARTIAL | The mounted row is in `cordis.patch.yml` under the DSH home (`src/dsh-hooks.ts:21`, `:50`). The answer hedged on the location. |
| 10 | NOT_IN_KB | Declined. The code leaves the file alone when it does not parse as a patch list (`src/dsh-hooks.ts:59`). |
| 11 | PARTIAL | The second call uses the cached promise. The probe timeout is 5 s (`packages/shared/src/exec.ts:108`). The timeout-to-2 result was inferred. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q3, Q7, Q8), PARTIAL 5/12 (Q1, Q2, Q6, Q9, Q11), INCORRECT 0/12, NOT_IN_KB 3/12 (Q4, Q5, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
