# K4 E2E validation, run 175

Questions: `_review/k4-questions-run175.md` (12). Answered from the knowledge base only, starting at `README.md` and following its routing rules. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §4.5 (write-sections registration), §6 (review, pending file); `06_Codebase_Knowledge_Design.md` §Interface | Partial: the KB names `src/review-store.ts` as the module that locks and atomically rewrites `.teamai/pending-review.jsonl`, but does not state that `write-sections` uses it, and does not say which module computes `target.file` (declined). | not checked | pending |
| 2 | 1 (component responsibility) | `42_Module_Detail_Tool_Packages.md` §tool-openclaw (`src/facts.ts`, `src/index.ts`) | `facts` carries the tools and the detector, with `platforms: {}`; `family` adds `tokens: {}` and the `launch` import. The object literal is not quoted, so the exact `family` field list is partly inferred. | not checked | pending |
| 3 | 1 (component responsibility) | `42_Module_Detail_Tool_Packages.md` §tool-openclaw (`src/definitions.ts` line 33 and comment at line 32; `src/detect.ts`) | `src/definitions.ts` sets `sessions: 'none'` (the comment says OpenClaw's rows in `openclaw-agent.sqlite` are not read); the version argv is `openclaw --version` in `src/detect.ts`. | not checked | pending |
| 4 | 2 (call relationships) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §4.5; `06_Codebase_Knowledge_Design.md` §Interface | Declined: the KB records only that `write-sections` is registered at `src/index.ts:1863`; its action body is marked outside the section. `buildDualContext` appears in no routed document. | not checked | pending |
| 5 | 2 (call relationships) | `01_Shared_Utilities_Design.md` §Module map (`home.ts`) and Flow 3 | `getUserHome` returns the value set by `useInstallHome(X)`; `memberHome` does not (it reads `HOME`, then `USERPROFILE`, then `os.homedir()`). The KB does not describe how `expandHome` reaches X, so that part is declined. | not checked | pending |
| 6 | 3 (allowed or refused) | `42_Module_Detail_Tool_Packages.md` §tool-openclaw (`src/definitions.ts` lines 28-29); `04_Tool_Adapters_Design.md` §Interface | Declined for the return value: `mcpScopeFor` is not documented. Partial: OpenClaw's MCP comes only from `mcp.servers` in `~/.openclaw/openclaw.json`, with no project MCP (`definitions.ts:29`). The two descriptor field names are not in the KB. | not checked | pending |
| 7 | 3 (allowed or refused) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §4.5 and §0 (G6) | Declined: the `write-sections` body is outside the KB, so it cannot say whether this reply is refused or which managed sections change. G6 gives only the general rule (`ImportInputError` exits 65). | not checked | pending |
| 8 | 4 (where data is stored) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §6 (review), §4.5 | Partial: queued items live in one file, `<cwd>/.teamai/pending-review.jsonl`, not one file per section. The KB does not give the file path form for each section, what `target.file` is relative to, or the recorded `source`. | not checked | pending |
| 9 | 4 (where data is stored) | `42_Module_Detail_Tool_Packages.md` §tool-openclaw (`src/definitions.ts` lines 10-12, 28); `18_CLI_Behaviour_Machine_and_Hooks.md` header (`~` is the member home) | OpenClaw MCP servers are read from `~/.openclaw/openclaw.json`, key `mcp.servers`, parsed as JSON5. The base is the member home (`~`), and the OpenClaw home can move through `OPENCLAW_STATE_DIR`. | not checked | pending |
| 10 | 5 (error or failure) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §4.5 | Declined: the `write-sections` body is outside the KB, so the state on disk after three empty sections and a missing folder, and the run log, are not documented. | not checked | pending |
| 11 | 5 (error or failure) | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` §6 (note on `patchManagedSection`, `src/section-patcher.ts`) | Declined: the KB states `patchManagedSection` was not read, so handling of an open anchor with no close anchor, and where a new anchor block goes, are not documented. | not checked | pending |
| 12 | 6 (knowledge boundary) | `01_Shared_Utilities_Design.md` and `README.md` cognitive boundary (third-party libraries); `42_Module_Detail_Tool_Packages.md` §tool-openclaw (`definitions.ts:28`) | Declined: the KB excludes third-party libraries, and `json5` behaviour is outside it. It records only that teamai parses `openclaw.json` as JSON5. Check the `json5` package's own documentation. | not checked | pending |

## KB gaps

- **`teamai import write-sections` action body** (`src/index.ts:1863` registration only; `20` §4.5 says the body is outside the section). This blocks Q1 (module for `target.file`), Q4 (call path, `buildDualContext`), Q7 (refusal and changed sections), Q10 (disk state and run log).
- **Managed-section patching** (`src/section-patcher.ts`, `patchManagedSection`, not read in pass). Blocks Q11 (open anchor without close anchor, placement of the new block) and Q7.
- **Link from `write-sections` to the pending-review store.** `20` §6 documents the file and its lock, but not that the import step writes through it. Blocks the exact answer to Q1 and Q8.
- **Pending-review item format.** The per-item file path form, `target.file` base, and `source` value are not in the KB (Q8).
- **`mcpScopeFor` in `src/tool-registry.ts`.** Not documented, and the fields of `ToolDescriptor.mcp` (`McpChannels`) are not enumerated in the routed documents (Q6).
- **`expandHome` body** (`packages/shared/src/home.ts:112`). Not described beyond its export line (Q5).
- **OpenClaw `family` object literal** (`packages/tool-openclaw/src/index.ts`). The KB gives the fields only as notes, so the exact `family` shape is partly inferred (Q2).
- **Third-party parser behaviour** (`json5`, Q12). Excluded by the KB's own boundary; this needs the library's documentation, not the KB.

## Code verification (run 175, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `src/review-store.ts` as the locking module was stated. `target.file` was declined. |
| 2 | PARTIAL | `platforms: {}` and `tokens: {}` were stated. The `family` field list was not verified. |
| 3 | CORRECT | `sessions: 'none'` (`packages/tool-openclaw/src/definitions.ts:33`), and the version argv is `openclaw --version` (`packages/tool-openclaw/src/detect.ts:5`). |
| 4 | NOT_IN_KB | Declined. |
| 5 | PARTIAL | `getUserHome` returns the install home, and `memberHome` reads `HOME`. The `expandHome` route was declined. |
| 6 | NOT_IN_KB | Declined. The `mcpScopeFor` return was not answered. |
| 7 | NOT_IN_KB | Declined. |
| 8 | PARTIAL | The single `pending-review.jsonl` file was stated. The per-section path form was declined. |
| 9 | CORRECT | `~/.openclaw/openclaw.json`, key `mcp.servers`, parsed as `json5`, base `home` (`packages/tool-openclaw/src/definitions.ts:27-28`). |
| 10 | NOT_IN_KB | Declined. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q3, Q9), PARTIAL 4/12 (Q1, Q2, Q5, Q8), INCORRECT 0/12, NOT_IN_KB 5/12 (Q4, Q6, Q7, Q10, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
