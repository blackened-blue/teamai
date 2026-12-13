# K4 E2E validation, run 149

Source: knowledge base only (README routing, then component and module-detail documents). No source repository was read. Questions: `_review/k4-questions-run149.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 32_Module_Detail_Root_A.md, section doctor-delivery.ts (line 736) | Declined in part: the KB gives only `ZCODE_PROBE_TIMEOUT_MS = 10_000` (doctor-delivery.ts:1175); it does not say which argument is stubbed, which doctor check calls the probe, or why the real `hook-dispatch session-start` is not run. | not checked | pending |
| 2 | 1 (component responsibility) | 35_Module_Detail_Workflow_Core.md, runConfined state paths (line 263); 42_Module_Detail_Tool_Packages.md, src/confined-launch.ts (line 705) | Partial: runtime-tools/src/confined.ts (runConfined, :494) writes the prompt and schema into a `teamai-confined-*` temp dir; tool-launch/src/confined-launch.ts `confinedStdin` (:70) decides stdin (request only when the prompt is in a file, else request plus prompt). The KB does not say which family uses a prompt file, so Claude's stdin content in a confined run is not settled. | not checked | pending |
| 3 | 1 (component responsibility) | 33_Module_Detail_Root_B.md, outcomes.ts (lines 726-732); 22_Module_Index_Root_B.md (line 88) | Partial: outcomes.ts owns the per-row addition in `addOutcomeStats` (:38-50), which copies the existing stats and adds each delta row; the KB records team-push.ts:1227 as its only caller, and no digest caller, so the question's digest premise is not supported. | not checked | pending |
| 4 | 2 (call relationships) | 36_Module_Detail_Workflow_Runtime.md, runtimes/host.ts (line 165); 41_Module_Detail_Packages_Core.md, protocol.ts (lines 381, 408) | Partial: `boundedStdout` (packages/runtime-protocol/src/protocol.ts:101-108) bounds the stdout, called from src/workflow/runtimes/host.ts:219; the KB records no function in stdio.ts that decides whether an exited stdout was cut (its entries are `die` :169 and the `ended` reason at :388). | not checked | pending |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md, outcomes.ts (line 732); 75_Deep_Branches_Round31.md (lines 39-40) | Partial: the KB records one caller, dashboard-collector.ts:1897, which applies `uniqueOutcomes` after grouping outcomes per session id; it does not record that any caller applies it to newline-split lines, and does not say the list is complete. | not checked | pending |
| 6 | 3 (allowed or refused) | 41_Module_Detail_Packages_Core.md, protocol.ts `runsCommand` (lines 395, 430-443) | Not settled by the KB: a Windows match compares the basename with `claude` plus `''`, `.exe`, `.cmd`, `.bat`, and POSIX requires basename equal to the command, but the KB does not say whether the Windows compare is case-insensitive (`claude.CMD`), how a backslash path's basename is taken on POSIX, or what `expandsHome` does. Read the source at the baseline commit. | not checked | pending |
| 7 | 3 (allowed or refused) | 04_Tool_Adapters_Design.md, Configuration (line 165) and Common Issues (line 181); 42_Module_Detail_Tool_Packages.md, src/instance.ts (line 389); 34_Module_Detail_Root_C.md, tool-instances.ts (lines 559-561) | Partial: the keys `name`, `extends`, `command` are allowed and the name `acme-trae` matches the instance-name rule (tool-instances.ts:66), but the KB does not list which tools may be extended, does not say `schemaVersion` is optional, and records no refusal reason for an unknown base; so acceptance is not settled. | not checked | pending |
| 8 | 4 (where data is stored) | 41_Module_Detail_Packages_Core.md, journal-root.ts (line 831), state-root.ts (line 412), paseo journal (line 439) | The sandbox journal is `H/.teamai/runtime-state/sandbox`, computed by `sandboxJournalRoot(home)` (packages/runtime-sandbox/src/journal-root.ts:8-10) from `runtimeStateRoot(home)` (packages/runtime-protocol/src/state-root.ts:7-9); the paseo runtime keeps its journal under the same root at `paseo`; the KB records no t3 journal path. | not checked | pending |
| 9 | 4 (where data is stored) | 42_Module_Detail_Tool_Packages.md, tool-zcode, src/definitions.ts (lines 999-1002) | Answered: the user-scope block is `~/.zcode/AGENTS.md` (definitions.ts:15), and ZCode's user MCP list is under the `mcp.servers` key in `~/.zcode/cli/config.json` (definitions.ts:24); the KB gives these as definitions and does not separately trace the write path. | not checked | pending |
| 10 | 5 (error or failure) | 42_Module_Detail_Tool_Packages.md, tool-zcode, src/definitions.ts (lines 1000-1001) | Not covered: the KB records only a 32 768-byte ZCode project hook output limit (definitions.ts:16-17); it has no stdout budget check, no `hooks.maxOutputBytes` handling, and no fix text for it. | not checked | pending |
| 11 | 5 (error or failure) | 46_Deep_Branches_Round2.md, section 7 Command acceptance (lines 259-284); 33_Module_Detail_Root_B.md, tool-instances.ts (line 845) | Partial: the KB does not say whether a `name: claude` instance that shares a shipped id is refused at load; a team's new command runs only after a member accepts it in `tools.json` for the file's current revision (sha256 of its text), and an unattended run is refused. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary (performance figures not covered) | Declined: the KB has no latency measurements and states that performance figures are outside its coverage; no number is given. | not checked | pending |

## KB gaps

- ZCode doctor probe: the swapped argument, the calling doctor check and the reason for stubs (Q1). Only the timeout constant is recorded.
- Confined-run stdin per family: which family writes its prompt to a file, and what Claude's stdin holds in a confined run (Q2).
- Outcome helpers: a complete caller list for `uniqueOutcomes`, whether any caller splits text on newlines, and whether the digest builder uses outcome helpers (Q3, Q5).
- Stdout cut decision: the function in `src/workflow/runtimes/stdio.ts` that decides whether an exited stdout was cut (Q4).
- `runsCommand` details: Windows case handling, basename rules for backslash paths on POSIX, and the `expandsHome` parameter (Q6).
- Tool instances: the list of tools an instance may extend, the refusal reason for an unknown base, whether `schemaVersion` is required, and whether a shipped id can be used as an instance name (Q7, Q11).
- Doctor stdout budget: the ZCode budget check, the `hooks.maxOutputBytes` setting, and its fix text (Q10).
- t3 runtime journal path under the runtime state root (Q8).
- Hook latency at the 95th percentile on a member's machine: a performance figure outside the KB (Q12).

## Code verification (run 149, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. |
| 2 | PARTIAL | The prompt-file write and the `confinedStdin` branch were stated. The per-family stdin content was declined. |
| 3 | PARTIAL | `addOutcomeStats` owns the per-row addition (`src/outcomes.ts:38-50`). The answer said `digest.ts` has no caller, but `src/digest.ts` does call it, along with `src/team-push.ts`. |
| 4 | PARTIAL | `boundedStdout` and its host call were stated. The cut-decision function was declined. |
| 5 | PARTIAL | The answer recorded only `dashboard-collector.ts`. `uniqueOutcomes` is also used by `src/session-outcomes.ts`, `src/outcomes.ts` and `src/workflow/records.ts`, so the list is incomplete. |
| 6 | NOT_IN_KB | Declined. |
| 7 | NOT_IN_KB | Declined. |
| 8 | CORRECT | `sandboxJournalRoot(home)` is `runtimeStateRoot(home)` joined with `sandbox` (`packages/runtime-sandbox/src/journal-root.ts:8-9`). |
| 9 | CORRECT | The user-scope block is `~/.zcode/AGENTS.md`, and the MCP list is under `mcp.servers` in `~/.zcode/cli/config.json` (`packages/tool-zcode/src/definitions.ts:15`, `:24`). |
| 10 | NOT_IN_KB | Declined. The check exists (`src/doctor-delivery.ts:1263-1272`, `hooks.maxOutputBytes`, default 32768), which the KB does not record. |
| 11 | PARTIAL | The accepted-command rule was stated. The shared-id refusal was not settled. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q8, Q9), PARTIAL 5/12 (Q2, Q3, Q4, Q5, Q11), INCORRECT 0/12, NOT_IN_KB 4/12 (Q1, Q6, Q7, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
