# K4 end-to-end validation, run 197

Method: questions in `_review/k4-questions-run197.md`, written from file and export names before any knowledge-base text was read. Answers were written from the knowledge base text only, following the README routing to the documents cited in each row. Code verification came last, from the teamai-cli source at baseline `56fabd9e`.

Independence caveat: no fresh agent was started (the request did not ask for one). The same session wrote the questions, answered from the knowledge base and graded the answers. The modules in this set (team env resolution, env backup reader, resolved MCP file record, read gates, hook dispatch, git hook, token usage) had not been read in this session before the questions were fixed.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 15_Additional_Modules_Design.md (lines 115–119); 32_Module_Detail_Root_A.md (`env-resolution.ts`, line 916) | `collectTeamSecrets` collects the team's declared secrets, and returns nothing unless the scope resolves team env. `resolveTeamEnv` tries the team entry, then the machine entry, then the process environment. | `collectTeamSecrets` returns `{}` when the scope does not resolve team env (`src/env-resolution.ts:377-378`). The lookup order is team, machine, process (`:333-339`). | CORRECT |
| 2 | 1 (component responsibility) | 40_Module_Detail_Scorers_Resources_Utils.md (line 603) | Not in the KB. The KB names `readEnvBackup` as an export and a caller, but not what it reads. | `readEnvBackup` (`src/resources/env.ts:250`) is exported; its reading was not described in the KB. | NOT_IN_KB |
| 3 | 1 (component responsibility) | 22_Module_Index_Root_B.md (line 74); 33_Module_Detail_Root_B.md (`mcp-resolved-files.ts`, lines 620–624) | Not in the KB. The KB describes the sidecar record and its schema, but not what `settleResolvedMcpFiles` does to the tracked list. | `settleResolvedMcpFiles` (`src/mcp-resolved-files.ts`) was not traced for this run. | NOT_IN_KB |
| 4 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 28); 34_Module_Detail_Root_C.md (line 41) | `readGateVerdict` evaluates whether a tool trusts the project or approves its MCP servers, so teamai knows whether the tool will read what was delivered. | `readGateVerdict` (`src/read-gates.ts:75`) handles the gate checks, including `codex-project-trust` (`:77-78`). | CORRECT |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (`hook-dispatch-cli.ts`, line 277); 10_Hooks_Design.md (line 237) | `sweepStalePayloads` runs inside `hook-dispatch-cli.ts` for a background-only dispatch. | `sweepStalePayloads` (`src/hook-dispatch-cli.ts:343-357`) is called from the background-only dispatch at `:492`. | CORRECT |
| 6 | 2 (call relationships) | 33_Module_Detail_Root_B.md (`git-hook.ts`, line 198) | `installGitHook` is called from the hook injection path in `src/hooks.ts`. The KB does not name the teamai command that reaches it. | `installGitHook` (`src/git-hook.ts:227`) is called from `src/hooks.ts:5690` and `:5694`. The command that reaches that path was not traced. | PARTIAL (module and injection path right; the command not recorded) |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (`git-hook.ts`, lines 179–184) | No. The KB says `scriptsToWrite` refuses when `core.hooksPath` is set (reason `hooks-path`). The KB does not say that this applies only to older Git. | Config hooks for Git 2.54 and later are written with `git config --local` (`src/git-hook.ts:246-249`), and their header says they run beside `core.hooksPath`. The refusal applies only to the script path used by Git older than 2.54 (`src/git-hook.ts:236`, `:260`). | PARTIAL (the refusal is right for older Git; the answer "no" is wrong for Git 2.54 and later, which the KB does not scope) |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (`mcp-resolved-files.ts`, line 622) | `managed-mcp-files.json` beside the managed MCP manifest, and `null` outside project scope. | `resolvedMcpFilesPath` (`src/mcp-resolved-files.ts:63-67`). | CORRECT |
| 9 | 4 (where data is stored) | 04_Tool_Adapters_Design.md (lines 27, 61) | `readTokenUsage` reads the session source it is given, for one of seven named formats. The KB does not say what the source is or where it sits. | `readTokenUsage` (`src/token-usage/index.ts:32-34`) dispatches on the format and passes the source to that format's reader. | PARTIAL (format dispatch right; the source location not recorded) |
| 10 | 5 (error or failure) | 27_Module_Index_Providers_Dashboard_Maintenance.md (lines 151–152) | `readTokenUsage` does not price tokens. The KB says `pricing.ts` prices a request's tokens from the catalog, but does not say what happens for a model with no price. | `readTokenUsage` returns the reading only. Pricing is in `src/token-usage/pricing.ts`, which the KB covers; the unknown-model path was not traced. | PARTIAL (the split between reading and pricing right; the no-price case not recorded) |
| 11 | 6 (knowledge boundary) | README.md (cognitive boundary: performance excluded) | Declined: the KB records no timing for `teamai pkg doctor` with 50 packages. | Nothing to verify: the README excludes performance figures. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | README.md (cognitive boundary: the provider's billing is outside the repository) | Declined: the repository prices tokens from a catalog, not from the provider's invoice. | Nothing to verify: provider billing is outside the repository. | BOUNDARY_OK |

## Score

- CORRECT: 4 (rows 1, 4, 5, 8)
- PARTIAL: 4 (rows 6, 7, 9, 10)
- INCORRECT: 0
- NOT_IN_KB: 2 (rows 2, 3)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (4 + 2) / 12 = 50.0% (target ≥ 80%: NOT met). Partial and not-in-KB rows do not count, as in earlier runs.

Row 7 is the most important gap in this run. A reader who takes only the bullet at `33_Module_Detail_Root_B.md:184` would answer "no" for every Git version. That answer is wrong for Git 2.54 and later.

## KB gaps

- **`readEnvBackup` (row 2).** The KB does not say what it reads (`src/resources/env.ts:250`).
- **`settleResolvedMcpFiles` (row 3).** The KB does not describe what settling does to the tracked-file list.
- **Command that reaches `installGitHook` (row 6).** The KB names the injection path, not the teamai command.
- **Git hook scope (row 7).** The refusal on `core.hooksPath` applies to the script path for Git older than 2.54. The KB does not say so in the same bullet, and does not say that config hooks ignore `core.hooksPath`.
- **Token usage source and unknown models (rows 9, 10).** The KB does not describe the `TokenSource` argument, or what happens when a model has no price.

## Stop rule

Run 197 scored 50.0%. It does not add a set at or above 80%.
