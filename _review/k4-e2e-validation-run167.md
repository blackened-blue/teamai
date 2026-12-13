# K4 E2E validation, run 167

Source of questions: `_review/k4-questions-run167.md` (12 questions).
Method: `README.md` routing. Rule 1 (one component) led to `05_Runtimes_Design.md`. Its Code Entry and Configuration sections do not cover the T3 or sandbox files named in the questions, so the file-level route was used: the Module Index (`29`, `30`) and the Module Detail (`41`) for the packages. The Shared Utilities overview (`01`) was used for `packages/shared`. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `30_Module_Index_Packages_B.md`, row `src/place.ts` (:48) and the scope note (:108) | Not covered: the KB names `place.ts` and its exports (`placeHandlers`, `handleFor`, `projectAt`), but not `projectFor` or the conditions before `options.added.add`. The index says `place.ts` (573 lines) was not read in full, so its behaviour is unverified. | not checked | pending |
| 2 | 1 (component responsibility) | `41_Module_Detail_Packages_Core.md`, `bounded-tail.ts` (`boundedEnds` :59-77) | Keeps the first `head` and last `tail` UTF-16 units itself; the KB does not say it hands the end to another function (the premise is not supported). It joins the parts with a newline "when cut" (:74), but the exact cut condition is not stated. | not checked | pending |
| 3 | 1 (component responsibility) | `41_Module_Detail_Packages_Core.md`, `deadline.ts` (`by` :13-22, comments :3, :12) | `by()` races the work against a timer and returns `done` or `late`. It does not cancel, stop or abort the work; the work keeps running after `late`. | not checked | pending |
| 4 | 2 (call relationships) | `41_Module_Detail_Packages_Core.md`, `runtime.ts` `open` (:230, :232) and `sweep.ts` (:17, :28-92, :89) | `open` calls `void sweep({ provider, journal, warn })` at `runtime.ts:232` with no `await`, so it does not wait for the sweep. The removal deadline is `by` from `deadline.ts`, with `SWEEP_MS = 6 * COMMAND_MS` (`sweep.ts:17`, used at `:89`). Whether `accepted` is written before the sweep is not stated (the accepted line is built at `:230`). | not checked | pending |
| 5 | 2 (call relationships) | `30_Module_Index_Packages_B.md`, `place.ts` row; `41_Module_Detail_Packages_Core.md`, `runtime-kit` `registerThrough` callers (:330) | Declined: the KB does not list the callers of `options.added.drop` or their enclosing function. It records only `place.ts:92` as a caller of `registerThrough`. | not checked | pending |
| 6 | 3 (allowed or refused) | `41_Module_Detail_Packages_Core.md`, `regular-file.ts` (flags :16, :19; `readRegularFileSync` :116-144; `readRegularFileNoLink` :92-110); `01_Shared_Utilities_Design.md`, Flow 2 (:173-176) | `readRegularFileNoLink` rejects a symlink: `lstat` at `:93` and `:95`, `O_NOFOLLOW` via `NONBLOCKING_READ_NO_LINK` (`:19`, `:99`), `ELOOP` mapped to `NotRegularFileError` (`:101`). For `readRegularFileSync`, the KB checks the opened handle's type (`:121-125`) but does not name its open flags. The KB conflicts with itself on `readRegularFile` (see gaps). | not checked | pending |
| 7 | 3 (allowed or refused) | `30_Module_Index_Packages_B.md`, `place.ts` row and scope note (:108) | Declined: the KB gives no skip conditions for `projectFor` and does not describe what happens when `mainCheckout(s.checkout)` rejects. | not checked | pending |
| 8 | 4 (where data is stored) | `01_Shared_Utilities_Design.md`, `getUserHome()` (:42-44); `41_Module_Detail_Packages_Core.md`, `home.ts` `memberHome()` (:62-65); `30_Module_Index_Packages_B.md`, `added-projects.ts` row (:38) | Partly: with no install home, `getUserHome()` returns `memberHome()`, which reads `HOME` first, so the home is `/home/member`. The KB does not give the `added-projects` file name, its path, or the functions that build it. | not checked | pending |
| 9 | 4 (where data is stored) | `41_Module_Detail_Packages_Core.md`, `warm.ts` `scratchOf` (:188-200), `WARM_BY` (:38), `removeLeftScratch` (:51-60) | The scratch directory is made with `mkdtemp` under `os.tmpdir()` (`:189`), named `teamai-warm-<pid>-*`. The process identifier in the name is the pid. | not checked | pending |
| 10 | 5 (error or failure) | `30_Module_Index_Packages_B.md`, `added-projects.ts` row (:38) | Declined: the KB records no file format, parse, or recovery behaviour for `added-projects.json`, so the truncated-file outcome is not stated. | not checked | pending |
| 11 | 5 (error or failure) | `41_Module_Detail_Packages_Core.md`, `bounded-tail.ts` (`boundedEnds` :59-77; `text()` drops a leading low surrogate :46-49) | Not settled: the KB does not state the output when the stream fits within `head + tail` (no cut). The expected string and its length are therefore not in the KB. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, "Explicitly not covered" (performance, load and latency figures) and "Runtime behaviour not verified"; `41_Module_Detail_Packages_Core.md`, `warm.ts` section (no timing) | Declined: the KB has no measured timing for `removeLeftScratch()`. Performance figures are outside the knowledge base. | not checked | pending |

## KB gaps

- **runtime-t3 file detail is missing.** No Module Detail document covers `packages/runtime-t3` (`place.ts`, `added-projects.ts`). The index (`30`) lists the files and flags `place.ts` as not read in full. Questions 1, 5, 7, 8 (path part) and 10 cannot be answered from the KB. The `05_Runtimes_Design.md` component document names the T3 runtime only at the bin and driver level.
- **`boundedEnds` delegation and cut rules.** The KB does not say whether `boundedEnds` calls an existing function for the tail, and does not define "cut" precisely or the output for a stream that fits (questions 2 and 11).
- **Conflict on link refusal in `packages/shared`.** `01_Shared_Utilities_Design.md` Flow 2 (:174) says `readRegularFile` opens with `O_NOFOLLOW` on POSIX. `41_Module_Detail_Packages_Core.md` gives `O_NOFOLLOW` only to `NONBLOCKING_READ_NO_LINK` (:19) and says `readRegularFileNoLink` is the link-refusing read. The open flags of `readRegularFileSync` are not stated in either document (question 6). Needs a source check, which this run did not do.
- **Write order in `runtime-sandbox` `open`.** The KB places the accepted-line construction (`:230`) before the sweep call (`:232`), but does not say when the accepted event is written (question 4).
- **Undefined constant.** `SWEEP_MS = 6 * COMMAND_MS` is given, but the value of `COMMAND_MS` is not in the KB (question 4).
- **Performance figures** are not in the KB by design (question 12).

## Code verification (run 167, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. |
| 2 | PARTIAL | The head is kept directly. The end is handed to `boundedTail(tail)` (`packages/runtime-sandbox/src/bounded-tail.ts`, `boundedEnds`), so the answer's "premise not supported" was wrong. The newline rule is `pushed > head + tail` (`text()`). |
| 3 | CORRECT | `by` races the work against a timer and returns `done` or `late` (`packages/runtime-sandbox/src/deadline.ts:13-20`). It does not cancel the work, and the work goes on (doc comment `:12`). |
| 4 | PARTIAL | `open` calls `void sweep(...)` without `await` (`packages/runtime-sandbox/src/runtime.ts:232`). The removal bound is `by(Date.now() + SWEEP_MS, ...)` (`src/sweep.ts:17`, `:89`). The order of the accepted write was not stated. |
| 5 | NOT_IN_KB | Declined. |
| 6 | PARTIAL | `readRegularFileNoLink` uses `lstat` and `O_NOFOLLOW` (`packages/shared/src/regular-file.ts:19`, `:93`). The open flags of `readRegularFileSync` (`NONBLOCKING_READ`, `:16`) have no `O_NOFOLLOW`, which the answer did not state. |
| 7 | NOT_IN_KB | Declined. |
| 8 | PARTIAL | The file is `~/.teamai/runtime-state/t3/added-projects.json` (`packages/runtime-t3/src/added-projects.ts:13`, `src/main.ts:141`). The answer declined the file name. |
| 9 | CORRECT | The scratch directory is made with `mkdtempSync` under `os.tmpdir()` with prefix `teamai-warm-<pid>-` (`packages/runtime-sandbox/src/warm.ts:189`). |
| 10 | NOT_IN_KB | Declined. |
| 11 | NOT_IN_KB | Declined. From the code the result is a lone high surrogate `\uD83D` of length 1, since the low half is dropped by `text()`. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q3, Q9), PARTIAL 4/12 (Q2, Q4, Q6, Q8), INCORRECT 0/12, NOT_IN_KB 5/12 (Q1, Q5, Q7, Q10, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
