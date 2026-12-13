# K2 verification log: group A (documents 01 to 05)

Code baseline: commit 56fabd9e8e7493efc140133ed095131e6ef26f8f. The repository was read only (grep, read, git ls-files, git grep).

## Method

1. Extracted every `path:line` and `path:line-range` citation, plus shorthand `:NN` references bound to the nearest file in the same line. Resolved each file against tracked files, using the document's nearby full paths to break basename ties.
2. For each citation, checked that the backticked name written before it appears on the cited line or range. Every citation with no exact name match was read by hand against the code. Table shorthand rows were checked the same way.
3. Checked that all 393 distinct backticked code identifiers exist in the repository (git grep). None are missing.
4. Resolved each [not verified] marker by grep where the code answers the question. Markers the code cannot answer stay in place.
5. Spot-checked headline counts (for example 21 workflows, 25 tool ids, 14 launch adapters, 7 token formats, 58 files in `src/utils`).

## Results

| Document | Citations checked (raw matches) | SUPPORTED | WRONG-LINE fixed | UNSUPPORTED fixed or removed | [not verified] before | [not verified] after |
|---|---|---|---|---|---|---|
| 01_Shared_Utilities_Design.md | 186 (187; 1 false match `[:16]`) | 184 | 2 | 1 claim (module count wording) | 2 | 2 (1 original, 1 new) |
| 02_Default_Resources_Design.md | 171 | 171 | 0 | 2 claims (caller list; agent cross-reference) | 4 | 0 |
| 03_Git_Providers_Design.md | 207 | 206 | 1 | 1 claim marked (import split) | 4 | 2 (1 original, 1 new) |
| 04_Tool_Adapters_Design.md | 137 | 137 | 0 | 0 | 3 | 0 |
| 05_Runtimes_Design.md | 148 | 148 | 0 | 0 | 3 | 1 |
| Total | 849 | 846 | 3 | 4 claims | 16 | 5 (3 original, 2 new) |

Notes on the table:
- The `fs.ts`, `git.ts`, `prompt.ts` and `params.yaml` rows use shorthand file names. They were checked against the file that each table describes.
- Several resolver matches attributed a cited line to the wrong package (for example `github/index.ts:127` for a GitCode line). Each was checked against the correct file and is counted as supported.
- Counts in the table are per citation. Claim-level corrections are listed separately.

## Changes (old text, then new text)

### 01_Shared_Utilities_Design.md

1. Line 199 (WRONG-LINE): "(named at `cache-index.ts:64`)" to "(defined at `cache-index.ts:14`)". Line 64 is a comment; the constant is defined at line 14.
2. Line 197 (WRONG-LINE): "`src/utils/git.ts:189`, `:198`" to "`src/utils/git.ts:189`, `:199`". The 30000 default is returned at line 199.
3. Line 218 (UNSUPPORTED wording): "imports 39 root-level `src/*.js` modules" to "imports 13 root-level `src/*.js` modules (39 import statements)". 39 counts import statements; 13 distinct modules are imported.
4. Line 219 (marker resolved): "Most hits are comments, and the count was not split further. [not verified: ...]" to "Most hits are comments: 20 of the 233 CJK lines are code (keyword lists and a regex in search-index.ts (15), tokenizer.ts (3) and dedup.ts (2)), and the rest are comments."
5. Line 13 (count not reproduced, marked): "478 non-test files import `@teamai/shared/*`" to the same text plus "[not verified: a grep of non-test source files under src and packages finds 468]".

Kept [not verified] (original, line 218): whether the `src/utils` to root-module import is intended. No code evidence of intent was found.

### 02_Default_Resources_Design.md

6. Line 51 (marker resolved): "sandbox resolution in `src/workflow/` [not verified: the exact reader function was not traced]" to "`src/workflow/runtimes/sandbox-profiles.ts:25` (`SANDBOX_MARKER`), `:154` (`locateSandboxProfile`)".
7. Line 133 (marker resolved): "workflow engine (caller list [not verified])" to "`src/workflow-commands.ts:587`, `src/status.ts:622`, `src/workflow/discovery/workflow-skills.ts:31`".
8. Line 135 (UNSUPPORTED caller, marker resolved): "pull, init [not verified: exact callers]" to "pull (`src/pull.ts:2407`, `:3103`), recall toggle (`src/recall-toggle.ts:127`)". No code calls `deployBuiltinRules` from init.
9. Line 198 (UNSUPPORTED statement, marker resolved): "The two paths are not cross-referenced in code. [not verified: ...]" to "The two paths meet only in `builtinAgentsReplacedByTeam` (`src/builtin-agents.ts:62`): a team `agents/` file of the same name replaces `teamai-recall` where it can reach a tool's directory (`src/builtin-agents.ts:47-61`; caller `src/resources/agents.ts:433`)." builtin-agents.ts imports the team agent resolver, so "not cross-referenced" was false.

### 03_Git_Providers_Design.md

10. Line 81 (WRONG-LINE): "`fetchGitLabMR` (`index.ts:88`)" to "`fetchGitLabMR` (`src/providers/gitlab/mr-fetch.ts:215`, called at `index.ts:89`)". The function is defined in mr-fetch.ts; index.ts:88 is the method that dispatches to it.
11. Line 82 (marker resolved): "`fetchTGitMR` (`src/providers/tgit/mr-fetch.ts:136`) [not verified: ...]" to "`fetchTGitMR` (`src/providers/tgit/mr-fetch.ts:136`), not exposed by `TGitProvider`; `src/import-mr.ts:38` calls it directly".
12. Line 118 (label kept consistent with the GitHub addition): "(verified for CNB only):" to "(CNB and GitHub):".
13. Line 123 (marker resolved): "[not verified: the equivalent GitHub credential helper write ... was not traced ...]" to "The GitHub write happens only when a token is present: `gitConfigLocal` (`gh-cli.ts:409`) resets the github.com helper list and adds `credential.https://github.com.helper` (`gh-cli.ts:478-482`). Nothing under `src` unsets either helper."
14. Line 230 (marker resolved): "[not verified: whether other spinner or message strings ... are Chinese; ...]" to "Other user-visible Chinese text exists: `gitcode/index.ts:57` and `:70`, and thrown errors at `tgit/mr-fetch.ts:146`, `:152` and `:160`. The 170 CJK lines in 11 files are mostly comments; the other 22 include the lines above, regex matchers and debug-log messages."
15. Line 231 (count not reproduced, marked): "... (`src/providers/registry.ts:8`). The architecture map" to "... (`src/providers/registry.ts:8`). [not verified: the split was not reproduced with a grep] The architecture map".

Kept [not verified] (original, line 232): whether any interpolated value in the `bash -c` and `execSync` calls can carry shell metacharacters from user input. This needs tracing every caller.

### 04_Tool_Adapters_Design.md

16. Line 15 (marker resolved): "No other lock in the tool packages [not verified: not exhaustively searched]." to "No other lock in the tool packages (no `lock` in non-test `packages/tool-*/src` files)."
17. Line 17 (marker resolved): "[not verified: which tools use it]" to "imported by the agy, codebuddy, cursor, hermes and opencode families and by `packages/tool-core/src/formats/codex.ts:48`".
18. Line 178 (marker resolved): "which platforms set it was not checked [not verified]." to "agy, copilot, hermes, muse and pi set it (`readOnly: true` in their `packages/tool-*/src/facts.ts`)."

### 05_Runtimes_Design.md

19. Line 153 (marker resolved): "unset [not verified default: read as runs a command]" to "unset, which counts as runs a command (`src/workflow/drivers/local/local-driver.ts:786` tests `exec !== false`)".
20. Line 154 (marker resolved): "unset [not verified default]" to "unset: no cap (`src/workflow/runtimes/sources.ts:110` sets the cap only when given)".

Kept [not verified] (original, line 146): how each sandbox provider isolates an attempt. Not traced.

## Observations not changed

- 03, Configuration table: the row labelled `spawnTimeoutMs` cites `contract.ts:25`, which is `timeoutMs` in `PullRequestRef`. `contract.ts:18` is the `spawnTimeoutMs` field, so the citation is supported; the label is loose.
- 01, Flow 3 and the Interface table: `windowsBatchOf` is defined at `exec.ts:274` and `batchLaunchOf` at `exec.ts:238`. The cited pair `:238`, `:277` covers both names, so it was left as is.
- Edge counts from the K1 matrix (documents 04 and 05) and the sub-counts in document 03 (20 import lines, 8 and 11 splits) were not re-derived. The 20-line split is now marked.
- No claim was removed outright. Each unsupported claim was corrected in place.
