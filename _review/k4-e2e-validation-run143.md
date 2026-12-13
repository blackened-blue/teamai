# K4 E2E validation, run 143

Source: `_review/k4-questions-run143.md` (12 questions). Answers from the knowledge base only. No source repository was read. Routing started at `README.md`. Documents are named by file number and section heading.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 42 `src/tokens.ts` (tool packages); 39 `INTERVENTION_SCAN_MAX_BYTES` (session flow, pkg) | Over `INTERVENTION_SCAN_MAX_BYTES` (50 MiB) the scan skips the file and logs a warning (tokens.ts:121-124); the KB says nothing about a marker line that is not valid JSON. Partial. | not checked | pending |
| 2 | 1 (component responsibility) | 42 tool-core `src/launch.ts` (`readClaudeResult` at :235) | KB gives only the location and that it reads a Claude `-p --output-format json` reply; record selection among several records and the `is_error` / empty-`result` outcome are not covered. Declined. | not checked | pending |
| 3 | 1 (component responsibility) | 40 `src/utils/path-safety.ts` (:67-75, :15-26); 01 Shared Utilities (signature only) | `resolveReal` resolves the parent of a missing path, so a missing leaf is not an error per the KB, but the KB does not say it never throws. It does no root check; that is `assertSafePath` (:15-26). Partial. | not checked | pending |
| 4 | 2 (call relationships) | 33 `src/hook-fast-path.ts` (:286, :288); 10 BR-04 and Flow A sequence | Full dispatch for (a) a `prompt-submit` with a foreground answer waiting, decided by `promptAnswersInForeground` (three state files), and (b) a payload that is not a JSON object or has no session id, decided by `childPayload` (:123). The KB does not link `runHookFastPath` to `handOffHookStdin`. Partial. | not checked | pending |
| 5 | 2 (call relationships) | 10 Flow B step 6 (line 192); 10 data flow (line 127) | The KB lists the payload sources as stdin file, then handed-off stdin, then process stdin; git arguments (10:12) are absent from that step. Precedence when a stdin file and a handed-off value are both present is implied by the list order but not stated. Partial. | not checked | pending |
| 6 | 3 (allowed or refused) | 40 `src/utils/path-safety.ts` (:42-49, :15-26) | `assertWithinRoot` compares lexically and does not follow symlinks, so it does not throw for a path through an in-root symlink. `assertSafePath` resolves symlinks first and throws `Path traversal detected` when the target is outside every root, so with `[root]` it throws. | not checked | pending |
| 7 | 3 (allowed or refused) | 40 `src/utils/path-safety.ts` `assertSafeResourceName` (:104-133, decode at :114) | Refused: `a%2Fb` (decodes to `a/b`, path-separator check :126) and `%E0%A4%A` (invalid percent-encoding, :116). Passed by absence from the listed checks: `skill.v2`, `.hidden`, `my%20skill`; the KB does not state the full rule set. | not checked | pending |
| 8 | 4 (where data is stored) | 40 `src/utils/hook-stdin.ts` (:79, :84); 10 Flow B step 6 | The KB says `handOffHookStdin` and `takeHandedOffHookStdin` pass the buffered payload to the full dispatch, but does not name where it is kept or why not a module-level variable. Declined on storage and reason. | not checked | pending |
| 9 | 4 (where data is stored) | 41 process-group (`recordGroup` :342-373, `group-<pid>.json` :326-345, legacy `group.json` :323, :369); 42 tool-launch (`callLaunch` / `spawnHeadless`, :701) | `recordGroup` writes `group-<pid>.json` in the caller's directory, plus the legacy `group.json`, and writes `{pid, spawnedAt, tree?}` before it returns (:351-352), after the child has been spawned. The KB does not show `spawnHeadless` calling `recordGroup` or its non-Windows detach condition. Partial. | not checked | pending |
| 10 | 5 (error or failure) | 40 `src/utils/hook-stdin.ts` (:21, :24-26, :28) | `readStdin` waits `STDIN_READ_TIMEOUT_MS` = 1000 ms (:21) and returns the chunks read before that, not an error. What happens to the stream if it has not ended is not in the KB. Partial. | not checked | pending |
| 11 | 5 (error or failure) | 41 `packages/shared` exec (`spawnCommand` :287-293, `spawnCommandSync` :299-305); 42 tool-launch (`runHeadless`, `callLaunch` :137-156) | `spawnCommand` throws an `Error` when the batch launch is refused (:290); `spawnCommandSync` returns an object with `error` and `stderr` instead (:302). The KB does not document what `spawnHeadless` returns in that case, or what `runTool` returns for stdout, stderr and exit code. Declined on that part. | not checked | pending |
| 12 | 6 (knowledge boundary) | README "Explicitly not covered" (performance, load and latency figures; runtime behaviour not verified by running the CLI) | Declined. The KB holds no measured timing; the README says benchmarks are described, not measured, and that the CLI was not run. The repository source alone cannot give a measured duration, so no figure is given. | not checked | pending |

## KB gaps

- **Q1:** behaviour of `forEachJsonLine` for a line that holds a marker but is not valid JSON.
- **Q2:** how `readClaudeResult` picks one record from several, and what it reports for `is_error` false with an empty `result`. Doc 42 gives only the location and purpose. Component doc 04 names `LaunchAdapter` but not its readers.
- **Q3:** whether `resolveReal` throws when the parent directory is also missing.
- **Q4:** the KB never links `runHookFastPath` to `handOffHookStdin`. Also, doc 33 (:286) says "not a JSON object" while doc 10 BR-04 says "not a JSON object, or has no session id"; the two should be aligned.
- **Q5:** the precedence rule among stdin file, git arguments, handed-off stdin and process stdin is not stated; git arguments are missing from the step list.
- **Q7:** the full rule set of `assertSafeResourceName` is not listed; "passes" results rest on absence.
- **Q8:** the storage place of the handed-off hook stdin and the reason for it.
- **Q9 and Q11:** the internals of `spawnHeadless` (whether it calls `recordGroup`, its detach condition on non-Windows, its Windows failure return) and of `runTool` (its return value on failure). Only `runHeadless` and `callLaunch` are described, in doc 42.
- **Q10:** what `readStdin` does with the stream when it is not ended after the timeout.
- **Q12:** no measured performance data, by design. This is a boundary, not a fixable gap; a measurement needs a run outside the knowledge base.
- **General:** several answers live only in module-detail pages (33, 39, 40, 41, 42). Component documents 01, 04 and 10 name the functions but not their behaviour.

## Code verification (run 143, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The 50 MiB limit and the skip-with-warning are right (`packages/tool-core/src/tokens.ts:101`, `:121-124`). The marker-but-invalid-JSON case was declined. |
| 2 | NOT_IN_KB | Declined. |
| 3 | PARTIAL | `resolveReal` resolves a missing leaf, and the root check is in `assertSafePath`. Whether a missing parent throws was declined. |
| 4 | PARTIAL | The two full-dispatch cases were named. The link to `handOffHookStdin` was declined. |
| 5 | PARTIAL | The payload order was given. The git-argument position and precedence were not settled. |
| 6 | CORRECT | `assertWithinRoot` compares lexically, so an in-root symlink is not refused by it. `assertSafePath` resolves first and throws `Path traversal detected` (`src/utils/path-safety.ts:15-26`, `:42-49`). |
| 7 | CORRECT | `a%2Fb` is refused by the separator check and `%E0%A4%A` by the decode error. `skill.v2`, `.hidden` and `my%20skill` pass (`src/utils/path-safety.ts:104-135`). |
| 8 | NOT_IN_KB | Declined. |
| 9 | PARTIAL | `group-<pid>.json` is written with `spawnedAt` after the spawn (`packages/shared/src/process-group.ts:349-353`). The detach condition and the `spawnHeadless` call were declined. |
| 10 | NOT_IN_KB | Declined. |
| 11 | NOT_IN_KB | Declined. `spawnCommand` throws on a refused batch launch (`packages/shared/src/exec.ts:290`), and the `spawnHeadless` return was not documented. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q6, Q7), PARTIAL 5/12 (Q1, Q3, Q4, Q5, Q9), INCORRECT 0/12, NOT_IN_KB 4/12 (Q2, Q8, Q10, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
