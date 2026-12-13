# K4 E2E validation, run 155

Knowledge base only. Question set: `_review/k4-questions-run155.md`. Routing followed from `README.md`: Rule 1 and the module-detail routes (docs 32, 33, 34, 41, 42), Rule 2 (Technical Architecture chapter 3 checked, no chain for these questions), Rule 4 (cognitive boundary). Baseline commit per the KB: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `41_Module_Detail_Packages_Core.md`, redact.ts section; `01_Shared_Utilities_Design.md`, module map (redact.ts row) | `collectEnvSecrets` decides from the variable name, using `SECRET_NAME_PATTERN` (redact.ts:59, used at :135); `redact` is described only by value (literal env values) and text shape patterns, and the KB names no name check in it. | not checked | pending |
| 2 | 1 (component responsibility) | `33_Module_Detail_Root_B.md`, pid-monitor.ts section (lines 753-759) | Declined: the KB says `resolveMonitorPid` walks up from the hook's parent to the first non-shell process, but does not name `walkToNonShell`, `commOf`, `ppidOf` or the walking logic. | not checked | pending |
| 3 | 1 (component responsibility) | `32_Module_Detail_Root_A.md`, env-resolution.ts section (lines 908-919); `15_Additional_Modules_Design.md`, section 2 | Declined: the KB does not describe `teamSecretsOf`, `environmentValuesOf`, or any warning on short declared secrets. The only related item is `MIN_DECLARED_SECRET_LENGTH = 4` at redact.ts:65 (41), which the KB does not tie to these functions. | not checked | pending |
| 4 | 2 (call relationships) | `33_Module_Detail_Root_B.md`, pid-monitor.ts section; `41_Module_Detail_Packages_Core.md`, process-group.ts section (`sendSignal`, lines 509-525); `teamai-cli-Technical-Architecture.md` chapter 3 (no chain for this) | Partly answered, and the KB conflicts with the premise: `isProcessAlive` calls `kill(pid, 0)` directly (pid-monitor.ts:231-237), not through process-group.ts; `sendSignal` maps `EPERM` to `denied`, but the KB does not say what `isProcessAlive` returns on `EPERM`. | not checked | pending |
| 5 | 2 (call relationships) | `42_Module_Detail_Tool_Packages.md`, tool-pi section (`src/pi-session.ts`, lines 903-907); `42_Module_Detail_Tool_Packages.md`, tool-core `src/tokens.ts` (`forEachJsonLine`, line 108) | Declined in part: `readPiSession` (pi-session.ts:39) is documented as reading Pi JSONL with cache usage counted apart, but the KB names no shared reader, no marker string and no skip line; `forEachJsonLine` (tokens.ts:108, streams lines containing given markers) is a candidate only, not linked to `readPiSession`. | not checked | pending |
| 6 | 3 (allowed or refused) | `41_Module_Detail_Packages_Core.md`, lookpath.ts section (`findOnPath`, lines 98-118; `SAFE_BIN_RE` at :31) | No: `findOnPath` returns null for any name that does not match `SAFE_BIN_RE`, which allows no `/`; the check is at lookpath.ts:104. | not checked | pending |
| 7 | 3 (allowed or refused) | `42_Module_Detail_Tool_Packages.md`, tool-pi section (`definitions.ts:28`, `sessions.ts:10`); `04_Tool_Adapters_Design.md`, Data Model and Common Issues | Partly answered: `sessions.ts:10` passes `!process.env.PI_CODING_AGENT_SESSION_DIR` as the third constructor argument, which is false when the variable is set; the KB does not give that parameter's name or what the flag does inside `PiAdapter`, so whether the project file is still read is not established. The documented lookup order puts the env var before the `sessionDir` setting. | not checked | pending |
| 8 | 4 (where data is stored) | `15_Additional_Modules_Design.md`, section 2 (secret-store.ts:63-73); `34_Module_Detail_Root_C.md`, secret-store.ts section | Answer: `<teamai home>/secrets/teams/<sha256>.json` (`~/.teamai/secrets/teams/...` by default); the hashed string is the repo identity from `repoIdentity()` (secret-store.ts:99). The KB conflicts on its source: doc 15 says the configured repo URL, doc 34 says the remote URL when it is a URL, else the configured URL, else the local path. | not checked | pending |
| 9 | 4 (where data is stored) | `42_Module_Detail_Tool_Packages.md`, tool-pi section (`session-adapter.ts`, `isReady`, line 283) | Declined: the KB says `isReady` takes a project path that defaults to the working directory, but does not describe `sessionDir` resolution, the storage roots it checks, or any absolute directory for `/work/app`. | not checked | pending |
| 10 | 5 (error or failure) | `33_Module_Detail_Root_B.md`, pid-monitor.ts section (lines 753-759) | Declined: the KB has no `walkToNonShell`, `commOf` or `ppidOf`, so the return value and stop line for this input are not documented. | not checked | pending |
| 11 | 5 (error or failure) | `42_Module_Detail_Tool_Packages.md`, tool-pi section (`pi-session.ts`, lines 903-907) | Declined: the KB says cache reads and writes are counted apart from `input` and maps `cacheRead` and `cacheWrite`, but it describes no de-duplication by id and timestamp, so the totals cannot be derived. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, Cognitive boundary, "Explicitly not covered" table (performance row, line 90) and "Runtime behaviour that was not verified" row (line 89) | Declined: the KB states that performance and latency figures are not covered, and that the CLI was not run to verify runtime behaviour; no median or measurement method is recorded. | not checked | pending |

## KB gaps

- `walkToNonShell` internals and the `resolveMonitorPid` argument flow: `commOf`, `ppidOf`, stop condition (Q2, Q10). Doc 33 gives only the high-level walk.
- `isProcessAlive` call chain and its `EPERM` result. Doc 33 says it calls `kill(pid, 0)` directly; doc 41 lists `pid-monitor.ts:238` as a `mayBeRunning` caller. The KB does not reconcile the two (Q4).
- `env-resolution.ts` functions `teamSecretsOf` and `environmentValuesOf`, and how short declared secrets are dropped or warned about (Q3). Doc 32 covers the resolution order only.
- The shared reader `readPiSession` passes, its marker string, and its skip line (Q5). `forEachJsonLine` is only a candidate.
- The name and effect of the `PiAdapter` constructor flag (Q7).
- `PiAdapter.isReady` storage roots and how a project `sessionDir` is resolved (Q9).
- The `readPiSession` de-duplication rule for repeated assistant lines (Q11).
- Source of the team secret file identity: doc 15 and doc 34 disagree (Q8).
- Technical Architecture chapter 3 has no call chains for PID monitoring, secret-store reads, or Pi session reading, so Rule 2 gave no hops for Q2, Q4 and Q5.
- Performance measurement (Q12): excluded by design (README cognitive boundary).

## Code verification (run 155, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `collectEnvSecrets` decides from the name with `SECRET_NAME_PATTERN` (`packages/shared/src/redact.ts:135`). `redact` works on values. |
| 2 | NOT_IN_KB | Declined. |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | The answer said `isProcessAlive` calls `kill(pid, 0)` directly. The source delegates to `mayBeRunning` (`src/pid-monitor.ts:237-239`). The answer flagged the conflict, but its own statement is inaccurate. |
| 5 | NOT_IN_KB | Declined in most parts. |
| 6 | CORRECT | `findOnPath` returns null for a name that fails `SAFE_BIN_RE`, which excludes `/` (`packages/shared/src/lookpath.ts:31`, `:104`). |
| 7 | PARTIAL | The third constructor argument was stated (`packages/tool-pi/src/sessions.ts:10`). Its effect was declined. |
| 8 | PARTIAL | The path `<teamai home>/secrets/teams/<sha256>.json` is right. The hashed string was flagged as conflicting in the KB. |
| 9 | NOT_IN_KB | Declined. |
| 10 | NOT_IN_KB | Declined. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q1, Q6), PARTIAL 3/12 (Q4, Q7, Q8), INCORRECT 0/12, NOT_IN_KB 6/12 (Q2, Q3, Q5, Q9, Q10, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
