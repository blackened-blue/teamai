# K4 E2E validation, run 134

Source: `_review/k4-questions-run134.md` (12 questions). Method: knowledge base only. Routing from `README.md`: Rule 1 (component internals), Rule 4 (values and "can it be done"), and the "file-level detail for one module" row. No file in the source repository was read. Answers below come from the knowledge base alone; code verification is left for a later pass.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `33_Module_Detail_Root_B.md`, section `omp-hooks.ts`; `10_Hooks_Design.md`, IF-02 | The extension file is `teamai-hooks.ts` under `hookAdapterDir('omp-extension')`; the KB does not give the marker string or the helper that checks it (partial). | not checked | pending |
| 2 | 1 (component responsibility) | `42_Module_Detail_Tool_Packages.md`, section `tool-zcode` (`src/definitions.ts`); `33_Module_Detail_Root_B.md`, section `instruction-targets.ts` | KB gives a 32 768 **byte** limit on ZCode project hook output (`definitions.ts:16-17`), not a character limit on an instruction channel; the copying module and the no-limit default are not in the KB (partial, term mismatch). | not checked | pending |
| 3 | 1 (component responsibility) | `33_Module_Detail_Root_B.md`, sections `hooks.ts` and `omp-hooks.ts`; `33_Module_Detail_Root_B.md`, section `hooks.ts` (caller line 3976) | `injectOmpHooks` (`omp-hooks.ts:317-323`) is the writer and uses `writeIfChanged`; the installed-check function in `hooks.ts` is not named, and the KB does not state the write result when content is already current (partial). | not checked | pending |
| 4 | 2 (call relationships) | `18_CLI_Behaviour_Machine_and_Hooks.md`, section `teamai uninstall` (What it removes); `34_Module_Detail_Root_C.md`, section `uninstall.ts` | KB cites only the OMP adapter-file step at `src/uninstall.ts:2114`; the scanned directories, the per-directory function and its argument are not recorded (declined in part). | not checked | pending |
| 5 | 2 (call relationships) | `07_Resource_Sync_Design.md`, Flows A and C; `33_Module_Detail_Root_B.md`, sections `pull.ts` and `instruction-targets.ts` | KB names the gates `instructionHookChannelInstallable` (`instruction-targets.ts:343-358`) and the skip for unmet gates (`:450`), but not the function in `src/pull.ts` that evaluates each condition (partial). | not checked | pending |
| 6 | 3 (allowed or refused) | `33_Module_Detail_Root_B.md`, section `omp-hooks.ts` | No: `injectOmpHooks` skips and warns when a file exists without the teamai marker (`omp-hooks.ts:317-320`) and does not write it. | not checked | pending |
| 7 | 3 (allowed or refused) | `42_Module_Detail_Tool_Packages.md`, section `tool-zcode`; `33_Module_Detail_Root_B.md`, section `instruction-targets.ts` | Declined: the KB does not cover the ZCode project instruction limit, whether pull counts ZCode as reached, shortening, an `AGENTS.md` fallback, or the message-building function. | not checked | pending |
| 8 | 4 (where data is stored) | `42_Module_Detail_Tool_Packages.md`, section `tool-dsh` (`src/definitions.ts`) | KB names the hook adapter id `dsh-hooks` at user level only; the adapter directory relative to the home and dsh home, and the file that points dsh at it, are not recorded (declined in part). | not checked | pending |
| 9 | 4 (where data is stored) | `33_Module_Detail_Root_B.md`, section `hermes-config.ts` (`hermesContextFileBudget`) | Read from `<home>/config.yaml` (home = `toolHome('hermes')`), key `context_file_max_chars` when it is a positive number; default `20_000` when the file cannot be parsed (`hermes-config.ts:20-36`). | not checked | pending |
| 10 | 5 (error or failure) | `33_Module_Detail_Root_B.md`, section `omp-hooks.ts`; `pull.ts` section (no OMP path) | The `injectOmpHooks` skip-and-warn behaviour is recorded; whether OMP is added to the unwritten list, the exact message, and its log level are not recorded (partial). | not checked | pending |
| 11 | 5 (error or failure) | `18_CLI_Behaviour_Machine_and_Hooks.md`, section `teamai uninstall`; `34_Module_Detail_Root_C.md`, section `uninstall.ts` | Declined: no error path for OMP extension removal is recorded; the KB covers only whole-teardown exit codes (`uninstall.ts:4350-4351`). | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, section "Cognitive boundary declaration" (Coverage and Explicitly not covered) | Declined: the KB has no timing or latency figures and no measured runs; it cannot give a per-call time, machine, or OMP version. | not checked | pending |

## KB gaps

- **OMP marker and helper (Q1, Q6):** the teamai marker string for `teamai-hooks.ts` and the helper that checks it are not named in any routed document.
- **OMP in the tool package list (Q1, Q3, Q4, Q10):** `omp` is a tool id in `04_Tool_Adapters_Design.md` but has no family section in `42_Module_Detail_Tool_Packages.md` and is absent from the 17-family list in `04`.
- **Installed-check and write result in `hooks.ts` (Q3):** the function that decides OMP is installed (`hooks.ts:3976`) is not named, and `writeIfChanged` behaviour on unchanged content is not defined in the KB.
- **Uninstall OMP removal (Q4, Q11):** the scanned directories, the per-directory function, its argument, and the error handling for a failed extension removal are not documented.
- **Pull reached-tools logic (Q5, Q10):** the `src/pull.ts` function that decides whether a session-hook tool is reached, and the OMP unwritten-list path with its message and log level, are not documented.
- **ZCode instruction channel (Q2, Q7):** the KB records a 32 768-byte limit on hook output, not a character limit on the instruction channel. The module that copies the limit into the pull hook list, the no-limit default, the over-limit behaviour, and the explanation message are all missing.
- **dsh adapter location (Q8):** the adapter directory and the pointer file in the dsh home are not recorded.
- **Documentation conflict (Q3, Q6):** `10_Hooks_Design.md` cites the `injectHooksToAllTools` call from pull at `src/pull.ts:3733`, while `33_Module_Detail_Root_B.md` cites `src/pull.ts:3717`. Neither is verified against the code at this point.
- **Performance (Q12):** no timing data exists, by design (cognitive boundary). Not a gap to fill from this KB.

## Code verification (run 134, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The OMP extension file is named. The teamai marker string is `[teamai]` (`src/omp-hooks.ts:53`), which the answer did not give. The checking helper was declined. |
| 2 | PARTIAL | The ZCode limit is 32768 and is in bytes (`packages/tool-zcode/src/definitions.ts:16-17`). The answer flagged the term mismatch. The copying module was declined. |
| 3 | PARTIAL | `injectOmpHooks` is the writer and uses `writeIfChanged` (`src/omp-hooks.ts:323`). The installed-check function was declined. |
| 4 | NOT_IN_KB | Declined. |
| 5 | NOT_IN_KB | Declined. The pull function that evaluates the gates was not named. |
| 6 | CORRECT | With a foreign file present, `injectOmpHooks` logs a warning and returns without writing (`src/omp-hooks.ts:317-320`). |
| 7 | NOT_IN_KB | Declined. |
| 8 | NOT_IN_KB | Declined. The dsh adapter directory and pointer file were not recorded. |
| 9 | CORRECT | The key is `context_file_max_chars`, and the default when unparseable is 20000 (`src/hermes-config.ts:20`, `:34-36`). |
| 10 | PARTIAL | The skip-and-warn behaviour was given. The unwritten-list effect and the message were not. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q6, Q9), PARTIAL 4/12 (Q1, Q2, Q3, Q10), INCORRECT 0/12, NOT_IN_KB 5/12 (Q4, Q5, Q7, Q8, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
