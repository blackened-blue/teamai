# K4 end-to-end validation, run 118

Source: knowledge base only. Routing started at `README.md`; no source repository was read. Questions: `_review/k4-questions-run118.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `04_Tool_Adapters_Design.md` (Project Overview 2 and 3, Architecture Design, Interface Design); `42_Module_Detail_Tool_Packages.md` (tool-codebuddy section); `34_Module_Detail_Root_C.md` (tools.ts section) | Facts come from each family package (`packages/tool-<family>/`), gathered by `BUILT_IN_FACTS` at `packages/tool-definitions/src/facts.ts:24`; the workbuddy entry is supplied by the tool-codebuddy family, which covers CLI, IDE and WorkBuddy; the KB does not cover the `toolPaths` custom-tool type (declined). | not checked | pending |
| 2 | 1 (component responsibility) | `33_Module_Detail_Root_B.md` (installations.ts section; the describeInstallation note in the doctor section) | Only the method part is covered: `describeInstallation` (`installations.ts:88`) selects `volta` from `managedByVolta` (`isVoltaPackageImage` on the entry or its prefix, `:90`); the `id` derivation and the `npm-global`, `vendored` and `local` rules are not in the KB (declined). | not checked | pending |
| 3 | 1 (component responsibility) | `41_Module_Detail_Packages_Core.md` (type-of-service.ts section); `01_Shared_Utilities_Design.md` (utils table, type-of-service row) | It wraps the process-wide `Socket.prototype.setTypeOfService` (marked with a Symbol so a second call returns early); it swallows `EINVAL` and returns `this`, rethrows any other error, and on a Node version without `setTypeOfService` (before Node 24, per the KB) returns early and changes nothing. | not checked | pending |
| 4 | 2 (call relationships) | `13_CLI_Core_Design.md` (Startup files table, Flow A, Anchors); `33_Module_Detail_Root_B.md` (installations.ts callers note); `teamai-cli-Technical-Architecture.md` section 4.1 | Before `program.parseAsync()` (`index.ts:2728`), in line order: the command-table-only guard (`:2711`), `ensureBundledRuntimeOnPath` (`:2714`, anchor only), `TEAMAI_DRY_RUN` for `--dry-run` (`:2720`), `registerRunningInstallation` (`:2722-2724`); earlier at module load: `applyNonInteractiveGitEnv` (`:118`), `ignoreTypeOfServiceRefusal` (`:121`), `new Command()` (`:123`), options (`:125-131`); `preAction` (`:133`) runs inside `parseAsync`, after all of these (order from line numbers). | not checked | pending |
| 5 | 2 (call relationships) | `14_Uncovered_Modules_Design.md` (section 6, Dry-run preview allowlist); `13_CLI_Core_Design.md` (BR-03, Flow A) | `dryRunRefusal` in `src/dry-run-guard.ts:197` decides; the caller is the `preAction` hook (`index.ts:133`), which gates the call with `if (opts.dryRun)` at `:155-158`; that check runs before the legacy auto-migration, which is at `:182` (per 13's Mutual exclusion and 14's order note). | not checked | pending |
| 6 | 3 (allowed or refused) | `17_CLI_Behaviour_Sync_and_Setup.md` (note 94, section 6 list); `14_Uncovered_Modules_Design.md` (section 6) | Not refused: `list` is in the `DRY_RUN_PREVIEW` allowlist (`src/dry-run-guard.ts`), which decides; `list` runs `autoDetectInit` with `dryRun: true` and writes nothing; `--json` is refused only together with `--source local` or `--agent`. | not checked | pending |
| 7 | 3 (allowed or refused) | `19_CLI_Behaviour_Workflows_and_Scoring.md` (note 78, section 3 `self-improvement run`, Dry run line); `14_Uncovered_Modules_Design.md` (section 6) | Yes, refused: `self-improvement run` is in `NO_DRY_RUN_PREVIEW` (`dry-run-guard.ts:188`); the message template is `teamai <cmd> has no --dry-run preview, nothing was run` with exit code 1; the exact rendered text for this nested command is inferred from the template and not stated verbatim. | not checked | pending |
| 8 | 4 (where data is stored) | `22_Module_Index_Root_B.md` (row for src/installations.ts); `33_Module_Detail_Root_B.md` (installations.ts section); `18_CLI_Behaviour_Machine_and_Hooks.md` (update section, line 431) | Read as the install record of each teamai copy it has run: `~/.teamai/installations.json` (`src/installations.ts:44-45`); it is written as `installations.json.<pid>.tmp` with mode `0o600` and then renamed over the target (`installations.ts:81-84`). The question's wording "the copy it has run" is interpreted as this record. | not checked | pending |
| 9 | 4 (where data is stored) | `13_CLI_Core_Design.md` (Startup files table, `src/index.ts:62-63`; header); `33_Module_Detail_Root_B.md` (package-info.ts section, lines 736-739); `22_Module_Index_Root_B.md` (package-info row) | Not written in `src/index.ts`: it is read when the CLI starts, from `package.json` (`index.ts:62-63` requires `../package.json`; `package-info.ts` returns its `version` field); the KB gives 0.22.0. The line that makes `--version` print it is not recorded. | not checked | pending |
| 10 | 5 (error or failure) | `33_Module_Detail_Root_B.md` (installations.ts section, lines 455-461); `13_CLI_Core_Design.md` (Flow A, BR-06) | Not answered: the KB records that `teamai list` triggers the registration (`index.ts:2722-2724`; `registersRunningInstallation` is false only for no args, `--dry-run`, help or version flags, and `uninstall`) and that writes go through a temp file and rename, but not whether a write error stops the command or where its text prints (declined). | not checked | pending |
| 11 | 5 (error or failure) | `32_Module_Detail_Root_A.md` (cli-int.ts section, lines 319-327) | `1e3` is rejected, since only digit strings with optional whitespace are accepted, and throws `<name> must be an integer >= 1` (no upper bound); ` 7 ` is accepted as an integer within the bounds, so it is not an error; the KB does not show the returned value literally (7 is inferred). | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` (Cognitive boundary: "Explicitly not covered", and "Runtime behaviour that was not verified by running the CLI") | Declined: the KB contains no timing, latency or performance figures, and states that performance is outside its coverage; no median can be given from it. | not checked | pending |

## KB gaps

- **Q1:** `toolPaths` and its custom-tool type are not documented. `34_Module_Detail_Root_C.md` (tools.ts) lists only `TOOL_IDS`, `TOOLS` and `STEP_LAUNCH_ADAPTERS`. Per-family details are checked only in aggregate (README boundary table), so a per-tool answer needs the `TOOLS` entry itself.
- **Q2:** `describeInstallation`'s `id` derivation, the `InstallationMethodSchema` values other than `volta`, and the `npm-global`, `vendored` and `local` rules are not in the KB. Only `managedByVolta` is covered.
- **Q4:** `ensureBundledRuntimeOnPath` (`index.ts:2714`) appears only as an anchor in 13; its body and what it does are not described.
- **Q5 and Q6:** the `DRY_RUN_PREVIEW` line range disagrees between documents: 14 section 6 gives `dry-run-guard.ts:14-105`, and 17 section 1 gives `:14-54`. Not reconciled.
- **Q7:** the rendered refusal text for a nested command (for example `self-improvement run`) is not recorded verbatim.
- **Q8:** the question's phrase "the copy it has run" is ambiguous; the answer assumes the installation record. The temp-file mode is covered only for `installations.json`.
- **Q9:** the line that wires the `--version` option to the version value is not recorded.
- **Q10:** whether `writeInstallations` errors are caught, and whether a failure reaches `reportCommandError`, are not recorded. The KB has no runtime verification of this path.
- **Q11:** the returned value for a valid input such as ` 7 ` is inferred, not stated.
- **Q12:** no performance or timing data exists in the KB, as expected for this area.

## Code verification (run 118, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The family-package source was named. The `toolPaths` custom-tool type was declined. |
| 2 | PARTIAL | The `volta` branch is covered. The `id` derivation and the other method values were declined. |
| 3 | CORRECT | `packages/shared/src/type-of-service.ts`: an `EINVAL` returns `this`, other errors are rethrown, and on Node before 24 nothing is set (`:21-32`). |
| 4 | CORRECT | Order in `src/index.ts`: `applyNonInteractiveGitEnv` (`:118`), `ignoreTypeOfServiceRefusal` (`:121`), `new Command()` (`:123`), the command-table guard (`:2711`), `TEAMAI_DRY_RUN` (`:2720`), `registerRunningInstallation` (`:2722-2724`), then `parseAsync` (`:2728`). |
| 5 | CORRECT | `dryRunRefusal` is at `src/dry-run-guard.ts:197`, and the `preAction` dry-run check is at `src/index.ts:155-158`. |
| 6 | CORRECT | `list` is in the preview allowlist, and `--json` is refused only with `--source local` or `--agent` (`src/status.ts:378-379`). |
| 7 | CORRECT | `self-improvement run` is in `NO_DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:188`), so it refuses with exit 1 via the shared template. |
| 8 | CORRECT | `~/.teamai/installations.json` (`src/installations.ts:44-45`), written as `${target}.${pid}.tmp` with mode `0o600`, then renamed (`:81-84`). |
| 9 | PARTIAL | The claim that `--version` reads `package.json` was not verified; no `package-info` file was found by grep. |
| 10 | NOT_IN_KB | Declined. |
| 11 | CORRECT | `parseIntOption` (`src/cli-int.ts`) accepts only digit strings with optional whitespace, so `1e3` throws `<name> must be an integer >= 1`, and ` 7 ` returns 7. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 7/12 (Q3, Q4, Q5, Q6, Q7, Q8, Q11), PARTIAL 3/12 (Q1, Q2, Q9), INCORRECT 0/12, NOT_IN_KB 1/12 (Q10), BOUNDARY_OK 1/1.
E2E accuracy = (7 + 1) / 12 = 66.7%.
