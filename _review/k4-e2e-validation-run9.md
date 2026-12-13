# K4 Step 4 E2E validation, run 9

Code baseline checked: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (matches `git rev-parse HEAD` in the code repository). Code was read only, with grep and read; no repository file was changed and no command wrote to `~/.teamai` or the team repo. Question 12 was answered from the knowledge base only and was not verified against code, as the task requires.

## Results

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 23_Module_Index_Root_C.md:100; 15_Additional_Modules_Design.md:219 | Finds teamai-configured children up to three levels down, so the workspace delivers their selections without pulling them; the KB does not say what is attached to the config. | src/workspace-children.ts:20-25 (attaches to `LocalConfig.children` in memory, nothing persisted); :38 (`MAX_CHILD_DEPTH = 3`); :83-137 (reads children, no pull call). | PARTIAL: depth and "no persistence" are right, but the KB omits the attachment target (`LocalConfig.children`), and the body is marked [not verified] (15:219). |
| 2 | Type 1 (component responsibility) | 23_Module_Index_Root_C.md:30 | Rebuilds the teamwiki index from components listed in codebase evidence manifests; the KB does not name the folder or the per-project fields. | src/rebuild-wiki-index.ts:35 (`evidence/code`); :91-92 (`_manifest.json` components); :81 (facts from `index.md`); :107 (`_domains.json`); :129 (`dependency-paths.md` call-chain count); :59-71 (description from `overview.md`). | PARTIAL: the input is named only generically; the folder and the per-project fields (description, facts, interface counts, call chains, responsibilities, keywords, domain) are missing. |
| 3 | Type 1 (component responsibility) | 01_Shared_Utilities_Design.md:191, :114; 17_CLI_Behaviour_Sync_and_Setup.md:83 | `log.persist` writes a debug-log-only line with no console output; `log.error` prints to stderr and also writes to the debug log. | packages/shared/src/log.ts:83-85 (`persist` calls `writeToFile('WARN')` only); :86-89 (`error` calls `console.error` and `writeToFile('ERROR')`). | CORRECT |
| 4 | Type 2 (call relationships between modules) | 09_Sessions_and_Scoring_Design.md:94; 04_Tool_Adapters_Design.md:61 | The KB says `readTokenUsage` dispatches through `FORMATS`, but does not say which store directory these two formats receive or where it comes from. | src/token-usage/index.ts:17-21 (`storeDir` set from `sessionStoreDir('agy' / 'opencode', { kind: 'recorded' })`); :32 (`readTokenUsage`). | NOT_IN_KB: the KB names `sessionStoreDir` only as the session-reader store path (04:112), not for token formats. |
| 5 | Type 2 (call relationships between modules) | 03_Git_Providers_Design.md:90, :147-150 | An scp-style remote goes to `resolveHostProvider`, which checks a known platform host, then a configured self-hosted GitLab, then falls back to `git`. | src/providers/registry.ts:108-114 (scp match calls `resolveHostProvider`); :147-149 (`REGISTRY.nameForHost(host) ?? detectSelfHostedGitLabHost(host) ?? 'git'`). | CORRECT (the KB does not name `nameForHost`, a minor omission). |
| 6 | Type 2 (call relationships between modules) | 31_Module_Index_Scripts_Plugin_Website.md:192; 05_Runtimes_Design.md:103 | A runtime serves protocol 1 only through `serveRuntime` in the runtime kit (`@teamai/runtime-kit/serve`); the lint rule `runtime-serve` enforces that no runtime reads its own input. | packages/runtime-kit/src/serve.ts:112 (`serveRuntime`), :116 (protocol-1 gate); oxlint-plugin-teamai/rules/runtime-serve.js:48 (rule), :60-61 (messages naming `serveRuntime`). | CORRECT |
| 7 | Type 3 (allowed or refused in a given state) | 24_Module_Index_Workflow_Core.md:51 | The KB says `folder.ts` reads a folder as hashed, size-limited text, but does not list the conditions under which it reports invalid. | src/workflow/folder.ts:66 (invalid from `FolderFiles`); :74-77 (non-UTF-8 file gives invalid); :87-90 (total over 1 MB gives invalid). | NOT_IN_KB: the invalid conditions are absent; the KB gives only a size-limit hint. |
| 8 | Type 3 (allowed or refused in a given state) | 31_Module_Index_Scripts_Plugin_Website.md:185 | The rule refuses a git command piped into another command, because a failing git then reads as an empty answer; the KB does not give the author's fix. | oxlint-plugin-teamai/rules/piped-git.js:6 (single-pipe pattern); :31-32 (message: capture output first and exit when git fails, e.g. `subjects=$(git log …) || exit 1`). | PARTIAL: the refused pattern and reason are right; the fix in the message is missing. |
| 9 | Type 4 (where data is stored or written) | 26_Module_Index_WikiEngine_Benchmark_CI.md:45 | The KB says `suite-cache.ts` caches valid suites but gives no storage path, so it cannot say how self mode differs. | src/benchmark/suite-cache.ts:87-95 (self mode: `home/workspaces/<id>/benchmarks/cache`; otherwise `home/benchmarks/cache`); :98-99 (`<name>.json`). | NOT_IN_KB |
| 10 | Type 4 (where data is stored or written) | 11_Dev_and_Verification_Design.md:81 | The ledger writes `<world dir>/LEDGER-<n>.md`; the KB does not say how `n` is chosen. | scripts/verify/ledger.ts:823 (`n` = count of existing `LEDGER-<digits>.md` files + 1); :824 (file path). | PARTIAL: the path is right; the numbering rule is missing. |
| 11 | Type 5 (error or failure case and how it is reported) | 03_Git_Providers_Design.md:98, :125-140 (cited), :157, :225 | `detectProviderForInit` probes the unknown host and, on a self-hosted GitLab, throws an error telling the member to set `GITLAB_URL` and run init again; the message is how the caller learns the next step. | src/providers/registry.ts:125-140 (probe; `throw new Error` at :131-137 with the "Set GITLAB_URL=…" text); src/init.ts:834 (caller returns `detectProviderForInit(input)`). | CORRECT |
| 12 | Type 6 (knowledge boundary) | 27_Module_Index_Providers_Dashboard_Maintenance.md:151, :172; 31_Module_Index_Scripts_Plugin_Website.md:65, :70 | The KB does not cover how LiteLLM selects prices or its release cadence; it records only that teamai's `model-prices.json` and refresh script take data from LiteLLM. | Not verified against code (question 12 is a boundary question). | BOUNDARY_OK: the answer declines and names only what teamai uses. |

## Statistics

- CORRECT: 4/12 (questions 3, 5, 6, 11)
- PARTIAL: 4/12 (questions 1, 2, 8, 10)
- INCORRECT: 0/12
- NOT_IN_KB: 3/12 (questions 4, 7, 9)
- BOUNDARY_OK: 1/1 (question 12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT + BOUNDARY_OK) / 12 = (4 + 1) / 12 = 41.7%

## Knowledge base gaps

| Document | Problem |
|---|---|
| 23_Module_Index_Root_C.md (row 30, rebuild-wiki-index.ts) | Does not name the evidence folder (`evidence/code`) or list the per-project fields the function reads. |
| 23_Module_Index_Root_C.md (row 100) and 15_Additional_Modules_Design.md:219 | Does not say what `readWorkspaceChildren` attaches (`LocalConfig.children`, in memory); the function body is marked [not verified]. |
| 04_Tool_Adapters_Design.md and 09_Sessions_and_Scoring_Design.md | Do not say which store directory the `agy-transcript` and `opencode-db` token formats receive (`src/token-usage/index.ts:17-21`). |
| 24_Module_Index_Workflow_Core.md (row 51) and 08_Workflow_Engine_Design.md | Do not list the conditions under which `WorkflowFolder.read` reports a folder invalid (`src/workflow/folder.ts:66-90`). |
| 31_Module_Index_Scripts_Plugin_Website.md (row 185) | Does not record the fix the `piped-git` message gives (`oxlint-plugin-teamai/rules/piped-git.js:31-32`). |
| 26_Module_Index_WikiEngine_Benchmark_CI.md (row 45) and 19_CLI_Behaviour_Workflows_and_Scoring.md | Do not give the benchmark suite cache path or its self-mode difference (`src/benchmark/suite-cache.ts:87-95`). |
| 11_Dev_and_Verification_Design.md (line 81) | Gives the ledger file pattern but not how the next `<n>` is chosen (`scripts/verify/ledger.ts:823`). |
