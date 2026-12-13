# K4 E2E validation, run 161

Source: knowledge base only (`/Users/blackened-blue/Desktop/codespaces/knowledge`). Questions: `_review/k4-questions-run161.md`. Entry: `README.md` routing (Rule 1 and the file-level module detail route).

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `33_Module_Detail_Root_B.md`, section `install-prefix.ts` (bullets 1 to 3); `22_Module_Index_Root_B.md` (install-prefix row) | Partial: with no `lib` parent, the flat check `<root>/node_modules/<package>` (install-prefix.ts:37-39) decides; the object's fields for that case are not stated, and `null` is returned only when there is no `node_modules` segment or it is at the path start (install-prefix.ts:21). | not checked | pending |
| 2 | 1 (component responsibility) | `33_Module_Detail_Root_B.md`, section `installations.ts` (describeInstallation bullet) and the `describeInstallation` bullet at line 862 | Partial: `method` is `'volta'`, because `managedByVolta` is set first from `isVoltaPackageImage` on the entry or its prefix (installations.ts:89-90), then selects `'volta'` (installations.ts:92-93). The `autoUpdateSupported` value is not in the KB. | not checked | pending |
| 3 | 1 (component responsibility) | `30_Module_Index_Packages_B.md`, row `src/within.ts` | Declined: the KB names `within` only as a bounded-wait helper at `packages/runtime-t3/src/within.ts:4`. It has no behaviour detail, so the settle-after-timeout result and the late value are not covered. | not checked | pending |
| 4 | 2 (call relationships) | `33_Module_Detail_Root_B.md`, section `installations.ts` (lines 455 and 146-148) | Partial: the KB says the inventory is read and then rewritten (`readInstallations`, `writeInstallations`); it does not say `describeInstallation` is called on this path, and it does not document the one-hour `RESEEN_EVERY_MS` gate, so the 30-minute case is uncertain. | not checked | pending |
| 5 | 2 (call relationships) | `33_Module_Detail_Root_B.md`, section `installations.ts` (callers bullet); `13_CLI_Core_Design.md`, "Code entry" (`program.parseAsync()` at `src/index.ts:2728`) | The call at `src/index.ts:2722-2724` is before `program.parseAsync()` (`:2728`), and it runs only when `registersRunningInstallation(args)` is true. The order comes from line numbers in the KB, not from a documented flow. | not checked | pending |
| 6 | 3 (allowed or refused) | `33_Module_Detail_Root_B.md`, section `install-prefix.ts` (`isVoltaPackageImage` bullet) | Not settled by the KB: the default `VOLTA_HOME` applies when the argument is omitted, and the path is compared to `<voltaHome>/tools/image/packages`. Whether an empty string counts as "no Volta home" (which uses the `VOLTA_PACKAGE_IMAGE` fallback, install-prefix.ts:43) is not stated. | not checked | pending |
| 7 | 3 (allowed or refused) | `33_Module_Detail_Root_B.md`, section `installations.ts` (`registersRunningInstallation` bullet, lines 123-127) | `['pull']` gives true (no exclusion applies); `['uninstall']` gives false; `['--help']` gives false; `['--dry-run', 'pull']` gives false (the KB states the `--dry-run` rule without its position); `['status', '--version']` gives false under the `--version` rule, but the KB does not say whether that rule checks any position. | not checked | pending |
| 8 | 4 (where data is stored) | `33_Module_Detail_Root_B.md`, section `installations.ts` (lines 455 and 83); `18_CLI_Behaviour_Machine_and_Hooks.md`, section 7 (`update`, the installations.json bullet) | The inventory is `<teamai home>/installations.json`; the payload's top-level keys are `version` (value 1) and `installations`. | not checked | pending |
| 9 | 4 (where data is stored) | `33_Module_Detail_Root_B.md`, section `hermes-config.ts` (config path bullet, line 220) | `getHermesConfigPath` appends `config.yaml`, and `getHermesAllowlistPath` appends `shell-hooks-allowlist.json`, both under `toolHome('hermes')`. | not checked | pending |
| 10 | 5 (error or failure) | `18_CLI_Behaviour_Machine_and_Hooks.md`, section 7 (call sites only, line 431) | Declined: the KB records where `setInstallationUpdate` is called (`src/update.ts`) but not its body, so whether an unknown `id` throws, adds a row or leaves the file unchanged is not covered. | not checked | pending |
| 11 | 5 (error or failure) | `33_Module_Detail_Root_B.md`, section `installations.ts` (`readInstallations` bullets, lines 58 and 60-64) | `readInstallations` returns an array with one record: the valid row is kept because records failing the schema are dropped one by one, and `[]` is returned only for read or parse errors. The schema's field list is not in the KB, so the rule that makes `entry` required is inferred from "fails the schema". | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, section "Cognitive boundary declaration", table "Explicitly not covered" (third-party libraries and SDKs; the repository's own code only) | Declined: the Volta source is outside this repository and outside the KB. The KB records only teamai's `VOLTA_PACKAGE_IMAGE` pattern, not Volta's crate or function. Check the Volta project source directly. | not checked | pending |

## KB gaps

- **Q1:** the return fields and values of `prefixFromEntryPath` for the flat layout (`33_Module_Detail_Root_B.md` says only that the check happens).
- **Q2:** the `autoUpdateSupported` value for the Volta method. No KB document mentions it.
- **Q3:** no module detail for `packages/runtime-t3/src/within.ts`. The module index (`30_Module_Index_Packages_B.md`) lists the file, but no detail document describes `within`.
- **Q4:** whether `registerRunningInstallation` calls `describeInstallation`, and what the `RESEEN_EVERY_MS` gate does with a `lastSeenAt` that is not yet one hour old.
- **Q6:** how an empty `voltaHome` string is handled (treated as given, or as absent).
- **Q7:** whether `--dry-run` and `--version` are checked in any argument position, or only at the start.
- **Q10:** the body of `setInstallationUpdate` and its behaviour when no row matches the `id`. The KB records call sites only.
- **Q11:** the field list of the installation record schema, so the `entry`-required rule is confirmed from source and not inferred.
- **Q12:** Volta's own source is outside the KB by design (boundary table). No fix is possible inside this KB.

## Code verification (run 161, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The `null` cases are right: no `node_modules` segment, or the segment at the path start (`src/install-prefix.ts:19`). The flat check is right (`:37-39`). The returned fields (`prefix`, `global: !posix`) were not stated. |
| 2 | PARTIAL | `method` is `volta` from `managedByVolta` (`src/installations.ts:89-93`). The `autoUpdateSupported` value is `method === 'npm-global'`, so `false` for Volta (`:107`). The answer did not give it. |
| 3 | NOT_IN_KB | Declined. The export is `within` at `packages/runtime-t3/src/within.ts:4`. |
| 4 | PARTIAL | `describeInstallation` is called at `src/installations.ts:147`. The reseen check `RESEEN_EVERY_MS` (one hour) returns the existing row at `:152`, so a 30-minute-old row returns without a write. The answer said this was uncertain. |
| 5 | CORRECT | The call at `src/index.ts:2724` is gated by `registersRunningInstallation(args)` and runs before `program.parseAsync()` at `:2728`. |
| 6 | PARTIAL | An empty `voltaHome` is falsy, so the `if (voltaHome)` branch is skipped and the `VOLTA_PACKAGE_IMAGE` pattern is used (`src/install-prefix.ts:50-51`, `:43`). The answer left it open. |
| 7 | CORRECT | Results match the rules: `['pull']` true; `['uninstall']`, `['--help']`, `['--dry-run','pull']`, `['status','--version']` false (`src/installations.ts:118-140`). |
| 8 | PARTIAL | The path `<teamai home>/installations.json` is right (`src/installations.ts:45`). The top-level keys written were not verified. |
| 9 | PARTIAL | `config.yaml` is right (`src/hermes-config.ts:16`). The `shell-hooks-allowlist.json` name was not verified. |
| 10 | NOT_IN_KB | Declined. The code returns without change when no row matches (`src/installations.ts:222`). |
| 11 | CORRECT | Invalid rows are dropped one by one and `[]` is returned only on read or parse errors (`src/installations.ts:53-68`). |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q5, Q7, Q11), PARTIAL 6/12 (Q1, Q2, Q4, Q6, Q8, Q9), INCORRECT 0/12, NOT_IN_KB 2/12 (Q3, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
