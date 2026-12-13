# K4 end-to-end validation, run 177

Answers from the knowledge base only. Routing started at README.md. Baseline commit: 56fabd9e8e7493efc140133ed095131e6ef26f8f. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, getUserHome / memberHome / useInstallHome entries (lines 105-107); 01_Shared_Utilities_Design.md, Flow 3 | memberHome() reads HOME, then USERPROFILE, then os.homedir(), and throws if all are empty; useInstallHome only affects getUserHome() (installHome ?? memberHome()), so memberHome() is not changed by it (inferred from that, not stated directly). | not checked | pending |
| 2 | 1 (component responsibility) | 14_Uncovered_Modules_Design.md, section 6 (Dry-run preview allowlist) | No: the KB describes NO_DRY_RUN_PREVIEW as documentation only, and the decision is DRY_RUN_PREVIEW membership; a path not in DRY_RUN_PREVIEW is refused with noDryRunPreview(path), exit 1 via index.ts:158, and only when --dry-run is passed. The KB does not show dryRunRefusal reading NO_DRY_RUN_PREVIEW. | not checked | pending |
| 3 | 1 (component responsibility) | 34_Module_Detail_Root_C.md, tool-home.ts section (lines 548-553); 21/23 module index (tool-home.ts row) | Declined for the asked part: the KB covers toolHome() (moved home, else default) and the XDG variable rule, but not realHost()'s env argument or the function that removes variables. | not checked | pending |
| 4 | 2 (call relationships) | 14_Uncovered_Modules_Design.md, section 6 (preAction order); 33_Module_Detail_Root_B.md, index.ts section (lines 415-417); 13_CLI_Core_Design.md, Business rules | Partly: the gate is "a step's attempt marker is set" (index.ts:142-146). The KB does not name the function that produces the install-home path or the file that defines it, so declined for those. | not checked | pending |
| 5 | 2 (call relationships) | 42_Module_Detail_Tool_Packages.md, packages/tool-definitions/src/registry.ts entry (lines 559-564); the tool-agy launch note (line 88); 04_Tool_Adapters_Design.md, Architecture (BUILT_IN_TOOLS) | stepLaunchOf(id) walks every family's launch map and returns family.launch[id]?.step, so a match needs a launch entry under that id with a step profile; it returns undefined when no family has the id. The KB does not state the iteration order. | not checked | pending |
| 6 | 3 (allowed or refused) | 14_Uncovered_Modules_Design.md, section 6 (special cases); 20_CLI_Behaviour_Knowledge_and_Dashboard.md, import options (line 392) | --from-tools without a previewing source is refused by the guard (dry-run-guard.ts:205-216), exit 1 through index.ts:158; the KB does not quote the message text for this case. For --from-org, the KB does not say whether it is refused (the DRY_RUN_PREVIEW entries are not enumerated), so that part is not settled. | not checked | pending |
| 7 | 3 (allowed or refused) | 18_CLI_Behaviour_Machine_and_Hooks.md, "teamai hooks remove" (lines 624-632); 14_Uncovered_Modules_Design.md, section 6 | Not settled: the routed docs give hooks remove's output and exit codes but no dry-run behaviour, and do not list it in either dry-run list. The refusal message template holds only the command name, so the reason string is not in it. The README index names a deep-branch note on "hooks remove dry-run refusal" (73_Deep_Branches_Round29.md), which this route does not point to, so it was not opened. | not checked | pending |
| 8 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md, src/utils/git-answers.ts (lines 1018-1023) | The file is <tmpdir>/teamai-<uid>/git-answers-<version>.json. The directory must be owned by the current user with no group or other permission bits, or nothing is kept; the file is used only when its stamp matches and its schema parses. | not checked | pending |
| 9 | 4 (where data is stored) | 38_Module_Detail_Providers_Dashboard_Maintenance.md, src/providers/tgit/oauth-token.ts (lines 561-566) | It checks <getUserHome()>/.netrc, then <legacyUserHome()>/.netrc. The second is not checked when legacyUserHome() gives no path, which 41 says happens when it equals the current home or a lookup throws. | not checked | pending |
| 10 | 5 (error or failure) | 38_Module_Detail_Providers_Dashboard_Maintenance.md, oauth-token.ts (line 563); 41_Module_Detail_Packages_Core.md, getUserHome / legacyUserHome (lines 107-108) | No: the error does not reach the caller; a failure to resolve a candidate path makes gfGetOAuthToken() return null. | not checked | pending |
| 11 | 5 (error or failure) | 32_Module_Detail_Root_A.md, codex-trust.ts section (lines 491-492) | Partly: probeCodexVersion runs codex --version under a mkdtemp CODEX_HOME removed in finally, so the directory is not left on disk. The KB does not say what it resolves to on non-zero exit or on a failed start. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, "Explicitly not covered" table; no component document applies | Declined: Node.js internals are outside this repository and outside the knowledge base, so this cannot be answered from the KB. | not checked | pending |

## KB gaps

- realHost() in src/tool-home.ts: its body, the env it passes for a moved home or not, and the function that removes variables (Q3). It is listed in the module index and imported by doc 43, but not described.
- The function that produces the install-home path in the preAction hook, and the file that defines it (Q4). The KB gives only the gate (index.ts:142-146).
- The entries of DRY_RUN_PREVIEW and NO_DRY_RUN_PREVIEW, and whether dryRunRefusal reads NO_DRY_RUN_PREVIEW (Q2, Q6, Q7).
- The import-specific refusal message, and whether import --from-org is previewed (Q6).
- hooks remove under --dry-run (Q7). Doc 18 is silent; the deep-branch note 73 is not on the routed path.
- The iteration order of stepLaunchOf (Q5).
- What probeCodexVersion resolves to when codex exits non-zero or cannot start (Q11).
- Node.js internals, such as os.homedir() on Windows and libuv (Q12). Out of scope for this KB.
- Internal inconsistency to check: doc 41, line 1264, says the body of memberHome() was not read, while its own getUserHome / memberHome entry (lines 105-107) gives the body. Confirm which is current (Q1).

## Code verification (run 177, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `getUserHome` returns the install home, else `memberHome`, which reads `HOME` and then `USERPROFILE` (`packages/shared/src/home.ts:42-44`, `:62-65`). `useInstallHome` does not change `memberHome`. |
| 2 | PARTIAL | `NO_DRY_RUN_PREVIEW` is defined at `src/dry-run-guard.ts:112`, and the refusal is by `DRY_RUN_PREVIEW` membership. Whether `dryRunRefusal` reads the no-preview map for its text was not settled. |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | The gate was stated. The install-home function was declined. |
| 5 | PARTIAL | The lookup returns undefined when no family has the id. The iteration order was declined. |
| 6 | PARTIAL | `--from-tools` refusal was stated. The `--from-org` case was declined. |
| 7 | NOT_IN_KB | Declined. `hooks remove` is in `NO_DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:120`), so it is refused and nothing runs. |
| 8 | CORRECT | The file is `teamai-<uid>/git-answers-<version>.json` under the temp directory, and the directory must belong to the uid with no group or other bits (`src/utils/git-answers.ts:88-94`). |
| 9 | CORRECT | `getUserHome()/.netrc` is checked first, then `legacyUserHome()/.netrc` only when it returns a path (`src/providers/tgit/oauth-token.ts:26-29`). |
| 10 | CORRECT | A throw while resolving the candidates is caught and returns `null` (`src/providers/tgit/oauth-token.ts:30-31`). |
| 11 | PARTIAL | The temporary `CODEX_HOME` is removed in `finally` (`src/codex-trust.ts:161`). The non-zero exit and start-failure results were declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q1, Q8, Q9, Q10), PARTIAL 5/12 (Q2, Q4, Q5, Q6, Q11), INCORRECT 0/12, NOT_IN_KB 2/12 (Q3, Q7), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
