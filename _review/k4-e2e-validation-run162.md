# K4 end-to-end validation, run 162

Source: `_review/k4-questions-run162.md` (12 questions). Answers use the knowledge base only, starting from `README.md` and following its routing rules. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `22_Module_Index_Root_B.md` (row `src/machine-id.ts`); `33_Module_Detail_Root_B.md` §machine-id.ts | Partial: the KB says the module derives the host machine id and the local-agent and instance ids from it, without the install path leaving the machine; the three inputs, the path reduction and the hex length are not documented. | not checked | pending |
| 2 | 1 (component responsibility) | `41_Module_Detail_Packages_Core.md` §redact.ts (`redactJson`, `:197-209`) | `redactJson` masks strings with `patterns: false`, so only the literal env-value layer runs and the shape patterns do not; it recurses arrays and objects, masking keys and values; values that are neither strings, arrays nor objects are returned unchanged. | not checked | pending |
| 3 | 1 (component responsibility) | `41_Module_Detail_Packages_Core.md` §redact.ts (`collectEnvSecrets`, `redactWithEnv`); `01_Shared_Utilities_Design.md` (`redact.ts` row) | Partial: `collectEnvSecrets` scans the env for names matching `SECRET_NAME_PATTERN` with values of 8+ characters that are not existing absolute paths; the KB does not say `redact` reads `process.env` (its signature is `redact(text, options)`); `redactWithEnv` combines both layers using `collectEnvSecrets`. | not checked | pending |
| 4 | 2 (call relationships) | `33_Module_Detail_Root_B.md` §launch-registry.ts; `04_Tool_Adapters_Design.md` (`launchAdapterOf`, `executableOf`) | Declined: the KB does not document `toolCommandEnv`, its helpers or its fallback order; it covers only `launchAdapterOf` and `executableOf`. | not checked | pending |
| 5 | 2 (call relationships) | `41_Module_Detail_Packages_Core.md` §process-group.ts (`stopProcess`, `TREE_KILL_FLAGS`) | Partial: on Windows the stop runs `taskkill` with `/T` and `/F` (`TREE_KILL_FLAGS`, `:752`, `:786-788`); the KB does not say what the returned promise resolves with on that path. | not checked | pending |
| 6 | 3 (allowed or refused) | `41_Module_Detail_Packages_Core.md` §redact.ts (`collectEnvSecrets`, `:129-144`) | Partial: `SSH_KEY` is excluded because `/etc/hosts` is an existing absolute path (`:139`); `DEPLOY_KEY` is returned only if its name matches `SECRET_NAME_PATTERN`, whose regex the KB does not give, since its value is 8+ characters and not an existing path. | not checked | pending |
| 7 | 3 (allowed or refused) | `42_Module_Detail_Tool_Packages.md` §tool-cursor (`src/definitions.ts`, `src/launch.ts`); `33_Module_Detail_Root_B.md` §launch-registry.ts | Declined for the return value: `launchTargetOf` is not in the KB; the KB says Cursor's facts declare `launch: 'cursor'` (`definitions.ts:40`) and its launch adapter runs the `cursor-agent` executable (`launch.ts:7`), but does not link these to `launchTargetOf`. | not checked | pending |
| 8 | 4 (where data is stored) | `41_Module_Detail_Packages_Core.md` §process-group.ts (`recordGroup`, `writeGroup`, `:323-373`, `:420-429`) | Partial: it writes `group-4242.json` in the directory (the per-group file; the legacy `group.json` is also written); first `{ pid, spawnedAt, tree? }`, then after the start is read it rewrites the file with the start, through a `.tmp` file and a rename; the exact key layout of the rewrite is not given. | not checked | pending |
| 9 | 4 (where data is stored) | `33_Module_Detail_Root_B.md` §machine-id.ts (`:27`, `:37-41`, `:60-86`) | Partly answered: the KB records an in-process cache only and no file write; a new process repeats the platform read (`ioreg` on macOS, `reg` on Windows, then hostname). "No file" is inferred from the absence of a write, not stated. | not checked | pending |
| 10 | 5 (error or failure) | `41_Module_Detail_Packages_Core.md` §redact.ts (`SECRET_PATTERNS`, `:79-97`; `redact`, `:150-190`) | Declined for the exact return value: the KB says PEM blocks are one of the `SECRET_PATTERNS` and that the shape layer runs by default, but does not give the PEM regex or the replacement output. | not checked | pending |
| 11 | 5 (error or failure) | No KB document covers `toolCommandEnv`; searched `33`, `04`, `43_Module_Detail_Scripts_Plugin_Website.md` §tool-home-env | Declined: the KB does not describe the missing-root behaviour or a runtime fix message; the only related text is a lint message ("Take a tool's home variables from toolCommandEnv in src/launch-registry.ts") from `teamai/tool-home-env`, which is not the runtime message. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` §Cognitive boundary declaration (Explicitly not covered; Low-confidence areas) | Declined: the KB contains no timing figures and excludes performance and latency figures; the CLI was not run against a real home directory, so no measurement exists here. | not checked | pending |

## KB gaps

- `src/machine-id.ts`: the inputs to `deriveLocalAgentId`, how the install path is reduced, and the output hex length. The function is named only in the index row (`22_Module_Index_Root_B.md`) and the caller line (`33_Module_Detail_Root_B.md`).
- `packages/shared/src/redact.ts`: the `SECRET_NAME_PATTERN` regex (needed for Q6), the PEM pattern and its replacement output (Q10), and whether `redact` reads `process.env` (Q3).
- `src/launch-registry.ts`: `toolCommandEnv` and `launchTargetOf` are not documented in any KB document. The launch-registry section covers only `launchAdapterOf`, `executableOf`, `LAUNCH_ORDER` and `toolsWith` (Q4, Q7, Q11).
- `packages/shared/src/process-group.ts`: the resolved value of `stopProcess` on Windows (Q5); the exact rewrite fields of the group record and the legacy `group.json` writer (Q8). The file is 887 lines and was read only at its header and exports (`29_Module_Index_Packages_A.md`, scope note), so helper-level answers are shallower than for `redact.ts`.
- Machine id persistence: the KB states the in-process cache only, not whether anything is written to disk (Q9).
- Performance figures (Q12): excluded by design (README boundary table). No KB document can answer this.

## Code verification (run 162, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. The code takes `agentType`, `machineId` and `installPath`, reduces the path to the first 8 hex of its SHA-1, and returns the first 16 hex of SHA-1 over the three joined (`src/machine-id.ts:116-120`). |
| 2 | CORRECT | Strings are masked with `patterns: false`, arrays and objects are walked (keys and values), and other values are returned as they are (`packages/shared/src/redact.ts:197-208`). |
| 3 | PARTIAL | `collectEnvSecrets` and `redactWithEnv` were named. The claim that `redact` does not read `process.env` was not verified. |
| 4 | NOT_IN_KB | Declined. `toolCommandEnv` has a `delivered` branch that starts from `instance?.home` (`src/launch-registry.ts:164-180`). The fallback order was not answered. |
| 5 | PARTIAL | On Windows the stop runs `taskkill /pid <pid> /T /F` with `windowsHide` and returns the `exit` promise (`packages/shared/src/process-group.ts:752`, `:786-790`). The answer did not state the resolved value. |
| 6 | PARTIAL | `SSH_KEY` is excluded because `/etc/hosts` is an existing absolute path. `DEPLOY_KEY` matches `SECRET_NAME_PATTERN` (`packages/shared/src/redact.ts:59`, `KEY`) and is returned. The answer did not state the regex or the final result. |
| 7 | NOT_IN_KB | Declined. `launchTargetOf('cursor')` returns `{ name, tool: 'cursor' }` when `cursor` is a launch tool (`src/launch-registry.ts:108-114`). |
| 8 | PARTIAL | The per-group file name and the rewrite-with-start were stated. They were not verified against `packages/shared/src/process-group.ts:323-429`. |
| 9 | PARTIAL | The in-process cache and the platform reads were stated. The "no file" claim was inferred and not verified. |
| 10 | NOT_IN_KB | Declined. The PEM pattern is at `packages/shared/src/redact.ts:80`. The output was not given. |
| 11 | NOT_IN_KB | Declined, and the KB has no runtime message. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q2), PARTIAL 5/12 (Q3, Q5, Q6, Q8, Q9), INCORRECT 0/12, NOT_IN_KB 5/12 (Q1, Q4, Q7, Q10, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (1 + 1) / 12 = 16.7%.
