# K4 E2E validation, run 159

Source: knowledge base only (`README.md` routing, then the routed documents). No file in the teamai-cli source repository was read. Questions: `_review/k4-questions-run159.md`. KB baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (KB generated 2026-11-28).

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md, section 2 Checkout roles (Purpose, Entry points, Corrupt file on read); 32_Module_Detail_Root_A.md, checkout-roles.ts section | `withCheckoutRole` (checkout-roles.ts:105) applies the recorded role to the config on load; if the file is unreadable it warns once and returns the config without a role (partial: the KB does not say whether the member's own `stepRole` is cleared in that case) | not checked | pending |
| 2 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, runtime-sandbox, journal-root.ts section (sandboxJournalRoot, lines 829-831) | Adds the segment `sandbox` (`runtimeStateRoot(home)/sandbox`); its comment says the module loads nothing else of the runtime (summary only; comment wording not recorded) | not checked | pending |
| 3 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md, tool-zcode, src/index.ts section; 29_Module_Index_Packages_A.md, tool-zcode rows | Partial: the KB records the ZCode family entry as having no launch, sessions, tokens or detector. It does not record which export fields are `{}` in index.ts, nor the doc comment. Only facts.ts (`platforms: {}`, `detect: {}`) is recorded | not checked | pending |
| 4 | 2 (call relationships) | 14_Uncovered_Modules_Design.md, section 2 Checkout roles (Entry points); 32_Module_Detail_Root_A.md, config.ts section | Partial: the KB records only that `withCheckoutRole` is called from config.ts:145 through `applyRoleAssignment`. The two calls in sequence and the return value are not recorded (declined for these) | not checked | pending |
| 5 | 2 (call relationships) | 18_CLI_Behaviour_Machine_and_Hooks.md, uninstall (home-only path); 34_Module_Detail_Root_C.md, uninstall.ts section | Declined: `removeHome`, `removeSandboxWarm` and the call sites of `removeAllBut` are not in the KB. The KB says sandbox warm images are removed when their state is not kept (uninstall.ts:4555-4559), before `~/.teamai/` is deleted, but gives no second condition and no ordering against `removeAllBut` | not checked | pending |
| 6 | 3 (allowed or refused) | 42_Module_Detail_Tool_Packages.md, tool-trae, src/definitions.ts section; 04_Tool_Adapters_Design.md | Partial: no user-scope agent read path is declared (user agents `unknown`, definitions.ts:22). The recorded code comment (:19) is about project `.trae/agents` and the Beta subagents switch, not the user-scope value. The KB has no "workflow agents" concept for trae | not checked | pending |
| 7 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md, section 2 Checkout roles (Apply, withCheckoutRole) | No. `withCheckoutRole` acts only on a project config that has a `projectRoot` (checkout-roles.ts:108), so a user-scope config is never given a copy's `stepRole` through it | not checked | pending |
| 8 | 4 (where data is stored) | 14_Uncovered_Modules_Design.md, section 2 (What the module owns; Files read and written); section 8 (state file scope note) | `<data home>/checkout-roles.json` (types.ts:4023-4025). The key is the checkout's real path, or the resolved path if that fails; clone.ts passes the workspace root and role-copy.ts the copy directory. Partial: the KB does not spell out the project data-home directory | not checked | pending |
| 9 | 4 (where data is stored) | 41_Module_Detail_Packages_Core.md, runtime-sandbox journal-root.ts section and runtime-protocol state-root.ts (runtimeStateRoot, lines 412-413) | `H/.teamai/runtime-state/sandbox`, since `runtimeStateRoot(home)` is `<home>/.teamai/runtime-state` and the sandbox journal root adds `sandbox` | not checked | pending |
| 10 | 5 (error or failure) | 14_Uncovered_Modules_Design.md, section 2 (Corrupt file, on write; Callers) | `recordCheckoutRole` returns `{ kind: 'unreadable', file, error }` and does not touch the file, so it does not rewrite it. clone.ts:681-683 then turns that into an undelivered result with kind `role_file` | not checked | pending |
| 11 | 5 (error or failure) | 14_Uncovered_Modules_Design.md, section 2 (Write, lock); 32_Module_Detail_Root_A.md, checkout-roles.ts section (lock wait, busy lock) | Returns `{ kind: 'busy', lock }` once the lock is still held after the wait. The wait is 50 attempts, 100 ms apart (`CHECKOUT_ROLES_LOCK_WAIT`, checkout-roles.ts:20). Whether 50 is the total number of tries is not settled: `withFileLock` is listed as not verified | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, "Explicitly not covered": performance, load and latency figures | Declined: the KB has no measured timing for `withCheckoutRole` or any other step, and the README says benchmarks are described, not measured | not checked | pending |

## KB gaps

- `applyRoleAssignment` in `src/config.ts`: only its call to `withCheckoutRole` (config.ts:145) is recorded. Its other call and return value are not.
- `src/uninstall.ts`: `removeHome` and `removeSandboxWarm` are not named. The home-only path is recorded as a summary, and the call sites of `removeAllBut` are not, so the order of steps and their conditions cannot be stated.
- Doc comment wording is not recorded for the ZCode `index.ts`, the trae user-scope agents (:22, reason per :19), or `journal-root.ts` (only a summary).
- ZCode `index.ts` export: the empty-object fields are not recorded. Only the `facts.ts` ones are.
- trae: the KB has no notion of "workflow agents" for trae.
- `runtime-sandbox` and `runtime-protocol` are outside the scope of module index 30 (`30_Module_Index_Packages_B.md`, line 115). They are covered only in `41_Module_Detail_Packages_Core.md`, so file-level detail there is a summary.
- The project-scope data-home directory is written only as `<data home>` for `checkout-roles.json`.
- Open in `14_Uncovered_Modules_Design.md`: `withFileLock` retry semantics (50 attempts), and whether an unreadable `checkout-roles.json` clears a member's `stepRole` on load.
- Q12 is outside the KB by design (performance figures), not a defect. The KB baseline is `56fabd9e`; code claims were not checked against the current source (column "Code verification" left as not checked).

## Code verification (run 159, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `withCheckoutRole` is right (`src/checkout-roles.ts:105`). The member's `stepRole` is stripped first (`:106`), so an unreadable file returns the config without a role. The warn-once detail was not checked. |
| 2 | CORRECT | `sandboxJournalRoot` adds `sandbox` under `runtimeStateRoot(home)`. The doc comment says the module loads nothing else of the runtime (`packages/runtime-sandbox/src/journal-root.ts:4-12`). |
| 3 | PARTIAL | The empty-object fields and the doc comment in `packages/tool-zcode/src/index.ts` were declined. |
| 4 | PARTIAL | `applyRoleAssignment` runs `assignMemberRoles` first, then `withCheckoutRole`, and returns the second result (`src/config.ts:141-146`). The answer declined the sequence. |
| 5 | NOT_IN_KB | Declined. The code calls `removeSandboxWarm` at `src/uninstall.ts:4564` inside the removal path. |
| 6 | PARTIAL | The Beta-switch comment is right (`packages/tool-trae/src/definitions.ts:19`). The user-scope reason is a different comment, which says the docs give `~/.trae-cn/agents` and nothing shows `~/.trae/agents`. The answer missed it. |
| 7 | CORRECT | The condition is `config.scope !== 'project' || config.projectRoot === undefined`, so a user-scope config returns with `stepRole` stripped (`src/checkout-roles.ts:108`). |
| 8 | PARTIAL | The file path and the key rule were stated. The project data-home directory was not spelled out. |
| 9 | CORRECT | `H/.teamai/runtime-state/sandbox` (`packages/runtime-sandbox/src/journal-root.ts`, `packages/runtime-protocol/src/state-root.ts`). |
| 10 | PARTIAL | The `unreadable` return shape is right (`src/checkout-roles.ts:26`). The `clone.ts` mapping and the no-rewrite claim were not checked. |
| 11 | PARTIAL | `CHECKOUT_ROLES_LOCK_WAIT` is `{ attempts: 50, delayMs: 100 }` (`src/checkout-roles.ts:20`). The answer said the total-tries question was unsettled. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q2, Q7, Q9), PARTIAL 7/12 (Q1, Q3, Q4, Q6, Q8, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q5), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
