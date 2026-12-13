# K4 E2E validation, run 182

Scope: answers taken from the knowledge base only (baseline `56fabd9e`). No source file was read. Questions: `_review/k4-questions-run182.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 21_Module_Index_Root_A.md row `bridged-team-hooks.ts` (:36); 32_Module_Detail_Root_A.md, section bridged-team-hooks.ts, Events and Block decision (:222, :224) | Not covered: the KB names no function that combines several matching hooks' decisions and says nothing about several PreToolUse blocks. It only states that exit code 2 blocks, with the reason as trimmed stderr or `Blocked by team hook <id>`. | not checked | pending |
| 2 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, section journal.ts, `holdFile` and `releaseHold` (:297-298) | `holdFile` decides: a live holder whose pid can run and whose hold is younger than `HOLD_STALE_MS` (60 s) makes the caller wait 50 ms; otherwise the stale hold is released (:176), by the rename-aside and removal in `releaseHold` (:127-142). | not checked | pending |
| 3 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, section places.ts, `PlaceWork` and `settled` (:334-338) | `release(handle)` records the release (adds the handle to the `released` set, :52); `settled(handle, ms)` makes a close wait: it returns true at once when nothing is pending, otherwise it races the pending work against an `ms` timer and resolves false on timeout. The KB does not say a person triggers the release. | not checked | pending |
| 4 | 2 (call relationships) | 32_Module_Detail_Root_A.md, section bridged-team-hooks.ts, Cache or state paths (:226) | Partly covered: a team-hook file that fails the hook-file schema is `invalid`, with the schema issues as the error. Declined: the KB does not say whether `runEvent` runs, names no stderr-message builder, and gives no call path from `runBridgedTeamHooks` to one. | not checked | pending |
| 5 | 2 (call relationships) | 41_Module_Detail_Packages_Core.md, section journal.ts, `update` and `read` (:289, :293) | Partly covered: `update` holds the key (:77) and then throws `<file> cannot be read ..., so it is not written over` (:82). The KB does not give the call order before that throw and does not say whether `change` is called; it states that no write happens. | not checked | pending |
| 6 | 3 (allowed or refused) | 21_Module_Index_Root_A.md row (:36); 32_Module_Detail_Root_A.md, section bridged-team-hooks.ts (:218-230) | Declined: neither document mentions `TEAMAI_HOOKS_DISABLED` or any description test that decides which entries run. | not checked | pending |
| 7 | 3 (allowed or refused) | 41_Module_Detail_Packages_Core.md, section journal.ts, `hold` (:299; queue at :184, :195-197) | The second call waits: same-process calls queue on `queued`, and the wait ends when the first release runs. A wait longer than `HOLD_STALE_MS` "stops waiting for an in-process holder" (:207); the KB does not say whether that rejects or proceeds. | not checked | pending |
| 8 | 4 (where data is stored) | 41_Module_Detail_Packages_Core.md, section journal.ts, File pattern (:290) and `write` (:292) | The file is `/x/dir/a%2Fb%20c.json`, using the file pattern `<dir>/<encodeURIComponent(key)>.json`; the encoding is JavaScript's standard function, which the KB does not restate. The record is written to a temp file at mode 0o600 and renamed into place, so the final file is 0o600 (the directory is created at 0o700). | not checked | pending |
| 9 | 4 (where data is stored) | 41_Module_Detail_Packages_Core.md, section journal.ts, `HoldPidSchema` (:295) and `holdFile` (:298) | The lock is a file in the `dir` given to `hold(dir, key)`, named by the first 32 hex characters of the SHA-256 of the key; its text is `<pid> <uuid>`. The KB gives the signature `holdFile(dir, file)` and does not state the full path explicitly. | not checked | pending |
| 10 | 5 (error or failure) | 32_Module_Detail_Root_A.md, section bridged-team-hooks.ts (:226); 10_Hooks_Design.md (no bridge coverage) | Declined on exit code, stdout and stderr: the KB says only that a file failing the hook-file schema is `invalid`, with the schema issues as the error. It does not say whether `{"hooks": "none"}` fails the schema, and gives no reply shape. | not checked | pending |
| 11 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md, section journal.ts, `read` (:289, :55-57) and `update` (:293, :82) | `read(key)` returns `unreadable`, with `file` and `why` (the schema error text via `z.prettifyError`). `update` on that key throws and does not overwrite the file. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, "Explicitly not covered" table (row: performance, load and latency figures) | Declined: the KB records no latency figures; the README says performance is not covered and benchmarks are described, not measured. | not checked | pending |

## KB gaps

- `bridged-team-hooks.ts` has no section in 10_Hooks_Design.md, though the module index assigns it to C5 Hooks. Its only coverage is the module index (21) and module detail (32). Neither names the function that combines several hooks' decisions (Q1), `runEvent` or the stderr-message builder (Q4), or `TEAMAI_HOOKS_DISABLED` and the entry-description test (Q6).
- The reply shape (exit code, stdout, stderr) for an invalid team-hook file is not documented (Q10).
- `hold`: the KB does not say whether a wait longer than `HOLD_STALE_MS` rejects or proceeds (Q7).
- `update`: the call order before the unreadable-record throw, and whether `change` is called, are not stated (Q5).
- `holdFile` to `releaseHold`: the KB gives the stale-hold outcome at :176 but does not name the call (Q2).
- Routing gap: 67_Deep_Branches_Round23.md lists "team-hook bridge reply formats" in the README index, and it may answer Q4 and Q10. The README routing does not point there, so it was not read.
- Routing gap: the README has no quick-navigation row for `packages/runtime-kit` primitives (`journal.ts`, `places.ts`). I routed them to 41 and 29, because 05_Runtimes_Design.md covers them only at protocol level.
- No performance or latency figures for the hook path (Q12). This is a declared boundary, not a gap to fill.

## Code verification (run 182, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. |
| 2 | CORRECT | A live holder younger than `HOLD_STALE_MS` makes the caller wait, otherwise the hold is taken over (`packages/runtime-kit/src/journal.ts:169`, `:103`). |
| 3 | PARTIAL | `release` records the handle and `settled` waits for pending work. The `places.ts` code was not verified. |
| 4 | PARTIAL | An invalid team-hook file returns a `none` reply with the invalid-file message before any event runs (`src/bridged-team-hooks.ts:382`). The answer declined this. |
| 5 | PARTIAL | The unreadable-record throw and the no-write rule are right (`packages/runtime-kit/src/journal.ts:82`). The call order was declined. |
| 6 | NOT_IN_KB | Declined. The kill switch is `TEAMAI_HOOKS_DISABLED=1` or `true` (`src/types.ts:4217-4221`), which the answer did not mention. |
| 7 | PARTIAL | Same-process calls queue, and the wait is bounded by `HOLD_STALE_MS` (`packages/runtime-kit/src/journal.ts:207`). The reject-or-proceed result was left open. |
| 8 | CORRECT | The file is `<dir>/<encodeURIComponent(key)>.json` (`packages/runtime-kit/src/journal.ts:38`), so `a/b c` becomes `a%2Fb%20c.json`. The temp file is written at 0600 (`:66`) and the directory at 0700 (`:62`). |
| 9 | CORRECT | The lock is in the given directory, named by the first 32 hex characters of the SHA-256 of the key (`packages/runtime-kit/src/journal.ts:192`). |
| 10 | NOT_IN_KB | Declined. The exit code, stdout and stderr were not stated. |
| 11 | CORRECT | `read` returns `unreadable` with `file` and `why`, and `update` throws without overwriting (`packages/runtime-kit/src/journal.ts:49-57`, `:82`). |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q2, Q8, Q9, Q11), PARTIAL 4/12 (Q3, Q4, Q5, Q7), INCORRECT 0/12, NOT_IN_KB 3/12 (Q1, Q6, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7%.
